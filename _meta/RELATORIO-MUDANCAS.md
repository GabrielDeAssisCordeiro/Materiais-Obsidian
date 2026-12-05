# Relatório de mudanças

## 1. Padronização de `00 - Início`

Todo material tem agora `Home - <Material>`, `Índice - <Material>` e `Trilha de aprendizado - <Material>`.

| Material | Antes | Depois |
|---|---|---|
| Assembly | pasta `00 - Índice`; nota `00 - Índice` (índice + roadmap) | pasta `00 - Início`; `Índice - Assembly` (sem o roadmap); **novas:** `Home - Assembly`, `Trilha de aprendizado - Assembly` (roadmap extraído do índice) |
| Python | pasta `00 - Índice e Roadmap`; `00 - Índice Python` | pasta `00 - Início`; `Índice - Python`; **novas:** `Home - Python`, `Trilha de aprendizado - Python` (roadmap, trilha com projetos e níveis extraídos do índice) |
| Rust | `Índice geral - Rust`, `Trilha de estudos - Rust` | `Índice - Rust`, `Trilha de aprendizado - Rust` |
| Cpp | `Índice Geral - Cpp`, `Trilha de Estudos - Cpp` | `Índice - Cpp`, `Trilha de aprendizado - Cpp` |
| Docker | `Índice geral - Docker` | `Índice - Docker` |
| Obsidian | `Índice geral - Obsidian` | `Índice - Obsidian` |
| Sandbox | `Índice Geral - Sandbox`; trilha em `11 - Referência` | `Índice - Sandbox`; `Trilha de aprendizado - Sandbox` movida para `00 - Início` |
| OpenClaw | `Trilhas de estudo`; sem índice | `Trilha de aprendizado - OpenClaw`; **nova:** `Índice - OpenClaw` (A–Z) |
| Jailbreaking | pasta `00 - Início Aqui`; `00 - Índice Jailbreaking`; `Plano de Estudos`; sem Home | pasta `00 - Início`; `Índice - Jailbreaking`; `Trilha de aprendizado - Jailbreaking`; **nova:** `Home - Jailbreaking` |
| Sistemas Operacionais | `Índice Geral - SO`; `Mapa de Estudos` em `16 - Extras`; sem Home | `Índice - SO`; `Trilha de aprendizado - SO` em `00 - Início`; **nova:** `Home - SO` |

Notas novas (Home, Índice e Trilha) foram montadas a partir de estruturas já existentes, sem conteúdo técnico novo. Vale revisá-las.

**Notas extras removidas de `00 - Início`** (os links para elas foram retirados ou reescritos): `Como usar este vault - Rust`, `MOC - Início - Rust`, `Como Usar este Vault - Cpp`, `Convenções - Cpp`, `Como usar este vault - Docker`, `Checklist de configuração inicial` e `Como usar este vault` (Obsidian), `Como Usar este Vault - SO`, `Como estudar - OpenClaw`, `Convenções do Arsenal`, `Como usar este vault - Integração` e `Convenções - Automação` (Cibersegurança). Hoje cada `00 - Início` tem somente `Home`, `Índice` e `Trilha de aprendizado`.

## 2. Vault Cibersegurança unificado

`Ciberseguranca-Vault` agora tem quatro pastas:

- `00 - Início`: `Home`, `Índice` e `Trilha de aprendizado - Cibersegurança` (novas).
- `01 - Arsenal de Ferramentas`: o antigo Ciberseguranca-Vault, com `00 - Meta` a `10 - Fundamentos`.
- `02 - Integração de Ferramentas`: o antigo Seguranca-Integracao-Vault; a antiga `Home - Integração` virou `MOC - Integração de Ferramentas`.
- `03 - Automação de Segurança`: o antigo Automacao-Seguranca-Vault; a antiga `Home - Automação` virou `MOC - Automação de Segurança`.

Tags: `integracao-seguranca` e `automacao-seguranca` viraram `ciberseguranca` mais `integracao-de-ferramentas` e `automacao-de-seguranca`; as notas do Arsenal ganharam `arsenal-de-ferramentas`.

Glossário: as três seções viraram uma só, "Cibersegurança", com 8 tópicos. Termos presentes em mais de uma parte (por exemplo ATT&CK, SIEM, SOAR, YARA, Playbook) ficam numa linha só, com cada definição identificada por parte.

## 3. Repositório no GitHub

