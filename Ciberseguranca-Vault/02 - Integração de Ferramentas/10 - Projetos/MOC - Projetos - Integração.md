---
titulo: "MOC - Projetos - Integração"
aliases: []
tags:
  - ciberseguranca
  - integracao-de-ferramentas
  - moc
  - projetos
tipo: moc
nivel: intermediario
criado: 2026-10-26
relacionados:
  - "[[MOC - Integração de Ferramentas]]"
  - "[[Projeto 01 - Conector Trivy para Jira]]"
  - "[[MOC - Segurança da Própria Ferramenta]]"
---

# MOC - Projetos - Integração

## Resumo

Cinco projetos guiados que consolidam o conteúdo do vault. Cada um tem objetivo, pré-requisitos, passo a passo, código de referência, critérios de conclusão e extensões. Volte à [[MOC - Integração de Ferramentas]].

## Conceitos-chave

Integração, automação, pipeline seguro, enriquecimento e detecção como código.

## Como funciona

Faça na ordem sugerida; os projetos 3 e 4 se combinam naturalmente.

## Notas

- [[Projeto 01 - Conector Trivy para Jira]] — Ler Trivy, deduplicar e abrir issues no Jira.
- [[Projeto 02 - Pipeline CI com Gates de Segurança]] — GitHub Actions com gitleaks, Semgrep, Trivy, SBOM e gate.
- [[Projeto 03 - Enriquecedor de Alertas com VirusTotal e MISP]] — Serviço de reputação com cache, cotas e pontuação explicável.
- [[Projeto 04 - Mini-SOAR com Webhook Fila e Playbook]] — Webhook assinado, fila, playbook e aprovação humana.
- [[Projeto 05 - Pipeline de Detecção como Código com Sigma]] — Regras Sigma com validação, testes e conversão no CI.

> [!warning] Laboratório
> Use apenas ambientes isolados, dados sintéticos e credenciais de teste.

## Exemplo prático

Comece pelo [[Projeto 01 - Conector Trivy para Jira]] e evolua até o [[Projeto 04 - Mini-SOAR com Webhook Fila e Playbook]].

## Boas práticas

Versione tudo e escreva testes antes de integrar com serviços reais.

## Erros comuns

Pular os critérios de conclusão.

## Referências para aprofundar

- [[MOC - Integração de Ferramentas]]

## Veja também

- [[MOC - Integração de Ferramentas]]
- [[MOC - Segurança da Própria Ferramenta]]
- [[MOC - Revisão - Integração]]
