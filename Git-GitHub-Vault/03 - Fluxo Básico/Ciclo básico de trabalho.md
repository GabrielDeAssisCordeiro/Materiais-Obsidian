---
titulo: "Ciclo básico de trabalho"
aliases:
  - "Fluxo local"
  - "Workflow básico"
tags:
  - "gitgithub"
  - "fluxo-basico"
  - "workflow"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git status]]"
  - "[[git add]]"
  - "[[git commit]]"
  - "[[git log]]"
---
# Ciclo básico de trabalho

O fluxo local mais comum com Git se resume a cinco passos que você repetirá milhares de vezes.

```mermaid
flowchart LR
    A[1. Editar arquivos] --> B[2. git status / git diff]
    B --> C[3. git add]
    C --> D[4. git commit]
    D --> E[5. git log]
    E --> A
```

| Passo | Comando | Pergunta que responde |
|---|---|---|
| 1 | (editor) | Qual mudança preciso fazer? |
| 2 | [[git status]], [[git diff]] | O que mudou? |
| 3 | [[git add]] | O que vai entrar no próximo commit? |
| 4 | [[git commit]] | Como descrevo esta mudança? |
| 5 | [[git log]] | O histórico ficou como eu esperava? |

## Sessão completa de exemplo
```bash
# 1. Criar o repositório
$ mkdir calculadora && cd calculadora
$ git init -b main
Initialized empty Git repository in /home/ana/calculadora/.git/

# 2. Primeira versão
$ echo "# Calculadora" > README.md
$ echo "def soma(a, b): return a + b" > calc.py
$ git status -s
?? README.md
?? calc.py

# 3. Preparar e commitar
$ git add .
$ git commit -m "Primeira versão da calculadora"
[main (root-commit) c0ffee1] Primeira versão da calculadora
 2 files changed, 2 insertions(+)
 create mode 100644 README.md
 create mode 100644 calc.py

# 4. Nova mudança
$ echo "def subtrai(a, b): return a - b" >> calc.py
$ git diff
diff --git a/calc.py b/calc.py
index 4e7a1b3..8d2f9c0 100644
--- a/calc.py
+++ b/calc.py
@@ -1 +1,2 @@
 def soma(a, b): return a + b
+def subtrai(a, b): return a - b

$ git commit -am "Adiciona subtração"
[main 5d8e2a4] Adiciona subtração
 1 file changed, 1 insertion(+)

# 5. Ver o histórico
$ git log --oneline
5d8e2a4 (HEAD -> main) Adiciona subtração
c0ffee1 Primeira versão da calculadora
```

## Boas práticas do ciclo
- **Um commit por ideia**: não misture correção de bug com reformatação.
- **Revise antes de commitar**: `git diff --staged`.
- **Mensagens claras**: o seu eu do futuro agradece.
- **Commit com frequência**: pequenos passos são fáceis de desfazer.
- **Mantenha o `.gitignore` atualizado** ([[Arquivo gitignore]]).

> [!tip] Em caso de dúvida, `git status`
> Ele sempre diz em que ponto do ciclo você está e sugere o próximo comando.

> [!example] Pratique
> Reproduza a sessão acima em uma pasta de testes e invente mais duas funções, cada uma em um commit separado. Depois rode `git log --stat`.

Próximo: [[MOC 04 - Branches e Merge]]

---
⬅️ Voltar ao MOC: [[MOC 03 - Fluxo Básico]]