Adicionados: `README.md` (substitui o `GUIA.md`, links markdown relativos), `.gitignore`, `.gitattributes`, `scripts/validate_vault.py`, `.github/workflows/validate.yml` e `.gitkeep` em `resultados/` (Jailbreaking).

Removidos: `GUIA.md`, `.obsidian` dos sub-vaults, `.trash` e `.obsidian/workspace.json`.

`CONTRIBUTING.md` e `LICENSE` não existem no repositório, por decisão sua.

## 4. Padronização de pastas (passos 0 e 1 da lista de inconsistências)

Decisões tomadas pelas sugestões: rótulo `Jailbreaking` no README e no Glossário (a pasta continua `Jailbreaking-Vault`) e pasta `SO-Vault`.

| Antes | Depois |
|---|---|
| `Assembly Vault/` | `Assembly-Vault/` |
| `Sistemas-Operacionais-Vault/` | `SO-Vault/` |
| `SO-Vault/12 - Sistemas Operacionais` | `12 - Sistemas Reais` |
| `SO-Vault/16 - Extras` | `16 - Material de Apoio` |
| `Jailbreaking-Vault/01 - Fundamentos` | `01 - Fundamentos de LLMs` (distingue de `02 - Fundamentos de Jailbreak`) |
| `Jailbreaking-Vault/08 - Pesquisa e Referências` | `08 - Referência` |
| `Assembly-Vault/11 - Recursos e Referências` | `11 - Referência` (a nota da pasta foi renomeada junto) |
| `Assembly-Vault/10 - Laboratórios e Projetos Práticos` | `10 - Laboratórios e Projetos` (idem) |
| `Python-Vault/09 - Projetos Práticos` | `09 - Projetos` |
| `Python-Vault/10 - Recursos e Referências` | `10 - Referência` |
| `OpenClaw-Vault/18 - Projetos Práticos` | `18 - Projetos` |
| `Rust-Vault/21` e `Cpp-Vault/20 - Checklists e Roteiros` | `Material de Apoio` |
| Cibersegurança, Integração: `10 - Projetos Práticos` | `10 - Projetos` |
| Cibersegurança, Integração: `Questões` e `Flashcards` | `01 - Questões` e `02 - Flashcards` |
| Cibersegurança, Arsenal: `10 - Fundamentos`, `01 - MOCs` ... `09 - Plataformas, Distros e Labs` | `01 - Fundamentos`, `02 - MOCs` ... `10 - Plataformas, Distros e Labs` |

Também foram atualizados: README (rótulo e pastas), grupos do grafo, seção do Glossário (`Jailbreaking`) e as âncoras para ela, mapas das Home, rótulos do Índice de Cibersegurança, títulos do Índice de Jailbreaking e os caminhos que apareciam nos textos e nos canvases.

Não alterado nesta etapa: nomes de notas (passo 3), metadados (passo 2) e a pasta `Exercícios e Casos` (Sandbox) e `Exercícios e Avaliações` (Jailbreaking), que têm conteúdo além de exercícios.

## 5. Metadados (passo 2 da lista de inconsistências)

Decisão: `titulo` existe em todas as notas, igual ao único H1.

- **`titulo`:** 867 notas ganharam a propriedade (todas as de Rust, Docker, Obsidian e Sandbox e as demais que não tinham). O valor é o H1 sem emoji nem crases.
- **`tipo`:** 122 notas sem tipo receberam um valor (79 do Python e 43 do Jailbreaking, a partir da pasta e do nome: conceito, projeto, solucao, exercicio, cheatsheet, referencia, laboratorio). 44 foram ajustadas:
  - Sinônimos unificados: `lab` para `laboratorio`, `comparativo` para `comparacao`, `cheat-sheet` para `cheatsheet`, `exercicios` para `exercicio` e `flashcards` para `revisao`.
  - Em `00 - Início`: `Home` é `moc`, `Índice` é `indice` e `Trilha de aprendizado` é `trilha`.
- **`nivel`:** 41 MOCs de Cibersegurança que não tinham receberam `iniciante`, como os MOCs dos outros materiais.
- **`relacionados`:** 41 notas do Jailbreaking receberam a propriedade, derivada dos links das próprias seções "Veja também", "Próximos passos" e similares. Nas demais notas sem a propriedade (Assembly, Python e Arsenal) não há seção equivalente, então não preenchi: seria inventar relações.
- **`criado`:** não preenchi nas notas que não têm data, porque não há data real. Passou a ser opcional. As 10 notas criadas nas etapas anteriores, que estavam com 2026-11-04, ficaram com 2026-11-21.

