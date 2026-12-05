---
titulo: "git reflog"
aliases:
  - "Reflog"
  - "Registro de referências"
tags:
  - "gitgithub"
  - "desfazer"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Recuperar commits perdidos]]"
  - "[[git reset]]"
  - "[[git rebase]]"
---
# git reflog

> [!info] Para que serve
> Mostra o **registro local de movimentos de HEAD** (e das branches): commits, trocas de branch, resets, rebases, merges. É a sua **rede de segurança**: mesmo após um `reset --hard` ou um rebase errado, o commit "perdido" costuma estar aqui.

## Sintaxe
```bash
git reflog [show] [<ref>]
git reflog expire --expire=<tempo> --all
```

## Opções principais
| Comando | O que faz |
|---|---|
| `git reflog` | Histórico de HEAD, do mais recente ao mais antigo |
| `git reflog show <branch>` | Histórico de uma branch específica |
| `git reflog --date=iso` | Mostra data e hora |
| `HEAD@{n}` | A posição de HEAD "n movimentos atrás" |
| `HEAD@{2.hours.ago}`, `main@{yesterday}` | Posições por tempo |
| `git reflog expire` | Limpa entradas antigas (raro) |

## Exemplo real
```bash
$ git reflog
3f2a9c1 (HEAD -> main) HEAD@{0}: reset: moving to HEAD~1
7d1e4b2 HEAD@{1}: commit: Adiciona tela de login
3f2a9c1 HEAD@{2}: commit (initial): Adiciona README
```
Leitura: cada linha traz o hash, a posição `HEAD@{n}` e **o que causou o movimento**. Aqui houve um `reset` que removeu `7d1e4b2` da branch — mas ele continua acessível.

**Voltar a um ponto**
```bash
$ git reset --hard HEAD@{1}
HEAD is now at 7d1e4b2 Adiciona tela de login
```

**Ver o que existia antes**
```bash
$ git show HEAD@{1}
$ git diff HEAD@{3} HEAD
```

**Por tempo**
```bash
$ git show main@{yesterday}
$ git log HEAD@{2.weeks.ago}..HEAD --oneline
```

**Reflog com datas**
```bash
$ git reflog --date=iso
3f2a9c1 HEAD@{2026-11-18 11:35:10 -0300}: reset: moving to HEAD~1
```

## Quanto tempo as entradas duram?
| Tipo | Padrão |
|---|---|
| Entradas ainda alcançáveis | 90 dias (`gc.reflogExpire`) |
| Entradas de commits inalcançáveis | 30 dias (`gc.reflogExpireUnreachable`) |

## Limitações
> [!warning] O reflog é **local**
> Cada clone tem o seu. Ele **não é enviado** no `git push` e não existe no GitHub. Se você apagar o repositório local, o reflog vai junto.

> [!warning] Só registra o que passou por HEAD/branches
> Edições nunca commitadas ou preparadas não aparecem. Arquivos só no diretório de trabalho não são recuperáveis por aqui.

> [!warning] Coleta de lixo
> Depois de expirarem, os commits órfãos podem ser removidos por `git gc`.

## Erros comuns
> [!warning] `fatal: log for 'HEAD' only has 4 entries`
> Você pediu `HEAD@{10}`, mas o reflog tem menos entradas. Rode `git reflog` e use um índice existente.

> [!warning] PowerShell não entende `HEAD@{1}`
> No PowerShell, use aspas: `git reset --hard "HEAD@{1}"`.

> [!warning] "Não encontro o commit"
> Pode ter expirado, ter acontecido em **outro clone** ou nunca ter sido commitado. Tente `git fsck --lost-found` ([[Recuperar commits perdidos]]).

## Dicas
> [!tip] Em caso de pânico, não faça mais nada
> Rode `git reflog`, ache o estado bom e use `git reset --hard <hash>` ou `git branch recuperada <hash>`. Passo a passo em [[Recuperar commits perdidos]].

> [!tip] Antes de operações arriscadas
> `git reflog` + um `git branch backup` dão duas camadas de proteção.

Próximo: [[Recuperar commits perdidos]]

---
⬅️ Voltar ao MOC: [[MOC 06 - Desfazendo Mudanças]]
