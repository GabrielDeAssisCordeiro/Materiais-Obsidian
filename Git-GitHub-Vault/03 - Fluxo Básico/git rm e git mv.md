---
titulo: "git rm e git mv"
aliases:
  - "git rm"
  - "git mv"
  - "Remover e renomear arquivos"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git add]]"
  - "[[git status]]"
  - "[[Arquivo gitignore]]"
---
# git rm e git mv

> [!info] Para que servem
> `git rm` remove arquivos do projeto **e** do rastreamento. `git mv` move ou renomeia arquivos e já registra a mudança no staging.

## Sintaxe
```bash
git rm [-r] [--cached] [-f] <arquivo>...
git mv <origem> <destino>
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git rm arquivo` | Apaga do disco **e** prepara a remoção no staging |
| `git rm -r pasta/` | Remove uma pasta recursivamente |
| `git rm --cached arquivo` | Para de rastrear, **mantendo** o arquivo no disco |
| `git rm -f arquivo` | Força, mesmo com modificações não commitadas |
| `git mv velho novo` | Renomeia ou move |

## Exemplos reais
**1. Remover um arquivo**
```bash
$ git rm velho.txt
rm 'velho.txt'
$ git status -s
D  velho.txt
$ git commit -m "Remove velho.txt"
```

**2. Parar de rastrear sem apagar**
```bash
$ git rm --cached config.local
rm 'config.local'
$ echo "config.local" >> .gitignore
```

**3. Renomear**
```bash
$ git mv README.txt README.md
$ git status -s
R  README.txt -> README.md
```

**4. Equivalente "manual"**
```bash
$ mv README.txt README.md
$ git add -A       # o Git detecta o renomeio pela similaridade do conteúdo
```
O Git não guarda "renomeações" explicitamente: ele as **deduz** comparando conteúdos.

## Erros comuns
> [!warning] `error: the following file has local modifications`
> ```text
> error: the following file has local modifications:
>     login.py
> (use --cached to keep the file, or -f to force removal)
> ```
> O arquivo tem mudanças não commitadas. Commit antes, use `--cached` para só desrastrear ou `-f` para descartar de vez.

> [!warning] `fatal: pathspec 'x' did not match any files`
> O arquivo não está rastreado ou o nome está errado.

> [!warning] Apaguei sem `git rm`
> Se você removeu pelo explorador de arquivos/`rm`, o Git mostra `deleted:` em [[git status]]. Basta `git add -A` (ou `git rm arquivo`) para registrar a remoção, ou `git restore arquivo` para recuperá-lo.

## Dicas
> [!tip] Histórico de arquivo renomeado
> Use `git log --follow -- novo-nome` para acompanhar o histórico através de renomeações.

> [!tip] Arquivo apagado ainda existe no histórico
> `git rm` não apaga o passado: o conteúdo continua nos commits anteriores.

Próximo: [[Ciclo básico de trabalho]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
