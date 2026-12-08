---
titulo: "MOC 03 - Processamento de Texto"
aliases:
  - "MOC Processamento de Texto"
tags:
  - "linuxshellbash"
  - "texto"
tipo: "moc"
nivel: "intermediario"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# MOC 03 - Processamento de Texto

## Objetivo
Reunir as notas sobre as ferramentas clássicas de manipulação de texto e busca de arquivos no Linux.

## Conceito
Seguindo a filosofia Unix, cada ferramenta faz uma coisa bem e todas se combinam por pipes. As notas partem das utilidades simples, passam pelas expressões regulares e chegam às ferramentas poderosas (`sed`, `awk`), terminando com receitas combinadas.

## Sintaxe / Exemplos comentados

### Ver e contar
1. [[cat less head e tail]]
2. [[cut sort e uniq]]
3. [[tr wc e tee]]

### Buscar e transformar
4. [[Expressões regulares BRE e ERE]]
5. [[grep - Linux Shell Bash]]
6. [[sed - Linux Shell Bash]]
7. [[awk - Linux Shell Bash]]

### Localizar e executar em lote
8. [[find]]
9. [[xargs]]

### Prática integrada
10. [[Receitas de texto]]

> [!tip] Como escolher a ferramenta
> - Filtrar linhas → `grep`
> - Pegar colunas simples → `cut`; colunas com espaços variáveis ou cálculo → `awk`
> - Substituir/apagar texto → `sed`
> - Contar/agrupar → `sort | uniq -c` ou `awk` com arrays
> - Achar arquivos → `find`; agir sobre eles → `-exec` ou `xargs`

## Armadilhas comuns
- Usar uma ferramenta pesada onde uma simples basta (ou o contrário).
- Esquecer as diferenças entre GNU e BSD/macOS em `sed -i`, `grep -P` e `find`.
- Esquecer aspas nos padrões.

## Exercícios

1. Escolha a ferramenta mais adequada: (a) listar arquivos `.log` com mais de 7 dias; (b) somar a 3ª coluna de um arquivo; (c) trocar `foo` por `bar` em um arquivo.
2. Quais notas ajudam a entender por que `uniq` não remove todas as duplicatas?

> [!tip]- Gabarito
> 1. (a) `find`; (b) `awk`; (c) `sed`.
> 2. [[cut sort e uniq]] (e [[Pipes - Linux Shell Bash]] para o uso em pipelines).

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 02 - Terminal e Shell]]
- [[MOC 04 - Bash Fundamentos]]
- [[MOC 07 - Exercícios]]
