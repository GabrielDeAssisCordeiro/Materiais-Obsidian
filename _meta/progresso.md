# Progresso — Materiais-Obsidian

Histórico completo: `_meta/RELATORIO-MUDANCAS.md`. Este arquivo só guarda o estado atual, decisões e pendências.

## Estado atual

- **Notas:** 1.998 | **Validador:** 0 erros | **Última atualização:** 2026-11-21
- **Materiais:** Assembly-Vault, Python-Vault, Rust-Vault, Cpp-Vault, Docker-Vault, Obsidian-Vault, Sandbox-Vault, OpenClaw-Vault, SO-Vault, Jailbreaking-Vault, Ciberseguranca-Vault

## Passos concluídos

0. Decisões de nomenclatura e estrutura (rótulo Jailbreaking, pasta SO-Vault, caixa por material, padrões de tipo).
1. Padronização de `00 - Início` (Home, Índice, Trilha de aprendizado) em todos os 11 materiais.
2. Renomeação de pastas e vaults (`Assembly-Vault`, `SO-Vault`, renumeração Arsenal, unificação Cibersegurança).
3. Metadados: `titulo` em 100% das notas; `tipo` inferido onde faltava; tags inline removidas.
4. Nomes por tipo: 130 notas com `Cheat Sheet - X`, `Projeto NN - X`, `Laboratório NN - X`, `FAQ - <Material>`, `Flashcards - X`, `Template - X`, `Roteiro de Estudo - <Material>`, `Exercícios - <Nível> - <Material>`.
5. Conceitos duplicados: 5 grupos mesclados em Cibersegurança; 10 grupos ligados com "Veja também" entre materiais.
6. Correções pontuais: Validação, Cgroups, `AI` → `IA`, vírgulas, 7 notas "uso dual" sem travessão.
7. README e validador atualizados com todas as convenções definidas.

## Decisões que afetam trabalho futuro

| Decisão | Regra |
|---|---|
| Pasta de SO | `SO-Vault` (sufixo ` - SO`) |
| Pasta de Assembly | `Assembly-Vault` (sem espaço) |
| Rótulo de Jailbreaking | `Jailbreaking` no README e Glossário; pasta continua `Jailbreaking-Vault` |
| `CI-CD` | Mantido com hífen (barra `/` proibida em nomes de arquivo) |
| Arsenal | Renumerado: `01 - Fundamentos` … `10 - Plataformas, Distros e Labs` |
| Cibersegurança | Um vault com 3 partes: `01 - Arsenal`, `02 - Integração de Ferramentas`, `03 - Automação de Segurança` |
| `titulo` | Obrigatório em todas as notas, igual ao H1 sem emoji |
| `tipo` | Sem sinônimos (`lab`→`laboratorio`, `comparativo`→`comparacao` etc.) |
| Tags inline | Proibidas (exceto `#flashcards/…` para revisão espaçada) |
| Notas mescladas | Preservam todo o texto original; trechos repetidos não foram removidos |
| `criado` | Opcional; nunca inventar datas |
| Caixa dos títulos | Title Case: C++, Assembly, Python, Sandbox, SO, Jailbreaking, Cibersegurança; sentence case: Rust, Docker, Obsidian, OpenClaw |
| Numeração de módulos | Python e Assembly mantêm numeração no nome do módulo (ex.: `01 - Introdução`); não padronizado com outros materiais |

## Pendências

