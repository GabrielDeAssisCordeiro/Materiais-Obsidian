---
titulo: "Templates de Pull Request"
aliases:
  - "PR template"
  - "pull_request_template.md"
tags:
  - "gitgithub"
  - "pull-request"
  - "template"
  - "github"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Boas práticas para Pull Requests]]"
  - "[[Criando um Pull Request]]"
  - "[[Arquivos de saúde da comunidade]]"
---
# Templates de Pull Request

> [!info] O que é
> Um **template de PR** é um arquivo Markdown que o GitHub usa para **pré-preencher a descrição** de todo novo Pull Request, lembrando o autor das informações que a equipe espera.

## Onde criar
O GitHub procura, na **branch padrão**, por um destes arquivos (nesta ordem de preferência prática):

| Local | Observação |
|---|---|
| `.github/pull_request_template.md` | Mais usado |
| `pull_request_template.md` (raiz) | Aceito |
| `docs/pull_request_template.md` | Aceito |

O nome do arquivo não diferencia maiúsculas de minúsculas (`PULL_REQUEST_TEMPLATE.md` também funciona).

## Exemplo
```markdown
## Descrição
<!-- O que muda e por quê? -->

## Tipo de mudança
- [ ] Correção de bug
- [ ] Nova funcionalidade
- [ ] Refatoração
- [ ] Documentação

## Como testar
<!-- Passos ou comandos -->

## Checklist
- [ ] Meu código segue o guia de estilo do projeto
- [ ] Adicionei/atualizei testes
- [ ] Os testes passam localmente
- [ ] Atualizei a documentação

## Issues relacionadas
Closes #
```
Comentários `<!-- ... -->` não aparecem no PR final.

## Vários templates
Crie a pasta `.github/PULL_REQUEST_TEMPLATE/` com arquivos como `bugfix.md` e `feature.md`. Para escolher um, o autor usa o parâmetro na URL:

```text
https://github.com/usuario/repo/compare/main...minha-branch?template=bugfix.md
```
(Não há seletor na interface para PRs; o parâmetro `template` na URL é o caminho.)

## Passo a passo
```bash
$ mkdir -p .github
$ cat > .github/pull_request_template.md << 'EOT'
## Descrição

## Como testar

## Checklist
- [ ] Testes adicionados
EOT
$ git add .github/pull_request_template.md
$ git commit -m "Adiciona template de Pull Request"
$ git push
```
O template só vale **depois de estar na branch padrão** (`main`).

## Templates de issue
Funcionam de forma parecida e ficam em `.github/ISSUE_TEMPLATE/`. Veja [[MOC 11 - Issues e Projects]].

## Dicas
> [!tip] Curto e objetivo
> Templates enormes são ignorados. Deixe só o que realmente muda a qualidade da revisão.

> [!tip] Um template por organização
> No repositório `.github` da organização, você define um padrão para todos os repositórios ([[Arquivos de saúde da comunidade]]).

> [!warning] O template não obriga nada
> Ele só preenche o texto. Para **exigir** revisões e checks, use [[Proteção de branch e rulesets]].

Próximo: [[CODEOWNERS]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
