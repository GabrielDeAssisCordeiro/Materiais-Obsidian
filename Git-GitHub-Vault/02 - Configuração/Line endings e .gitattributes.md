---
titulo: "Line endings e .gitattributes"
aliases:
  - "autocrlf"
  - "CRLF vs LF"
  - ".gitattributes"
tags:
  - "gitgithub"
  - "configuracao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git config]]"
  - "[[O arquivo .gitconfig]]"
  - "[[Instalar Git no Windows]]"
---
# Line endings e .gitattributes

## O problema
- **Windows** termina linhas com **CRLF** (`\r\n`).
- **Linux e macOS** usam apenas **LF** (`\n`).

Se cada pessoa da equipe usa um sistema, o Git pode enxergar **todas as linhas** como alteradas, gerando diffs enormes e conflitos desnecessários.

## Solução 1: `core.autocrlf`
Configuração por usuário:

| Sistema | Valor recomendado | Efeito |
|---|---|---|
| Windows | `true` | Converte CRLF → LF ao commitar e LF → CRLF ao extrair |
| Linux / macOS | `input` | Converte CRLF → LF ao commitar, não mexe ao extrair |
| Qualquer | `false` | Não converte nada |

```bash
# Windows
$ git config --global core.autocrlf true

# Linux e macOS
$ git config --global core.autocrlf input
```

## Solução 2 (melhor): `.gitattributes` no repositório
Como a regra fica **no repositório**, vale para todos, independentemente da configuração pessoal.

```gitattributes
# Normaliza automaticamente arquivos de texto
* text=auto

# Força LF em scripts de shell
*.sh text eol=lf

# Força CRLF em scripts do Windows
*.bat text eol=crlf
*.cmd text eol=crlf

# Arquivos binários: nunca converter
*.png binary
*.jpg binary
*.pdf binary
```

## Avisos que você pode ver
```text
warning: in the working copy of 'app.py', LF will be replaced by CRLF the next time Git touches it
```
É informativo: o Git converterá o fim de linha conforme a configuração. Não indica perda de dados.

## Inspecionar
```bash
$ git ls-files --eol
i/lf    w/crlf  attr/text=auto      	app.py
i/lf    w/lf    attr/                	README.md
```
`i/` = no index (o que será commitado), `w/` = no diretório de trabalho.

## Erros comuns
> [!warning] Todos os arquivos aparecem como modificados
> Depois de mudar `autocrlf` ou adicionar `.gitattributes`, rode `git add --renormalize .` e faça um commit só para isso.

> [!warning] Script `.sh` falha com `^M: bad interpreter`
> O arquivo foi salvo com CRLF. Garanta `*.sh text eol=lf` no `.gitattributes`.

> [!tip] Padronize no editor também
> Um arquivo `.editorconfig` com `end_of_line = lf` evita o problema na origem.

Próximo: [[MOC 03 - Fluxo Básico]]

---
⬅️ Voltar ao MOC: [[MOC 02 - Configuração]]
