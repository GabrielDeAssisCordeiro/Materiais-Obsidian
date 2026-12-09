---
titulo: "PDUs por camada"
aliases:
  - "PDU"
  - "Protocol Data Unit"
  - "Unidades de dados"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Modelo OSI]]"
  - "[[Encapsulamento e desencapsulamento passo a passo]]"
  - "[[Modelo TCP-IP]]"
  - "[[_MOC - Modelos de Referencia]]"
---

# PDUs por camada

## Resumo
**PDU** (*Protocol Data Unit*) é o nome da unidade de dados em cada camada. Usar o termo correto (segmento, pacote, quadro) comunica com precisão onde está o problema. Cada PDU contém o cabeçalho da sua camada e, como carga útil, o PDU da camada superior.

## Conceitos-chave
- **Dados / mensagem:** PDU das camadas de aplicação, apresentação e sessão.
- **Segmento (TCP) e datagrama (UDP):** PDU do transporte, identifica **portas**.
- **Pacote (ou datagrama IP):** PDU da camada de rede, identifica **endereços IP**.
- **Quadro (frame):** PDU do enlace, identifica **endereços MAC** e contém FCS.
- **Bits:** PDU da camada física.
- **SDU (Service Data Unit):** carga recebida da camada superior; PDU = cabeçalho + SDU.

## Como funciona
| Camada OSI | PDU | Endereçamento | Dispositivo típico | Informação de controle |
|---|---|---|---|---|
| 7 a 5 | Dados | Nomes (URL, e-mail) | Hosts, proxies | Formato, comandos |
| 4 | Segmento / datagrama | Porta de origem e destino | Firewall stateful, load balancer L4 | Sequência, ACK, janela |
| 3 | Pacote | IP de origem e destino | Router, switch L3 | TTL, protocolo, fragmentação |
| 2 | Quadro | MAC de origem e destino | Switch, ponto de acesso | EtherType, FCS |
| 1 | Bits | Nenhum | Hub, repetidor, cabos | Sincronização, codificação |

```mermaid
flowchart LR
  D["Dados"] --> S["[TCP] Dados"]
  S --> P["[IP] [TCP] Dados"]
  P --> Q["[ETH] [IP] [TCP] Dados [FCS]"]
  Q --> B["010101..."]
```

Observe que o endereço de destino em cada camada tem escopo diferente: a porta identifica **o processo** no host, o IP identifica **o host** na rede, e o MAC identifica **a interface** no enlace local.

## Exemplo prático
> [!example] Tamanhos típicos
> Dado HTTP de 500 bytes enviado por TCP/IPv4/Ethernet: segmento = 500 + 20 = 520 bytes; pacote = 520 + 20 = 540 bytes; quadro = 540 + 14 + 4 = **558 bytes**. Um ACK puro do TCP tem 0 bytes de dados: segmento de 20, pacote de 40 e quadro de 58 bytes, mas o Ethernet completa o payload até o mínimo de 46 bytes (padding), resultando em quadro de **64 bytes**.

## Boas práticas
- Use o termo correto em chamados e documentação: "pacote descartado" (L3) é diferente de "quadro com erro de FCS" (L2).
- Em capturas, observe cada PDU separadamente no Wireshark (painel de detalhes por camada).

## Erros comuns
> [!warning] Cuidado
> - Chamar tudo de "pacote". Em provas e em análises técnicas, a distinção importa.
> - Esquecer o trailer FCS ao calcular o tamanho do quadro.
> - Achar que o TCP entrega "pacotes": ele entrega um **fluxo de bytes** à aplicação.

## Referências para aprofundar
- ISO 7498-1, definição de PDU e SDU.
- RFC 791, RFC 793 / 9293 e IEEE 802.3.

## Veja também
[[Modelo OSI]] · [[Encapsulamento e desencapsulamento passo a passo]] · [[Encapsulamento - visao geral]] · [[_MOC - Modelos de Referencia]]

