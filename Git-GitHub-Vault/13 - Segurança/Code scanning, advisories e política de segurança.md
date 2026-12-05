---
titulo: "Code scanning, advisories e política de segurança"
aliases:
  - "CodeQL"
  - "SECURITY.md"
  - "Security advisories"
tags:
  - "gitgithub"
  - "seguranca"
  - "actions"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Visão geral de segurança no Git e GitHub]]"
  - "[[Arquivos de saúde da comunidade]]"
  - "[[Dependabot e alertas de segurança]]"
---
# Code scanning, advisories e política de segurança

## Code scanning (análise estática) com CodeQL
O **code scanning** analisa o código procurando **vulnerabilidades** (injeção de SQL, XSS, uso inseguro de funções etc.). O motor padrão do GitHub é o **CodeQL**. Os resultados aparecem em **Security → Code scanning** e como comentários no PR.

> [!note] Disponibilidade
> Gratuito para repositórios **públicos**; em privados depende do plano/recurso de segurança contratado. Verifique em [docs.github.com](https://docs.github.com/code-security).

**Ativar de forma simples:** **Settings → Code security → Code scanning → Set up → Default**.

**Ou com workflow próprio:** `.github/workflows/codeql.yml`
```yaml
name: CodeQL
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  schedule:
    - cron: "0 3 * * 1"

jobs:
  analyze:
    runs-on: ubuntu-latest
    permissions:
      security-events: write
      contents: read
    strategy:
      matrix:
        language: [python]
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: ${{ matrix.language }}
      - uses: github/codeql-action/analyze@v3
```
Linguagens comuns: `python`, `javascript-typescript`, `java-kotlin`, `go`, `csharp`, `ruby`, `cpp`.

## Alertas: como tratar
1. Leia o **caminho do dado** (origem → ponto vulnerável).
2. Corrija ou, se for falso positivo, **dispense com justificativa** (*Dismiss alert*).
3. Feche o ciclo: o alerta se resolve quando o código corrigido chega à branch padrão.

## Política de segurança (`SECURITY.md`)
Diz às pessoas **como reportar vulnerabilidades com responsabilidade**, sem abrir issue pública.
```markdown
# Política de segurança

## Versões suportadas
| Versão | Suporte |
|---|---|
| 2.x | ✅ |
| 1.x | ⚠️ apenas correções críticas |

## Como reportar
Use **Security → Report a vulnerability** neste repositório
ou escreva para seguranca@exemplo.com.
Não abra issues públicas. Respondemos em até 5 dias úteis.
```
Coloque em `SECURITY.md` na raiz, em `.github/` ou `docs/` ([[Arquivos de saúde da comunidade]]).

## Relato privado de vulnerabilidades
Em **Settings → Code security → Private vulnerability reporting → Enable**, pesquisadores podem enviar relatos **privados** pelo botão *Report a vulnerability*.

## Security advisories
Um **advisory** é o documento oficial sobre uma vulnerabilidade: descrição, versões afetadas, correção e gravidade.

```mermaid
flowchart LR
    A[Relato privado] --> B[Rascunho de advisory<br/>privado]
    B --> C[Corrigir em fork privado temporário]
    C --> D[Publicar advisory + release corrigida]
    D --> E[Alertas do Dependabot<br/>para quem usa a biblioteca]
```
- Permite **solicitar um CVE** pelo GitHub.
- Dá espaço seguro para desenvolver a correção antes de divulgar.
- Ao publicar, usuários do pacote recebem alertas.

## Camadas de defesa (resumo)
| Camada | Recurso |
|---|---|
| Código próprio | Code scanning (CodeQL) + revisão ([[Code review]]) |
| Dependências | Dependabot ([[Dependabot e alertas de segurança]]) |
| Segredos | Secret scanning e push protection ([[Vazamento de segredos e credenciais]]) |
| Processo | Branches protegidas ([[Proteção de branch e rulesets]]) |
| Pipeline | Workflows seguros ([[Segurança de workflows do Actions]]) |
| Comunicação | `SECURITY.md` e advisories |

> [!tip] Comece pequeno
> Ative Dependabot, secret scanning e proteção de branch primeiro. São os de melhor custo-benefício.

Próximo: [[MOC 14 - Git Avançado]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
