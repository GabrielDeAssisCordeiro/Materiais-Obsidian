O fluxo completo está em `_meta/incorporacao.md` e nos prompts de `_meta/prompt_continuacao.md`. Aqui está um resumo prático:

### Fluxo rápido

**1. Prepare o ambiente (uma vez, local)**

```
git clone https://github.com/GabrielDeAssisCordeiro/Materiais-Obsidian
cd Materiais-Obsidian
python -m pip install pyyaml
New-Item -ItemType Directory -Force -Path _entrada
```

**2. Coloque o ZIP do vault novo em** `_entrada/`

```
Copy-Item "$HOME\Downloads\Novo-Material.zip" "_entrada\"
```

**3. Fase 1 — Entrada (você faz, sem Claude)**

```
Expand-Archive -Path "_entrada\Novo-Material.zip" -DestinationPath "_entrada\Novo" -Force
```

Veja o que tem lá e anote o que não entra: `.obsidian/`, notas "como usar", "convenções", glossário interno, templates e canvases separados.

**4. Fase 2 — Análise (você faz, sem Claude)**

```
python scripts/analisar_vault_novo.py "_entrada\Novo\"
```

Leia o relatório. Anote as colisões, os candidatos a duplicado e os problemas de propriedades.

**5. Fase 3 — Mapeamento (você + Claude, conversa nova)**

Cole o prompt **Modo incorporação** de `_meta/prompt_continuacao.md`, diga que está na Fase 3 e anexe:

- O relatório da Fase 2 (copie o terminal ou redirecione para um arquivo).
    
- O vault (ZIP ou a pasta `_entrada\Novo\` compactada).
    
- `_meta/progresso.md` (para o Claude saber o estado atual).
    

Para salvar a saída do relatório em um arquivo, você pode utilizar:

```
python scripts/analisar_vault_novo.py "_entrada\Novo\" | Out-File -FilePath "_entrada\relatorio.txt" -Encoding utf8
```

O Claude vai propor o arquivo `_meta/incorporacao/Novo.yml`. Você revisa e aprova.

**6. Fase 4 — Transformação (você faz, sem Claude)**

```
python scripts/incorporar_vault.py "_entrada\Novo\" --mapa "_meta\incorporacao\Novo.yml"
```

Leia o resultado do _dry-run_. Se estiver tudo correto:

```
python scripts/incorporar_vault.py "_entrada\Novo\" --mapa "_meta\incorporacao\Novo.yml" --aplicar
python scripts/validate_vault.py
```

**7. Fase 5 — Lotes editoriais (você + Claude, por pasta)**

Para cada pasta que precisar de revisão (Home, Índice, Trilha, notas mescladas):

```
python scripts/empacotar_lote.py "Novo-Vault\00 - Início" --saida "_entrada\lote_inicio.zip" --glossario "Novo"
```

Cole o prompt **Modo incorporação**, diga Fase 5 e anexe o lote. O Claude devolve um ZIP pequeno com apenas os arquivos alterados. Você descompacta na raiz.

Para extrair o ZIP na raiz:

```
Expand-Archive -Path "_entrada\lote_inicio.zip" -DestinationPath "." -Force
```

**8. Fases 6 e 7 — Integração e fechamento (você + Claude)**

Mesmo padrão: prompt de incorporação, informe a fase e anexe o `_meta/progresso.md` atualizado. O Claude acrescenta a linha no README, no grafo e no Glossário (seção por seção), e sugere o commit.

---

### Regras práticas para economizar tokens

|Situação|O que fazer|
|---|---|
|Claude sem acesso à web|Anexe só o lote da fase (`empacotar_lote.py`) + `CLAUDE.md` + `_meta/progresso.md`|
|Claude com acesso à web|Ele lê os arquivos pelo raw do GitHub; você só anexa o zip da fase|
|Glossário|Nunca anexe o arquivo inteiro; use `--glossario "Assunto"` no empacotador|
|Dúvida sobre convenção|Aponte para o README no GitHub; não recrie a documentação no prompt|
|Claude devolveu arquivos|Descompacte na raiz do vault e rode `python scripts/validate_vault.py` antes de qualquer commit|

---

### Referências

| Arquivo                                 | Para que serve                                                                 |
| --------------------------------------- | ------------------------------------------------------------------------------ |
| `_meta/incorporacao.md`                 | Descrição detalhada de cada fase                                               |
| `_meta/incorporacao/_modelo.yml`        | Template do mapeamento da Fase 3                                               |
| `_meta/prompt_continuacao.md`           | Prompts prontos para novas conversas                                           |
| `scripts/analisar_vault_novo.py --help` | Opções do analisador (incluindo `--ajudar-encoding` para zips sem marca UTF-8) |
| `scripts/incorporar_vault.py --help`    | Opções do transformador                                                        |
| `CLAUDE.md`                             | Instruções que qualquer Claude deve ler antes de agir                          |