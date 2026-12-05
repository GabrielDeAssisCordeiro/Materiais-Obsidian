---
titulo: "O arquivo .gitignore"
aliases:
  - ".gitignore"
  - "gitignore"
  - "Ignorar arquivos"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git status]]"
  - "[[git add]]"
  - "[[git rm e git mv]]"
---
# O arquivo .gitignore

> [!info] Para que serve
> Lista padrões de arquivos e pastas que o Git deve **ignorar**: não aparecem em `git status` nem entram em `git add .`.

## O que costuma ser ignorado
- Dependências: `node_modules/`, `venv/`, `vendor/`
- Arquivos gerados: `build/`, `dist/`, `*.pyc`, `__pycache__/`
- Segredos e configuração local: `.env`, `*.pem`
- Logs e temporários: `*.log`, `*.tmp`
- Arquivos do sistema/editor: `.DS_Store`, `Thumbs.db`, `.idea/`

## Sintaxe dos padrões
| Padrão | Significado |
|---|---|
| `# texto` | Comentário |
| `*.log` | Qualquer arquivo terminado em `.log` |
| `?` | Um caractere qualquer |
| `[abc]` | Um dos caracteres listados |
| `build/` | A **pasta** `build` (barra no final) |
| `/TODO.txt` | Só na **raiz** do repositório (barra no início) |
| `docs/**/*.pdf` | `**` casa qualquer profundidade de pastas |
| `!importante.log` | **Negação**: não ignora este arquivo |

## Exemplo completo
```gitignore
# Dependências
node_modules/
venv/

# Build
dist/
build/
*.pyc
__pycache__/

# Segredos
.env
*.pem

# Logs
*.log
!logs/.gitkeep

# Sistema e editores
.DS_Store
Thumbs.db
.idea/
.vscode/*
!.vscode/settings.json
```

## Testando as regras
```bash
$ git check-ignore -v debug.log
.gitignore:20:*.log	debug.log
```
Formato: `arquivo-de-regras:linha:padrão	caminho`. Se não houver saída, o arquivo **não** está ignorado.

## Onde colocar regras
| Local | Alcance |
|---|---|
| `.gitignore` na raiz (e em subpastas) | Todo o time, versionado |
| `.git/info/exclude` | Só você, neste repositório (não versionado) |
| `core.excludesFile` (ex.: `~/.gitignore_global`) | Só você, em todos os repositórios |

```bash
$ git config --global core.excludesFile ~/.gitignore_global
```

## Já commitei o arquivo e agora quero ignorar
O `.gitignore` **só afeta arquivos não rastreados**. Para parar de rastrear um arquivo já commitado (mantendo-o no disco):

```bash
$ git rm --cached .env
rm '.env'
$ git commit -m "Para de versionar .env"
```
Para uma pasta: `git rm -r --cached node_modules`.

## Erros comuns
> [!warning] Adicionei ao `.gitignore` e continua aparecendo
> O arquivo já era rastreado. Use `git rm --cached` como acima.

> [!warning] Segredo já foi commitado
> Remover do `.gitignore` e do índice **não apaga o histórico**. Considere a credencial comprometida e **troque-a**. Veja [[MOC 13 - Segurança]].

> [!warning] Negação não funciona
> Não é possível re-incluir um arquivo se a **pasta pai** estiver ignorada. Ignore o conteúdo (`pasta/*`) em vez da pasta (`pasta/`).

> [!warning] Pastas vazias
> O Git não versiona pastas vazias. Convenção: crie um arquivo `.gitkeep` dentro dela.

## Dicas
> [!tip] Comece de um modelo
> O repositório [github/gitignore](https://github.com/github/gitignore) tem modelos por linguagem e framework; o GitHub também oferece escolher um ao criar o repositório.

> [!tip] Crie o `.gitignore` **antes** do primeiro commit
> Evita ter que limpar o histórico depois.

Próximo: [[Anatomia da pasta .git]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
