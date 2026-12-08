---
titulo: "Álgebra booleana"
aliases:
  - "Boole"
  - "Leis de De Morgan"
  - "Simplificação booleana"
tags:
  - "arquiteturadecomputadores"
  - "logica-digital"
  - "calculo"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Portas lógicas]]"
  - "[[Mapas de Karnaugh]]"
  - "[[Circuitos combinacionais e sequenciais]]"
---

# Álgebra booleana

## Definição
Álgebra de variáveis binárias com as operações AND ($\cdot$), OR ($+$) e NOT ($\overline{\ \ }$), usada para descrever e simplificar circuitos.

## Como funciona

| Lei | Forma AND | Forma OR |
|---|---|---|
| Identidade | $A\cdot1=A$ | $A+0=A$ |
| Anulação | $A\cdot0=0$ | $A+1=1$ |
| Idempotência | $A\cdot A=A$ | $A+A=A$ |
| Complemento | $A\cdot\overline A=0$ | $A+\overline A=1$ |
| Comutativa | $AB=BA$ | $A+B=B+A$ |
| Distributiva | $A(B+C)=AB+AC$ | $A+BC=(A+B)(A+C)$ |
| Absorção | $A(A+B)=A$ | $A+AB=A$ |
| De Morgan | $\overline{AB}=\overline A+\overline B$ | $\overline{A+B}=\overline A\cdot\overline B$ |
| Dupla negação | $\overline{\overline A}=A$ | |

**Formas canônicas:** soma de produtos (SOP, **minitermos**) e produto de somas (POS, **maxtermos**).

> [!tip] Passos para projetar
> Tabela-verdade → SOP (somar minitermos das linhas com saída 1) → simplificar (álgebra ou [[Mapas de Karnaugh]]) → desenhar portas.

## Exemplo resolvido
Simplificar $F = AB + A\overline B + \overline A B$:

$$F = A(B+\overline B) + \overline A B = A\cdot1 + \overline A B = A + \overline A B = A + B$$

(usando $A+\overline AB = A+B$). Conferência pela tabela: $F=0$ só para $A=B=0$ ✓ (é um OR).

**XOR em SOP:** $A\oplus B = \overline A B + A\overline B$.

## Erros comuns
> [!warning] Cuidado
> - Aplicar De Morgan sem trocar a operação ($\overline{AB}\ne\overline A\,\overline B$).
> - Esquecer parênteses ao complementar expressões compostas.
> - Parar a simplificação cedo demais (não é mínima).

## Dicas de prova
> [!question] Como cai
> "Simplifique" e "prove a equivalência": use tabela-verdade como verificação final.

## Resumo
Leis de identidade, absorção e De Morgan permitem reduzir expressões e portas; SOP/POS são as formas padrão.

↩ [[MOC 03 - Lógica Digital]] · Próximo: [[Mapas de Karnaugh]]
