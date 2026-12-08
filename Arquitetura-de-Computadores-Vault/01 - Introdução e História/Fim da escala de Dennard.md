---
titulo: "Fim da escala de Dennard"
aliases:
  - "Dennard scaling"
  - "Power wall"
  - "Muro de potência"
tags:
  - "arquiteturadecomputadores"
  - "introducao"
  - "desempenho"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Lei de Moore]]"
  - "[[Gerações de computadores]]"
  - "[[MOC 07 - Desempenho]]"
---

# Fim da escala de Dennard

## Definição
**Escala de Dennard** (1974): ao reduzir as dimensões lineares dos transistores por um fator $\kappa$ e escalar a tensão proporcionalmente, a **densidade de potência permanece constante**, permitindo clocks mais altos "de graça". Por volta de **2005**, a tensão deixou de cair (corrente de fuga), e a escala acabou: surge o **muro de potência** (*power wall*).

## Como funciona
Potência dinâmica de um circuito CMOS:

$$P_{din} = \alpha \, C \, V^2 \, f$$

($\alpha$ = fator de atividade, $C$ = capacitância, $V$ = tensão, $f$ = frequência.)

Escala clássica (por transistor): $C \to C/\kappa$, $V \to V/\kappa$, $f \to \kappa f$, área $\to 1/\kappa^2$:

$$P' = \frac{C}{\kappa}\cdot\frac{V^2}{\kappa^2}\cdot \kappa f = \frac{P}{\kappa^2}$$

Como há $\kappa^2$ vezes mais transistores na mesma área, a densidade de potência é **constante**.

Sem escalar $V$: $P' = \frac{C}{\kappa}V^2\kappa f = P$ por transistor; com $\kappa^2$ transistores, a densidade de potência **multiplica por $\kappa^2$**.

> [!tip] Consequência
> Em vez de subir o clock, a indústria passou a adicionar **núcleos** (multicore), caches maiores, SIMD e aceleradores. Ver [[MOC 15 - Multiprocessadores e Paralelismo]].

## Exemplo resolvido
Um chip dissipa $60$ W a $3$ GHz e $1{,}2$ V. Reduzindo para $1{,}0$ V e $2{,}4$ GHz (mesmo $\alpha C$):

$$\frac{P'}{P} = \left(\frac{1{,}0}{1{,}2}\right)^2 \cdot \frac{2{,}4}{3} = 0{,}694 \cdot 0{,}8 = 0{,}556$$

$$P' = 60 \cdot 0{,}556 \approx 33{,}3 \text{ W}$$

Queda de $20\%$ no clock gerou queda de $\approx 44\%$ na potência — por isso reduzir $V$ é a alavanca mais forte.

## Erros comuns
> [!warning] Cuidado
> - Esquecer o termo $V^2$: potência é **quadrática** na tensão.
> - Ignorar a **potência estática** (fuga), relevante em nós pequenos.
> - Dizer que "Moore acabou em 2005": o que acabou foi Dennard; a densidade seguiu crescendo.

## Dicas de prova
> [!question] Como cai
> "Por que os fabricantes migraram para multicore?" → muro de potência/calor, ILP limitado e fim da escala de Dennard.

## Resumo
$P = \alpha C V^2 f$. Dennard garantia potência constante por área; ao parar de escalar $V$, o clock estagnou (~3–5 GHz) e o paralelismo virou o caminho.

↩ [[MOC 01 - Introdução e História]] · Próximo: [[Arquitetura de von Neumann]]
