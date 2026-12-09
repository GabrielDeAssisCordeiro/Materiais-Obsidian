---
titulo: "MOC 05 - Bash Avançado"
aliases:
  - "MOC Bash Avançado"
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "moc"
nivel: "avancado"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 04 - Bash Fundamentos]]"
  - "[[MOC 06 - Administração]]"
  - "[[MOC 08 - Projetos]]"
---

# MOC 05 - Bash Avançado

## Objetivo
Reunir as notas sobre técnicas avançadas de Bash e práticas para escrever scripts seguros, legíveis e robustos.

## Conceito
Depois dos fundamentos ([[MOC 04 - Bash Fundamentos]]), este módulo cobre o que separa um script improvisado de um script de produção: tratamento de argumentos, sinais, depuração, análise estática, portabilidade, segurança e padrões de projeto.

## Sintaxe / Exemplos comentados

### Argumentos e entrada
1. [[Parâmetros posicionais e shift]]
2. [[getopts]]
3. [[Here-docs e here-strings]]
4. [[Substituição de processos]]

### Processos, escopo e sinais
5. [[Subshells e escopo]]
6. [[trap e limpeza]]
7. [[set -euo pipefail]]

### Qualidade e depuração
8. [[Depuração de scripts]]
9. [[shellcheck]]
10. [[Guia de estilo]]

### Compatibilidade e proteção
11. [[Portabilidade de scripts]]
12. [[Segurança em scripts]]

### Síntese
13. [[Padrões de scripts robustos]]

> [!tip] Como estudar
> Leia na ordem e, ao final, monte o modelo de [[Padrões de scripts robustos]] como base dos projetos em [[MOC 08 - Projetos]].

> [!question] Autoavaliação
> Você sabe explicar por que `set -e` não substitui o tratamento explícito de erros? Se não, revise [[set -euo pipefail]].

## Armadilhas comuns
- Adotar `set -euo pipefail` como "mágica" sem conhecer suas exceções.
- Ignorar o `shellcheck` e a segurança até o script ir para produção.
- Usar `#!/bin/sh` com recursos do Bash.

## Exercícios

1. Liste três mecanismos que ajudam um script a limpar recursos temporários mesmo se for interrompido.
2. Qual nota consultar para decidir entre `#!/bin/sh` e `#!/usr/bin/env bash`?

> [!tip]- Gabarito
> 1. `trap ... EXIT`, `mktemp` (com remoção na saída) e `flock` (liberação automática do bloqueio).
> 2. [[Portabilidade de scripts]].

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 04 - Bash Fundamentos]]
- [[MOC 06 - Administração]]
- [[MOC 08 - Projetos]]
