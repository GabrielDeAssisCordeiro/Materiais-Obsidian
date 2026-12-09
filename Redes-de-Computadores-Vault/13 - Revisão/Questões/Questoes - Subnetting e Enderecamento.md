---
titulo: "Questões: Subnetting, IPv4, IPv6 e Serviços de Rede"
aliases:
  - "Questões: Subnetting, IPv4, IPv6 e Serviços de Rede"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Subnetting e VLSM]]"
  - "[[Exercicios resolvidos de subnetting]]"
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[IPv6 formato e tipos de endereco]]"
  - "[[_MOC - Revisao]]"
---

# Questões: Subnetting, IPv4, IPv6 e Serviços de Rede

## Resumo
16 questões de múltipla escolha (numeradas de 24 a 39) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 24.** Dado o host 192.168.5.130/25, qual o endereço de rede e o de broadcast?

- A) Rede 192.168.5.128; broadcast 192.168.5.191
- B) Rede 192.168.5.0; broadcast 192.168.5.127
- C) Rede 192.168.5.129; broadcast 192.168.5.254
- D) Rede 192.168.5.128; broadcast 192.168.5.255

> [!question]- Gabarito comentado
> **Resposta: D.** /25 = 255.255.255.128, bloco de 128. Múltiplos: 0 e 128. 130 está no bloco de 128, então rede .128 e broadcast .128 + 128 − 1 = .255.

**Questão 25.** Qual o broadcast da rede do host 10.1.1.200/27?

- A) 10.1.1.223
- B) 10.1.1.255
- C) 10.1.1.207
- D) 10.1.1.199

> [!question]- Gabarito comentado
> **Resposta: A.** /27 → bloco de 32. Múltiplos: 192, 224. 200 está no bloco 192; broadcast = 192 + 32 − 1 = 223.

**Questão 26.** Quantos hosts úteis existem em um bloco /22?

- A) 1.024
- B) 510
- C) 1.022
- D) 2.046

> [!question]- Gabarito comentado
> **Resposta: C.** 32 − 22 = 10 bits de host: 2¹⁰ − 2 = 1.022 hosts úteis.

**Questão 27.** Qual o menor prefixo (mais hosts) que atende uma sub-rede de 60 hosts?

- A) /28 (14 hosts)
- B) /25 (126 hosts)
- C) /26 (62 hosts)
- D) /27 (30 hosts)

> [!question]- Gabarito comentado
> **Resposta: C.** Precisa de 60 + 2 = 62 endereços: 2⁶ = 64 ≥ 62, logo 6 bits de host e prefixo /26 (62 hosts úteis). O /25 seria desperdício.

**Questão 28.** Um bloco /24 é dividido em 8 sub-redes iguais. Qual o novo prefixo e quantos hosts úteis cada uma tem?

- A) /27; 30 hosts
- B) /28; 14 hosts
- C) /26; 62 hosts
- D) /27; 32 hosts

> [!question]- Gabarito comentado
> **Resposta: A.** 2³ = 8 sub-redes → empresta 3 bits: /27. Hosts: 2⁵ − 2 = 30 (os 32 incluem rede e broadcast).

**Questão 29.** Qual a rede e o broadcast de 172.20.100.5/21?

- A) Rede 172.20.96.0; broadcast 172.20.100.255
- B) Rede 172.20.100.0; broadcast 172.20.107.255
- C) Rede 172.20.96.0; broadcast 172.20.103.255
- D) Rede 172.20.64.0; broadcast 172.20.127.255

> [!question]- Gabarito comentado
> **Resposta: C.** /21 = 255.255.248.0; bloco de 8 no 3º octeto. Múltiplos de 8 ≤ 100: 96. Rede 172.20.96.0; broadcast 96 + 8 − 1 = 103 → 172.20.103.255.

**Questão 30.** Qual a melhor sumarização para 10.0.4.0/24, 10.0.5.0/24, 10.0.6.0/24 e 10.0.7.0/24?

- A) 10.0.4.0/21
- B) 10.0.4.0/22
- C) 10.0.0.0/22
- D) 10.0.4.0/23

> [!question]- Gabarito comentado
> **Resposta: B.** 3º octeto 4 a 7 = 00000100 a 00000111: 6 bits comuns, prefixo 16 + 6 = /22 com início em 4 (alinhado a múltiplo de 4).

**Questão 31.** A rede 192.168.1.0/24 foi dividida em /27. Qual é o último host utilizável da primeira sub-rede (192.168.1.0/27)?

