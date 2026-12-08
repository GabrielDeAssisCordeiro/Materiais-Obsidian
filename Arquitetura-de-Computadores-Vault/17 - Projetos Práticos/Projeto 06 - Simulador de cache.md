---
titulo: "Projeto 06 - Simulador de cache"
aliases:
  - "Simulador de cache"
  - "Cache em Python"
tags:
  - "arquiteturadecomputadores"
  - "cache"
tipo: "projeto"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Exemplo de simulação de cache]]"
  - "[[AMAT e caches multinível]]"
  - "[[Políticas de escrita]]"
---

# Projeto 06 - Simulador de cache

> [!info] Ficha do projeto
> **Nível:** intermediário · **Tempo estimado:** 2 a 3 horas · **Ferramentas:** Python 3

## Objetivo
Implementar um simulador de **cache associativa por conjunto** (LRU ou FIFO, *write-back*, *write-allocate*), medir **taxa de acertos**, **AMAT** e **writebacks**, e verificar o efeito da **ordem de acesso**, da **associatividade** e do **tamanho do bloco**.

## Pré-requisitos
- Ler [[Conceitos básicos de cache]], [[Cache associativa por conjunto]], [[Políticas de substituição]], [[Políticas de escrita]] e [[AMAT e caches multinível]].
- Rever o rastreio manual em [[Exemplo de simulação de cache]].

## Passo a passo
1. Crie a classe `Cache` com parâmetros `tamanho`, `bloco`, `vias` e `politica`. Cada conjunto é um `OrderedDict {tag: sujo}` cuja ordem representa **LRU → MRU**.
2. No método `acessar`: calcule `bloco`, `idx = bloco % n_conj` e `tag = bloco // n_conj`. Se a tag existe: acerto (no LRU, mova-a para o fim; se for escrita, marque como suja). Senão: falta; se o conjunto está cheio, expulse o primeiro item (e conte um **writeback** se estava sujo); insira a nova tag (*write-allocate*).
3. Teste a trilha de 8 acessos do vault com 1, 2 e 8 vias e compare com a tabela de [[Exemplo de simulação de cache]].
4. Gere trilhas de **varredura de matriz** $64\times64$ de `int` (por linhas e por colunas) e meça faltas e AMAT com $t_{acerto}=1$ e penalidade de $100$ ciclos.
5. Varie o tamanho do bloco (16–128 B) na varredura por linhas.
6. Teste o *write-back*: 100 escritas na mesma palavra e depois acessos que forçam a expulsão da linha suja.

## Código completo
```python
"""Projeto 6 - Simulador de cache associativa por conjunto (LRU ou FIFO), write-back."""
from collections import OrderedDict

class Cache:
    def __init__(self, tamanho, bloco, vias, politica="LRU"):
        assert tamanho % (bloco * vias) == 0
        self.bloco, self.vias, self.politica = bloco, vias, politica
        self.n_conj = tamanho // (bloco * vias)
        # cada conjunto: OrderedDict {tag: sujo}; a ordem representa LRU -> MRU
        self.conj = [OrderedDict() for _ in range(self.n_conj)]
        self.acertos = self.faltas = self.writebacks = 0

    def acessar(self, endereco, escrita=False):
        num_bloco = endereco // self.bloco
        idx, tag = num_bloco % self.n_conj, num_bloco // self.n_conj
        s = self.conj[idx]
        if tag in s:
            self.acertos += 1
            if self.politica == "LRU":
                s.move_to_end(tag)           # marca como mais recente
            if escrita:
                s[tag] = True
            return True
        self.faltas += 1
        if len(s) == self.vias:
            _, sujo = s.popitem(last=False)  # expulsa o primeiro (LRU ou o mais antigo no FIFO)
            if sujo:
                self.writebacks += 1
        s[tag] = bool(escrita)               # write-allocate
        return False

    def taxa_acerto(self):
        total = self.acertos + self.faltas
        return self.acertos / total if total else 0.0

def amat(taxa_falta, t_acerto=1, penalidade=100):
    return t_acerto + taxa_falta * penalidade

def trilha_matriz(n, por_linhas=True, base=0, tam=4):
    """Enderecos de uma varredura de matriz n x n de inteiros (row-major)."""
    for a in range(n):
        for b in range(n):
            i, j = (a, b) if por_linhas else (b, a)
            yield base + (i * n + j) * tam

def rodar(trilha, **cfg):
    c = Cache(**cfg)
    for e in trilha:
        c.acessar(e)
    return c

if __name__ == "__main__":
    # 1) Trilha pequena do vault: 8 blocos de 16 B (128 B)
    tr = [0x000, 0x004, 0x010, 0x084, 0x008, 0x090, 0x000, 0x014]
    for vias in (1, 2, 8):
        c = rodar(tr, tamanho=128, bloco=16, vias=vias)
        print(f"{vias} via(s): acertos = {c.acertos}/8  ({100*c.taxa_acerto():.0f}%)")
    # 2) Varredura de matriz 64x64 de ints (16 KiB) em cache de 4 KiB, bloco de 64 B
    print()
    print("Matriz 64x64, cache 4 KiB, bloco 64 B")
    print(f"{'ordem':10s} {'vias':>4s} {'taxa de faltas':>15s} {'AMAT (ciclos)':>14s}")
    for nome, por_linhas in (("linhas", True), ("colunas", False)):
        for vias in (1, 4):
            c = rodar(trilha_matriz(64, por_linhas), tamanho=4096, bloco=64, vias=vias)
            m = c.faltas / (c.faltas + c.acertos)
            print(f"{nome:10s} {vias:4d} {100*m:14.2f}% {amat(m):14.2f}")
    # 3) Efeito do tamanho do bloco na varredura por linhas
    print()
    print("Tamanho do bloco x taxa de faltas (varredura por linhas, 4 vias)")
    for b in (16, 32, 64, 128):
        c = rodar(trilha_matriz(64, True), tamanho=4096, bloco=b, vias=4)
        print(f"bloco {b:3d} B -> faltas = {100*c.faltas/(c.faltas+c.acertos):.2f}%")
    # 4) Write-back: 100 escritas na mesma palavra
    c = Cache(tamanho=4096, bloco=64, vias=4)
    for _ in range(100):
        c.acessar(0x100, escrita=True)
    for k in range(1, 5):                       # forca a expulsao da linha suja
        c.acessar(0x100 + k * 4096 // 4 * 4, escrita=False)
    print()
    print(f"100 escritas na mesma palavra: faltas = {c.faltas}, writebacks = {c.writebacks}")
```