- [ ] **Revisão editorial das 5 notas mescladas em Cibersegurança** (NIST CSF, CIS Controls, MITRE ATT&CK, Human-in-the-Loop, Shift Left): trechos repetidos entre as seções Arsenal/Integração/Automação precisam de enxugamento manual.
- [ ] **Revisar as Home/Índice/Trilha criadas sem conteúdo novo** (Assembly, Python, Jailbreaking, SO, OpenClaw, Cibersegurança): montadas a partir da estrutura existente; verificar se o conteúdo é adequado.
- [ ] **`relacionados` ausente** em ~94% das notas de Assembly, ~98% de Python e ~51% de Cibersegurança. Preencher exige revisão manual.
- [ ] **`criado` ausente** em OpenClaw, SO e parte de Cibersegurança. Deixar opcional até haver data real.
- [ ] **Caixa dos títulos** só documentada no README; notas existentes não foram uniformizadas.
- [ ] **`Jailbreaking-Vault/02 - Fundamentos de Jailbreak`** quase homônima com `01 - Fundamentos de LLMs`; aguarda decisão editorial (renomear ou mesclar).
- [ ] **MOCs por pasta** ausentes em Assembly, Python e Jailbreaking (outros 8 materiais têm).
- [ ] **Pastas `Exercícios e Casos`** (Sandbox) e **`Exercícios e Avaliações`** (Jailbreaking) têm conteúdo além de exercícios; nome não padronizado com os demais.
- [ ] **Aliases** nas 10 notas ligadas por "Veja também" mas com nomes diferentes (Capabilities, AppArmor/SELinux, Hipervisores, Defesa em camadas, Menor privilégio, IaC, ANY.RUN, Cgroups, Gestão de segredos, Cheat Sheet de GDB).
- [ ] **`Estrutura de Projeto`** (Docker) vs **`Estrutura de Projetos`** (C++): sufixar ou ligar.
- [ ] **LICENSE**: seção "A definir" no README; aguarda decisão do usuário.
- [ ] **Prefixos por tipo no validador**: `validate_vault.py` não recusa nomes fora dos padrões definidos (ex.: `Roteiro Semanal` em vez de `Roteiro de Estudo - X`).

## Incorporações

| Material   | Pasta            | Fase atual                                         | Pendências | Data |
| ---------- | ---------------- | -------------------------------------------------- | ---------- | ---- |
| Git-GitHub | Git-GitHub-Vault | Concluída (fases 1–7, 200 notas) | Nenhuma | 2026-12-06 |
| Arquitetura-de-Computadores | Arquitetura-de-Computadores-Vault | Concluída (fases 1–7, 198 notas) | Nenhuma | 2026-12-08 |
| Linux-Shell-Bash | Linux-Shell-Bash-Vault | Concluída (fases 1–7, 100 notas) | `criado` ausente em 99 notas (origem sem datas) | 2026-12-09 |
| Redes-de-Computadores | Redes-de-Computadores-Vault | Fase 3 concluída (Redes-de-Computadores.yml aprovado, decisões A–L) | Fase 4 | 2026-12-09 |

## Registro

