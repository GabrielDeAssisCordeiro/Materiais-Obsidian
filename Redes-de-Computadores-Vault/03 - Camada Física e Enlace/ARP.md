---
titulo: "ARP"
aliases:
  - "Address Resolution Protocol"
  - "Resolução de endereços"
  - "Cache ARP"
  - "Gratuitous ARP"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Enderecamento MAC]]"
  - "[[Quadro Ethernet]]"
  - "[[Switches e tabela MAC]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# ARP

## Resumo
O **ARP** (*Address Resolution Protocol*, RFC 826) descobre o **endereço MAC** correspondente a um **endereço IPv4** na mesma rede local. Antes de enviar um quadro, o host precisa do MAC do destino (ou do gateway); o ARP faz essa tradução por **broadcast** e guarda o resultado em um cache. Em IPv6, o papel é cumprido pelo *Neighbor Discovery* (ICMPv6).

## Conceitos-chave
- **ARP Request:** broadcast (`ff:ff:ff:ff:ff:ff`) perguntando "quem tem o IP X?".
- **ARP Reply:** unicast do dono do IP informando seu MAC.
- **Cache ARP:** tabela IP → MAC com expiração (minutos).
- **Gratuitous ARP:** o host anuncia seu próprio IP/MAC; usado para detectar conflitos de IP e atualizar caches (e em failover, como VRRP).
- **Proxy ARP:** um router responde por hosts de outra rede.
- **EtherType:** `0x0806`. Sem número de porta ou de protocolo IP: roda direto sobre Ethernet.

## Como funciona
Formato do pacote ARP (28 bytes para IPv4 sobre Ethernet):

| Campo | Tamanho | Valor típico |
|---|---|---|
| Hardware type (HTYPE) | 2 B | 1 (Ethernet) |
| Protocol type (PTYPE) | 2 B | 0x0800 (IPv4) |
| HLEN / PLEN | 1 B / 1 B | 6 / 4 |
| Operation (OPER) | 2 B | 1 = request, 2 = reply |
| Sender MAC (SHA) | 6 B | MAC de quem pergunta |
| Sender IP (SPA) | 4 B | IP de quem pergunta |
| Target MAC (THA) | 6 B | 00:00:00:00:00:00 no request |
| Target IP (TPA) | 4 B | IP procurado |

```mermaid
sequenceDiagram
    participant A as Host A 192.168.1.10
    participant L as Rede local
    participant B as Host B 192.168.1.20
    A->>L: ARP Request (broadcast): quem tem 192.168.1.20?
    L->>B: entrega a todos
    B-->>A: ARP Reply (unicast): 192.168.1.20 está em MAC B
    Note over A: Guarda IP→MAC no cache
```

Para falar com um IP **fora** da sub-rede, o host faz ARP do **gateway padrão**, não do destino final (ver [[Encapsulamento e desencapsulamento passo a passo]]).

## Exemplo prático
```bash
# Linux
ip neigh show
arp -a
# Windows
arp -a
# Limpar o cache
sudo ip neigh flush all        # Linux
arp -d *                       # Windows (administrador)
```
> [!example] Captura
> No Wireshark, filtre `arp`. O request aparece com destino `ff:ff:ff:ff:ff:ff` e o reply, com destino unicast. O quadro é completado com 18 bytes de padding (ver [[Quadro Ethernet]]).

## Boas práticas
- Em troubleshooting, consulte o cache ARP: entrada "incomplete" indica que o destino não respondeu.
- Habilite **Dynamic ARP Inspection** (DAI) nos switches para mitigar ARP spoofing (tema da pasta de segurança).
- Em redes grandes, mantenha sub-redes pequenas para limitar o tráfego de broadcast ARP.

## Erros comuns
> [!warning] Cuidado
> - O ARP **não tem autenticação**: qualquer host pode responder por qualquer IP (base do ARP spoofing).
> - IP duplicado na rede: caches se alternam e a conectividade fica intermitente.
> - Confundir "ping falha" com "sem conectividade": o ARP pode estar funcionando enquanto o ICMP é bloqueado.

## Referências para aprofundar
- RFC 826 (ARP), RFC 5227 (detecção de conflito de endereço IPv4).
- Stevens, *TCP/IP Illustrated*, vol. 1.

## Veja também
[[Enderecamento MAC]] · [[Quadro Ethernet]] · [[Switches e tabela MAC]] · [[Requisicao web atravessando as camadas]] · [[_MOC - Camada Fisica e Enlace]]

