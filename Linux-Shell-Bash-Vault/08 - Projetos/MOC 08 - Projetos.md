---
titulo: "MOC 08 - Projetos"
aliases:
  - "MOC Projetos"
tags:
  - "linuxshellbash"
tipo: "moc"
nivel: "avancado"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[MOC 06 - Administração]]"
  - "[[MOC 07 - Exercícios]]"
---

# MOC 08 - Projetos

## Objetivo
Reunir cinco projetos guiados que consolidam o conteúdo do vault em scripts completos e utilizáveis.

## Conceito
Cada projeto traz requisitos, ambiente de teste, **script completo**, passos de verificação, extensões sugeridas e exercícios. Os scripts foram escritos com [[Padrões de scripts robustos]]: validação, códigos de saída, simulação (`-n`/`--check`) e limpeza.

## Sintaxe / Exemplos comentados

| # | Projeto | Habilidades | Nível |
|---|---|---|---|
| 1 | [[Projeto 01 - Script de backup]] | `tar`, `getopts`, `flock`, rotação com `find`, checksum | intermediário |
| 2 | [[Projeto 02 - Monitor de disco]] | `df -P`, `read`, arrays, códigos de saída, agendamento | intermediário |
| 3 | [[Projeto 03 - Organizador de arquivos]] | globbing, `case`, arrays associativos, colisões de nomes | intermediário |
| 4 | [[Projeto 04 - Analisador de logs]] | `awk`, pipelines, `.gz`, stdin, relatórios | intermediário |
| 5 | [[Projeto 05 - Instalador idempotente]] | idempotência, `--check`, desinstalação, links, `cmp` | avançado |

### Ordem sugerida
1. Comece pelo **Projeto 3** ou **4** se estiver confortável com [[MOC 04 - Bash Fundamentos]].
2. Passe aos **Projetos 1 e 2**, que usam [[getopts]], [[trap e limpeza]] e agendamento ([[Cron e systemd timers]]).
3. Conclua com o **Projeto 5**, que exige a mentalidade de estado desejado.

> [!tip] Como trabalhar
> 1. Monte o ambiente de teste (`/tmp/lab-linux/projetoN`).
> 2. Digite o script (não apenas cole) e rode `bash -n` e, se tiver, `shellcheck` ([[shellcheck]]).
> 3. Execute os testes do passo a passo, inclusive os de erro.
> 4. Implemente ao menos **uma extensão** sugerida.

> [!warning] Segurança
> Os projetos usam diretórios de laboratório. Antes de apontar para dados reais, rode em modo de simulação, tenha backup e revise [[Segurança em scripts]].

## Armadilhas comuns
- Executar remoções e rotações sem simulação prévia.
- Pular o teste de restauração do backup.
- Agendar sem definir `PATH` e redirecionar logs.

## Exercícios

1. Qual projeto melhor demonstra o conceito de idempotência e por quê?
2. Combine os Projetos 1 e 2: como o monitor poderia disparar um backup ao atingir alerta?

> [!tip]- Gabarito
> 1. O [[Projeto 05 - Instalador idempotente]]: cada passo verifica o estado antes de alterar, e reexecutar não produz mudanças.
> 2. Em um agendamento: `monitor_disco.sh ...; rc=$?; (( rc >= 1 )) && backup.sh ...` (ou um `||` sobre o código de saída), com `flock` para evitar sobreposição.

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 05 - Bash Avançado]]
- [[MOC 06 - Administração]]
- [[MOC 07 - Exercícios]]
