---
titulo: "MOC 01 - Fundamentos de Linux"
aliases:
  - "MOC Fundamentos Linux"
tags:
  - "linuxshellbash"
  - "fundamentos"
tipo: "moc"
nivel: "iniciante"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[MOC 07 - Exercícios]]"
---

# MOC 01 - Fundamentos de Linux

## Objetivo
Reunir as notas sobre os conceitos fundamentais do Linux: história, estrutura do sistema, usuários, permissões e processos.

## Conceito
Este módulo é o ponto de partida da trilha (nível iniciante). Siga a ordem abaixo: primeiro o contexto e a estrutura do sistema, depois quem pode fazer o quê, e por fim os processos em execução.

## Sintaxe / Exemplos comentados

### Contexto e estrutura
1. [[História e filosofia Unix]]
2. [[Kernel vs distribuição]]
3. [[Distribuições Linux]]
4. [[Hierarquia de diretórios FHS]]
5. [[Tudo é arquivo]]

### Usuários, grupos e permissões
6. [[Usuários e grupos]]
7. [[Permissões de arquivos - Linux Shell Bash]] (`chmod`, `chown`, `umask`)
8. [[sudo e privilégios]]

### Processos e sinais
9. [[Processos e ps]] (`ps`, `top`)
10. [[Sinais e kill]]
11. [[Controle de jobs]] (`jobs`, `fg`, `bg`)

> [!tip] Próximo módulo
> Depois deste módulo, siga para [[MOC 02 - Terminal e Shell]].

## Armadilhas comuns
- Pular a parte de permissões: ela é pré-requisito para scripts executáveis.
- Praticar como root: use um usuário comum e `sudo` apenas quando necessário.

## Exercícios

1. Monte um mapa mental ligando kernel, distribuição, processos e permissões.
2. Quais notas deste módulo você precisaria revisar para explicar por que um script não executa?

> [!tip]- Gabarito
> 1. Exemplo: kernel → processos → usuário dono → permissões nos arquivos; distribuição → pacotes e `/etc`.
> 2. [[Permissões de arquivos - Linux Shell Bash]] (bit `x`), [[Hierarquia de diretórios FHS]] (caminho/`PATH`) e [[Usuários e grupos]] (dono e grupo).

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 02 - Terminal e Shell]]
- [[MOC 07 - Exercícios]]
