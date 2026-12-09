---
titulo: "Encapsulamento: visão geral"
aliases:
  - "Encapsulamento"
  - "Desencapsulamento"
  - "PDU"
  - "Camadas de protocolos"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[O que e uma rede]]"
  - "[[Desempenho de redes]]"
  - "[[Padronizacao - IETF IEEE ITU e RFCs]]"
  - "[[_MOC - Fundamentos]]"
---

# Encapsulamento: visão geral

## Resumo
**Encapsulamento** é o processo de adicionar cabeçalhos (e, às vezes, trailers) aos dados à medida que descem pelas camadas de protocolos na origem. No destino ocorre o inverso, o **desencapsulamento**. Cada camada conversa logicamente com a camada equivalente do outro lado, ignorando o conteúdo das demais.

## Conceitos-chave
- **PDU (Protocol Data Unit):** unidade de dados de cada camada: **dado/mensagem** (aplicação), **segmento** (TCP) ou **datagrama** (UDP) no transporte, **pacote** na rede, **quadro** (*frame*) no enlace e **bits** na física.
- **Cabeçalho (header):** metadados da camada (endereços, portas, controle).
- **Trailer:** informação ao final do PDU, como o FCS do quadro Ethernet.
- **Payload:** carga útil, que é o PDU da camada superior.
- **MTU:** tamanho máximo do payload da camada de enlace (1.500 bytes em Ethernet).

## Como funciona
```mermaid
flowchart TB
  A["Aplicação: dados HTTP"] --> T["Transporte: cabeçalho TCP + dados = segmento"]
  T --> R["Rede: cabeçalho IP + segmento = pacote"]
  R --> E["Enlace: cabeçalho Ethernet + pacote + FCS = quadro"]
  E --> F["Física: bits no meio"]
```

Na origem, a aplicação gera os dados; o TCP acrescenta portas, números de sequência e controle; o IP acrescenta endereços de origem e destino; a Ethernet acrescenta endereços MAC e o FCS. Os routers intermediários **desencapsulam até a camada 3**, consultam o endereço IP de destino, reencapsulam em um novo quadro (com novos MACs) e enviam adiante. O destino desencapsula tudo, camada por camada, até entregar os dados à aplicação.

| Camada | PDU | Principal informação adicionada | Tamanho típico do cabeçalho |
|---|---|---|---|
| Transporte (TCP) | Segmento | Portas, sequência, ACK, janela | 20 bytes (sem opções) |
| Rede (IPv4) | Pacote | IP de origem e destino, TTL | 20 bytes (sem opções) |
| Enlace (Ethernet) | Quadro | MAC de origem e destino, tipo, FCS | 14 bytes + 4 de FCS |

O detalhamento camada a camada, com os modelos OSI e TCP/IP, é apresentado na pasta de modelos de referência.

## Exemplo prático
> [!example] Eficiência do quadro Ethernet
> Quantos bytes de dados úteis cabem em um quadro Ethernet de tamanho máximo transportando TCP/IP?
> - Payload do quadro (MTU): 1.500 bytes
> - Cabeçalho IP: 20 bytes e cabeçalho TCP: 20 bytes
> - Dados da aplicação (MSS): 1.500 − 20 − 20 = **1.460 bytes**
> - Quadro: 14 (cabeçalho) + 1.500 + 4 (FCS) = **1.518 bytes**
> - No fio, acrescentam-se 8 bytes de preâmbulo e 12 bytes de intervalo entre quadros: 1.538 bytes
> - Eficiência = 1.460 / 1.538 ≈ **94,9%**
>
> Em um enlace de 1 Gbps, o goodput máximo com TCP é então de cerca de 949 Mbps.

## Boas práticas
- Considere a sobrecarga de cabeçalhos ao dimensionar links, principalmente com tráfego de pacotes pequenos (voz, jogos).
- Ao usar túneis (VPN, VXLAN), lembre que cabeçalhos adicionais reduzem o MTU efetivo.
- Use capturas de pacotes para "ver" cada camada de encapsulamento.

## Erros comuns
> [!warning] Cuidado
> - Dizer que o router "lê" o conteúdo HTTP. Em encaminhamento normal, ele só olha até a camada 3.
> - Esquecer que os endereços MAC mudam a cada salto, enquanto os IPs fim a fim se mantêm (exceto com NAT).
> - Confundir segmento com pacote: são PDUs de camadas diferentes.

## Referências para aprofundar
- RFC 1122 (requisitos para hosts da Internet).
- Kurose & Ross, seção 1.5 (camadas de protocolos e encapsulamento).

## Veja também
[[O que e uma rede]] · [[Desempenho de redes]] · [[Padronizacao - IETF IEEE ITU e RFCs]] · [[_MOC - Fundamentos]]

