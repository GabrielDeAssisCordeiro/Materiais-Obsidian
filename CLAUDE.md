# CLAUDE.md

Repositório: https://github.com/GabrielDeAssisCordeiro/Materiais-Obsidian (branch main, público)

## Antes de agir

1. Leia `README.md` (convenções completas) e `_meta/progresso.md` (estado atual, pendências e decisões já tomadas).
2. Se a tarefa for incorporar um vault novo, leia também `_meta/incorporacao.md`.
3. Não invente convenções; se a regra não estiver no README, pergunte.

## Acesso a arquivos

- **Com acesso à web:** leia arquivos individuais por `https://raw.githubusercontent.com/GabrielDeAssisCordeiro/Materiais-Obsidian/main/<caminho>` (encode espaços como `%20`). Leia só o necessário.
- **Sem acesso à web:** peça ao usuário o lote de arquivos como anexo. Arquivos anexados são cópias de trabalho; o estado válido é sempre o de main.
- **Nunca releia o vault inteiro.** Trabalhe por material ou pasta. O Glossário.md tem ~100 KB; use grep/sed por seção `##`, nunca carregue o arquivo inteiro.

## Estrutura resumida

```
Materiais-Obsidian/
├── <Nome>-Vault/          # 13 materiais (Assembly-Vault, Python-Vault, …)
│   └── 00 - Início/       # Home - X, Índice - X, Trilha de aprendizado - X (somente esses 3)
├── Templates/             # Template - X (todos os materiais)
├── Anexos/                # canvases, .base (todos os materiais)
├── Glossário.md           # 13 seções ## por assunto, ~100 KB
├── MOC - Templates.md
├── README.md              # convenções, como adicionar material, tabela de materiais
├── scripts/               # validate_vault.py, gerar_indice.py, etc.
├── _meta/                 # progresso.md, incorporacao.md, indice.md, indice/ (não são notas)
└── _entrada/              # vaults em análise — fora do Git (.gitignore)
```

## Regras de trabalho

- **Lotes pequenos.** Entregue só arquivos novos ou alterados em zip UTF-8 (Python `zipfile`, `flag_bits` com marca UTF-8).
- **Validador sempre.** Rode `python scripts/validate_vault.py` antes de entregar. Confirme "X notas validadas, nenhum erro". Arquivos em `_meta/` e `_entrada/` não são contados como notas.
- **Scripts, não nota a nota.** Tarefas mecânicas (renomear, reescrever links, padronizar frontmatter) vão em `scripts/`.
- **Relatório antes de mudança grande.** Mostre contagens e exemplos; espere aprovação.
- **Atualize `_meta/progresso.md`** (seções Registro e Incorporações) ao fim de cada etapa.

## Armadilhas conhecidas

| Situação | Regra |
|---|---|
| Renomear uma nota | Atualizar: wikilinks (com `\|alias` e `#âncora`), aliases no frontmatter, `titulo` e H1, caminhos em canvases (271 nós de arquivo), Índice do material, MOCs |
| Nome de nota novo | Verificar unicidade no vault todo (sem distinção de maiúsculas e acentos) |
| Nomes de arquivo | Sem `—` nem `()`. Separador: ` - `. Acentos em UTF-8 |
| Tags | Só no frontmatter; sem `#tags` inline no corpo (exceto `#flashcards/…`) |
| `00 - Início` | Somente `Home - X`, `Índice - X` e `Trilha de aprendizado - X` |
| Zip de entrada | Pode vir sem marca UTF-8; decodificar nomes cp437→utf-8 quando necessário |
| Glossário | Nunca ler/escrever o arquivo inteiro; inserir seção a seção |
| `titulo` | Obrigatório em todas as notas, igual ao H1 sem emoji |
| `tipo` | Sem sinônimos: não usar `lab`, `comparativo`, `cheat-sheet`, `exercicios`, `flashcards` |
| Notas mescladas | Não apagar texto sem aprovação do usuário |
| `criado` | Nunca inventar datas; deixar ausente se não houver data real |

## Prompt de continuação

Veja `_meta/prompt_continuacao.md` para colar no início de conversas novas.
