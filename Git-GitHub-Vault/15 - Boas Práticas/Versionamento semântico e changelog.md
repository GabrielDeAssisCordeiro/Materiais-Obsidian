---
titulo: "Versionamento semântico e changelog"
aliases:
  - "Semantic Versioning"
  - "CHANGELOG"
tags:
  - "gitgithub"
  - "boas-praticas"
  - "release"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Conventional Commits]]"
  - "[[git tag]]"
  - "[[Releases com tags e GitHub Releases]]"
---
# Versionamento semântico e changelog

## SemVer 2.0.0
**Versionamento semântico** dá significado aos números: `MAIOR.MENOR.PATCH`. Especificação: [semver.org](https://semver.org).

```text
  2  .  4  .  1
  │     │     └─ PATCH: correções compatíveis
  │     └─────── MINOR: novas funcionalidades compatíveis
  └───────────── MAJOR: mudanças incompatíveis (breaking changes)
```

| Mudança | Incrementa | Exemplo |
|---|---|---|
| Corrigir bug sem alterar a API | **PATCH** | `1.4.2` → `1.4.3` |
| Adicionar funcionalidade compatível | **MINOR** (zera PATCH) | `1.4.3` → `1.5.0` |
| Mudar a API de forma incompatível | **MAJOR** (zera os demais) | `1.5.0` → `2.0.0` |

### Regras importantes
- **`0.y.z`**: desenvolvimento inicial; a API pode mudar a qualquer momento.
- **`1.0.0`**: define a API pública estável.
- **Pré-lançamentos**: `1.0.0-alpha.1`, `1.0.0-beta.2`, `1.0.0-rc.1` (precedem `1.0.0`).
- **Metadados de build**: `1.0.0+20261118` (ignorados na precedência).
- Uma versão publicada **nunca** é alterada: correções geram nova versão.

**Ordem de precedência**
```text
1.0.0-alpha < 1.0.0-alpha.1 < 1.0.0-beta < 1.0.0-rc.1 < 1.0.0 < 1.0.1 < 1.1.0 < 2.0.0
```

## Tags no Git
Use o prefixo `v`: `v1.4.2`.
```bash
$ git tag -a v1.4.2 -m "Versão 1.4.2"
$ git push origin v1.4.2
```
Veja [[git tag]] e [[Releases com tags e GitHub Releases]].

## Intervalos em gerenciadores de pacotes (exemplo npm)
| Notação | Aceita |
|---|---|
| `1.2.3` | Exatamente essa |
| `^1.2.3` | `>=1.2.3 <2.0.0` (compatível) |
| `~1.2.3` | `>=1.2.3 <1.3.0` (só patches) |

## Changelog
Um **CHANGELOG.md** conta **o que mudou** em cada versão, **para pessoas** (não é um `git log` bruto). O modelo [Keep a Changelog](https://keepachangelog.com) é muito usado.

```markdown
# Changelog
Todas as mudanças relevantes deste projeto são documentadas aqui.
O formato segue o Keep a Changelog e o projeto adota o Versionamento Semântico.

## [Não lançado]

## [1.5.0] - 2026-11-18
### Adicionado
- Filtro de busca por nome (#12).

### Corrigido
- Erro ao buscar nomes com acento (#14).

### Alterado
- Mensagens de erro de login mais claras.

## [1.4.2] - 2026-10-30
### Segurança
- Atualiza dependência vulnerável `requests`.

[Não lançado]: https://github.com/anasouza/meu-projeto/compare/v1.5.0...HEAD
[1.5.0]: https://github.com/anasouza/meu-projeto/compare/v1.4.2...v1.5.0
```
Seções padrão: **Adicionado**, **Alterado**, **Obsoleto**, **Removido**, **Corrigido**, **Segurança**.

## Gerando o changelog
| Abordagem | Como |
|---|---|
| **Manual** | Mantenha a seção "Não lançado" a cada PR |
| **Notas do GitHub** | *Generate release notes* ou `gh release create --generate-notes` |
| **A partir de Conventional Commits** | `release-please`, `semantic-release`, `git-cliff` ([[Automatizando convenções]]) |

## Release em 6 passos
```mermaid
flowchart LR
    A[Atualizar CHANGELOG] --> B[Definir versão<br/>SemVer]
    B --> C[Commit de release]
    C --> D["git tag -a vX.Y.Z"]
    D --> E["git push --tags"]
    E --> F[GitHub Release]
```

> [!tip] CalVer
> Alguns projetos usam **versionamento por calendário** (`2026.11`, `26.11.1`), útil para produtos com entregas periódicas. Escolha um esquema e mantenha-o.

> [!warning] Quebrar compatibilidade sem MAJOR
> É a causa mais comum de reclamação em bibliotecas. Se mudou a API pública, é MAJOR.

Próximo: [[Commits atômicos e histórico limpo]]

---
⬅️ Voltar ao MOC: [[MOC 15 - Boas Práticas]]
