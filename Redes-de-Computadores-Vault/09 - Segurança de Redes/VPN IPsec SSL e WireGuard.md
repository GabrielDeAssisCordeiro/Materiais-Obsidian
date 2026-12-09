---
titulo: "VPN: IPsec, SSL/TLS e WireGuard"
aliases:
  - "VPN"
  - "IPsec"
  - "IKEv2"
  - "WireGuard"
  - "OpenVPN"
  - "Site-to-site"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[TLS certificados e PKI]]"
  - "[[NAT e PAT e enderecos privados]]"
  - "[[Fragmentacao e MTU]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# VPN: IPsec, SSL/TLS e WireGuard

## Resumo
Uma **VPN** (*Virtual Private Network*) cria um **túnel criptografado** sobre uma rede não confiável (Internet), oferecendo confidencialidade, integridade e autenticação. Há dois usos principais: **site-to-site** (interliga redes de filiais) e **acesso remoto** (um usuário se conecta à rede da empresa). As tecnologias mais comuns são **IPsec**, **VPNs TLS/SSL** (OpenVPN, AnyConnect) e **WireGuard**.

## Conceitos-chave
- **IPsec (RFC 4301):** conjunto de protocolos na camada de rede. **ESP** (protocolo IP 50) cifra e autentica; **AH** (protocolo 51) apenas autentica. **IKEv2** (UDP 500; **4500** para NAT-T) negocia chaves e **SAs** (*Security Associations*).
- **Modo túnel vs. transporte:** o túnel encapsula o pacote IP original inteiro (padrão em VPN site-to-site); o transporte protege só a carga.
- **VPN SSL/TLS:** roda sobre TLS (TCP/UDP 443); atravessa firewalls facilmente; comum no acesso remoto.
- **WireGuard:** protocolo moderno, simples (~4.000 linhas de código), sobre **UDP** (porta padrão 51820). Usa Curve25519 (troca de chaves), ChaCha20-Poly1305 (criptografia) e BLAKE2s (hash). Identifica pares por **chaves públicas**.
- **Split tunneling:** só o tráfego para a rede corporativa passa pelo túnel; **full tunnel** envia tudo.
- **Overhead:** o encapsulamento reduz o MTU efetivo (ver [[Fragmentacao e MTU]]).
- **PFS (*Perfect Forward Secrecy*):** o comprometimento de uma chave não revela sessões passadas.

## Como funciona
```mermaid
sequenceDiagram
    participant A as Gateway A (Filial 1)
    participant B as Gateway B (Filial 2)
    A->>B: IKE_SA_INIT (algoritmos, DH, nonces)
    B-->>A: IKE_SA_INIT
    A->>B: IKE_AUTH (identidade, certificado ou PSK, Child SA)
    B-->>A: IKE_AUTH
    Note over A,B: SA ESP criada (túnel)
    A->>B: ESP: pacote IP original cifrado
```

| Característica | IPsec (IKEv2) | OpenVPN / TLS | WireGuard |
|---|---|---|---|
| Camada | Rede (L3) | Aplicação sobre TLS | Rede (L3, interface virtual) |
| Porta/protocolo | UDP 500/4500, ESP (50) | UDP 1194 ou TCP/UDP 443 | UDP 51820 (configurável) |
| Complexidade | Alta | Média | **Baixa** |
| Desempenho | Alto (aceleração em hardware) | Médio | **Alto** |
| Interoperabilidade | **Muito alta** (padrão IETF) | Boa | Crescente |
| Autenticação | PSK ou certificados | Certificados/usuário | Chaves públicas |

**Overhead de WireGuard:** IPv4 externo (20) + UDP (8) + cabeçalho WireGuard (32) = **60 bytes**; com IPv6 externo, 80 bytes. Por isso o MTU padrão da interface é **1420** (1500 − 80).

## Exemplo prático
Site-to-site com WireGuard (lab prático correspondente na pasta de laboratórios):

```text
# Servidor A: /etc/wireguard/wg0.conf  (rede interna 10.1.0.0/24)
[Interface]
Address = 10.99.0.1/30
PrivateKey = <CHAVE_PRIVADA_A>
ListenPort = 51820

[Peer]
PublicKey = <CHAVE_PUBLICA_B>
Endpoint = 198.51.100.20:51820
AllowedIPs = 10.99.0.2/32, 10.2.0.0/24
PersistentKeepalive = 25
```
```bash
wg genkey | tee privada | wg pubkey > publica        # gerar o par de chaves
sudo wg-quick up wg0 && sudo wg show
sudo sysctl -w net.ipv4.ip_forward=1                 # permitir o roteamento entre as redes
ping 10.2.0.10                                       # teste através do túnel
```
> [!example] MTU e MSS
> Em um túnel com MTU de 1420, o MSS do TCP deve ser limitado a 1420 − 40 = **1.380 bytes** (`iptables ... --clamp-mss-to-pmtu`), evitando fragmentação.

## Boas práticas
- Use **IKEv2** com certificados (ou PSK longa e única por par), AES-GCM e grupos DH modernos (Curve25519 ou 2048+ bits).
- Evite sobreposição de redes privadas entre os sites (planeje o endereçamento).
- Em acesso remoto, exija **MFA** e aplique políticas por grupo; prefira *split tunneling* controlado.
- Ajuste MSS/MTU e monitore o estado do túnel (*keepalives*, SNMP, logs).
- Rotacione chaves e proteja as privadas (permissões `600`).

## Erros comuns
> [!warning] Cuidado
> - **Propostas incompatíveis** (fase 1/2) entre as pontas: o túnel não sobe.
> - NAT no caminho sem NAT-T: o ESP é bloqueado (porta 4500 ou UDP).
> - Esquecer o **roteamento** e as regras de firewall após criar o túnel.
> - Chave pré-compartilhada fraca ou reutilizada em vários sites.
> - Túnel "funciona no ping" mas falha com dados grandes (MTU/MSS).

## Referências para aprofundar
- RFC 4301 (IPsec), RFC 7296 (IKEv2), RFC 4303 (ESP); Donenfeld, *WireGuard: Next Generation Kernel Network Tunnel*.
- Documentação de strongSwan, OpenVPN e WireGuard (wireguard.com).

## Veja também
[[TLS certificados e PKI]] · [[NAT e PAT e enderecos privados]] · [[Fragmentacao e MTU]] · [[Firewalls]] · [[_MOC - Seguranca de Redes]]

