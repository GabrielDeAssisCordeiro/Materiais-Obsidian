---
titulo: "Trilha de aprendizado - Linux Shell Bash"
aliases:
  - "Roteiro de estudos"
tags:
  - "linuxshellbash"
tipo: "trilha"
nivel: "iniciante"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Índice - Linux Shell Bash]]"
  - "[[Glossário]]"
---

# Trilha de aprendizado - Linux Shell Bash

## Objetivo
Oferecer uma trilha sequencial, dividida em três níveis, para aprender Linux, Shell e Bash do zero até a escrita de scripts robustos.

## Conceito
A trilha segue a ordem natural de dependência: primeiro o sistema, depois o terminal, depois as ferramentas de texto, depois os scripts e, por fim, a administração. Cada etapa termina com prática (exercícios, projetos e flashcards).

> [!tip] Ritmo sugerido
> De 4 a 6 horas por semana. Em cerca de 10 a 12 semanas você percorre toda a trilha.

## Sintaxe / Exemplos comentados

### 🟢 Nível 1 — Iniciante (semanas 1 a 3)
Meta: sentir-se confortável no terminal e entender como o Linux é organizado.

1. [[MOC 01 - Fundamentos de Linux]] — Unix, kernel vs. distribuição, FHS, "tudo é arquivo", usuários, permissões, processos.
2. [[MOC 02 - Terminal e Shell]] — navegação, `man`, globbing, redirecionamento, pipes, variáveis de ambiente, `PATH`, aliases, histórico.

**Checkpoint:** consegue navegar, criar, copiar e mover arquivos, ajustar permissões e encadear comandos com pipes?

### 🟡 Nível 2 — Intermediário (semanas 4 a 7)
Meta: processar texto com fluência e escrever scripts úteis.

3. [[MOC 03 - Processamento de Texto]] — `grep`, `sed`, `awk`, `find`, `xargs` e receitas combinadas.
4. [[MOC 04 - Bash Fundamentos]] — variáveis, aspas, expansões, condicionais, laços, funções, arrays, `read`.
5. [[MOC 07 - Exercícios]] — bateria progressiva para fixar as etapas 1 a 4.

**Checkpoint:** consegue escrever um script com argumentos, laços e tratamento básico de erros?

### 🔴 Nível 3 — Avançado (semanas 8 a 12)
Meta: criar scripts robustos e administrar sistemas.

6. [[MOC 05 - Bash Avançado]] — `getopts`, here-docs, `trap`, `set -euo pipefail` (com ressalvas), depuração, `shellcheck`, segurança.
7. [[MOC 06 - Administração]] — pacotes, `systemd`, `cron`, discos, rede, SSH, `rsync`, logs, `tar`.
8. [[MOC 08 - Projetos]] — cinco projetos guiados para consolidar tudo.

**Checkpoint:** consegue automatizar uma rotina de backup com logs e agendamento?

### Apoio contínuo
- [[MOC 09 - Cheat Sheets]] — consulta rápida durante a prática.
- [[MOC 10 - Flashcards]] — revisão espaçada ao longo de toda a trilha.
- [[Glossário]] — termos sempre à mão.

### Visão geral da trilha

```text
Fundamentos → Terminal/Shell → Texto → Bash básico → Bash avançado → Administração
     │              │             │          │              │               │
     └──────────────┴─────────────┴──────────┴──────────────┴───────────────┘
              Exercícios · Flashcards · Cheat Sheets · Projetos
```

## Armadilhas comuns
- **Pular para o Bash avançado cedo demais:** sem domínio de aspas e expansões, os scripts ficam frágeis.
- **Estudar só teoria:** reserve metade do tempo para prática.
- **Não revisar:** sem repetição espaçada, comandos são esquecidos em poucos dias.
- **Ambiente inadequado:** use uma máquina virtual, contêiner ou WSL para experimentar com segurança.

## Exercícios

1. Monte um calendário de estudos de 12 semanas distribuindo os módulos acima.
2. Identifique em qual nível você se encontra hoje e qual checkpoint ainda não domina.
3. Escolha um dos projetos de [[MOC 08 - Projetos]] como meta final e anote por quê.

> [!tip]- Gabarito
> 1. Exemplo: semanas 1–3 nível 1; 4–7 nível 2; 8–12 nível 3, com revisão de flashcards 3 vezes por semana.
> 2. Resposta pessoal; use os checkpoints como autoavaliação.
> 3. Resposta pessoal; um bom critério é escolher o projeto que resolve uma tarefa real do seu dia a dia.

## Veja também
- [[Home - Linux Shell Bash]]
- [[Índice - Linux Shell Bash]]
- [[Glossário]]
