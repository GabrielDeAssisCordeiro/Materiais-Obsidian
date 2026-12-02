# Prompts de continuação

Cole o bloco adequado no início de uma conversa nova.

---

## Modo continuação (tarefas gerais)

```
Repositório: https://github.com/GabrielDeAssisCordeiro/Materiais-Obsidian (main, público)

Antes de agir:
1. Leia CLAUDE.md e _meta/progresso.md (raw do GitHub ou nos anexos).
2. Trabalhe só no lote de arquivos que eu anexar (ou leia pelo raw se tiver acesso à web).
3. Devolva só arquivos alterados em zip UTF-8 e as linhas novas do Registro de _meta/progresso.md.
4. Se houver ambiente de execução, rode `python scripts/validate_vault.py` e confirme "X notas, 0 erros"; senão, liste o que preciso validar manualmente.
5. Não releia nem reempacote o vault inteiro; trabalhe por pasta ou material.

Tarefa: [DESCREVA AQUI]
```

---

## Modo incorporação (adicionar vault novo)

```
Repositório: https://github.com/GabrielDeAssisCordeiro/Materiais-Obsidian (main, público)

Antes de agir:
1. Leia CLAUDE.md, _meta/progresso.md e _meta/incorporacao.md (raw ou nos anexos).
2. Veja a tabela "Incorporações" do progresso para saber em qual fase estamos.
3. Execute SOMENTE a fase pedida abaixo.
4. Entregue o relatório ou os arquivos da fase em zip UTF-8, mais a linha atualizada da tabela "Incorporações".
5. Não avance para a próxima fase sem minha aprovação.

Material a incorporar: [NOME DO MATERIAL]
Fase a executar: [1 / 2 / 3 / 4 / 5 / 6 / 7]
Arquivos anexados: [zip do vault novo e/ou _meta/incorporacao/<Nome>.yml]
```
