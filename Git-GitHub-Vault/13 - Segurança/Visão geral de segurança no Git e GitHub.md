---
titulo: "Visão geral de segurança no Git e GitHub"
aliases:
  - "Segurança no GitHub"
  - "Checklist de segurança"
tags:
  - "gitgithub"
  - "seguranca"
  - "boas-praticas"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Autenticação em dois fatores - 2FA]]"
  - "[[Chaves SSH]]"
  - "[[Commits assinados com GPG]]"
  - "[[Vazamento de segredos e credenciais]]"
---
# Visão geral de segurança no Git e GitHub

> [!info] Princípio
> Segurança em Git/GitHub é proteger **três coisas**: **quem você é** (contas e credenciais), **o que você publica** (código e histórico sem segredos) e **o que roda** (dependências e pipelines).

```mermaid
flowchart TD
    S[Segurança] --> A[Identidade]
    S --> C[Conteúdo]
    S --> P[Processo]
    A --> A1[2FA e passkeys]
    A --> A2[Chaves SSH]
    A --> A3[Tokens com escopo mínimo]
    A --> A4[Commits assinados]
    C --> C1[Sem segredos no histórico]
    C --> C2[.gitignore e varredura]
    C --> C3[Dependências atualizadas]
    P --> P1[Branches protegidas e revisão]
    P --> P2[Workflows com permissões mínimas]
    P --> P3[Política de segurança e advisories]
```

## Mapa das notas
| Tema | Nota |
|---|---|
| Conta | [[Autenticação em dois fatores - 2FA]] |
| Acesso por chave | [[Chaves SSH]] |
| Autoria verificável | [[Commits assinados com GPG]], [[Commits assinados com SSH]] |
| Credenciais | [[Tokens de acesso e credenciais]] |
| Segredos expostos | [[Vazamento de segredos e credenciais]] |
| Dependências | [[Dependabot e alertas de segurança]] |
| Pipelines | [[Segurança de workflows do Actions]] |
| Código e vulnerabilidades | [[Code scanning, advisories e política de segurança]] |

## Checklist essencial
**Conta**
- [ ] 2FA ativo (de preferência app autenticador, chave de segurança ou passkey)
- [ ] Códigos de recuperação guardados
- [ ] Sessões e dispositivos revisados periodicamente

**Acesso**
- [ ] Chave SSH com senha (*passphrase*), tipo Ed25519
- [ ] Tokens com **escopo mínimo** e **validade curta**
- [ ] Nenhum token na URL do remoto

**Repositório**
- [ ] `.gitignore` cobre `.env`, chaves e arquivos locais
- [ ] Secret scanning e *push protection* ativos (quando disponíveis)
- [ ] `main` protegida: PR, revisão, CI ([[Proteção de branch e rulesets]])
- [ ] `SECURITY.md` explicando como reportar falhas

**Dependências e CI**
- [ ] Dependabot alerts e updates
- [ ] Workflows com `permissions` mínimas
- [ ] Actions de terceiros fixadas e revisadas

> [!warning] Segurança não é um recurso, é um hábito
> A maior parte dos vazamentos vem de **erros comuns**: `.env` commitado, token em screenshot, dependência desatualizada. A prevenção é barata; a limpeza, não.

Próximo: [[Autenticação em dois fatores - 2FA]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