Cobertura depois: `titulo`, `tipo` e `tags` em 100% das notas; `nivel` em 100%; `relacionados` em 100% nos materiais que já tinham, 95% no Jailbreaking, 6% no Assembly, 2% no Python e 49% em Cibersegurança.

README: a tabela de convenções agora lista as propriedades obrigatórias e opcionais e o vocabulário comum de `tipo`. O validador passou a exigir `titulo`, `tipo`, `nivel` e `tags` (nos templates, só `titulo`), recusar os sinônimos acima e conferir o `tipo` das três notas de `00 - Início`.

## 6. Nomes de notas por tipo (passo 3 da lista de inconsistências)

Padrões decididos: dois dígitos em `Projeto NN` e `Laboratório NN`; prefixo do tipo em Title Case. 130 notas foram renomeadas, com 734 links reescritos em 203 arquivos, `titulo` e H1 atualizados (exceto nos templates, que mantêm os placeholders) e os caminhos dos canvases corrigidos.

| Tipo | Padrão | Notas |
|---|---|---|
| Cheat Sheet | `Cheat Sheet - X` (`de`, `da` e `do` removidos) | 33 |
| Projeto | `Projeto NN - X` | 56 |
| Laboratório | `Laboratório NN - X` | 19 |
| FAQ | `FAQ - <Material>` | 6 |
| Flashcards | `Flashcards - X` | 19 |
| Template | `Template - X` | 33 |
| Roteiro | `Roteiro de Estudo - <Material>` | 4 |
| Exercícios | `Exercícios - <Nível> - <Material>` (níveis do Obsidian e do Sandbox) | 6 |

Pontos que mereciam decisão:

- **Numeração nova:** os 9 projetos do OpenClaw (`Projeto - X`) e os 6 laboratórios da Automação (`Lab - X`) não tinham número. Numerei na ordem em que aparecem nos MOCs respectivos.
- **Colisões de template:** seis templates tinham o mesmo nome ignorando maiúsculas e ganharam sufixo do material: `Template - Exercício - Cpp` e `Template - exercício - Rust`; `Template - Nota de Conceito - Sandbox` e `Template - nota de conceito - Rust`; `Template - Projeto - OpenClaw` e `Template - projeto - Rust`.
- **Exercícios por nível:** os do Obsidian e do Sandbox foram renomeados com sufixo para não colidirem. Os `Exercícios de <tema>` (Rust, C++, Docker) e `Exercícios e Gabarito` (SO) foram mantidos.
- **MOCs de apoio:** `MOC - Checklists e Roteiros` (Rust), `MOC - Checklists e Roteiros - Cpp`, `MOC - Material de Apoio` (Docker) e `MOC - Extras` (SO) viraram `MOC - Material de Apoio - <Material>`. Também: `MOC - Cheatsheets` virou `MOC - Cheat Sheets`, `MOC - Projetos Práticos - OpenClaw` virou `MOC - Projetos - OpenClaw` e `MOC - Projetos Práticos` (Integração) virou `MOC - Projetos - Integração`.
- **Índices:** Cpp, Docker, OpenClaw e Cibersegurança foram reagrupados e reordenados; o Sandbox foi reordenado por pasta. Nenhuma entrada se perdeu.

Não alterado: Python e Assembly (numeração no nome do módulo), `Projeto Final` (Jailbreaking), `Laboratório Guiado` e `Laboratório de Análise de Malware` (tópicos, não numerados).

## 7. Conceitos duplicados (passo 4 da lista de inconsistências)

**Mesclados** (dentro de Cibersegurança). Cada nota unificada tem uma seção por parte, com o texto original de cada nota (cabeçalhos rebaixados um nível, nada foi apagado), `aliases` com os nomes antigos, tags e `relacionados` reunidos e o nível mais alto entre as fontes. Os 209 links que apontavam para as notas antigas, em 77 arquivos, passaram a apontar para a nova.

| Nota unificada | Notas que reuniu | Local |
|---|---|---|
| `NIST CSF` | `NIST Cybersecurity Framework` (Arsenal), `NIST CSF` (Integração), `Framework NIST CSF` (Automação) | Arsenal, `01 - Fundamentos/02 - Padrões e Frameworks` |
| `CIS Controls` | `CIS Controls` (Integração), `Framework CIS Controls` (Automação) | idem |
| `MITRE ATT&CK` | `MITRE ATT&CK` (Arsenal), `MITRE ATT&CK - Integração`, `Framework MITRE ATT&CK` (Automação) | idem |
| `Human-in-the-Loop` | `Human-in-the-Loop` (Integração), `Human in the Loop - Automação` | Integração, `07 - Automação e Orquestração` |
| `Shift Left` | `Security Gates e Shift-Left` (Integração), `Shift Left` (Automação) | Automação, `05 - DevSecOps` |

