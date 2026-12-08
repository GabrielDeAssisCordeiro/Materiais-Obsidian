---
titulo: "Exercícios Intermediário 4 - Cache e memória virtual"
aliases:
  - "Exercícios Intermediário 4 - Cache e memória virtual"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "memoria-virtual"
tipo: "exercicio"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[MOC 11 - Memória Cache]]"
  - "[[MOC 12 - Memória Virtual]]"
---

# Exercícios Intermediário 4 - Cache e memória virtual

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** intermediário · **Tema:** Cache e memória virtual · **Exercícios:** 13

> [!tip] Revise antes
> Notas: [[Cache de mapeamento direto]], [[Cache associativa por conjunto]], [[Tipos de faltas de cache]], [[AMAT e caches multinível]], [[Políticas de escrita]], [[Paginação - Arquitetura de Computadores]], [[TLB]], [[Falta de página e substituição de páginas]], [[Tabelas de páginas]], [[Organização de memória e interleaving]]. Verifique com os [[Projeto 06 - Simulador de cache]] e [[Projeto 07 - Simulador de memória virtual com TLB]].

### Exercício 1 — Campos do endereço e overhead

Cache de mapeamento direto de 32 KiB, bloco de 64 B, endereço de 32 bits. Calcule offset, índice, tag e o total de bits de armazenamento (inclua validade).

> [!success]- Gabarito e resolução
> Linhas $=32\,768/64=512$. Offset $=6$; índice $=\log_2512=9$; tag $=32-15=\mathbf{17}$.
> Por linha: $64\cdot8+17+1=530$ bits. Total $=512\times530=271\,360$ bits $=33{,}125$ KiB → overhead $530/512-1\approx\mathbf{3{,}5\%}$.

### Exercício 2 — Associativa por conjunto

Cache de 64 KiB, 4 vias, bloco de 32 B, endereço de 32 bits. Quantos conjuntos e quantos bits de offset, índice e tag?

> [!success]- Gabarito e resolução
> Blocos $=65\,536/32=2\,048$; conjuntos $=2\,048/4=\mathbf{512}$. Offset $=5$; índice $=9$; tag $=32-14=\mathbf{18}$.

### Exercício 3 — Traço e os 3 Cs

Cache de 4 blocos; acessos aos blocos `1, 5, 1, 9, 5, 1`. Conte as faltas na cache **direta**, em **2 vias (LRU)** e **totalmente associativa (LRU)**, e classifique as faltas.

> [!success]- Gabarito e resolução
> - **Direta** (índice $=\text{bloco}\bmod4$): todos os blocos caem no índice $1$ → `1 M, 5 M, 1 M, 9 M, 5 M, 1 M` = **6 faltas**.
> - **2 vias** (2 conjuntos; todos no conjunto 1): `[1]` M; `[1,5]` M; `1` **H** → `[5,1]`; `9` M (expulsa 5) → `[1,9]`; `5` M (expulsa 1) → `[9,5]`; `1` M → **5 faltas**.
> - **Totalmente associativa:** `1 M, 5 M, 1 H, 9 M, 5 H, 1 H` = **3 faltas**.
>
> Classificação (a partir da totalmente associativa): **compulsórias $=3$** (blocos distintos 1, 5, 9); capacidade $=0$; conflito: direta $6-3=3$; 2 vias $5-3=2$.

### Exercício 4 — AMAT em dois níveis

L1: $1$ ciclo, taxa de faltas $8\%$. L2: $12$ ciclos, taxa de faltas local $25\%$. Memória: $150$ ciclos. Calcule o AMAT e a taxa de faltas global de L2.

> [!success]- Gabarito e resolução
> $AMAT=1+0{,}08\times(12+0{,}25\times150)=1+0{,}08\times49{,}5=\mathbf{4{,}96}$ ciclos. Taxa global de L2 $=0{,}08\times0{,}25=\mathbf{2\%}$.

### Exercício 5 — CPI com memória

CPI base $1{,}2$; $1{,}4$ acessos à memória por instrução (busca + dados); taxa de faltas global $3\%$; penalidade $80$ ciclos. Qual o CPI?

> [!success]- Gabarito e resolução
> $CPI=1{,}2+1{,}4\times0{,}03\times80=1{,}2+3{,}36=\mathbf{4{,}56}$. Os stalls de memória dominam ($74\%$ do CPI).

### Exercício 6 — Write-through × write-back

Um laço faz $1\,000$ escritas de 4 B espalhadas por 10 blocos de 64 B, que depois são expulsos. Compare o tráfego para a memória (sem *write buffer*).

> [!success]- Gabarito e resolução
> - Write-through: $1\,000\times4=\mathbf{4\,000}$ B.
> - Write-back: cada bloco sujo é escrito **uma vez**: $10\times64=\mathbf{640}$ B → $\approx6{,}25\times$ menos tráfego.

### Exercício 7 — Tamanho da tabela de páginas

