---
titulo: "CODEOWNERS"
aliases:
  - "Code owners"
  - "Donos do código"
tags:
  - "gitgithub"
  - "pull-request"
  - "github"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Proteção de branch e rulesets]]"
  - "[[Code review]]"
  - "[[Visibilidade, permissões e organizações]]"
---
# CODEOWNERS

> [!info] O que é
> O arquivo **`CODEOWNERS`** diz **quem é responsável por cada parte do código**. Quando um PR altera um arquivo coberto por uma regra, o GitHub **solicita automaticamente a revisão** dos donos e, se a proteção de branch exigir, **bloqueia o merge** sem a aprovação deles.

## Onde fica
Em um destes caminhos, na **branch padrão**:
```text
.github/CODEOWNERS
CODEOWNERS
docs/CODEOWNERS
```
Se houver mais de um, o GitHub usa o primeiro encontrado, na ordem acima.

## Sintaxe
Cada linha: **padrão** seguido de um ou mais **donos**.
```gitignore
# Comentário

# Todo o repositório (padrão para qualquer coisa não coberta abaixo)
*                         @anasouza

# Por extensão
*.sql                     @org/time-dados

# Por pasta
/docs/                    @maria
/src/api/                 @org/time-backend @joao

# Arquivo específico
/.github/workflows/       @org/devops

# Por e-mail
/legal/                   juridico@exemplo.com
```
| Dono | Formato |
|---|---|
| Pessoa | `@usuario` |
| Time | `@organizacao/nome-do-time` |
| E-mail | `pessoa@exemplo.com` (vinculado a uma conta) |

### Regras importantes
- **A última regra que casar vence** (a de baixo sobrepõe as de cima). Coloque o padrão geral primeiro e as exceções depois.
- Os padrões seguem a sintaxe do `.gitignore`, **exceto**: não suporta `!` (negação), nem `[]` com classes de caracteres, nem escapar `#`.
- Para uma regra sem dono (remover responsabilidade), deixe só o padrão na linha.
- Donos precisam ter **permissão de escrita** no repositório.

## Como funciona na prática
```mermaid
flowchart LR
    A[PR altera<br/>src/api/user.py] --> B[CODEOWNERS:<br/>/src/api/ → @org/time-backend]
    B --> C[GitHub pede revisão<br/>do time backend]
    C --> D{Branch protegida exige<br/>review de code owners?}
    D -- Sim --> E[Merge bloqueado<br/>até aprovação do time]
    D -- Não --> F[Review é só um pedido]
```

## Exigir aprovação dos donos
Em **Settings → Branches** (ou **Rules → Rulesets**), ative **Require review from Code Owners** na `main` ([[Proteção de branch e rulesets]]).

## Verificando erros
O GitHub valida o arquivo: ao abrir `CODEOWNERS` no site, um aviso aponta linhas com sintaxe inválida ou donos sem acesso.

> [!warning] Dono sem permissão
> Se o usuário/time não tiver acesso de escrita, a regra é **ignorada** silenciosamente (aparece como erro na validação).

> [!warning] Arquivo fora da branch padrão
> Mudanças no `CODEOWNERS` só valem quando chegam à branch padrão. Em PRs, vale a versão da **branch base**.

> [!tip] Seja específico
> Donos demais em tudo vira ruído. Cubra áreas críticas (infra, segurança, `.github/workflows/`, migrações de banco).

> [!tip] Proteja o próprio arquivo
> Adicione `/.github/CODEOWNERS @org/admins` para ninguém se desvincular das revisões sem aprovação.

Próximo: [[Proteção de branch e rulesets]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
