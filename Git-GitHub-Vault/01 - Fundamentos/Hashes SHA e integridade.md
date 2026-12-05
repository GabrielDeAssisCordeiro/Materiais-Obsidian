---
titulo: "Hashes SHA e integridade"
aliases:
  - "SHA-1"
  - "Hash de commit"
  - "Integridade"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Como o Git pensa - snapshots]]"
  - "[[As três áreas do Git]]"
  - "[[Glossário]]"
---
# Hashes SHA e integridade

> [!info] Resumo
> Todo objeto do Git (blob, tree, commit, tag) é identificado por um **hash** calculado a partir do seu **conteúdo**. Se o conteúdo muda, o hash muda. Isso garante **integridade**: qualquer corrupção ou adulteração é detectada.

## Como é um hash
```text
9fceb02d0ae598e95dc970b74767f19372d61af8
```
- Por padrão o Git usa **SHA-1**: 40 caracteres hexadecimais.
- Você raramente digita o hash inteiro: os **7 primeiros caracteres** costumam bastar (`9fceb02`), desde que não haja ambiguidade.

## Endereçamento por conteúdo
O Git calcula o hash do conteúdo (mais um pequeno cabeçalho). Você pode ver isso na prática:

```bash
$ git init -b main lab-hash && cd lab-hash
$ echo 'test content' | git hash-object --stdin
d670460b4b4aece5915caf5c68d12f560a9fe3e4
```

Mesmo conteúdo → mesmo hash, em qualquer computador do mundo. Para guardar o objeto no repositório, use `-w`; para ver o conteúdo, use `git cat-file -p`:

```bash
$ echo 'test content' | git hash-object -w --stdin
d670460b4b4aece5915caf5c68d12f560a9fe3e4
$ git cat-file -p d670460b4b4aece5915caf5c68d12f560a9fe3e4
test content
```

## Cadeia de integridade
O hash de um commit inclui o hash da sua tree **e** o do commit pai. Alterar um commit antigo muda o hash dele e, em cascata, o de **todos** os commits seguintes.

```mermaid
flowchart LR
    A[A<br/>hash 1a2b] --> B[B<br/>hash 3c4d<br/>pai = 1a2b]
    B --> C[C<br/>hash 5e6f<br/>pai = 3c4d]
```

> [!warning] Consequência para o dia a dia
> Comandos como `rebase` e `commit --amend` **não editam** commits: criam **novos** commits com hashes diferentes. Por isso reescrever histórico já publicado exige cuidado (veja [[MOC 05 - Rebase e Histórico]]).

## E as colisões do SHA-1?
Em 2017 foi demonstrada uma colisão prática no SHA-1 (ataque *SHAttered*). O Git passou a usar uma versão com detecção desses ataques e há suporte a **SHA-256** como alternativa, ainda considerado experimental/em transição:

```bash
$ git init --object-format=sha256 lab-sha256
```

> [!note] Compatibilidade
> Repositórios SHA-256 ainda não interoperam com todos os serviços (como o GitHub). Para uso comum, o padrão SHA-1 continua sendo o que você encontrará.

> [!tip] Hash abreviado
> `git log --oneline` mostra hashes abreviados. Se houver ambiguidade, o Git aumenta o tamanho automaticamente.

Próximo: [[Git vs GitHub]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