VA de 32 bits, páginas de 8 KiB, PTE de 4 B. Quantos bits de offset e VPN? Qual o tamanho da tabela linear?

> [!success]- Gabarito e resolução
> Offset $=\log_28\,192=13$; VPN $=32-13=\mathbf{19}$. Tabela $=2^{19}\times4=2^{21}$ B $=\mathbf{2}$ MiB por processo.

### Exercício 8 — Traduzir um endereço

Páginas de 4 KiB. A página virtual `0x1F` está no quadro `0x3A`. Traduza `0x0001F4A8`.

> [!success]- Gabarito e resolução
> VPN $=\text{0x0001F4A8}\gg12=\text{0x1F}$; offset $=\text{0x4A8}$.
> $PA=\text{0x3A}\times\text{0x1000}+\text{0x4A8}=\mathbf{0x3A4A8}$.

### Exercício 9 — EAT

$t_{TLB}=1$ ns, $t_{mem}=80$ ns, taxa de acerto da TLB $98\%$, tabela de 3 níveis. Calcule o EAT.

> [!success]- Gabarito e resolução
> $EAT=0{,}98\times(1+80)+0{,}02\times(1+3\times80+80)=0{,}98\times81+0{,}02\times321=79{,}38+6{,}42=\mathbf{85{,}8}$ ns (contra $4\times80=320$ ns sem TLB).

### Exercício 10 — Substituição de páginas

Sequência `2 3 2 1 5 2 4 5 3 2 5 2` com 3 quadros. Conte as faltas de FIFO e LRU.

> [!success]- Gabarito e resolução
> **FIFO — 9 faltas**
>
> | Página | Resultado | Quadros (antigo → novo) |
> |---|---|---|
> | 2 | FALTA | 2 |
> | 3 | FALTA | 2 3 |
> | 2 | acerto | 2 3 |
> | 1 | FALTA | 2 3 1 |
> | 5 | FALTA | 3 1 5 |
> | 2 | FALTA | 1 5 2 |
> | 4 | FALTA | 5 2 4 |
> | 5 | acerto | 5 2 4 |
> | 3 | FALTA | 2 4 3 |
> | 2 | acerto | 2 4 3 |
> | 5 | FALTA | 4 3 5 |
> | 2 | FALTA | 3 5 2 |
>
> **LRU — 7 faltas**
>
> | Página | Resultado | Quadros (antigo → novo) |
> |---|---|---|
> | 2 | FALTA | 2 |
> | 3 | FALTA | 2 3 |
> | 2 | acerto | 3 2 |
> | 1 | FALTA | 3 2 1 |
> | 5 | FALTA | 2 1 5 |
> | 2 | acerto | 1 5 2 |
> | 4 | FALTA | 5 2 4 |
> | 5 | acerto | 2 4 5 |
> | 3 | FALTA | 4 5 3 |
> | 2 | FALTA | 5 3 2 |
> | 5 | acerto | 3 2 5 |
> | 2 | acerto | 3 5 2 |
>
> LRU explora a recência (a página 2 é reutilizada muitas vezes) e acerta mais.

### Exercício 11 — RISC-V Sv39

Quantos bits tem cada índice de tabela no Sv39? Quanto espaço virtual cobre? Quantos acessos à memória por falta de TLB (incluindo o dado)? Quanto uma tabela de nível 0 mapeia?

> [!success]- Gabarito e resolução
> Sv39: $39=9+9+9+12$: **3 índices de 9 bits** (512 entradas de 8 B por tabela de 4 KiB). Espaço virtual $=2^{39}=\mathbf{512}$ GiB. Falta de TLB: $3$ acessos de tabela $+1$ de dado $=\mathbf4$. Uma tabela de nível 0 mapeia $512\times4\ \text{KiB}=\mathbf{2}$ MiB.

### Exercício 12 — VIPT

Uma cache L1 de 64 KiB com 16 vias pode ser VIPT sem *aliasing* com páginas de 4 KiB? E com 8 vias?

> [!success]- Gabarito e resolução
> Condição: $\dfrac{\text{tamanho}}{\text{vias}}\le\text{página}$.
> - 16 vias: $64/16=4$ KiB $\le4$ KiB ✓ **sim**.
> - 8 vias: $64/8=8$ KiB $>4$ KiB ✗ — o índice usa bits do número de página virtual; exige coloração de páginas ou tratamento de aliases.

### Exercício 13 — Interleaving

Uma memória tem 8 bancos intercalados (palavras consecutivas em bancos consecutivos). Qual o ganho para acessos sequenciais? E para acessos com passo de 8 palavras?

> [!success]- Gabarito e resolução
> Sequenciais: bancos acessados em sequência → acessos **sobrepostos** (até $8\times$ a vazão, limitada pelo barramento).
> Passo $8$: o endereço $=8k$ cai sempre no banco $8k\bmod8=0$ → **todos no mesmo banco** → sem ganho (conflito de banco).

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **13/13**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: [[Exercícios Intermediário 5 - E-S e armazenamento]]