Resultado: 9 notas antigas removidas e 2 novas (`NIST CSF` e `CIS Controls` passaram para a pasta de padrões do Arsenal), 1.998 notas no total. As entradas duplicadas do Índice de Cibersegurança foram removidas.

**Ligados com "Veja também"** (materiais diferentes, assuntos próximos): Capabilities (Docker e Sandbox); AppArmor e SELinux (Docker, Sandbox e SO); Hipervisores (SO e Sandbox); Defesa em Camadas e Defesa em Profundidade (Jailbreaking e Sandbox); Menor privilégio (4 notas); IaC (Sandbox e Cibersegurança); ANY.RUN (Arsenal e Sandbox); Cgroups (Sandbox, Docker e SO); gestão de segredos (Cibersegurança, Docker e Sandbox); Cheat Sheet de GDB (Assembly e C++). Foram 42 links, com 3 seções "Veja também" criadas.

**Também corrigido:** 162 linhas de tags inline (`#tag #tag`) que restavam no fim das notas do Python (79) e de Cibersegurança (83) e recriavam centenas de tags de uso único no Obsidian, desfazendo a unificação de tags. Foram mantidas só as de flashcards (`#flashcards/...`), que o plugin de repetição espaçada usa. O validador passou a recusar tags inline.

Limitação: as notas mescladas preservam todo o texto, então há trechos repetidos entre as seções (por exemplo "Boas práticas" em cada parte). Vale uma revisão editorial para enxugá-los.

## 8. Correções pontuais e convenções (passos 5–7 da lista de inconsistências)

### Correções de nome (passo 5)

| Antes | Depois | Notas afetadas |
|---|---|---|
| `Validacao de Entrada` | `Validação de Entrada` | 7 (acento perdido) |
| `cgroups - SO` | `Cgroups - SO` | 23 (maiúscula inicial, como `Cgroups` e `Cgroups - Docker`) |
| `O que é AI Jailbreaking` | `O que é Jailbreaking de IA` | 11 (IA em vez de AI) |
| `Depuração com GDB LLDB e Visual Studio` | `Depuração com GDB, LLDB e Visual Studio` | 9 (vírgula antes de LLDB) |
| `Instruções LABEL, SHELL, STOPSIGNAL e ONBUILD` | `Instruções LABEL SHELL STOPSIGNAL e ONBUILD` | 2 (sem vírgulas, como os outros nomes de instrução Docker) |

**Uso dual (7 notas):** os travessões `—` e parênteses `(uso dual …)` foram removidos dos nomes. O novo padrão é ` - Uso Dual <Escopo>`:

| Antes | Depois |
|---|---|
| `Hashcat (uso dual — cripto-senha)` | `Hashcat - Uso Dual Criptografia` |
| `John the Ripper (uso dual — cripto-senha)` | `John the Ripper - Uso Dual Criptografia` |
| `ExifTool (metadados — uso dual OSINT)` | `ExifTool - Uso Dual OSINT` |
| `Maltego (uso dual — OSINT)` | `Maltego - Uso Dual OSINT` |
| `Prowler (uso dual — cloud)` | `Prowler - Uso Dual Cloud` |
| `Kali Linux (uso dual — plataforma)` | `Kali Linux - Uso Dual Plataforma` |
| `Parrot Security OS (uso dual — plataforma)` | `Parrot Security OS - Uso Dual Plataforma` |

**Referências de pastas antigas (Arsenal):** 11 arquivos ainda citavam as numerações pré-renumeração do Arsenal (por exemplo `1.9-Cloud-Ofensivo`, `1.10-Password-Cracking`, `4.4-Analise-Estatica`). Corrigidas para os nomes atuais.

**Não alterado:** `CI-CD` nos nomes de pasta e de nota, porque a barra `/` é proibida em nomes de arquivo em todos os sistemas operacionais e mudaria pastas reais. `CI-CD` é a grafia consistente adotada. As variantes de `Validação` que restaram (`Validação de Entradas e Saídas`, `Complexidade e Invalidação de Iteradores`, `Emulação de Adversário para Validação Defensiva`) têm assuntos distintos e ficam.

