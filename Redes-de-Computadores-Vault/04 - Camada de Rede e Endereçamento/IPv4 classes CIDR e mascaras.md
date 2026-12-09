---
titulo: "IPv4: classes, CIDR e máscaras"
aliases:
  - "CIDR"
  - "Máscara de sub-rede"
  - "Classes IP"
  - "Prefixo"
tags:
  - "redesdecomputadores"
  - "ip"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 cabecalho]]"
  - "[[Subnetting e VLSM]]"
  - "[[Exercicios resolvidos de subnetting]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# IPv4: classes, CIDR e máscaras

## Resumo
O endereço IPv4 tem duas partes: **rede** e **host**. A **máscara** (ou comprimento de prefixo) diz onde termina uma e começa a outra. Originalmente havia **classes** com máscaras fixas; desde 1993, o **CIDR** (*Classless Inter-Domain Routing*, RFC 4632) permite prefixos de qualquer tamanho (`/n`), o que economiza endereços e permite sumarização de rotas.

## Conceitos-chave
- **Máscara:** sequência de 1s (parte de rede) seguida de 0s (parte de host). `255.255.255.0` = `/24`.
- **Endereço de rede:** todos os bits de host = 0. **Broadcast:** todos os bits de host = 1.
- **Hosts utilizáveis:** 2^(32−n) − 2.
- **Classes (histórico):** A (1 a 126, /8), B (128 a 191, /16), C (192 a 223, /24), D (224 a 239, multicast), E (240 a 255, experimental).
- **Endereços especiais:** `0.0.0.0` (rota padrão/ "este host"), `127.0.0.0/8` (loopback), `169.254.0.0/16` (link-local, APIPA), `255.255.255.255` (broadcast limitado), `224.0.0.0/4` (multicast).
- **Operação AND:** rede = IP AND máscara.

## Como funciona
| Prefixo | Máscara | Bits de host | Hosts úteis | Bloco (último octeto) |
|---|---|---|---|---|
| /24 | 255.255.255.0 | 8 | 254 | 256 |
| /25 | 255.255.255.128 | 7 | 126 | 128 |
| /26 | 255.255.255.192 | 6 | 62 | 64 |
| /27 | 255.255.255.224 | 5 | 30 | 32 |
| /28 | 255.255.255.240 | 4 | 14 | 16 |
| /29 | 255.255.255.248 | 3 | 6 | 8 |
| /30 | 255.255.255.252 | 2 | 2 | 4 |

O **tamanho do bloco** (256 − valor do octeto da máscara) indica de quanto em quanto crescem as sub-redes. A máscara `/31` (RFC 3021) é usada em enlaces ponto a ponto (2 endereços, sem rede e broadcast) e `/32` identifica um único host (loopbacks).

```mermaid
graph LR
  subgraph "192.168.10.77/26"
    A["Rede: 26 bits"] --- B["Host: 6 bits"]
  end
```

**Sumarização:** blocos contíguos e alinhados podem ser agregados em um único prefixo menor, reduzindo a tabela de rotas. Quatro redes `/24` consecutivas e alinhadas (192.168.0.0 a 192.168.3.0) viram `192.168.0.0/22`.

## Exemplo prático
> [!example] Cálculo com AND
> IP `192.168.10.77`, máscara `/26` = `255.255.255.192`.
> - Último octeto: 77 = `01001101`; máscara 192 = `11000000`.
> - 77 AND 192 = `01000000` = **64** → rede `192.168.10.64`.
> - Broadcast: host todo em 1 → `01111111` = 127 → `192.168.10.127`.
> - Hosts válidos: `.65` a `.126` (62 hosts).
>
> **Quantos hosts em /20?** 32 − 20 = 12 bits de host → 2¹² − 2 = **4.094**.

## Boas práticas
- Dimensione cada sub-rede com 20 a 30% de folga de crescimento.
- Use prefixos `/30` ou `/31` em enlaces ponto a ponto e `/32` em loopbacks.
- Documente o plano de endereçamento (IPAM).

## Erros comuns
> [!warning] Cuidado
> - Usar o endereço de rede ou o de broadcast em um host.
> - Achar que as classes ainda determinam a máscara: hoje manda o prefixo.
> - Esquecer o −2 ao contar hosts (e que /31 e /32 são exceções).

## Referências para aprofundar
- RFC 4632 (CIDR), RFC 3021 (/31), RFC 5735 / 6890 (endereços especiais).
- Odom, *CCNA Official Cert Guide*, capítulos de endereçamento.

## Veja também
[[IPv4 cabecalho]] · [[Subnetting e VLSM]] · [[Exercicios resolvidos de subnetting]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Camada de Rede e Enderecamento]]