| Data | O que foi feito | Notas afetadas |
|---|---|---|
| 2026-11-21 | Auditoria completa e aplicação dos passos 1–7 (estrutura, metadados, nomes, duplicados, pontuais, README, validador) | 2.005 → 1.998 notas |
| 2026-11-21 | Geração do bootstrap: CLAUDE.md, _meta/, scripts/ adicionais, patch no validador | Nenhuma nota alterada |
| 2026-12-02 | Git-GitHub, Fase 3: Git-GitHub.yml rascunhado | Nenhuma nota alterada |
| 2026-12-02 | Git-GitHub, Fase 3: Git-GitHub.yml aprovado com decisões 1–7 e duplicados preenchidos | Nenhuma nota alterada |
| 2026-12-02 | Git-GitHub, Fase 3 fechada: Git-GitHub.yml com 5 ligações e 4 extras aprovadas | Nenhuma nota alterada |
| 2026-12-03 | analisar_vault_novo.py corrigido (links, similaridade, aliases, pasta embrulho) | Nenhuma nota alterada |
| 2026-12-03 | Git-GitHub, Fase 3: Git-GitHub.yml reescrito conforme _modelo.yml | Nenhuma nota alterada |
| 2026-12-03 | Git-GitHub: diagnóstico dos erros do validador após a Fase 4 | Nenhuma nota alterada |
| 2026-12-03 | Git-GitHub: pos_incorporacao.py e Git-GitHub.pos.yml entregues; Git-GitHub.yml atualizado | Nenhuma nota alterada |
| 2026-12-03 | Git-GitHub: pos_incorporacao.py com passo 4b (tipos trilha e indice) | Nenhuma nota alterada |
| 2026-12-03 | Git-GitHub, Fase 4 fechada: pos_incorporacao.py aplicado; RELATORIO-MUDANCAS.md movido para _meta/ | 203 notas incorporadas, 2 canvases, 4 templates |
| 2026-12-04 | Git-GitHub, Fase 5, lote 00 - Início: Home, Índice e Trilha revisados | 3 |
| 2026-12-04 | Git-GitHub, Fase 5, lote 19 - Referências: MOC 19 - Referências criado a partir do MOC Anexos original; rodapés e títulos ajustados; Home com título Home - Git e GitHub | 12 (1 nova) |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 01 - Fundamentos e 02 - Configuração: revisados; MOC 01 com Índice em relacionados | 25 revisadas, 1 alterada |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 03 - Fluxo Básico e 04 - Branches e Merge: revisados, sem alterações | 21 revisadas, 0 alteradas |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 05 - Rebase e Histórico e 06 - Desfazendo Mudanças: revisados, sem alterações | 15 revisadas, 0 alteradas |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 07 - Repositórios Remotos e 08 - GitHub Fundamentos: "Veja também" reposicionado e relacionados completado em git tag e git push | 21 revisadas, 2 alteradas |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 09 - Pull Requests e Code Review e 10 - Fluxos de Trabalho: revisados; MOC 10 com o canvas em relacionados | 18 revisadas, 1 alterada |
| 2026-12-04	Git-GitHub, Fase 5, lotes 11 - Issues e Projects e 12 - GitHub Actions: revisados; "Veja também" reposicionado e relacionados completado em O que é GitHub Actions	20 revisadas, 1 alterada |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 13 - Segurança e 14 - Git Avançado: revisados; "Veja também" reposicionado e relacionados completado em 3 notas | 22 revisadas, 3 alteradas |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 15 - Boas Práticas e 16 - Solução de Problemas: revisados, sem alterações | 21 revisadas, 0 alteradas |
| 2026-12-04 | Git-GitHub, Fase 5, lotes 17 - Projetos Práticos e 18 - Exercícios: revisados; MOC 18 aponta para o MOC 19 e MOC 19 com "Anterior" | 18 revisadas, 2 alteradas; Fase 5 concluída (20 pastas) |
| 2026-12-05 | Git-GitHub, Fase 6: seção do Glossário (60 termos) e script de inserção, README, grafo, MOC - Templates, MOC - Anexos, gerar_indice.py e Índice ajustados | 1 nota do vault; 8 arquivos de integração |
| 2026-12-06 | Incorporação do Git-GitHub concluída: 203 notas de origem, 4 descartadas, 4 templates movidos, MOC 19 - Referências criado, Glossário com 60 termos, validador sem erros | 200 incorporadas |
| 2026-12-07 | Arquitetura-de-Computadores, Fase 3: Arquitetura-de-Computadores.yml rascunhado (42 duplicados: 35 ligar, 7 ignorar; 134 tags mapeadas) | Nenhuma nota alterada |
| 2026-12-07 | Arquitetura-de-Computadores, Fase 3 aprovada (decisões A–H); incorporar_vault.py corrigido: titulo e H1 de templates preservam "{{title}}" | Nenhuma nota alterada |
| 2026-12-07 | Arquitetura-de-Computadores, Fase 4: incorporar_vault.py aplicado (122 erros no validador); diagnóstico e Arquitetura-de-Computadores.pos.yml entregues (testado em cópia: 0 erros) | Nenhuma nota alterada no repositório |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 4 concluída (0 erros). Fase 5, lotes 00 - Início e 19 - Referências: Home, Índice e Trilha revisados; MOC 19 - Referências - Arquitetura de Computadores criado a partir do MOC Anexos original (sufixo, pois MOC 19 - Referências já existe no Git-GitHub); rodapés dos anexos ajustados | 13 (1 nova) |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 01 - Introdução e História e 02 - Representação de Dados: revisados; MOC 01 e MOC 02 com título e H1 iguais ao nome da nota; "Veja também" reposicionado antes do rodapé e relacionados completado em 3 notas | 25 revisadas, 5 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 03 - Lógica Digital e 04 - Arquitetura do Conjunto de Instruções: revisados; MOC 03 e MOC 04 com título e H1 iguais ao nome da nota; "Veja também" reposicionado e relacionados completado em Arquitetura ARM e Arquitetura x86 | 23 revisadas, 4 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 05 - Linguagem de Máquina e Assembly e 06 - Processador: revisados; MOC 05 e MOC 06 com título e H1 iguais ao nome da nota; "Veja também" reposicionado e relacionados completado em 6 notas | 21 revisadas, 8 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 07 - Desempenho e 08 - Pipeline: revisados; MOC 07 e MOC 08 com título e H1 iguais ao nome da nota | 18 revisadas, 2 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 09 - Paralelismo no Nível de Instrução e 10 - Hierarquia de Memória: revisados; MOC 09 e MOC 10 com título e H1 iguais ao nome da nota; MOC 10 com o canvas em relacionados; "Veja também" reposicionado e relacionados completado em Princípio da localidade | 16 revisadas, 3 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 11 - Memória Cache e 12 - Memória Virtual: revisados; MOC 11 e MOC 12 com título e H1 iguais ao nome da nota; "Veja também" reposicionado e relacionados completado em 9 notas | 21 revisadas, 11 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 13 - Entrada e Saída e 14 - Armazenamento: revisados; MOC 13 e MOC 14 com título e H1 iguais ao nome da nota; "Veja também" reposicionado e relacionados completado em 5 notas | 18 revisadas, 7 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 15 - Multiprocessadores e Paralelismo e 16 - Arquiteturas Modernas: revisados; MOC 15 e MOC 16 com título e H1 iguais ao nome da nota; "Veja também" reposicionado e relacionados completado em 5 notas | 17 revisadas, 7 alteradas |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 5, lotes 17 - Projetos Práticos e 18 - Exercícios: revisados; MOC 17 e MOC 18 com título e H1 iguais ao nome da nota; MOC 18 aponta para o MOC 19 | 26 revisadas, 2 alteradas; Fase 5 concluída (20 pastas) |
| 2026-12-08 | Git-GitHub: 3 templates com `titulo` e H1 corrompidos ("title}}") corrigidos para "{{title}}" (Template - Exercício, Template - Nota de conceito, Template - Projeto) | 3 |
| 2026-12-08 | Linux-Shell-Bash, Fase 4: pos_incorporacao.py generalizado (templates_pasta, templates_renomear, renomear_forca_titulo, rótulo) e Linux-Shell-Bash.pos.yml; Índice criado; 17 erros do validador corrigidos | 100 notas em Linux-Shell-Bash-Vault, 3 templates |
| 2026-12-08 | Arquitetura-de-Computadores, Fase 6: seção do Glossário (70 termos em 9 tópicos) e arquivo de inserção, README, grafo (cor 0xEC4899), MOC - Templates, MOC - Anexos, gerar_indice.py e Índice do material ajustados | 1 nota do vault; 9 arquivos de integração |
| 2026-12-08 | Incorporação de Arquitetura-de-Computadores concluída: 206 notas de origem, 5 descartadas, 4 templates movidos, MOC 19 - Referências - Arquitetura de Computadores criado, Glossário com 70 termos, validador sem erros; cobertura 100% nas 4 propriedades, 0 órfãs, 0 nomes quase-duplicados; relatorio_cobertura.py e gerar_indice.py incluem o material | 198 incorporadas |
| 2026-12-08 | Linux-Shell-Bash, Fase 3: Linux-Shell-Bash.yml aprovado com D1–D3 (padrão) | Nenhuma nota alterada |
| 2026-12-08 | Linux-Shell-Bash, Fase 4: pos_incorporacao.py generalizado e Linux-Shell-Bash.pos.yml; Índice criado; 17 erros do validador corrigidos | 100 notas, 3 templates |
| 2026-12-08 | Linux-Shell-Bash, Fase 5 (11 pastas): relacionados completados com o "Veja também"; aliases dos MOCs 07 e 09 corrigidos; menção a nota descartada removida | 98 alteradas |
| 2026-12-09 | Linux-Shell-Bash, Fase 6: README, grafo, MOC - Templates, Glossário (47 verbetes, 6 tópicos), índices; templates com {{title}} restaurado | 100 notas, 3 templates |
| 2026-12-09 | Linux-Shell-Bash, Fase 7 fechada: validador sem erros do material; cobertura 100% (criado 1%) | 100 notas |
| 2026-12-09 | Redes-de-Computadores, Fase 3: Redes-de-Computadores.yml e proposta de renomeação rascunhados (161 notas, 161 tags mapeadas, 56 pares de duplicados) | Nenhuma nota alterada |
| 2026-12-09 | Redes-de-Computadores, Fase 3 fechada: Redes-de-Computadores.yml aprovado com decisões A–L | Nenhuma nota alterada |
