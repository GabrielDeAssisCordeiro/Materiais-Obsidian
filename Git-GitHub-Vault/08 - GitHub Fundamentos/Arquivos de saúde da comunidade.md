---
titulo: "Arquivos de saúde da comunidade"
aliases:
  - "Community files"
  - "CONTRIBUTING"
tags:
  - "gitgithub"
  - "referencia"
  - "github"
  - "open-source"
tipo: "referencia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[README e Markdown no GitHub]]"
  - "[[Licenças de código aberto]]"
  - "[[Templates de Pull Request]]"
  - "[[CODEOWNERS]]"
---
# Arquivos de saúde da comunidade

São arquivos que o GitHub reconhece e destaca para tornar o projeto **acolhedor e fácil de contribuir**. A aba **Insights → Community Standards** mostra o que falta.

## Lista
| Arquivo | Para que serve | Onde pode ficar |
|---|---|---|
| `README.md` | Apresentação do projeto | raiz, `.github/` ou `docs/` |
| `LICENSE` | Licença de uso ([[Licenças de código aberto]]) | raiz |
| `CONTRIBUTING.md` | Como contribuir: setup, estilo, fluxo de PR | raiz, `.github/` ou `docs/` |
| `CODE_OF_CONDUCT.md` | Regras de convivência | raiz, `.github/` ou `docs/` |
| `SECURITY.md` | Como **reportar vulnerabilidades** com responsabilidade | raiz, `.github/` ou `docs/` |
| `SUPPORT.md` | Onde pedir ajuda | raiz, `.github/` ou `docs/` |
| `.github/ISSUE_TEMPLATE/` | Modelos de issue ([[MOC 11 - Issues e Projects]]) | `.github/` |
| `.github/pull_request_template.md` | Modelo de PR ([[Templates de Pull Request]]) | `.github/` (ou raiz/`docs/`) |
| `.github/CODEOWNERS` | Responsáveis por áreas do código ([[CODEOWNERS]]) | `.github/`, raiz ou `docs/` |
| `.github/FUNDING.yml` | Botão **Sponsor** | `.github/` |
| `.github/dependabot.yml` | Atualizações automáticas de dependências ([[MOC 13 - Segurança]]) | `.github/` |
| `.github/workflows/*.yml` | Automações ([[MOC 12 - GitHub Actions]]) | `.github/workflows/` |

## Estrutura típica
```text
meu-projeto/
├── .github/
│   ├── CODEOWNERS
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── pull_request_template.md
│   ├── dependabot.yml
│   └── workflows/
│       └── ci.yml
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── SECURITY.md
└── src/
```

## Modelo de `CONTRIBUTING.md`
```markdown
# Como contribuir

1. Faça um *fork* e crie uma branch: `git switch -c feature/minha-ideia`.
2. Rode os testes: `pytest`.
3. Use mensagens no padrão Conventional Commits.
4. Abra um Pull Request descrevendo **o quê** e **por quê**.

Dúvidas? Abra uma issue com o rótulo `pergunta`.
```

## Modelo de `SECURITY.md`
```markdown
# Política de segurança

## Reportando uma vulnerabilidade
Não abra issues públicas. Use *Security → Report a vulnerability*
ou escreva para seguranca@exemplo.com. Respondemos em até 5 dias úteis.
```

## Repositório `.github` da organização
Um repositório chamado `.github` (público) na conta ou organização serve de **padrão** para todos os repositórios que não tenham os próprios arquivos de comunidade.

> [!tip] Código de conduta pronto
> O [Contributor Covenant](https://www.contributor-covenant.org) é um modelo muito usado.

Próximo: [[Visibilidade, permissões e organizações]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
