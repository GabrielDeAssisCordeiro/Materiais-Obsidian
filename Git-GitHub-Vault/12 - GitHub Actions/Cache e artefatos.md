---
titulo: "Cache e artefatos"
aliases:
  - "actions/cache"
  - "upload-artifact"
tags:
  - "gitgithub"
  - "actions"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Jobs, steps e runners]]"
  - "[[CI na prática - testes e lint]]"
  - "[[Matrizes de build]]"
---
# Cache e artefatos

| | **Cache** | **Artefato** |
|---|---|---|
| Objetivo | **Acelerar** execuções reaproveitando dependências | **Guardar/compartilhar** resultados (build, relatórios) |
| Entre execuções | ✅ | ✅ (para baixar depois) |
| Entre jobs da mesma execução | Pode | ✅ (principal uso) |
| Actions | `actions/cache` (ou `cache:` do `setup-*`) | `actions/upload-artifact` / `download-artifact` |

## Cache
### Jeito simples: `cache:` nas actions `setup-*`
```yaml
steps:
  - uses: actions/checkout@v4
  - uses: actions/setup-node@v4
    with:
      node-version: 20
      cache: npm
  - run: npm ci
```
```yaml
steps:
  - uses: actions/checkout@v4
  - uses: actions/setup-python@v5
    with:
      python-version: "3.12"
      cache: pip
  - run: pip install -r requirements.txt
```

### Jeito manual: `actions/cache`
```yaml
- name: Cache de dependências
  uses: actions/cache@v4
  with:
    path: ~/.cache/pip
    key: pip-${{ runner.os }}-${{ hashFiles('requirements.txt') }}
    restore-keys: |
      pip-${{ runner.os }}-
```
| Campo | Significado |
|---|---|
| `path` | O que guardar |
| `key` | Identificador **exato** do cache; muda quando o arquivo de dependências muda |
| `restore-keys` | Prefixos de reserva se não houver cache com a chave exata |

Na saída do passo: `Cache restored from key: ...` (acerto) ou `Cache not found for input keys: ...` (falha, o cache é criado no fim do job).

> [!warning] Regras do cache
> - Caches **não** são para guardar segredos.
> - Têm limite de tamanho por repositório e expiram se não forem usados por alguns dias.
> - Quem tem acesso de leitura pode acessar caches: não grave credenciais.

## Artefatos
### Enviar
```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: |
          mkdir -p dist
          echo "conteúdo" > dist/app.txt
      - uses: actions/upload-artifact@v4
        with:
          name: pacote
          path: dist/
          retention-days: 7
          if-no-files-found: error
```
### Baixar em outro job
```yaml
  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/download-artifact@v4
        with:
          name: pacote
          path: dist/
      - run: ls dist
```
### Baixar pelo terminal
```bash
$ gh run download 9876543210 --name pacote
```

> [!warning] Nomes únicos com `upload-artifact@v4`
> Em jobs com matriz, cada artefato precisa de um **nome diferente** (ex.: `pacote-${{ matrix.os }}`). Veja [[Matrizes de build]].

## Relatórios de teste
```yaml
- run: pytest --junitxml=relatorio.xml
- if: always()
  uses: actions/upload-artifact@v4
  with:
    name: relatorio-testes
    path: relatorio.xml
```
`if: always()` garante o envio mesmo quando os testes falham.

> [!tip] Boas práticas
> Gere artefatos **uma vez** (job de build) e reutilize nos jobs seguintes, em vez de recompilar.

Próximo: [[Matrizes de build]]

---
⬅️ Voltar ao MOC: [[MOC 12 - GitHub Actions]]
