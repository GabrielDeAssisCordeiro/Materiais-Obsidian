---
titulo: "Tipos de sistemas de controle de versão"
aliases:
  - "CVCS vs DVCS"
  - "Centralizado vs distribuído"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[O que é controle de versão]]"
  - "[[História do Git]]"
  - "[[Repositório local e remoto]]"
---
# Tipos de sistemas de controle de versão

Existem três gerações de sistemas de controle de versão.

## 1. Locais
Guardam as versões em um banco de dados no próprio computador. Exemplo clássico: **RCS** (anos 1980). Não resolvem a colaboração.

## 2. Centralizados (CVCS)
Um **servidor central** guarda o histórico; cada pessoa tem apenas uma cópia de trabalho. Exemplos: **CVS**, **Subversion (SVN)**, **Perforce**.

```mermaid
flowchart TB
    S[(Servidor central<br/>histórico completo)]
    A[Dev A<br/>só a versão atual] <--> S
    B[Dev B<br/>só a versão atual] <--> S
    C[Dev C<br/>só a versão atual] <--> S
```

**Limitações**
- Se o servidor cair, ninguém registra mudanças nem consulta o histórico.
- Quase tudo depende de rede.
- Se o disco do servidor corromper sem backup, o histórico se perde.

## 3. Distribuídos (DVCS)
**Cada pessoa tem uma cópia completa** do repositório, com todo o histórico. Exemplos: **Git**, **Mercurial**.

```mermaid
flowchart TB
    R[(Repositório remoto<br/>ex.: GitHub)]
    A[(Dev A<br/>histórico completo)] <--> R
    B[(Dev B<br/>histórico completo)] <--> R
    C[(Dev C<br/>histórico completo)] <--> R
    A <-.-> B
```

**Vantagens**
- Trabalha-se **offline**: commit, histórico, branches e merge são locais.
- Operações rápidas (quase tudo acontece no disco local).
- Cada clone é um backup completo.
- Fluxos flexíveis: vários remotos, forks, contribuição entre pares.

## Comparação
| Característica | Centralizado (SVN) | Distribuído (Git) |
|---|---|---|
| Histórico completo local | ❌ | ✅ |
| Commit sem rede | ❌ | ✅ |
| Branches | Possíveis, mais "pesadas" | Baratas e rápidas |
| Ponto único de falha | Servidor | Nenhum (várias cópias) |
| Curva de aprendizado inicial | Mais simples | Mais conceitos |

> [!info] E o GitHub?
> O Git é distribuído, mas as equipes costumam eleger um repositório remoto "de referência" (como o do GitHub) para sincronizar. Veja [[Repositório local e remoto]].

Próximo: [[História do Git]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
