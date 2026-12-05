---
titulo: "Boas práticas para Pull Requests"
aliases:
  - "PR bom"
  - "Boas práticas de PR"
tags:
  - "gitgithub"
  - "pull-request"
  - "boas-praticas"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Criando um Pull Request]]"
  - "[[Code review]]"
  - "[[Templates de Pull Request]]"
  - "[[MOC 15 - Boas Práticas]]"
---
# Boas práticas para Pull Requests

## 1. Pequeno e focado
- **Um propósito por PR.** Não misture refatoração, correção de bug e funcionalidade nova.
- Como referência, mire em algumas **centenas de linhas** alteradas; PRs gigantes são revisados de forma superficial.
- Dividir uma funcionalidade grande em PRs encadeados é normal.

## 2. Título claro
Descreve o efeito, no imperativo ou no padrão da equipe:
```text
✅ Adiciona busca por nome na tela inicial
✅ feat(busca): filtra resultados por nome
❌ Atualizações
❌ Ajustes finais v2
```

## 3. Descrição útil
Responda: **O quê? Por quê? Como testar? O que o revisor deve olhar?**
```markdown
## O que muda
Adiciona campo de busca por nome na tela inicial.

## Por quê
Usuários não conseguiam achar contatos em listas longas (#12).

## Como testar
1. `pytest tests/test_busca.py`
2. Abrir a tela inicial e digitar "Ana".

## Notas para o revisor
Evitei criar índice novo; ver comentário em `busca.py`.

Closes #12
```
Inclua **capturas de tela** ou GIFs em mudanças visuais.

## 4. Commits limpos
- Mensagens boas ([[MOC 15 - Boas Práticas]]).
- Remova commits "wip" antes de pedir revisão ([[Squash e fixup]]), ou use *squash and merge*.

## 5. Revise o seu próprio PR
Leia o diff completo antes. Remova `print`s de depuração, arquivos acidentais e segredos.

## 6. CI verde
Não peça revisão com checks falhando, a menos que explique por quê.

## 7. Atualizado com a base
Mantenha o PR sem conflitos ([[Atualizando e resolvendo conflitos em um PR]]).

## 8. Responda ao feedback
Agradeça, corrija ou justifique. Resolva conversas quando concluídas.

## 9. Use *draft* para ideias iniciais
Ótimo para pedir direção cedo, sem formalidade.

## 10. Apague a branch depois do merge
Ative **Automatically delete head branches** em *Settings → General*.

## Checklist rápido antes de abrir
- [ ] A branch parte da `main` atualizada
- [ ] Escopo único e claro
- [ ] Testes adicionados ou atualizados
- [ ] Testes locais passando
- [ ] Sem segredos, binários desnecessários ou código comentado
- [ ] Documentação atualizada
- [ ] Título e descrição explicam o contexto
- [ ] Issue vinculada (`Closes #N`)

> [!tip] Padronize com um template
> Um [[Templates de Pull Request|template de PR]] garante que essas informações apareçam sempre.

Próximo: [[Templates de Pull Request]]

---
⬅️ Voltar ao MOC: [[MOC 09 - Pull Requests e Code Review]]
