---
titulo: "Questões: Redes Modernas"
aliases:
  - "Questões: Redes Modernas"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Datacenter spine-leaf e VXLAN]]"
  - "[[NFV]]"
  - "[[Redes em nuvem]]"
  - "[[Containers e redes]]"
  - "[[Edge computing]]"
  - "[[_MOC - Revisao]]"
---

# Questões: Redes Modernas

## Resumo
8 questões de múltipla escolha (numeradas de 73 a 80) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 73.** Quantos pacotes por segundo corresponde a 10 Gbps de quadros de 64 bytes (incluindo preâmbulo e IFG)?

- A) ≈ 14,88 milhões
- B) ≈ 1,25 milhão
- C) ≈ 148 milhões
- D) ≈ 10 milhões

> [!question]- Gabarito comentado
> **Resposta: A.** Cada quadro ocupa 84 bytes (672 bits) no fio: 10 × 10⁹ / 672 ≈ 14,88 Mpps.

**Questão 74.** Uma topologia spine-leaf tem 6 leaves e 3 spines, com cada leaf ligado a todos os spines. Quantos enlaces leaf–spine existem?

- A) 18
- B) 36
- C) 12
- D) 9

> [!question]- Gabarito comentado
> **Resposta: A.** 6 × 3 = 18 enlaces. Leaves não se ligam entre si, nem spines entre si.

**Questão 75.** Cada leaf tem 32 portas de 10 Gbps para servidores e 4 uplinks de 40 Gbps. Qual a relação de oversubscription?

- A) 8:1
- B) 4:1
- C) 1:1
- D) 2:1

> [!question]- Gabarito comentado
> **Resposta: D.** Downlink: 32 × 10 = 320 Gbps; uplink: 4 × 40 = 160 Gbps; 320 / 160 = 2:1.

**Questão 76.** Quantas redes lógicas distintas um VNI de 24 bits do VXLAN permite?

- A) 16.777.216
- B) 65.536
- C) 4.094
- D) 1.048.576

> [!question]- Gabarito comentado
> **Resposta: A.** 2²⁴ = 16.777.216, bem acima dos 4.094 IDs de VLAN.

**Questão 77.** Qual o overhead de encapsulamento do VXLAN (Ethernet externo + IP + UDP + VXLAN)?

- A) 74 bytes
- B) 20 bytes
- C) 28 bytes
- D) 50 bytes

> [!question]- Gabarito comentado
> **Resposta: D.** 14 (Ethernet) + 20 (IP) + 8 (UDP) + 8 (VXLAN) = 50 bytes; por isso o underlay precisa de MTU maior.

**Questão 78.** Na nuvem, qual a diferença entre Security Group e Network ACL?

- A) O SG só existe em redes locais.
- B) Ambos são stateful e idênticos.
- C) O SG é stateless e opera na sub-rede; a NACL é stateful.
- D) O SG é stateful e só permite; a NACL é stateless e permite ou nega por sub-rede.

> [!question]- Gabarito comentado
> **Resposta: D.** SG: nível da instância, stateful, apenas regras de permissão. NACL: nível da sub-rede, stateless, com regras numeradas de permitir e negar.

**Questão 79.** Em um cluster Kubernetes sem nenhuma NetworkPolicy, qual o comportamento padrão entre pods?

- A) Todo o tráfego é bloqueado.
- B) Todo o tráfego é permitido.
- C) Só tráfego dentro do mesmo namespace é permitido.
- D) Só tráfego HTTPS é permitido.

> [!question]- Gabarito comentado
> **Resposta: B.** Sem políticas, o Kubernetes permite toda a comunicação entre pods. O ideal é aplicar *default deny* e liberar o necessário.

**Questão 80.** 20 câmeras de 5 Mbps cada geram 100 Mbps. Com análise na borda, apenas 1% do volume vai à nuvem. Qual a taxa enviada?

- A) 1 Mbps
- B) 0,1 Mbps
- C) 5 Mbps
- D) 10 Mbps

> [!question]- Gabarito comentado
> **Resposta: A.** 1% de 100 Mbps = 1 Mbps. É um dos ganhos da computação de borda.


## Exemplo prático
> [!example] Folha de respostas
> 73-A · 74-A · 75-D · 76-A · 77-D · 78-D · 79-B · 80-A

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
[[Datacenter spine-leaf e VXLAN]] · [[NFV]] · [[Redes em nuvem]] · [[Containers e redes]] · [[Edge computing]] · [[_MOC - Revisao]]

