---
titulo: "Templates de issue"
aliases:
  - "Issue templates"
  - "Issue forms"
tags:
  - "gitgithub"
  - "issues"
  - "template"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Issues]]"
  - "[[Templates de Pull Request]]"
  - "[[Arquivos de saúde da comunidade]]"
  - "[[Labels]]"
---
# Templates de issue

Templates guiam quem abre a issue a fornecer as informações certas. Existem **dois formatos**, ambos em `.github/ISSUE_TEMPLATE/` na **branch padrão**.

| Formato | Arquivo | Quando usar |
|---|---|---|
| **Markdown** | `*.md` com *front matter* | Simples, texto livre |
| **Issue forms** | `*.yml` | Formulário com campos obrigatórios, listas e caixas de seleção |

## Template em Markdown
`.github/ISSUE_TEMPLATE/bug_report.md`
```markdown
---
name: Relato de bug
about: Algo não funciona como esperado
title: "[Bug] "
labels: bug
assignees: ""
---

## O que acontece

## Passos para reproduzir
1.
2.

## Resultado esperado

## Ambiente
- Versão:
- Sistema:
```

## Issue form (YAML)
`.github/ISSUE_TEMPLATE/bug_report.yml`
```yaml
name: Relato de bug
description: Algo não funciona como esperado
title: "[Bug]: "
labels: ["bug", "triagem"]
body:
  - type: markdown
    attributes:
      value: |
        Obrigado por reportar! Preencha os campos abaixo.
  - type: input
    id: versao
    attributes:
      label: Versão
      placeholder: "1.2.0"
    validations:
      required: true
  - type: textarea
    id: passos
    attributes:
      label: Passos para reproduzir
      description: Descreva o que você fez, passo a passo.
      value: |
        1. ...
        2. ...
    validations:
      required: true
  - type: dropdown
    id: sistema
    attributes:
      label: Sistema operacional
      options:
        - Windows
        - macOS
        - Linux
    validations:
      required: true
  - type: checkboxes
    id: verificacoes
    attributes:
      label: Verificações
      options:
        - label: Procurei por issues duplicadas
          required: true
```
Tipos de campo: `markdown`, `input`, `textarea`, `dropdown`, `checkboxes`. Os campos com `required: true` impedem o envio vazio.

## Template para sugestões
`.github/ISSUE_TEMPLATE/feature_request.yml`
```yaml
name: Sugestão de funcionalidade
description: Proponha uma melhoria
title: "[Sugestão]: "
labels: ["enhancement"]
body:
  - type: textarea
    id: problema
    attributes:
      label: Qual problema isto resolve?
    validations:
      required: true
  - type: textarea
    id: proposta
    attributes:
      label: Como você imagina a solução?
```

## Configuração do seletor (`config.yml`)
`.github/ISSUE_TEMPLATE/config.yml` controla a tela "New issue":
```yaml
blank_issues_enabled: false
contact_links:
  - name: Dúvidas gerais
    url: https://github.com/anasouza/meu-projeto/discussions
    about: Para perguntas, use as Discussões.
```
- `blank_issues_enabled: false` remove a opção "Open a blank issue".
- `contact_links` desvia perguntas para outros canais.

## Publicando
```bash
$ mkdir -p .github/ISSUE_TEMPLATE
$ git add .github/ISSUE_TEMPLATE
$ git commit -m "Adiciona templates de issue"
$ git push
```
Vale a pena criar uma issue de teste para conferir o formulário.

## Erros comuns
> [!warning] O template não aparece
> Confira: (1) está na **branch padrão**; (2) caminho exato `.github/ISSUE_TEMPLATE/`; (3) extensão `.md` ou `.yml`; (4) YAML válido (a aba **Code** do arquivo mostra erros de sintaxe).

> [!warning] Indentação do YAML
> Use **espaços** (nunca tabulação). Um espaço errado invalida o formulário.

> [!tip] Menos é mais
> Formulários longos desencorajam. Peça só o essencial.

Próximo: [[Labels]]

---
⬅️ Voltar ao MOC: [[MOC 11 - Issues e Projects]]