- A) 192.168.1.32
- B) 192.168.1.30
- C) 192.168.1.29
- D) 192.168.1.31

> [!question]- Gabarito comentado
> **Resposta: B.** Bloco de 32: rede .0, broadcast .31, último host .30 (30 hosts úteis: .1 a .30).

**Questão 32.** Qual o último host utilizável da rede 192.168.10.64/26?

- A) 192.168.10.125
- B) 192.168.10.128
- C) 192.168.10.126
- D) 192.168.10.127

> [!question]- Gabarito comentado
> **Resposta: C.** Bloco de 64: rede .64, broadcast .127, último host .126.

**Questão 33.** Os hosts 192.168.1.30/27 e 192.168.1.33/27 estão na mesma sub-rede?

- A) Sim: a máscara /27 os agrupa.
- B) Só se houver um switch.
- C) Não: o primeiro está em 192.168.1.0/27 e o segundo em 192.168.1.32/27.
- D) Sim: ambos estão em 192.168.1.0/24.

> [!question]- Gabarito comentado
> **Resposta: C.** Bloco de 32: .30 pertence à faixa .0–.31 e .33 à faixa .32–.63. Para se comunicarem, precisam de um router.

**Questão 34.** Em um plano VLSM de 192.168.1.0/24, a primeira rede /25 foi alocada em 192.168.1.0/25. Onde fica a próxima sub-rede /27 (28 hosts)?

- A) 192.168.1.130/27
- B) 192.168.1.0/27
- C) 192.168.1.128/27
- D) 192.168.1.127/27

> [!question]- Gabarito comentado
> **Resposta: C.** O primeiro endereço livre após o /25 é 192.168.1.128, que é múltiplo de 32 (alinhado). Para 28 hosts, o /27 (30 úteis) atende.

**Questão 35.** Quantas sub-redes /64 existem em um prefixo IPv6 /48?

- A) 256
- B) 4.096
- C) 65.536
- D) 1.024

> [!question]- Gabarito comentado
> **Resposta: C.** 64 − 48 = 16 bits: 2¹⁶ = 65.536 sub-redes /64.

**Questão 36.** Qual a forma comprimida de 2001:0db8:0000:0000:0000:0000:0000:0001?

- A) 2001:db8::1
- B) 2001:0db8::1:
- C) 2001:db8:0:1::
- D) 2001:db8::0:1::

> [!question]- Gabarito comentado
> **Resposta: A.** Removem-se zeros à esquerda e substitui-se a maior sequência de grupos zero por ::, uma única vez: 2001:db8::1.

**Questão 37.** Com lease DHCP de 8 horas, quando o cliente tenta renovar por broadcast (T2)?

- A) Após 4 horas (50%)
- B) Após 7 horas (87,5%)
- C) Após 8 horas
- D) Após 6 horas

> [!question]- Gabarito comentado
> **Resposta: B.** T1 = 50% = 4 h (unicast); T2 = 87,5% = 7 h (broadcast para qualquer servidor).

**Questão 38.** Qual o identificador de interface EUI-64 do MAC 00:50:56:AB:CD:EF?

- A) 0250:56FF:FEAB:CDEF
- B) 0050:56AB:FFFE:CDEF
- C) 0250:56AB:CDEF:FFFE
- D) 0050:56FF:FEAB:CDEF

> [!question]- Gabarito comentado
> **Resposta: A.** Insere FF:FE no meio (00:50:56:FF:FE:AB:CD:EF) e inverte o 7º bit do primeiro byte: 00 → 02.

**Questão 39.** Qual o wildcard mask correto para 192.168.10.0/27 em uma ACL?

- A) 0.0.0.27
- B) 255.255.255.224
- C) 0.0.0.31
- D) 0.0.0.32

> [!question]- Gabarito comentado
> **Resposta: C.** Wildcard = 255.255.255.255 − máscara: 255.255.255.255 − 255.255.255.224 = 0.0.0.31.


## Exemplo prático
> [!example] Folha de respostas
> 24-D · 25-A · 26-C · 27-C · 28-A · 29-C · 30-B · 31-B · 32-C · 33-C · 34-C · 35-C · 36-A · 37-B · 38-A · 39-C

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
[[Subnetting e VLSM]] · [[Exercicios resolvidos de subnetting]] · [[IPv4 classes CIDR e mascaras]] · [[IPv6 formato e tipos de endereco]] · [[_MOC - Revisao]]

