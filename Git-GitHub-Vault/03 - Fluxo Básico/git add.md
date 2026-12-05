---
titulo: "git add"
aliases:
  - "Preparar alterações"
tags:
  - "gitgithub"
  - "fluxo-basico"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git status]]"
  - "[[git commit]]"
  - "[[As três áreas do Git]]"
---
# git add

> [!info] Para que serve
> Move alterações do diretório de trabalho para a **área de preparação (staging)**, definindo o que entrará no próximo commit.

## Sintaxe
```bash
git add <arquivo>...
git add [-A | -u | -p | -n] [<caminho>]
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git add arquivo.txt` | Prepara um arquivo |
| `git add pasta/` | Prepara todos os arquivos da pasta |
| `git add .` | Prepara tudo a partir da pasta atual (novos, modificados e removidos) |
| `git add -A` | Prepara tudo no repositório inteiro |
| `git add -u` | Prepara só arquivos **já rastreados** (modificados e removidos) |
| `git add -p` | Modo interativo: escolhe **trechos** (hunks) |
| `git add -n .` | *Dry run*: mostra o que seria adicionado, sem adicionar |
| `git add -f arquivo` | Força adicionar arquivo ignorado |
| `git add '*.py'` | Prepara por padrão (aspas evitam expansão pelo shell) |

## Exemplos reais
**1. Preparar um arquivo**
```bash
$ git add README.md
$ git status -s
M  README.md
```

**2. Simular antes de executar**
```bash
$ git add -n .
add 'README.md'
add 'login.py'
```

**3. Escolher trechos com `-p`**
```bash
$ git add -p app.py
@@ -1,3 +1,4 @@
 def main():
+    print("iniciando")
     run()
(1/2) Stage this hunk [y,n,q,a,d,j,J,g,/,e,?]?
```
Respostas mais usadas: `y` (sim), `n` (não), `s` (dividir o trecho), `e` (editar), `q` (sair).

**4. Preparar tudo**
```bash
$ git add .
$ git status -s
M  README.md
A  login.py
A  notas.txt
```

## Erros comuns
> [!warning] `fatal: pathspec 'arquvo.txt' did not match any files`
> Nome errado ou arquivo inexistente. Confira com `ls` e use `Tab` para completar.

> [!warning] "The following paths are ignored by one of your .gitignore files"
> O arquivo casa com uma regra de [[Arquivo gitignore|.gitignore]]. Para adicioná-lo mesmo assim: `git add -f arquivo` (raramente é uma boa ideia).

> [!warning] Editou depois do `add`
> Se o arquivo mudar de novo, ele aparece como `MM`. Rode `git add` outra vez.

> [!warning] `git add .` leva tudo
> Inclui arquivos que você talvez não queira (segredos, binários, `node_modules`). Revise com `git status` e mantenha o `.gitignore` em dia.

## Dicas
> [!tip] Commits focados
> Use `git add -p` para separar mudanças não relacionadas em commits diferentes — o histórico fica muito mais legível.

> [!tip] Desfazer o `add`
> `git restore --staged arquivo` tira do staging sem perder a edição.

Próximo: [[git commit]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
