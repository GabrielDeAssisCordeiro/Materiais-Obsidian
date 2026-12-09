---
titulo: "Comparação entre OSI e TCP/IP"
aliases:
  - "OSI vs TCP/IP"
  - "Diferenças entre OSI e TCP/IP"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Modelo OSI]]"
  - "[[Modelo TCP-IP]]"
  - "[[PDUs por camada]]"
  - "[[_MOC - Modelos de Referencia]]"
---

# Comparação entre OSI e TCP/IP

## Resumo
Os dois modelos organizam a comunicação em camadas, mas com propósitos distintos. O [[Modelo OSI]] é **teórico**, detalhado e foi desenhado antes dos protocolos; o [[Modelo TCP-IP]] é **prático**, nasceu das implementações e é o que a Internet usa. Compará-los ajuda a traduzir entre a linguagem do dia a dia (OSI) e a realidade dos protocolos (TCP/IP).

## Conceitos-chave
- **Origem:** OSI pela ISO (1984); TCP/IP pelo DoD/ARPANET (anos 1970) e padronizado pelo IETF.
- **Número de camadas:** 7 no OSI; 4 no TCP/IP (ou 5 na versão didática).
- **Abordagem:** OSI "modelo primeiro, protocolos depois"; TCP/IP "protocolos primeiro, modelo depois".
- **Serviços, interfaces e protocolos:** o OSI separa claramente os três conceitos; o TCP/IP é menos rígido.
- **Conexão:** o OSI previa serviços orientados e não orientados a conexão na camada de rede; o TCP/IP tem IP sem conexão e transporte com as duas opções.

## Como funciona
| Aspecto | OSI | TCP/IP |
|---|---|---|
| Camadas | 7 | 4 (ou 5) |
| Camadas superiores | Aplicação, Apresentação e Sessão separadas | Tudo na Aplicação |
| Camadas inferiores | Enlace e Física separadas | Acesso à rede (ou separadas em 5 camadas) |
| Uso real | Referência e ensino | Internet inteira |
| Rede | Orientada e não orientada a conexão | Apenas IP sem conexão |
| Transporte | Orientado e não orientado | TCP e UDP |
| Rigidez | Alta | Flexível |

```mermaid
flowchart LR
  subgraph OSI
    o7[7 Aplicação]; o6[6 Apresentação]; o5[5 Sessão]; o4[4 Transporte]; o3[3 Rede]; o2[2 Enlace]; o1[1 Física]
  end
  subgraph TCPIP
    t4[Aplicação]; t3[Transporte]; t2[Internet]; t1[Acesso à rede]
  end
  o7 --> t4; o6 --> t4; o5 --> t4
  o4 --> t3; o3 --> t2; o2 --> t1; o1 --> t1
```

Por que o OSI não venceu? Os protocolos OSI chegaram tarde, eram complexos e caros de implementar, enquanto o TCP/IP já funcionava, tinha código aberto (em sistemas BSD) e uma base instalada crescente. O modelo, porém, sobreviveu como vocabulário universal.

## Exemplo prático
> [!example] Traduzindo termos
> "Switch de camada 2" e "firewall de camada 7" são termos OSI. Em TCP/IP, o switch opera na camada de **Acesso à rede** e o firewall de aplicação na **Aplicação**. Quando alguém diz "problema de camada 4", pense em portas, TCP e UDP, independentemente do modelo usado.

## Boas práticas
- Adote o OSI para comunicação e documentação; use o TCP/IP para raciocinar sobre protocolos reais.
- Combine: modelo de 5 camadas é o mais comum em cursos (Aplicação, Transporte, Rede, Enlace, Física).

## Erros comuns
> [!warning] Cuidado
> - Afirmar que o TCP/IP "não tem" camada física: ela existe, apenas não é especificada pelo modelo original.
> - Tratar o mapeamento 1:1 como exato; é uma aproximação.

> [!question] Para refletir
> Em qual camada do OSI você colocaria o TLS? Em qual camada do TCP/IP? Discuta por que a resposta não é única.

## Referências para aprofundar
- Tanenbaum & Wetherall, seção 1.4 (modelos de referência).
- ISO 7498 e RFC 1122.

## Veja também
[[Modelo OSI]] · [[Modelo TCP-IP]] · [[PDUs por camada]] · [[_MOC - Modelos de Referencia]]

