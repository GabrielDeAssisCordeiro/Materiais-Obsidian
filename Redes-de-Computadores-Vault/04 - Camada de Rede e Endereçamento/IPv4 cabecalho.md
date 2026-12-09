---
titulo: "IPv4: cabeçalho e funcionamento"
aliases:
  - "IPv4"
  - "Internet Protocol versão 4"
  - "Datagrama IP"
  - "Cabeçalho IPv4"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[Fragmentacao e MTU]]"
  - "[[ICMP]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# IPv4: cabeçalho e funcionamento

## Resumo
O **IPv4** (RFC 791) é o protocolo de camada 3 que endereça e encaminha **datagramas** fim a fim pela Internet. Oferece serviço de **melhor esforço**: sem conexão, sem garantia de entrega, de ordem ou de ausência de duplicatas. Cada datagrama é roteado de modo independente, com base no endereço de destino de 32 bits.

## Conceitos-chave
- **Endereço IPv4:** 32 bits, em notação decimal pontuada (`192.168.1.10`). Total de 2³² = 4.294.967.296 endereços.
- **Sem conexão e sem estado:** o router não guarda memória de cada fluxo.
- **TTL (Time To Live):** contador decrementado a cada router; ao chegar a 0, o pacote é descartado e um ICMP "Time Exceeded" é enviado. Evita loops infinitos.
- **Protocol:** indica o protocolo da camada superior (6 = TCP, 17 = UDP, 1 = ICMP, 89 = OSPF, 47 = GRE, 50 = ESP).
- **Checksum do cabeçalho:** protege apenas o cabeçalho e é recalculado a cada salto (porque o TTL muda).

## Como funciona
Cabeçalho IPv4 (20 a 60 bytes):

| Campo | Bits | Função |
|---|---|---|
| Version | 4 | Valor 4 |
| IHL | 4 | Tamanho do cabeçalho em palavras de 32 bits (mín. 5 = 20 B) |
| DSCP / ECN | 6 + 2 | Qualidade de serviço e notificação de congestionamento |
| Total Length | 16 | Cabeçalho + dados (máx. 65.535 B) |
| Identification | 16 | Identifica fragmentos do mesmo datagrama |
| Flags | 3 | Reservado, DF (não fragmentar), MF (mais fragmentos) |
| Fragment Offset | 13 | Posição do fragmento, em unidades de 8 bytes |
| TTL | 8 | Limite de saltos |
| Protocol | 8 | Protocolo da carga |
| Header Checksum | 16 | Verificação do cabeçalho |
| Source Address | 32 | IP de origem |
| Destination Address | 32 | IP de destino |
| Options | variável | Raramente usado |

```mermaid
flowchart LR
  H[Host] --> R1[Router 1 TTL-1] --> R2[Router 2 TTL-1] --> R3[Router 3 TTL-1] --> D[Destino]
```

Cada router executa: (1) valida o checksum; (2) decrementa o TTL (se chegar a 0, descarta); (3) consulta a tabela de rotas pelo **maior prefixo** correspondente ao destino; (4) fragmenta, se necessário; (5) recalcula o checksum e encaminha. Os campos de fragmentação são detalhados em [[Fragmentacao e MTU]].

## Exemplo prático
> [!example] Lendo um cabeçalho
> Bytes iniciais: `45 00 00 3C ...`. O primeiro byte `45` significa versão 4 e IHL = 5 (5 × 4 = **20 bytes**). `00 3C` é o Total Length = 60 bytes, logo a carga útil tem 60 − 20 = **40 bytes**. No Wireshark, o filtro `ip.ttl < 5` ajuda a achar pacotes prestes a expirar e `ip.flags.df == 1` a ver os que proíbem fragmentação.
>
> **TTL típicos:** Linux e macOS iniciam em 64; Windows, em 128; equipamentos de rede, em 255. Um ping que responde com TTL 117 provavelmente partiu de 128 e atravessou 11 routers.

## Boas práticas
- Use `traceroute` e `ping` para observar TTL e RTT.
- Planeje o endereçamento com hierarquia e sumarização (ver [[Subnetting e VLSM]]).
- Habilite filtros anti-spoofing (RFC 3704) na borda.

## Erros comuns
> [!warning] Cuidado
> - Achar que IP "garante" entrega: quem garante é TCP ou a aplicação.
> - Confundir IHL (em palavras de 4 bytes) com o tamanho em bytes.
> - Ignorar o campo Protocol em capturas: ele diz qual protocolo vem em seguida.

## Referências para aprofundar
- RFC 791 (IP), RFC 1122, RFC 2474 (DSCP), RFC 3168 (ECN).
- Stevens, *TCP/IP Illustrated*, vol. 1, cap. 5.

## Veja também
[[IPv4 classes CIDR e mascaras]] · [[Fragmentacao e MTU]] · [[ICMP]] · [[Encapsulamento e desencapsulamento passo a passo]] · [[_MOC - Camada de Rede e Enderecamento]]

