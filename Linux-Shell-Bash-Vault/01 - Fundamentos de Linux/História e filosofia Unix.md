---
titulo: "História e filosofia Unix"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Kernel vs distribuição]]"
  - "[[Tudo é arquivo]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Distribuições Linux]]"
---

# História e filosofia Unix

## Objetivo
Entender de onde vêm o Unix e o Linux e quais princípios de projeto explicam por que as ferramentas de linha de comando funcionam como funcionam.

## Conceito

### Linha do tempo resumida
| Ano | Marco |
|---|---|
| 1969 | Ken Thompson e Dennis Ritchie, nos Bell Labs, começam o Unix |
| 1972–73 | O Unix é reescrito em C, o que facilita a portabilidade |
| Anos 1970–80 | Surgem variantes: BSD (Berkeley), System V (AT&T) |
| 1983 | Richard Stallman anuncia o projeto GNU (um sistema livre compatível com Unix) |
| 1988 em diante | Primeiros padrões POSIX (IEEE) uniformizam interfaces Unix |
| 1991 | Linus Torvalds anuncia o kernel Linux |
| 1990s em diante | Combinação do kernel Linux com as ferramentas GNU forma os sistemas "GNU/Linux" |

> [!tip] Unix, Unix-like e Linux
> "Unix" é, em sentido estrito, uma marca certificada. **Linux** é um kernel e os sistemas baseados nele são **Unix-like**: seguem a filosofia e grande parte das interfaces, sem descenderem diretamente do código original.

### A filosofia Unix
Resumida por Doug McIlroy e outros autores, ela se apoia em ideias simples:

1. **Faça uma coisa e faça bem feita:** cada programa tem um propósito claro.
2. **Programas devem cooperar:** a saída de um vira a entrada de outro.
3. **Texto é a interface universal:** fluxos de texto são fáceis de inspecionar, filtrar e combinar.
4. **Prefira composição a monolitos:** ferramentas pequenas e combináveis.
5. **Automatize e prototipe cedo:** scripts de shell são cidadãos de primeira classe.

## Sintaxe / Exemplos comentados

A filosofia aparece em uma linha: contar quantos usuários têm Bash como shell, combinando ferramentas simples.

```bash
# cut extrai o 7º campo (o shell) de cada linha de /etc/passwd
# sort ordena; uniq -c conta ocorrências consecutivas iguais
# sort -rn ordena numericamente em ordem decrescente
cut -d: -f7 /etc/passwd | sort | uniq -c | sort -rn
```

> [!example] Composição
> Nenhum dos quatro comandos "sabe" sobre `/etc/passwd` ou shells. Cada um faz uma tarefa genérica; o resultado vem da combinação por pipes. Veja mais em [[MOC 02 - Terminal e Shell]].

## Armadilhas comuns
- **Dizer que "Linux é um sistema operacional completo":** tecnicamente, Linux é o kernel; o sistema completo é kernel + userland. Veja [[Kernel vs distribuição]].
- **Confundir GNU, Linux e POSIX:** GNU são ferramentas e licenças; Linux é o kernel; POSIX é um padrão de interfaces.
- **Achar que o Unix é só história:** conceitos como pipes, permissões e "tudo é arquivo" continuam centrais hoje.

## Exercícios

1. Quem criou o kernel Linux e em que ano foi anunciado?
2. Explique por que "texto como interface universal" facilita combinar programas.
3. Execute o pipeline do exemplo e descreva o que cada etapa faz.

> [!tip]- Gabarito
> 1. Linus Torvalds, em 1991.
> 2. Todo programa lê e escreve texto, então a saída de um pode ser lida por qualquer outro sem conversões especiais.
> 3. `cut` isola o shell de cada usuário; o primeiro `sort` agrupa iguais; `uniq -c` conta; o último `sort -rn` mostra os mais comuns primeiro.

## Veja também
- [[Kernel vs distribuição]]
- [[Tudo é arquivo]]
- [[Distribuições Linux]]
- [[MOC 01 - Fundamentos de Linux]]
