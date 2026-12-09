---
titulo: "Questões: Aplicação e Redes Sem Fio"
aliases:
  - "Questões: Aplicação e Redes Sem Fio"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DNS resolucao e cache]]"
  - "[[NTP]]"
  - "[[SNMP]]"
  - "[[Roaming e planejamento de cobertura]]"
  - "[[Seguranca Wi-Fi]]"
  - "[[_MOC - Revisao]]"
---

# Questões: Aplicação e Redes Sem Fio

## Resumo
11 questões de múltipla escolha (numeradas de 52 a 62) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 52.** Qual registro DNS indica o servidor de e-mail de um domínio?

- A) A
- B) PTR
- C) CNAME
- D) MX

> [!question]- Gabarito comentado
> **Resposta: D.** O registro MX (com prioridade) aponta para os servidores de e-mail do domínio.

**Questão 53.** O resolvedor recursivo consulta raiz, TLD e servidor autoritativo em sequência. Esse tipo de consulta entre servidores é:

- A) Multicast
- B) Recursiva
- C) Iterativa
- D) Reversa

> [!question]- Gabarito comentado
> **Resposta: C.** O cliente faz uma consulta recursiva ao resolvedor; este faz consultas iterativas a cada nível da hierarquia.

**Questão 54.** Qual código HTTP indica que o serviço está temporariamente indisponível?

- A) 404
- B) 503
- C) 200
- D) 301

> [!question]- Gabarito comentado
> **Resposta: B.** 503 Service Unavailable. 404 = não encontrado; 301 = redirecionamento permanente; 200 = OK.

**Questão 55.** Qual protocolo de e-mail mantém as mensagens no servidor e sincroniza vários dispositivos?

- A) FTP
- B) IMAP
- C) SMTP
- D) POP3

> [!question]- Gabarito comentado
> **Resposta: B.** O IMAP mantém as mensagens no servidor. O POP3 baixa; o SMTP envia.

**Questão 56.** Em NTP: T1 = 10,000 s; T2 = 10,080 s; T3 = 10,082 s; T4 = 10,022 s. Qual o offset do cliente em relação ao servidor?

- A) 100 ms
- B) 70 ms
- C) 80 ms
- D) 20 ms

> [!question]- Gabarito comentado
> **Resposta: B.** offset = ((T2 − T1) + (T3 − T4)) / 2 = (0,080 + 0,060) / 2 = 0,070 s. O delay seria 0,022 − 0,002 = 20 ms.

**Questão 57.** Em 60 s, o contador de uma interface de 100 Mbps aumentou 45.000.000 bytes. Qual a utilização média?

- A) 45%
- B) 60%
- C) 4,5%
- D) 6%

> [!question]- Gabarito comentado
> **Resposta: D.** 45.000.000 × 8 = 360.000.000 bits; / 60 s = 6 Mbps; 6/100 = 6%.

**Questão 58.** Qual a menor quantidade de APs necessária para 200 usuários, com meta de 40 clientes por AP?

- A) 5
- B) 8
- C) 4
- D) 50

> [!question]- Gabarito comentado
> **Resposta: A.** 200 / 40 = 5 APs (pelo critério de capacidade).

**Questão 59.** Qual conjunto de canais de 20 MHz de 2,4 GHz não se sobrepõe?

- A) 1, 4 e 8
- B) 1, 3 e 5
- C) 2, 7 e 12
- D) 1, 6 e 11

> [!question]- Gabarito comentado
> **Resposta: D.** Os canais distam 5 MHz, mas ocupam 20 MHz: só 1, 6 e 11 ficam livres de sobreposição.

**Questão 60.** Qual recurso do WPA3-Personal reduz o risco de ataques de dicionário offline?

- A) WEP com chave de 128 bits
- B) TKIP
- C) Ocultar o SSID
- D) SAE (Simultaneous Authentication of Equals)

> [!question]- Gabarito comentado
> **Resposta: D.** O SAE substitui o PSK do WPA2 no handshake, impedindo que um capturador teste senhas offline; o TKIP e o WEP são obsoletos.

**Questão 61.** Quantos segundos leva distribuir um arquivo de 15.000 Mbit a 10 pares, no modelo P2P (servidor 30 Mbps, cada par 2 Mbps de upload, download mínimo 10 Mbps)?

- A) 1.500 s
- B) 5.000 s
- C) 3.000 s
- D) 500 s

> [!question]- Gabarito comentado
> **Resposta: C.** D = max{F/us; F/dmin; N·F/(us + Σui)} = max{500; 1.500; 150.000/50 = 3.000} = 3.000 s. No cliente-servidor seriam 5.000 s.

**Questão 62.** Uma CDN tem hit ratio de 80%, 20 ms até o edge e 180 ms do edge à origem. Qual a latência média?

- A) 36 ms
- B) 200 ms
- C) 20 ms
- D) 56 ms

> [!question]- Gabarito comentado
> **Resposta: D.** Hit: 20 ms (80%); miss: 20 + 180 = 200 ms (20%). Média = 0,8 × 20 + 0,2 × 200 = 16 + 40 = 56 ms.


## Exemplo prático
> [!example] Folha de respostas
> 52-D · 53-C · 54-B · 55-B · 56-B · 57-D · 58-A · 59-D · 60-D · 61-C · 62-D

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
[[DNS resolucao e cache]] · [[NTP]] · [[SNMP]] · [[Roaming e planejamento de cobertura]] · [[Seguranca Wi-Fi]] · [[_MOC - Revisao]]

