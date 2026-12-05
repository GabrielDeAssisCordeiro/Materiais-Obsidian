---
titulo: "MOC 13 - Segurança"
aliases: []
tags:
  - "gitgithub"
  - "seguranca"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Home - Git e GitHub]]"
  - "[[MOC 12 - GitHub Actions]]"
  - "[[MOC 14 - Git Avançado]]"
---
# MOC 13 - Segurança

> [!abstract] Objetivo da pasta
> Proteger contas, credenciais, commits, dependências e pipelines.

## Notas
| Nota | Conteúdo |
|---|---|
| [[Visão geral de segurança no Git e GitHub]] | Mapa e checklist geral |
| [[Autenticação em dois fatores - 2FA]] | Proteger a conta |
| [[Chaves SSH]] | Autenticar sem senha |
| [[Commits assinados com GPG]] | Autoria verificável com GPG |
| [[Commits assinados com SSH]] | Autoria verificável com SSH |
| [[Tokens de acesso e credenciais]] | PAT, credential helpers, `gh` |
| [[Vazamento de segredos e credenciais]] | Resposta a incidentes e prevenção |
| [[Dependabot e alertas de segurança]] | Dependências sempre em dia |
| [[Segurança de workflows do Actions]] | Injeção, permissões, runners |
| [[Code scanning, advisories e política de segurança]] | CodeQL, `SECURITY.md`, advisories |

## Linha do tempo de uma boa configuração
```mermaid
flowchart LR
    A["Dia 1<br/>2FA + SSH"] --> B["Dia 2<br/>Tokens mínimos<br/>+ .gitignore"]
    B --> C["Semana 1<br/>Commits assinados<br/>+ branch protection"]
    C --> D["Semana 2<br/>Dependabot<br/>+ secret scanning"]
    D --> E["Mês 1<br/>Code scanning<br/>+ workflows seguros"]
```

## Cola rápida
```bash
ssh-keygen -t ed25519 -C "voce@exemplo.com"
ssh -T git@github.com
git config --global gpg.format ssh
git config --global commit.gpgsign true
git log --show-signature -1
gitleaks detect --source .
gh auth status
```

## Checklist de conclusão
- [ ] 2FA com dois métodos e códigos de recuperação guardados
- [ ] Chave SSH com passphrase cadastrada e testada
- [ ] Commits assinados mostrando **Verified**
- [ ] Token fine-grained criado e revogado em teste
- [ ] Simulei um vazamento e executei o plano de resposta
- [ ] Dependabot e secret scanning ativos

> [!tip] Próxima pasta
> Recursos poderosos do Git: [[MOC 14 - Git Avançado]].

---
⬅️ Voltar à [[Home - Git e GitHub]] · Anterior: [[MOC 12 - GitHub Actions]]
