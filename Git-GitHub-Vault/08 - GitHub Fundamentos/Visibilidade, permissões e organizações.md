---
titulo: "Visibilidade, permissões e organizações"
aliases:
  - "Permissões no GitHub"
  - "Organizações GitHub"
  - "Colaboradores"
tags:
  - "gitgithub"
  - "github"
  - "seguranca"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Criando um repositório no GitHub]]"
  - "[[Proteção de branch e rulesets]]"
  - "[[CODEOWNERS]]"
---
# Visibilidade, permissões e organizações

## Visibilidade do repositório
| | **Public** | **Private** | **Internal** |
|---|---|---|---|
| Quem vê | Qualquer pessoa | Só quem foi convidado | Membros da empresa (GitHub Enterprise) |
| Indexado por buscadores | Sim | Não | Não |
| Fork por qualquer um | Sim | Depende das configurações | Depende |

> [!warning] Tornar público é irreversível na prática
> Mesmo que você volte para privado, cópias, forks e caches podem existir. **Nunca** publique segredos; veja [[MOC 13 - Segurança]].

Mudar: **Settings → General → Danger Zone → Change repository visibility**.

## Pessoas e papéis em repositórios
**Settings → Collaborators** (conta pessoal) ou **Manage access** (organização).

| Papel | Pode |
|---|---|
| **Read** | Ver e clonar; comentar |
| **Triage** | Gerenciar issues e PRs (rótulos, atribuições), sem escrever código |
| **Write** | Dar push, criar branches, mesclar PRs |
| **Maintain** | Write + gerenciar o repositório sem ações destrutivas |
| **Admin** | Controle total, inclusive apagar e mudar visibilidade |

Em contas pessoais há o papel simples de **colaborador** (acesso de escrita).

## Organizações
Contas compartilhadas para empresas, times e projetos.
- **Membros** e **proprietários (owners)**.
- **Times (teams)** com permissões por repositório (e usados no [[CODEOWNERS]]).
- Configurações centralizadas: segurança, 2FA obrigatório, políticas de branch.
- Repositórios pertencem à organização, não a uma pessoa.

```mermaid
flowchart TD
    ORG[Organização] --> T1[Time Backend]
    ORG --> T2[Time Frontend]
    T1 --> R1[(api)]
    T1 --> R2[(infra)]
    T2 --> R3[(web)]
```

## Outras ações em *Settings → General*
| Ação | Efeito |
|---|---|
| **Archive** | Deixa o repositório somente leitura (mantém histórico) |
| **Transfer ownership** | Move para outra conta/organização (mantém issues, estrelas e redireciona URLs) |
| **Rename** | Muda o nome; o GitHub redireciona a URL antiga |
| **Delete** | Remove definitivamente |

Depois de renomear ou transferir, atualize os remotos locais:
```bash
$ git remote set-url origin git@github.com:nova-org/novo-nome.git
```

> [!tip] Princípio do menor privilégio
> Dê o **papel mais baixo** que permita à pessoa fazer o trabalho. Em dúvida, comece em *Read* ou *Triage*.

Próximo: [[Forks]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
