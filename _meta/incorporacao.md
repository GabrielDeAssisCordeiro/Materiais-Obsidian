# Procedimento de incorporação de vault novo

Leia `README.md` (convenções) e `_meta/progresso.md` (decisões vigentes) antes de começar.
Registre cada fase concluída na tabela "Incorporações" e no "Registro" do `_meta/progresso.md`.

---

## Fase 1 — Entrada

**Automático.**

1. Extraia o zip do vault novo em `_entrada/<Nome>/` (fora do Git; já no `.gitignore`).
2. Se o zip não tiver a marca UTF-8 nos nomes, decodifique com `cp437→utf-8` (ver `scripts/incorporar_vault.py --ajudar-encoding`).
3. Liste, mas **não apague**, os arquivos que não entrarão no vault:
   - `.obsidian/`, `.trash/`
   - Notas cujo `tipo` seja `guia` e cujo nome contenha "como usar", "convenções" ou equivalente.
   - Glossário interno (será mesclado na Fase 6).
   - Templates (serão movidos para `Templates/` na Fase 4).
   - Canvases/anexos (serão movidos para `Anexos/` na Fase 4).
4. Entregue: lista de arquivos descartados e contagem de notas que entrarão.

**Decisão necessária:** confirmar a lista de descartados antes de avançar.

---

## Fase 2 — Análise

**Automático:** `python scripts/analisar_vault_novo.py _entrada/<Nome>/`

O script produz um relatório curto (contagens e até 5 exemplos por item):

- Notas por pasta e distribuição de `tipo`.
- Propriedades ausentes ou com nome antigo (`title`, `título`, `level`, `status`, `data`).
- Valores de `tipo` e `nivel` fora do vocabulário do README.
- Tags inline no corpo (exceto `#flashcards`).
- Links quebrados internos ao vault.
- Wikilinks ambíguos (nome que resolve para mais de uma nota).
- Nomes que colidem com notas existentes no vault principal (sem maiúsculas e sem acentos).
- Aliases em conflito com notas existentes.
- Estrutura de pastas vs. padrão numerado `NN - Nome`.
- Canvases, anexos e templates presentes.
- Termos candidatos ao Glossário (notas sem equivalente em nenhuma seção atual).
- **Candidatos a conceito duplicado:** nomes iguais ou muito parecidos com notas existentes (tabela: nome novo | nome existente | material existente | similaridade).

**Decisão necessária:** revisar o relatório antes de avançar.

---

## Fase 3 — Mapeamento

**Manual (você + Claude).**

Crie `_meta/incorporacao/<Nome>.yml` a partir de `_meta/incorporacao/_modelo.yml`.
Preencha cada campo do mapeamento:
- Nome do material, pasta `Nome-Vault`, rótulo (README/Glossário/grafo).
- Mapa de pastas antigas → pastas numeradas.
- Mapa de `tipo`, `nivel` e tags (antigos → padrão do README).
- Padrão de caixa dos títulos (Title Case ou sentence case).
- Sufixo para colisões (ex.: ` - Docker`).
- Lista de arquivos ignorados (da Fase 1).
- Para cada candidato a duplicado: `mesclar` ou `ligar`.
  - **Mesclar** (padrão quando as notas são do mesmo vault): nota unificada com uma seção `##` por parte, texto original preservado, aliases com os nomes antigos, tags e `relacionados` reunidos, nível mais alto, links reescritos.
  - **Ligar** (quando são de materiais diferentes): acrescentar "Veja também" em cada nota.

Entregue o `.yml` preenchido para aprovação antes de avançar.

---

## Fase 4 — Transformação automática

**Automático:** `python scripts/incorporar_vault.py _entrada/<Nome>/ --mapa _meta/incorporacao/<Nome>.yml`

Por padrão roda em `--dry-run` (mostra o que faria, sem alterar). Use `--aplicar` para executar.
Sempre opera em **cópia de trabalho** (`_entrada/<Nome>_transformado/`), nunca no vault principal diretamente.

O script:
1. Normaliza frontmatter: `titulo` igual ao H1 sem emoji, `tipo`, `nivel`, `tags`, `aliases`, `relacionados`.
2. Remove tags inline (exceto `#flashcards`).
3. Renomeia colisões com o sufixo definido no `.yml`.
4. Aplica prefixos de nome por tipo do README (`Cheat Sheet - X`, `Projeto NN - X` etc.).
5. Move canvases/anexos para `Anexos/` e templates para `Templates/`.
6. Reescreve wikilinks e caminhos de canvases.
7. Cria `00 - Início/` com Home, Índice e Trilha via `scripts/novo_material.py`.
8. Aplica as decisões de mesclar/ligar do `.yml`.
9. Roda `scripts/validate_vault.py` na cópia e reporta erros.

**Decisão necessária:** revisar o dry-run antes de executar com `--aplicar`.

---

## Fase 5 — Lotes editoriais

**Manual (você + Claude), pasta a pasta.**

- Revise e complete o conteúdo das notas `Home`, `Índice` e `Trilha de aprendizado` criadas automaticamente.
- Revise trechos repetidos nas notas mescladas.
- Preencha `relacionados` onde houver base real (links já existentes em "Veja também" ou seções equivalentes).
- Não invente conteúdo técnico novo; não invente datas em `criado`.

Entregue um zip pequeno por pasta revisada.

---

## Fase 6 — Integração

**Automático + manual.**

1. Linha na tabela "Materiais" do `README.md`.
2. Grupo de cor em `.obsidian/graph.json`.
3. Seção `##` e tópicos `###` no `Glossário.md` (inserir por seção com `scripts/incorporar_vault.py --glossario`; nunca ler/escrever o arquivo inteiro de uma vez).
4. Entrada no `MOC - Templates.md` e `Anexos/MOC - Anexos.md`.
5. Índice do material (`_meta/indice/<Material>.md` via `scripts/gerar_indice.py`).

---

## Fase 7 — Fechamento

**Automático + manual.**

1. Rodar `scripts/validate_vault.py`; confirmar 0 erros.
2. Rodar `scripts/relatorio_cobertura.py`; anotar pendências.
3. Atualizar `_meta/progresso.md`: linha na tabela "Incorporações" e linha no "Registro".
4. Sugerir mensagem de commit: `feat: incorporar <Nome> (<N> notas, fases 1–7)`.

---

## Regras gerais

- Nunca descartar texto de nota sem aprovação explícita.
- Nunca inventar datas em `criado`.
- Toda decisão de mesclar ou renomear fica registrada no `.yml`.
- Se a Fase 4 produzir erros no validador, corrija antes de avançar para a Fase 5.
