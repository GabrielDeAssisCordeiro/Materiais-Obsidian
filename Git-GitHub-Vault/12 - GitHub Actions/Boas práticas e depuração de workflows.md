---
titulo: "Boas práticas e depuração de workflows"
aliases:
  - "Debug do Actions"
  - "Boas práticas Actions"
tags:
  - "gitgithub"
  - "actions"
  - "solucao-de-problemas"
  - "boas-praticas"
tipo: "guia"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[Workflows reutilizáveis e actions compostas]]"
  - "[[Segurança de workflows do Actions]]"
  - "[[CI na prática - testes e lint]]"
---
# Boas práticas e depuração de workflows

## Boas práticas
| Prática | Como |
|---|---|
| **Menor privilégio** | `permissions: contents: read` no topo; eleve só onde precisa |
| **Fixar versões** | `actions/checkout@v4` (tag major) ou, para máxima segurança, **SHA completo** do commit |
| **Cancelar execuções obsoletas** | `concurrency` com `cancel-in-progress: true` |
| **Limitar tempo** | `timeout-minutes` em todo job |
| **Usar cache** | `cache:` do `setup-*` ou `actions/cache` |
| **Evitar duplicação** | Workflows reutilizáveis e actions compostas |
| **Filtrar gatilhos** | `paths`/`branches` para não rodar à toa |
| **Atualizar actions** | Dependabot para `github-actions` ([[Dependabot e alertas de segurança]]) |
| **Nunca imprimir segredos** | Passe via `env`; não use `echo` |

### Fixar por SHA
```yaml
- uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11   # v4.1.1
```
> [!note] Qual SHA usar?
> Pegue o SHA **do commit da tag** desejada na página de releases da própria action e comente a versão ao lado. O hash acima é apenas ilustrativo: **confira sempre** no repositório oficial.

## Depuração

### 1. Ler o log
Aba **Actions** → execução → job → passo. Os passos falhos abrem automaticamente. Pelo terminal:
```bash
$ gh run list --workflow=ci.yml --limit 5
$ gh run view <id> --log-failed
$ gh run rerun <id> --failed        # reexecuta só os jobs que falharam
```

### 2. Logs de depuração
Reexecute com **Enable debug logging** (botão *Re-run jobs*). Ou defina os *secrets/variáveis* `ACTIONS_STEP_DEBUG=true` e `ACTIONS_RUNNER_DEBUG=true`.

### 3. Imprimir contexto (sem segredos!)
```yaml
- name: Contexto do evento
  run: |
    echo "evento: ${{ github.event_name }}"
    echo "ref: ${{ github.ref }}"
    echo "sha: ${{ github.sha }}"
```

### 4. Agrupar e anotar logs
```yaml
- run: |
    echo "::group::Instalando"
    pip install -r requirements.txt
    echo "::endgroup::"
    echo "::warning file=app.py,line=10::Função obsoleta"
    echo "::error::Algo deu errado"
```

### 5. Resumo da execução
```yaml
- run: |
    echo "## Resultado" >> "$GITHUB_STEP_SUMMARY"
    echo "- Testes: **ok**" >> "$GITHUB_STEP_SUMMARY"
```

### 6. Testar localmente
- **`actionlint`**: valida a sintaxe do YAML.
- **`act`**: executa workflows em contêineres Docker na sua máquina (cobre boa parte dos casos, com limitações).
```bash
$ actionlint
$ act -j test
```

### 7. Sessão de depuração
Para investigar um runner, use uma action de terminal remoto de terceiros **somente** com cuidado e em repositórios privados: ela expõe o ambiente (inclusive secrets) a quem tiver acesso à sessão.

## Erros comuns
| Sintoma | Causa provável |
|---|---|
| `Invalid workflow file` | Indentação ou chave inválida |
| Workflow não dispara | Arquivo fora de `.github/workflows/`, ou na branch errada, ou filtros de `branches`/`paths` |
| `Resource not accessible by integration` | Faltou `permissions` (ex.: `contents: write`) |
| `command not found` | Ferramenta não instalada no runner; use `setup-*` ou `apt-get` |
| Cache nunca é encontrado | A `key` muda a cada execução (ex.: usa `github.sha`) |
| Check obrigatório "pendente" para sempre | O job é filtrado por `paths` e nunca roda; ajuste a regra ou o filtro |
| Segredo vazio em PR de fork | Comportamento esperado (proteção) |

> [!tip] Faça mudanças pequenas
> Altere um passo por vez e use uma branch de teste: ciclos curtos tornam a depuração rápida.

Próximo: [[MOC 13 - Segurança]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
