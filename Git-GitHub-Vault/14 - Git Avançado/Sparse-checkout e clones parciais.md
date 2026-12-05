---
titulo: "Sparse-checkout e clones parciais"
aliases:
  - "sparse-checkout"
  - "Clone parcial"
  - "partial clone"
tags:
  - "gitgithub"
  - "git-avancado"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[git clone]]"
  - "[[Monorepo vs multi-repo]]"
  - "[[Git LFS]]"
---
# Sparse-checkout e clones parciais

> [!info] Para que serve
> Em repositórios **enormes** (monorepos), você raramente precisa de **todos** os arquivos. O **sparse-checkout** deixa **só algumas pastas** no diretório de trabalho; o **clone parcial** evita baixar objetos que você não vai usar.

| Técnica | O que economiza |
|---|---|
| **Sparse-checkout** | Espaço em disco e tempo de operações (só as pastas escolhidas aparecem) |
| **Clone parcial** (`--filter`) | **Download**: baixa blobs sob demanda |
| **Clone raso** (`--depth`) | Download: só os últimos N commits |

## Sparse-checkout (modo *cone*)
### Sintaxe
```bash
git sparse-checkout init --cone
git sparse-checkout set <pasta>...
git sparse-checkout list
git sparse-checkout add <pasta>...
git sparse-checkout disable
```

### Exemplos reais
Em um repositório existente:
```bash
$ git sparse-checkout init --cone
$ git sparse-checkout set services/api docs
$ ls
docs  services  README.md
$ ls services
api
$ git sparse-checkout list
docs
services/api
```
Apenas `services/api`, `docs` e os arquivos da raiz foram materializados; as outras pastas **não estão no disco** (mas continuam no repositório).

**Voltar a tudo**
```bash
$ git sparse-checkout disable
```

> [!note] Modo *cone*
> Trabalha com **diretórios inteiros** e é muito mais rápido que padrões livres. É o recomendado.

## Clone parcial + sparse (o melhor dos dois)
```bash
$ git clone --filter=blob:none --sparse https://github.com/org/monorepo.git
Cloning into 'monorepo'...
$ cd monorepo
$ git sparse-checkout set services/api
```
- `--filter=blob:none`: baixa o histórico e as árvores, mas **os conteúdos (blobs)** só quando necessários.
- `--sparse`: já começa em modo sparse (só a raiz).

Outros filtros: `--filter=tree:0` (ainda mais econômico, para fluxos específicos como CI de leitura) e `--filter=blob:limit=1m` (não baixa arquivos > 1 MB).

## Quando usar
- **Monorepos** grandes ([[Monorepo vs multi-repo]]).
- Equipe que trabalha em **uma parte** do código.
- **CI** que precisa só de uma pasta.

No GitHub Actions:
```yaml
steps:
  - uses: actions/checkout@v4
    with:
      sparse-checkout: |
        services/api
        docs
      sparse-checkout-cone-mode: true
```

## Erros comuns
> [!warning] Arquivos "desaparecem" do disco
> Ao definir `set`, o que está fora da lista **sai do diretório de trabalho**. Não se perde nada (continua no Git), mas edições não commitadas em arquivos fora do padrão podem impedir a mudança.

> [!warning] Ferramentas procuram em pastas ausentes
> Editores, builds e `grep` só enxergam o que está materializado. Inclua dependências entre pastas com `git sparse-checkout add`.

> [!warning] Clone parcial exige conexão
> Ao acessar um arquivo ainda não baixado, o Git precisa do remoto. Offline, falha.

## Dicas
> [!tip] Verificar
> `git config core.sparseCheckout` mostra `true` quando ativo; `git sparse-checkout list` mostra as pastas.

Próximo: [[Git LFS]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
