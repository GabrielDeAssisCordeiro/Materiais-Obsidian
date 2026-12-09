---
titulo: "Lab 08: VPN site-to-site com WireGuard"
aliases:
  - "Lab 08"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[VPN IPsec SSL e WireGuard]]"
  - "[[Fragmentacao e MTU]]"
  - "[[Firewalls]]"
---

# Lab 08: VPN site-to-site com WireGuard

## Resumo
**Objetivo:** Interligar duas redes remotas (Site A e Site B) por um túnel WireGuard, com roteamento entre as LANs, e comprovar que o tráfego é cifrado.

**Pré-requisitos:** Conhecer [[VPN IPsec SSL e WireGuard]]; duas VMs/containers Linux (gateways) e dois hosts de LAN (ou *namespaces*); `sudo`, `wireguard-tools` e Wireshark/tcpdump.

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Underlay:** `198.51.100.0/24` (gateway A `198.51.100.10`, gateway B `198.51.100.20`).
- **LANs:** Site A `10.1.0.0/24` (gateway `10.1.0.1`, host `10.1.0.10`); Site B `10.2.0.0/24` (gateway `10.2.0.1`, host `10.2.0.10`).
- **Túnel:** `10.99.0.0/30` (A `10.99.0.1`, B `10.99.0.2`), UDP `51820`.

## Como funciona
### Topologia
```mermaid
graph LR
  HA["Host A 10.1.0.10"] --- GA["Gateway A wg0 10.99.0.1 | eth0 198.51.100.10"]
  GA == "Túnel WireGuard UDP 51820 (cifrado)" === GB["Gateway B wg0 10.99.0.2 | eth0 198.51.100.20"]
  GB --- HB["Host B 10.2.0.10"]
```

### Passo a passo
1. **Instale e gere as chaves** em cada gateway:
```bash
sudo apt update && sudo apt install -y wireguard tcpdump
umask 077
wg genkey | tee privada | wg pubkey > publica
cat publica          # envie a CHAVE PÚBLICA ao outro lado (a privada nunca sai do equipamento)
```
2. **Gateway A**, `/etc/wireguard/wg0.conf`:
```text
[Interface]
Address = 10.99.0.1/30
PrivateKey = <CHAVE_PRIVADA_A>
ListenPort = 51820
MTU = 1420

[Peer]
PublicKey = <CHAVE_PUBLICA_B>
Endpoint = 198.51.100.20:51820
AllowedIPs = 10.99.0.2/32, 10.2.0.0/24
PersistentKeepalive = 25
```
3. **Gateway B**, `/etc/wireguard/wg0.conf` (espelhado):
```text
[Interface]
Address = 10.99.0.2/30
PrivateKey = <CHAVE_PRIVADA_B>
ListenPort = 51820
MTU = 1420

[Peer]
PublicKey = <CHAVE_PUBLICA_A>
Endpoint = 198.51.100.10:51820
AllowedIPs = 10.99.0.1/32, 10.1.0.0/24
PersistentKeepalive = 25
```
4. **Habilite o encaminhamento** e o firewall nos dois gateways:
```bash
sudo sysctl -w net.ipv4.ip_forward=1
echo "net.ipv4.ip_forward=1" | sudo tee /etc/sysctl.d/99-forward.conf
sudo ufw allow 51820/udp        # se houver firewall
sudo wg-quick up wg0 && sudo systemctl enable wg-quick@wg0
```
5. Configure o **gateway padrão** dos hosts de LAN apontando para o seu gateway (`10.1.0.1` e `10.2.0.1`).
6. **Teste:** `sudo wg show`; do Host A, `ping 10.2.0.10`; `traceroute 10.2.0.10` (deve passar por `10.99.0.1` e `10.99.0.2`).
7. **Comprove a criptografia:** no gateway A, `sudo tcpdump -ni eth0 udp port 51820` durante o ping (você verá só UDP opaco) e `sudo tcpdump -ni wg0 icmp` (você vê o ICMP em claro dentro do túnel).
8. **MSS/MTU:** `ping -M do -s 1392 10.2.0.10` (1.392 + 28 = 1.420) funciona; com `-s 1393` deve falhar.

## Exemplo prático
> [!example] Resultado esperado
> - `sudo wg show` em A: `latest handshake: X seconds ago`, `transfer: ... received, ... sent` e `allowed ips: 10.99.0.2/32, 10.2.0.0/24`.
> - `ping 10.2.0.10` do Host A responde (RTT da rede de laboratório).
> - Em `eth0`, o tcpdump exibe apenas `UDP, length N` entre `198.51.100.10.51820` e `198.51.100.20.51820`; **nenhum ICMP legível**. Em `wg0`, aparecem os pacotes ICMP `10.1.0.10 > 10.2.0.10`.
> - O overhead do WireGuard sobre IPv4 é de **60 bytes** (20 IP + 8 UDP + 32 WireGuard), por isso o MTU da interface é 1.420.

## Boas práticas
- Proteja as chaves privadas (`chmod 600`) e nunca as publique no repositório do vault.
- Planeje as redes de modo que **não se sobreponham** entre os sites.
- Use `PersistentKeepalive` quando houver NAT no caminho; faça *MSS clamping* (`iptables -t mangle -A FORWARD -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu`).

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **`latest handshake` ausente:** UDP 51820 bloqueado, `Endpoint` ou chaves trocados (a chave pública de cada lado deve ser a do **outro**).
> - **Handshake OK, mas ping falha:** `ip_forward` desligado, `AllowedIPs` sem a LAN remota, hosts sem gateway correto, ou firewall bloqueando `wg0`.
> - **Ping funciona e transferências travam:** problema de MTU/MSS (use 1.420 e *clamp*).
> - **`Address already in use`:** porta 51820 ocupada ou interface `wg0` já ativa (`wg-quick down wg0`).
> - **Rota sobreposta:** as duas LANs com o mesmo prefixo.

> [!question] Desafio extra
> 1. Adicione um **Site C** em topologia *hub-and-spoke* (A como hub) e propague as rotas com `AllowedIPs`.
> 2. Acrescente **OSPF ou BGP** sobre o túnel (FRR) em vez de rotas por `AllowedIPs`.
> 3. Crie uma regra de firewall para que só a LAN do Site A acesse a porta 443 do Site B.
> 4. Meça o throughput com `iperf3` dentro do túnel e compare com o enlace sem VPN.

## Referências para aprofundar
- wireguard.com (documentação oficial e *whitepaper*); `wg(8)` e `wg-quick(8)`.
- RFC 4301 (IPsec) para comparação.

## Veja também
[[VPN IPsec SSL e WireGuard]] · [[Fragmentacao e MTU]] · [[Firewalls]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Laboratorios Praticos]]

