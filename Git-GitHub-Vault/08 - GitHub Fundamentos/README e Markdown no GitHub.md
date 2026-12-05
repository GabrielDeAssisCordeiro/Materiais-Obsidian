---
titulo: "README e Markdown no GitHub"
aliases:
  - "README"
  - "Markdown no GitHub"
tags:
  - "gitgithub"
  - "github"
  - "markdown"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Criando um repositório no GitHub]]"
  - "[[Perfil README e portfólio]]"
  - "[[Arquivos de saúde da comunidade]]"
---
# README e Markdown no GitHub

O **README.md** é o cartão de visitas do projeto: o GitHub o exibe na página inicial do repositório. Ele é escrito em **Markdown**.

## O que um bom README tem
1. **Título e descrição** (o que é e para quê).
2. **Pré-requisitos e instalação**.
3. **Como usar** (exemplos curtos).
4. **Como contribuir** (ou link para `CONTRIBUTING.md`).
5. **Licença**.
6. Opcional: capturas de tela, *badges*, roadmap, contato.

## Markdown essencial
| Resultado | Sintaxe |
|---|---|
| Título | `# Título`, `## Subtítulo` |
| **Negrito** | `**texto**` |
| *Itálico* | `*texto*` |
| Código inline | `` `git status` `` |
| Link | `[texto](https://exemplo.com)` |
| Imagem | `![alt](caminho/imagem.png)` |
| Lista | `- item` ou `1. item` |
| Citação | `> texto` |
| Tarefa | `- [ ] pendente` / `- [x] feito` |
| Linha horizontal | `---` |

**Bloco de código com linguagem**
````markdown
```bash
git clone https://github.com/usuario/repo.git
```
````

**Tabela**
```markdown
| Comando | Função |
|---|---|
| `git add` | Prepara |
| `git commit` | Grava |
```

## Recursos do GitHub Flavored Markdown
- **Alertas** (blocos destacados):
  ```markdown
  > [!NOTE]
  > Informação útil.

  > [!WARNING]
  > Cuidado com isto.
  ```
  Tipos: `NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`.
- **Diagramas Mermaid** em blocos ```` ```mermaid ````.
- **Menções**: `@usuario`; **issues e PRs**: `#42`; **commits**: o hash colado vira link.
- **Emoji**: `:rocket:` → 🚀.
- **Seções recolhíveis**:
  ```html
  <details><summary>Ver mais</summary>

  Conteúdo escondido.

  </details>
  ```

## Badges (selos)
Exibem estado do projeto, por exemplo da pipeline:
```markdown
![CI](https://github.com/usuario/repo/actions/workflows/ci.yml/badge.svg)
```
Também há serviços como [shields.io](https://shields.io).

## Modelo de README
````markdown
# Calculadora Python

Calculadora de linha de comando com as quatro operações.

## Instalação
```bash
git clone https://github.com/usuario/calculadora-python.git
cd calculadora-python
python calc.py 2 + 3
```

## Uso
```text
$ python calc.py 2 + 3
5
```

## Contribuindo
Veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença
Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
````

## Onde o GitHub procura o README
`.github/README.md`, a raiz do repositório ou `docs/README.md` — nessa ordem de precedência. Links **relativos** (`docs/guia.md`) funcionam e acompanham a branch.

> [!warning] Não coloque segredos no README
> Nem senhas, tokens ou URLs internas. O README é público em repositórios públicos.

> [!tip] Pré-visualize antes de commitar
> O VS Code (`Ctrl+Shift+V`) e a aba **Preview** do editor web do GitHub mostram o resultado.

Próximo: [[Licenças de código aberto]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
