---
titulo: "git clean"
aliases:
  - "Remover arquivos não rastreados"
tags:
  - "gitgithub"
  - "desfazer"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git restore]]"
  - "[[Arquivo gitignore]]"
  - "[[git status]]"
---
# git clean

> [!info] Para que serve
> Remove do diretório de trabalho os arquivos **não rastreados** (untracked). Complementa o `restore`, que só mexe em arquivos já conhecidos.

> [!warning] Operação destrutiva e sem volta
> Arquivos untracked **não estão no Git**: depois de removidos, não há como recuperá-los pelo reflog. Sempre faça o *dry run* primeiro.

## Sintaxe
```bash
git clean [-n | -f | -i] [-d] [-x | -X] [<caminho>]
```

## Opções principais
| Opção | O que faz |
|---|---|
| `-n`, `--dry-run` | **Simula**: mostra o que seria removido |
| `-f`, `--force` | Executa de verdade (obrigatório por padrão) |
| `-d` | Inclui **pastas** não rastreadas |
| `-i` | Modo interativo |
| `-x` | Remove também arquivos **ignorados** pelo `.gitignore` |
| `-X` | Remove **somente** arquivos ignorados |

## Exemplos reais
**1. Sempre comece pelo dry run**
```bash
$ git clean -n
Would remove notas.txt
```
```bash
$ git clean -nd
Would remove notas.txt
Would remove rascunhos/
```

**2. Executar**
```bash
$ git clean -f
Removing notas.txt
$ git clean -fd
Removing rascunhos/
```

**3. Interativo**
```bash
$ git clean -i
Would remove the following items:
  notas.txt
*** Commands ***
    1: clean                2: filter by pattern    3: select by numbers
    4: ask each             5: quit                 6: help
What now>
```

**4. Limpar artefatos de build (arquivos ignorados)**
```bash
$ git clean -fdX
Removing build/
Removing __pycache__/
```

**5. Voltar ao estado "recém-clonado"**
```bash
$ git restore .          # descarta edições em arquivos rastreados
$ git clean -fdx         # remove untracked e ignorados
```

## Erros comuns
> [!warning] `fatal: clean.requireForce defaults to true and neither -i, -n, nor -f given; refusing to clean`
> É uma trava de segurança. Use `-n` para ver ou `-f` para executar.

> [!warning] Apaguei meu `.env`
> `-x` remove arquivos ignorados, como `.env` e configurações locais. Prefira `-fd` (sem `-x`), ou `-fdX` só quando quiser limpar o que é gerado.

> [!warning] Pastas de outros repositórios aninhados
> O Git não entra em pastas que são repositórios. Para isso seria `-ff`; evite.

## Dicas
> [!tip] Regra de ouro
> `-n` antes de `-f`. Sempre.

> [!tip] Alternativa segura
> `git stash -u` guarda os arquivos untracked temporariamente em vez de apagá-los ([[MOC 14 - Git Avançado]]).

Próximo: [[Guia - como desfazer cada situação]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
