---
titulo: "Comutação de circuitos e de pacotes"
aliases:
  - "Circuit switching"
  - "Packet switching"
  - "Multiplexação estatística"
  - "Store-and-forward"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[O que e uma rede]]"
  - "[[Desempenho de redes]]"
  - "[[Historia e evolucao da Internet]]"
  - "[[_MOC - Fundamentos]]"
---

# Comutação de circuitos e de pacotes

## Resumo
Para levar dados da origem ao destino por vários enlaces compartilhados, a rede precisa de uma técnica de **comutação**. Há duas abordagens: **comutação de circuitos**, que reserva recursos de ponta a ponta (rede telefônica clássica), e **comutação de pacotes**, em que os dados são divididos em pacotes que competem pelos enlaces (Internet).

## Conceitos-chave
- **Circuito:** caminho dedicado estabelecido antes da transmissão (fases: estabelecimento, transferência, encerramento). A capacidade fica reservada mesmo sem uso.
- **Pacote:** unidade de dados com cabeçalho (endereços, controle) e carga útil (*payload*).
- **Store-and-forward:** o router recebe o pacote **inteiro** antes de retransmiti-lo ao próximo enlace.
- **Multiplexação:** compartilhar um enlace entre vários fluxos. Em circuitos usa-se **TDM** (divisão de tempo) ou **FDM** (divisão de frequência); em pacotes, **multiplexação estatística**.
- **Datagrama vs. circuito virtual:** na rede de pacotes sem conexão (IP), cada pacote é roteado de forma independente; em circuitos virtuais (ATM, MPLS), há um caminho pré-definido.
- **Fila e perda:** quando a chegada de pacotes excede a capacidade de saída, formam-se filas e, se estouram, ocorre descarte.

## Como funciona
```mermaid
flowchart LR
  subgraph Circuitos
    A1[Origem] ==reserva== X1[Central] ==reserva== B1[Destino]
  end
  subgraph Pacotes
    A2[Origem] -->|p1 p2 p3| R1[Router] -->|p1 p3| R2[Router] --> B2[Destino]
    R1 -->|p2| R3[Router] --> B2
  end
```

| Característica | Circuitos | Pacotes |
|---|---|---|
| Reserva de recursos | Sim | Não (compartilhado) |
| Estabelecimento | Obrigatório | Desnecessário (datagrama) |
| Eficiência com tráfego em rajadas | Baixa | Alta |
| Atraso | Constante e previsível | Variável (filas) |
| Perda | Não há após o estabelecimento | Possível por congestionamento |
| Exemplo | Telefonia tradicional | Internet |

Em redes de pacotes, o ganho vem da **multiplexação estatística**: como os usuários raramente transmitem todos ao mesmo tempo, o mesmo enlace atende muito mais usuários do que em circuitos. O custo é a possibilidade de **filas, atraso variável e perdas**, que protocolos como TCP e mecanismos de QoS administram.

## Exemplo prático
> [!example] Comparando os dois métodos
> **Circuitos (TDM):** um enlace de 1,536 Mbps é dividido em 24 slots. Cada circuito recebe 1,536 / 24 = 0,064 Mbps (64 kbps). Para enviar 640.000 bits: 640.000 / 64.000 = **10 s**. Com 500 ms de estabelecimento, o total é **10,5 s**.
>
> **Multiplexação estatística:** enlace de 1 Mbps; cada usuário ativo usa 100 kbps, mas só está ativo 10% do tempo. Em circuitos, cabem 1.000 / 100 = **10 usuários**. Em pacotes, com 35 usuários, a probabilidade de mais de 10 estarem ativos ao mesmo tempo é de cerca de 0,04%, ou seja, praticamente o mesmo desempenho com mais de 3 vezes mais usuários.
>
> **Store-and-forward:** pacote de 12.000 bits (1.500 bytes) por 3 enlaces de 10 Mbps em sequência. Cada enlace leva 12.000 / 10.000.000 = 1,2 ms. Total: 3 × 1,2 = **3,6 ms** (sem propagação e fila).

## Boas práticas
- Use QoS para priorizar voz e vídeo em redes de pacotes.
- Dimensione os enlaces para o **pico** de tráfego, não só para a média.
- Monitore filas e descartes nas interfaces dos routers.

## Erros comuns
> [!warning] Cuidado
> - Achar que "pacotes seguem sempre o mesmo caminho". No modelo de datagramas, podem seguir rotas diferentes e chegar fora de ordem.
> - Esquecer que o atraso de store-and-forward soma-se a cada salto.

## Referências para aprofundar
- Kurose & Ross, seções 1.3 e 1.4 (núcleo da rede e atrasos).
- RFC 1958 (princípios arquiteturais da Internet).

## Veja também
[[Desempenho de redes]] · [[Historia e evolucao da Internet]] · [[Topologias de rede]] · [[_MOC - Fundamentos]]

