---
titulo: "Questões: Segurança e Gerenciamento"
aliases:
  - "Questões: Segurança e Gerenciamento"
tags:
  - "redesdecomputadores"
  - "questoes"
  - "revisao"
tipo: "revisao"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Principios de seguranca CIA e ameacas]]"
  - "[[Firewalls]]"
  - "[[ACLs]]"
  - "[[IDS e IPS]]"
  - "[[Syslog]]"
  - "[[FCAPS e gerenciamento de redes]]"
---

# Questões: Segurança e Gerenciamento

## Resumo
10 questões de múltipla escolha (numeradas de 63 a 72) com **gabarito comentado** em blocos recolhidos. Tente resolver antes de abrir o gabarito e refaça à mão os cálculos numéricos.

## Conceitos-chave
- Cada questão tem quatro alternativas (A a D) e uma única correta.
- Clique em *Gabarito comentado* para ver a resposta e a explicação.
- Meta: acertar ao menos **80%** antes de avançar de bloco.

## Como funciona
**Questão 63.** Qual princípio da tríade CIA é atacado por um ataque de negação de serviço (DoS)?

- A) Disponibilidade
- B) Confidencialidade
- C) Integridade
- D) Não repúdio

> [!question]- Gabarito comentado
> **Resposta: A.** DoS tenta tornar o serviço indisponível. A interceptação afeta a confidencialidade; a alteração de dados, a integridade.

**Questão 64.** Qual a principal vantagem de um firewall stateful sobre um filtro stateless?

- A) Bloqueia todo o tráfego de entrada.
- B) Dispensa o uso de regras.
- C) Aceita automaticamente o tráfego de retorno de conexões iniciadas internamente.
- D) Funciona só na camada 7.

> [!question]- Gabarito comentado
> **Resposta: C.** O stateful mantém uma tabela de conexões e permite as respostas associadas, sem regras de retorno explícitas.

**Questão 65.** Em uma ACL, qual é o efeito de colocar `permit ip any any` **antes** de uma regra `deny`?

- A) O deny tem prioridade, pois é mais restritivo.
- B) A ACL é rejeitada pelo router.
- C) Os dois são aplicados ao mesmo tempo.
- D) O deny nunca será aplicado, pois a primeira regra já casa com tudo.

> [!question]- Gabarito comentado
> **Resposta: D.** A ACL é avaliada em ordem e a primeira correspondência vale. Regras específicas vêm antes das gerais.

**Questão 66.** Qual o papel de uma DMZ?

- A) Servir de rede de backup.
- B) Armazenar os bancos de dados mais sensíveis.
- C) Hospedar serviços públicos em um segmento isolado, limitando o impacto de um comprometimento.
- D) Substituir o firewall.

> [!question]- Gabarito comentado
> **Resposta: C.** A DMZ fica entre a Internet e a rede interna; os servidores expostos não têm acesso livre à LAN.

**Questão 67.** Um IDS tem sensibilidade de 99%, taxa de falsos positivos de 1% e 1% do tráfego é malicioso. Qual a probabilidade de um alerta ser um ataque real?

- A) 99%
- B) 90%
- C) 1%
- D) 50%

> [!question]- Gabarito comentado
> **Resposta: D.** Verdadeiros: 0,01 × 0,99 = 0,0099. Falsos: 0,99 × 0,01 = 0,0099. P = 0,0099 / (0,0099 + 0,0099) = 50% (efeito da taxa-base).

**Questão 68.** Qual o overhead do WireGuard sobre IPv4 e o MTU padrão da interface do túnel?

- A) 28 bytes; MTU 1.472
- B) 20 bytes; MTU 1.480
- C) 80 bytes; MTU 1.500
- D) 60 bytes; MTU 1.420

> [!question]- Gabarito comentado
> **Resposta: D.** IP (20) + UDP (8) + WireGuard (32) = 60 bytes. O MTU padrão de 1.420 comporta também o caso IPv6 (80 bytes).

**Questão 69.** Qual mecanismo bloqueia servidores DHCP falsos em uma rede local?

- A) STP
- B) DHCP snooping
- C) DAI
- D) Port security

> [!question]- Gabarito comentado
> **Resposta: B.** O DHCP snooping só aceita OFFERs/ACKs vindos de portas confiáveis. O DAI valida ARP; o port security limita MACs.

**Questão 70.** A mensagem de syslog `<189>` indica qual facility e severidade?

- A) local7 e Notice (5)
- B) auth e Critical (2)
- C) user e Error (3)
- D) kern e Debug (7)

> [!question]- Gabarito comentado
> **Resposta: A.** 189 / 8 = 23 (local7), resto 5 (Notice).

**Questão 71.** Qual o tempo de parada anual aproximado de um serviço com 99,9% de disponibilidade?

- A) 5,26 minutos
- B) 87,6 horas
- C) 52,6 minutos
- D) 8,76 horas

> [!question]- Gabarito comentado
> **Resposta: D.** 0,1% de 8.760 h = 8,76 h. Para 99,99% seriam ≈ 52,6 min e para 99,999% ≈ 5,26 min.

**Questão 72.** Um equipamento tem MTBF de 1.000 h e MTTR de 10 h. Qual a disponibilidade?

- A) ≈ 100%
- B) ≈ 90%
- C) ≈ 99,9%
- D) ≈ 99,01%

> [!question]- Gabarito comentado
> **Resposta: D.** Disponibilidade = MTBF / (MTBF + MTTR) = 1.000 / 1.010 ≈ 0,9901 (99,01%). Reduzir o MTTR eleva a disponibilidade.


## Exemplo prático
> [!example] Folha de respostas
> 63-A · 64-C · 65-D · 66-C · 67-D · 68-D · 69-B · 70-A · 71-D · 72-D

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
[[Principios de seguranca CIA e ameacas]] · [[Firewalls]] · [[ACLs]] · [[IDS e IPS]] · [[Syslog]] · [[FCAPS e gerenciamento de redes]] · [[_MOC - Revisao]]