## Resultado esperado
Saída real da execução (conferida):
```text
1 via(s): acertos = 2/8  (25%)
2 via(s): acertos = 4/8  (50%)
8 via(s): acertos = 4/8  (50%)

Matriz 64x64, cache 4 KiB, bloco 64 B
ordem      vias  taxa de faltas  AMAT (ciclos)
linhas        1           6.25%           7.25
linhas        4           6.25%           7.25
colunas       1         100.00%         101.00
colunas       4         100.00%         101.00

Tamanho do bloco x taxa de faltas (varredura por linhas, 4 vias)
bloco  16 B -> faltas = 25.00%
bloco  32 B -> faltas = 12.50%
bloco  64 B -> faltas = 6.25%
bloco 128 B -> faltas = 3.12%

100 escritas na mesma palavra: faltas = 5, writebacks = 1
```

**Como interpretar:**
- Trilha de 8 acessos: $25\%$ (direta), $50\%$ (2 vias e totalmente associativa) — igual ao rastreio manual.
- **Linhas × colunas:** por linhas, $1$ falta a cada $16$ `int`s ($64$ B / $4$ B) $=6{,}25\%$ → AMAT $=1+0{,}0625\times100=7{,}25$. Por colunas, o passo é $256$ B: cada acesso cai em **outra linha** e as $64$ linhas de uma coluna disputam poucos conjuntos → **$100\%$ de faltas** (conflito/capacidade), AMAT $\approx101$ — $14\times$ pior, só pela ordem dos laços ([[Princípio da localidade]]).
- **Bloco:** dobrar o bloco **divide** as faltas compulsórias da varredura sequencial ($25\to12{,}5\to6{,}25\to3{,}12\%$) — localidade espacial.
- **Write-back:** 100 escritas geram **1** escrita na memória (na expulsão), contra 100 do *write-through*.

## Desafio extra
- Inclua uma segunda cache (**L2**) e calcule o AMAT de dois níveis ([[AMAT e caches multinível]]).
- Classifique as faltas em **compulsórias, de capacidade e de conflito** (compare com a cache totalmente associativa de mesma capacidade).
- Implemente **pseudo-LRU em árvore** e a política **aleatória**; compare com LRU.
- Aplique **tiling** à multiplicação de matrizes (gere a trilha) e meça a redução de faltas ([[Otimizações de cache]]).
- Leia uma trilha real (por exemplo, gerada por `valgrind --tool=lackey --trace-mem=yes`) e simule uma L1 de 32 KiB, 8 vias, 64 B.

## Conceitos relacionados
[[Conceitos básicos de cache]] · [[Cache de mapeamento direto]] · [[Cache associativa por conjunto]] · [[Tipos de faltas de cache]] · [[Políticas de substituição]] · [[Políticas de escrita]] · [[AMAT e caches multinível]] · [[Princípio da localidade]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 07 - Simulador de memória virtual com TLB]]
