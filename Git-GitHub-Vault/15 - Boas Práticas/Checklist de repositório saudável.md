---
titulo: "Checklist de repositório saudável"
aliases:
  - "Repo checklist"
  - "Auditoria de repositório"
tags:
  - "gitgithub"
  - "referencia"
  - "boas-praticas"
tipo: "referencia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Arquivos de saúde da comunidade]]"
  - "[[Proteção de branch e rulesets]]"
  - "[[Visão geral de segurança no Git e GitHub]]"
---
# Checklist de repositório saudável

Use esta lista ao criar um repositório novo e como auditoria periódica.

## 📄 Documentação
- [ ] `README.md` com descrição, instalação, uso e contribuição ([[README e Markdown no GitHub]])
- [ ] `LICENSE` escolhida ([[Licenças de código aberto]])
- [ ] `CONTRIBUTING.md` com fluxo, convenções e como rodar testes
- [ ] `CODE_OF_CONDUCT.md` (projetos com contribuição externa)
- [ ] `SECURITY.md` com canal de reporte de vulnerabilidades
- [ ] `CHANGELOG.md` ou release notes automáticas ([[Versionamento semântico e changelog]])
- [ ] Descrição, *topics* e site configurados no GitHub

## 🧹 Higiene do código
- [ ] `.gitignore` adequado à linguagem ([[Arquivo gitignore]])
- [ ] `.gitattributes` para fins de linha ([[Line endings e .gitattributes]])
- [ ] `.editorconfig` (indentação, fim de linha)
- [ ] `.env.example` sem valores reais
- [ ] Nenhum arquivo gerado/binário grande versionado (ou usa [[Git LFS]])
- [ ] Linter e formatador configurados

## 🔀 Fluxo e colaboração
- [ ] Branch padrão `main` **protegida**: PR obrigatório, revisão, CI ([[Proteção de branch e rulesets]])
- [ ] Estratégia de merge definida e configurada ([[Estratégias de merge em Pull Requests]])
- [ ] *Automatically delete head branches* ativado
- [ ] `CODEOWNERS` para áreas críticas ([[CODEOWNERS]])
- [ ] Templates de PR e de issue ([[Templates de Pull Request]], [[Templates de issue]])
- [ ] Labels e milestones úteis ([[Labels]], [[Milestones]])
- [ ] Convenção de commits e nomes documentada ([[Conventional Commits]], [[Convenções de nomes - branches, tags e remotos]])

## ⚙️ Automação (CI/CD)
- [ ] Workflow de CI: lint + testes em PRs ([[CI na prática - testes e lint]])
- [ ] `permissions` mínimas nos workflows ([[Segurança de workflows do Actions]])
- [ ] Cache habilitado ([[Cache e artefatos]])
- [ ] Release automatizada a partir de tags ([[CD e deploy com environments]])
- [ ] Badges de status no README

## 🔒 Segurança
- [ ] 2FA ativo para todos os mantenedores ([[Autenticação em dois fatores - 2FA]])
- [ ] Dependabot (alerts, security e version updates) ([[Dependabot e alertas de segurança]])
- [ ] Secret scanning e push protection ativos ([[Vazamento de segredos e credenciais]])
- [ ] Code scanning (CodeQL) quando aplicável ([[Code scanning, advisories e política de segurança]])
- [ ] Permissões de acesso revisadas (menor privilégio) ([[Visibilidade, permissões e organizações]])
- [ ] Commits assinados em branches críticas ([[Commits assinados com SSH]])

## 🔁 Manutenção periódica (trimestral)
- [ ] Triagem de issues e PRs antigos ([[Triagem e Discussions]])
- [ ] Remover branches obsoletas
- [ ] Revisar colaboradores e chaves de deploy
- [ ] Atualizar dependências e actions
- [ ] Revisar o acordo de fluxo de trabalho

> [!tip] Automatize a criação
> Crie um **repositório-modelo** (*template repository*) com esses arquivos prontos: *Settings → Template repository*.

Próximo: [[MOC 16 - Solução de Problemas]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
