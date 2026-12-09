---
titulo: "Questões: Roteamento e Transporte"
aliases:
  - "Questões: Roteamento e Transporte"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Tabela de roteamento]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[TCP sequencia ACK e janela deslizante]]"
  - "[[TCP controle de congestionamento]]"
  - "[[_MOC - Revisao]]"
---

# Questões: Roteamento e Transporte

## Resumo
12 questões de múltipla escolha (numeradas de 40 a 51) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 40.** Uma rede é aprendida por OSPF (AD 110) e por RIP (AD 120). Qual rota entra na tabela?

- A) A do OSPF, pela menor distância administrativa.
- B) A mais recente.
- C) A do RIP, por ter menos saltos.
- D) As duas, sempre.

> [!question]- Gabarito comentado
> **Resposta: A.** Para o mesmo prefixo, vence a menor AD; as métricas de protocolos diferentes não são comparáveis.

**Questão 41.** O destino 10.1.2.77 casa com 10.0.0.0/8, 10.1.0.0/16, 10.1.2.0/24 e 0.0.0.0/0. Qual rota é usada?

- A) A de menor métrica
- B) 0.0.0.0/0
- C) 10.0.0.0/8
- D) 10.1.2.0/24 (maior prefixo)

> [!question]- Gabarito comentado
> **Resposta: D.** O roteamento usa o maior prefixo correspondente (longest match), antes de AD e métrica.

**Questão 42.** Com a banda de referência ajustada para 10.000 Mbps, qual o custo OSPF de um enlace de 1 Gbps?

- A) 0,1
- B) 1
- C) 10
- D) 100

> [!question]- Gabarito comentado
> **Resposta: C.** Custo = referência / banda = 10.000 / 1.000 = 10. Com a referência padrão (100 Mbps), 1 Gbps e 100 Mbps teriam o mesmo custo (1).

**Questão 43.** Qual o número máximo de saltos válido no RIP?

- A) 15
- B) 255
- C) 30
- D) 16

> [!question]- Gabarito comentado
> **Resposta: A.** O RIP aceita até 15 saltos; 16 representa rota inalcançável.

**Questão 44.** Qual solução permite o roteamento entre VLANs com um único cabo entre o switch e o router?

- A) Port security
- B) Um cabo por VLAN no router, sem trunk
- C) Router-on-a-stick (subinterfaces 802.1Q)
- D) STP

> [!question]- Gabarito comentado
> **Resposta: C.** No router-on-a-stick, o trunk 802.1Q leva todas as VLANs e o router tem uma subinterface por VLAN.

**Questão 45.** Qual o transporte e a porta do BGP?

- A) IP protocolo 89
- B) UDP 179
- C) TCP 520
- D) TCP 179

> [!question]- Gabarito comentado
> **Resposta: D.** O BGP usa uma sessão TCP na porta 179. O OSPF é protocolo IP 89; o RIP usa UDP 520.

**Questão 46.** No TCP, o cliente envia SYN com seq = 5000. Qual deve ser o número de confirmação (ack) do SYN+ACK do servidor?

- A) 5002
- B) 5000
- C) 0
- D) 5001

> [!question]- Gabarito comentado
> **Resposta: D.** O SYN consome um número de sequência; o servidor confirma o próximo esperado: 5001.

**Questão 47.** Janela TCP de 65.535 bytes (sem window scaling) e RTT de 100 ms. Qual o throughput máximo?

- A) ≈ 52,4 Mbps
- B) ≈ 5,24 Mbps
- C) ≈ 524 Mbps
- D) ≈ 0,52 Mbps

> [!question]- Gabarito comentado
> **Resposta: B.** Throughput ≈ janela / RTT = 65.535 × 8 / 0,1 ≈ 5,24 Mbps, independente da banda do link.

**Questão 48.** Em slow start, com cwnd inicial de 10 MSS e sem perdas, qual a cwnd após 3 RTTs?

- A) 80 MSS
- B) 13 MSS
- C) 40 MSS
- D) 30 MSS

> [!question]- Gabarito comentado
> **Resposta: A.** A cwnd dobra a cada RTT: 10 → 20 → 40 → 80 (supondo ssthresh maior).

**Questão 49.** Após um timeout com cwnd = 48 MSS, quais os novos valores de ssthresh e cwnd?

- A) ssthresh = 24 e cwnd = 1 MSS
- B) ssthresh = 24 e cwnd = 24
- C) ssthresh = 48 e cwnd = 24
- D) ssthresh = 1 e cwnd = 48

> [!question]- Gabarito comentado
> **Resposta: A.** No timeout: ssthresh = cwnd/2 = 24 e a cwnd volta a 1 MSS (slow start). Com 3 ACKs duplicados (Reno), cwnd = ssthresh.

**Questão 50.** Qual aplicação é mais adequada para UDP?

- A) Transferência de um arquivo de contrato
- B) Acesso SSH a um servidor
- C) Envio de e-mail (SMTP)
- D) Chamada de voz em tempo real

> [!question]- Gabarito comentado
> **Resposta: D.** Voz tolera perdas e não aceita atrasos de retransmissão. Arquivos, SSH e e-mail exigem entrega confiável e ordenada (TCP).

**Questão 51.** Qual o tamanho máximo de dados de um datagrama UDP em IPv4?

- A) 1.472 bytes
- B) 65.507 bytes
- C) 65.535 bytes
- D) 1.500 bytes

> [!question]- Gabarito comentado
> **Resposta: B.** 65.535 − 20 (IP) − 8 (UDP) = 65.507 bytes. Na prática, fica abaixo do MTU para evitar fragmentação.


## Exemplo prático
> [!example] Folha de respostas
> 40-A · 41-D · 42-C · 43-A · 44-C · 45-D · 46-D · 47-B · 48-A · 49-A · 50-D · 51-B

## Boas práticas
- Anote as questões erradas e crie flashcards para elas.
- Em cálculos, escreva todos os passos, inclusive a conferência.
- Refaça as erradas depois de 48 horas.

## Erros comuns
> [!warning] Atenção
> Decorar a letra do gabarito não ajuda: entenda por que as alternativas incorretas estão erradas.

## Referências para aprofundar
- Notas de origem listadas em *Veja também* e suas referências.

## Veja também
[[Tabela de roteamento]] · [[Distancia administrativa e metricas]] · [[TCP sequencia ACK e janela deslizante]] · [[TCP controle de congestionamento]] · [[_MOC - Revisao]]

