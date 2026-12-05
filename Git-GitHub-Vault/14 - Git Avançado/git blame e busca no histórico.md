---
titulo: "git blame e busca no histórico"
aliases:
  - "git blame"
  - "git log -S"
  - "Investigar histórico"
tags:
  - "gitgithub"
  - "historico"
  - "fluxo-basico"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[git log]]"
  - "[[git show]]"
  - "[[git bisect]]"
---
# git blame e busca no histórico

> [!info] Para que serve
> Responder perguntas como **"quem mudou esta linha e por quê?"** e **"quando este código apareceu (ou sumiu)?"**. Não é para culpar ninguém: é para **entender o contexto**.

## `git blame`
### Sintaxe
```bash
git blame [<opções>] [<commit>] [--] <arquivo>
```

**Opções principais**
| Opção | O que faz |
|---|---|
| `-L <início>,<fim>` | Só um intervalo de linhas |
| `-L :<função>` | Linhas de uma função |
| `-w` | Ignora diferenças de espaço em branco |
| `-C` | Detecta linhas **copiadas** de outros arquivos |
| `-M` | Detecta linhas **movidas** dentro do arquivo |
| `--ignore-rev <commit>` | Ignora um commit (ex.: reformatação em massa) |
| `-e` | Mostra e-mail em vez do nome |

### Exemplos reais
```bash
$ git blame -L 1,3 login.py
^3f2a9c1 (Ana Souza  2026-11-17 16:05:41 -0300 1) def login(usuario, senha):
7d1e4b2c (João Lima  2026-11-18 10:42:15 -0300 2)     if not usuario:
7d1e4b2c (João Lima  2026-11-18 10:42:15 -0300 3)         return False
```
Colunas: **hash**, **autor**, **data**, **nº da linha**, **conteúdo**. O `^` indica o commit inicial do arquivo (ou o limite da busca).

**Ver o commit completo**
```bash
$ git show 7d1e4b2
```

**Ignorar commits de formatação em massa**
`.git-blame-ignore-revs`
```text
# Aplica formatação com black
a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0
```
```bash
$ git config blame.ignoreRevsFile .git-blame-ignore-revs
```
O GitHub também respeita um arquivo chamado `.git-blame-ignore-revs` na raiz, na visualização de *blame* do site.

> [!tip] No GitHub
> Em qualquer arquivo, o botão **Blame** mostra o mesmo, e clicar no ícone ao lado de um commit navega para a versão **anterior** a ele.

## Busca no histórico com `git log`
| Comando | O que responde |
|---|---|
| `git log -S"texto"` | Em quais commits o número de ocorrências de "texto" **mudou** (*pickaxe*) |
| `git log -G"regex"` | Em quais commits uma linha casando com a regex foi **adicionada ou removida** |
| `git log -L :funcao:arquivo` | **Histórico de uma função** |
| `git log -L 10,20:arquivo` | Histórico de um **intervalo de linhas** |
| `git log --follow -- arquivo` | Histórico de um arquivo, **atravessando renomeações** |
| `git log --diff-filter=D -- arquivo` | Quando um arquivo foi **apagado** |
| `git log --grep="texto"` | Busca na **mensagem** |
| `git log --author="Ana" --since="2 weeks ago"` | Por autor e data |

**Exemplos**
```bash
$ git log -S"calcula_desconto" --oneline
5f4e3d2 Corrige cálculo de desconto
9e8d7c6 Adiciona calcula_desconto
```
```bash
$ git log -L :login:login.py --oneline
7d1e4b2 Valida usuário vazio

diff --git a/login.py b/login.py
...
```
```bash
$ git log --diff-filter=D --name-only --oneline -- "*.py"
c3d4e5f Remove módulo legado
legado.py
```

## `git grep`: buscar no código atual (ou em um commit)
```bash
$ git grep -n "TODO"
app.py:10:# TODO: tratar erro de rede
busca.py:3:# TODO: paginação
$ git grep -n "login" v1.0.0 -- "*.py"
```

## Fluxo de investigação
```mermaid
flowchart TD
    A[Linha estranha no código] --> B[git blame -L]
    B --> C[git show &lt;commit&gt;]
    C --> D{Contexto claro?}
    D -- Não --> E["git log -S / -L<br/>para ver a evolução"]
    D -- Sim --> F[Decidir a mudança]
    E --> F
    A2[Bug que apareceu do nada] --> G[git bisect]
```

## Erros comuns
> [!warning] `fatal: no such path 'x' in HEAD`
> O arquivo não existe nessa versão. Informe o commit (`git blame <commit> -- arquivo`) ou use `git log --follow`.

> [!warning] Blame aponta para o commit de formatação
> Use `-w`, `-M`, `-C` ou `blame.ignoreRevsFile`.

## Dicas
> [!tip] Mensagens boas ajudam o blame
> O blame só é útil se as mensagens explicam o **porquê** ([[MOC 15 - Boas Práticas]]).

Próximo: [[Comandos úteis do dia a dia]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