### Convenções documentadas no README (passo 6)

Acrescentadas à tabela de convenções:
- **Caixa dos títulos:** Title Case nos materiais onde já é a norma (C++, Assembly, Python, Sandbox, SO, Jailbreaking, Cibersegurança); sentence case nos demais (Rust, Docker, Obsidian, OpenClaw).
- **Tags:** sem `#tags` inline no corpo das notas, exceto `#flashcards/...` para revisão espaçada.
- **Nomes de nota:** os 8 prefixos padronizados no passo 3.
- **Separador:** ` - ` (espaço-hífen-espaço), sem `—` nem `()` em nomes de nota.
- **Pastas de código:** exceção documentada para snake_case e inglês (`labkit/`, `tests/`, `codigo/`).
- **`tipo`:** sufixo do material para notas cujo nome colidiria com outro (`FAQ - Docker`, não `FAQ Docker`).

### Validador (passo 7)

Novas regras acrescentadas ao `scripts/validate_vault.py`:
1. `titulo` obrigatório em todas as notas (nos templates, só `titulo`).
2. `tipo`, `nivel` e `tags` obrigatórios fora de templates.
3. Sinônimos de `tipo` recusados (`lab`, `comparativo`, `cheat-sheet`, `exercicios`, `flashcards`).
4. Tipo esperado nas três notas de `00 - Início` (`moc`, `indice`, `trilha`).
5. Tags inline no corpo recusadas (exceto `#flashcards`).
6. `—` e `(uso dual` em nomes de nota recusados; usar ` - `.

## 9. Estado final

**1.998 notas, 0 erros no validador.**

| Verificação | Resultado |
|---|---|
| `titulo` em todas as notas | ✓ |
| `tipo`, `nivel`, `tags` em todas as notas (exceto templates) | ✓ |
| Um só H1 por nota, igual ao `titulo` | ✓ (templates com `{{title}}` são a única exceção esperada) |
| Nomes de nota únicos (exatos e normalizados) | ✓ |
| Aliases sem repetição e sem conflito com nomes | ✓ |
| Chaves de propriedade antigas (`título`, `title`, `status`, `data`) | ✓ nenhuma |
| Links quebrados | ✓ 0 (os 2 aparentes no script manual eram falsos positivos: o Obsidian resolve `[[Exemplo de Base.base]]` pelo nome curto) |
| Links ambíguos | ✓ 0 |
| Canvases: nós de arquivo existentes | ✓ 235/235 |
| Âncoras do Glossário válidas | ✓ |
| `00 - Início` com exatamente as três notas padrão | ✓ nos 11 vaults |
| Tags inline no corpo das notas | ✓ nenhuma (exceto `#flashcards`) |
| Nomes com `—` ou `(uso dual` | ✓ nenhum |
| Sinônimos de `tipo` (`lab`, `comparativo`, `cheat-sheet`, etc.) | ✓ nenhum |

**Passos aplicados (em ordem):**
1. Padronização de `00 - Início` — Home, Índice e Trilha de aprendizado em todos os materiais.
2. Renomeação de pastas e vaults — `Assembly-Vault`, `SO-Vault`, renumeração do Arsenal, unificação de Cibersegurança.
3. Metadados — `titulo` em 100% das notas; `tipo` inferido onde faltava; tags inline removidas.
4. Nomes por tipo — 130 notas com `Cheat Sheet - X`, `Projeto NN - X`, `Laboratório NN - X`, `FAQ - <Material>`, `Flashcards - X`, `Template - X`, `Roteiro de Estudo - <Material>` e `Exercícios - <Nível> - <Material>`.
5. Conceitos duplicados — 5 grupos mesclados em Cibersegurança; 10 grupos ligados com "Veja também" entre materiais.
6. Correções pontuais — Validação, Cgroups, AI → IA, vírgulas, 7 notas "uso dual".
7. README e validador atualizados com todas as convenções definidas.

**Fora do escopo desta sessão (revisão editorial):**
- As notas mescladas preservam todo o texto das partes, incluindo trechos repetidos entre seções.
- A propriedade `relacionados` continua ausente em Assembly (6%) e Python (2%), onde não há seções "Veja também" para derivá-la.
- A propriedade `criado` não foi preenchida onde não há data real.
- A caixa dos títulos dentro dos materiais (sentence vs. Title Case) não foi uniformizada, apenas documentada.
