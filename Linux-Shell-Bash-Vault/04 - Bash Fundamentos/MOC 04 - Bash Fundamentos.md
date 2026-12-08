---
titulo: "MOC 04 - Bash Fundamentos"
aliases:
  - "MOC Bash Fundamentos"
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "moc"
nivel: "intermediario"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 03 - Processamento de Texto]]"
  - "[[MOC 05 - Bash Avançado]]"
---

# MOC 04 - Bash Fundamentos

## Objetivo
Reunir as notas que ensinam a escrever scripts Bash do zero: da primeira linha (`#!`) até a leitura de arquivos linha a linha.

## Conceito
Este módulo é a base da programação em shell. A ordem sugerida vai do ambiente de execução (shebang, variáveis), passa por quoting e expansões (o coração do Bash), segue para o controle de fluxo (testes, `if`, laços), e termina em funções, arrays e I/O.

## Sintaxe / Exemplos comentados

### Primeiros passos
1. [[Shebang e execução de scripts]]
2. [[Variáveis - Linux Shell Bash]]
3. [[Aspas e quoting]]

### Expansões
4. [[Expansão de parâmetros]]
5. [[Aritmética, substituição de comandos e chaves]]

### Controle de fluxo
6. [[Testes com test e colchetes]]
7. [[if e case]]
8. [[Laços for while e until]]

### Organização e dados
9. [[Funções - Linux Shell Bash]]
10. [[Arrays - Linux Shell Bash]]

### Saída e entrada
11. [[Códigos de saída]]
12. [[read e leitura de arquivos]]

> [!tip] Próximo módulo
> Após dominar estes temas, avance para [[MOC 05 - Bash Avançado]] (parâmetros, `getopts`, `trap`, boas práticas).

> [!question] Autoavaliação
> Você consegue explicar, sem consultar, por que `rm $arquivo` é perigoso e como corrigir? Se não, revise [[Aspas e quoting]].

## Armadilhas comuns
- Escrever scripts sem aspas nas variáveis.
- Misturar recursos do Bash com `#!/bin/sh`.
- Ignorar os códigos de saída dos comandos.

## Exercícios

1. Escreva um script que receba um diretório, valide-o, liste seus arquivos `.txt` e imprima o total.
2. Quais notas deste módulo você precisaria revisar para escrever esse script?

> [!tip]- Gabarito
> 1. Use `[ -d "$1" ]`, um `for f in "$1"/*.txt` com `nullglob` (ou `[ -e "$f" ] || continue`), um contador e `exit` com código apropriado.
> 2. [[Shebang e execução de scripts]], [[Testes com test e colchetes]], [[Laços for while e until]], [[Aspas e quoting]], [[Códigos de saída]].

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 03 - Processamento de Texto]]
- [[MOC 05 - Bash Avançado]]
- [[MOC 07 - Exercícios]]
