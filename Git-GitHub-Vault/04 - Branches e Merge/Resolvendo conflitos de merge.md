---
titulo: "Resolvendo conflitos de merge"
aliases:
  - "Conflito de merge"
  - "Merge conflict"
  - "Resolver conflitos"
tags:
  - "gitgithub"
  - "branches"
  - "merge"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git merge]]"
  - "[[Fast-forward vs merge commit]]"
  - "[[git status]]"
  - "[[MOC 16 - Solução de Problemas]]"
---
# Resolvendo conflitos de merge

> [!info] O que é um conflito
> Ocorre quando duas branches alteram **a mesma região** de um arquivo (ou uma edita e a outra apaga). O Git não sabe qual versão vale e **pede a sua decisão**. Não é um erro: é uma pergunta.

## Reproduzindo um conflito
```bash
$ git init -b main lab-conflito && cd lab-conflito
$ echo 'print("Olá")' > app.py
$ git add . && git commit -m "Cria app"

$ git switch -c feature/saudacao
$ echo 'print("Oi, tudo bem?")' > app.py
$ git commit -am "Muda saudação na feature"

$ git switch main
$ echo 'print("Bem-vindo!")' > app.py
$ git commit -am "Muda saudação na main"

$ git merge feature/saudacao
Auto-merging app.py
CONFLICT (content): Merge conflict in app.py
Automatic merge failed; fix conflicts and then commit the result.
```

## Passo 1: ver o que está em conflito
```bash
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   app.py

no changes added to commit (use "git add" and/or "git commit -a")
```

## Passo 2: entender os marcadores
```bash
$ cat app.py
<<<<<<< HEAD
print("Bem-vindo!")
=======
print("Oi, tudo bem?")
>>>>>>> feature/saudacao
```

| Marcador | Significado |
|---|---|
| `<<<<<<< HEAD` | Início da versão da **branch atual** (a que recebe o merge) |
| `=======` | Separador |
| `>>>>>>> feature/saudacao` | Fim da versão da **branch que está sendo integrada** |

## Passo 3: decidir e editar
Edite o arquivo deixando o resultado **final** desejado e **apague os três marcadores**. Você pode ficar com uma das versões, com as duas ou escrever algo novo:

```python
print("Bem-vindo! Oi, tudo bem?")
```

## Passo 4: marcar como resolvido e concluir
```bash
$ git add app.py
$ git status -s
M  app.py
$ git commit
[main 8c9d0e1] Merge branch 'feature/saudacao'
```
(Também é possível `git merge --continue`.) Rode os testes antes de commitar.

## Atalhos para escolher um lado inteiro
```bash
$ git restore --ours app.py       # fica com a versão da branch atual
$ git restore --theirs app.py     # fica com a versão da outra branch
$ git add app.py
```
> [!warning] `ours` e `theirs` invertem no rebase
> Durante um `git rebase`, "ours" é a branch **sobre a qual você está reaplicando** e "theirs" são **os seus commits**. Cuidado ao usar atalhos nesse contexto ([[git rebase]]).

## Ferramentas visuais
- **VS Code**: mostra "Accept Current / Accept Incoming / Accept Both" em cada conflito.
- **`git mergetool`**: abre uma ferramenta configurada (Meld, KDiff3, VS Code etc.).

```bash
$ git config --global merge.tool vscode
$ git config --global mergetool.vscode.cmd 'code --wait --merge $REMOTE $LOCAL $BASE $MERGED'
$ git mergetool
```

## Estilo `zdiff3`: mais contexto
```bash
$ git config --global merge.conflictStyle zdiff3
```
Passa a mostrar também o **ancestral comum**, o que ajuda a decidir:
```text
<<<<<<< HEAD
print("Bem-vindo!")
||||||| parent of 4d5e6f7 (Muda saudação na feature)
print("Olá")
=======
print("Oi, tudo bem?")
>>>>>>> 4d5e6f7 (Muda saudação na feature)
```

## Desistir do merge
```bash
$ git merge --abort
```
Volta ao estado de antes do merge (suas edições não commitadas anteriores podem ser afetadas; por isso faça merge com o diretório limpo).

## Outros tipos de conflito
| Mensagem | Significado | O que fazer |
|---|---|---|
| `CONFLICT (modify/delete)` | Um lado editou, outro apagou | Decida: `git add arquivo` para manter ou `git rm arquivo` para apagar |
| `CONFLICT (rename/rename)` | Renomeado de formas diferentes | Escolha o nome final com `git mv` |
| `CONFLICT (add/add)` | Mesmo arquivo criado nos dois lados | Edite como um conflito de conteúdo |
| Arquivos binários | Não há como mesclar linha a linha | Escolha uma versão com `--ours`/`--theirs` |

## Dicas para ter menos conflitos
- Integre a `main` na sua branch com **frequência**.
- Faça **branches curtas** e PRs pequenos.
- Evite reformatar arquivos inteiros junto com mudanças de lógica.
- Combine com a equipe quem mexe em quê.
- Ative `rerere` para o Git lembrar de resoluções repetidas: `git config --global rerere.enabled true`.

## Erros comuns
> [!warning] Commitei com os marcadores `<<<<<<<` dentro do arquivo
> Acontece quando se faz `git add` sem editar. Procure antes de commitar: `git grep -n '^<<<<<<<'`. Ou use `git diff --check`.

> [!warning] "Unmerged paths" persiste
> Falta `git add` no arquivo resolvido.

> [!tip] Liste só os arquivos em conflito
> `git diff --name-only --diff-filter=U`

Próximo: [[MOC 05 - Rebase e Histórico]]

---
⬅️ Voltar ao MOC: [[MOC 04 - Branches e Merge]]
