---
titulo: "Projeto 07 - Simulador de memória virtual com TLB"
aliases:
  - "Paginação e TLB"
  - "Simulador de memória virtual"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Paginação - Arquitetura de Computadores]]"
  - "[[TLB]]"
  - "[[Falta de página e substituição de páginas]]"
---

# Projeto 07 - Simulador de memória virtual com TLB

> [!info] Ficha do projeto
> **Nível:** avançado · **Tempo estimado:** 3 a 4 horas · **Ferramentas:** Python 3

## Objetivo
Simular a **tradução de endereços virtuais** com tabela de páginas, **TLB** (LRU) e memória física limitada com **substituição de páginas** (FIFO ou LRU), contando acertos/faltas de TLB, **faltas de página** e o **tempo efetivo de acesso (EAT)**.

## Pré-requisitos
- Ler [[Paginação - Arquitetura de Computadores]], [[Tabelas de páginas]], [[TLB]] e [[Falta de página e substituição de páginas]].
- Rever [[Exemplo de tradução de endereço completa]].

## Passo a passo
1. Defina `TAM_PAGINA = 4096` (offset de 12 bits). Separe o VA em `vpn = va // 4096` e `offset = va % 4096`.
2. Estruturas: `tabela {VPN → quadro}` (páginas residentes), `quadros` (ordem de uso → política de substituição) e `tlb` (`OrderedDict`, LRU).
3. `traduzir(va)`: (a) consulte a TLB; (b) em falta de TLB, consulte a tabela; (c) se a página não está residente, ocorre **falta de página**: obtenha um quadro livre ou **escolha a vítima**, remova seu mapeamento da tabela **e da TLB**; (d) atualize a TLB e calcule `PA = quadro × 4096 + offset`.
4. Execute a trilha de 9 endereços (3 quadros, TLB de 2 entradas) e acompanhe a coluna *evento*.
5. Calcule o **EAT** com a fórmula do vault para $h=0{,}99$; $0{,}90$ e sem TLB.
6. Reproduza a sequência clássica de páginas com 3 quadros e compare **FIFO** × **LRU**.

## Código completo
```python
"""Projeto 7 - Simulador de memoria virtual: tabela de paginas, TLB e substituicao de paginas."""
from collections import OrderedDict

TAM_PAGINA = 4096                     # 4 KiB -> offset de 12 bits

class MemoriaVirtual:
    def __init__(self, n_quadros, n_tlb, politica="LRU"):
        self.n_quadros, self.n_tlb, self.politica = n_quadros, n_tlb, politica
        self.tabela = {}              # VPN -> quadro (apenas paginas residentes)
        self.quadros = OrderedDict()  # quadro_ocupado: VPN (ordem LRU->MRU ou FIFO)
        self.tlb = OrderedDict()      # VPN -> quadro (LRU)
        self.tlb_acertos = self.tlb_faltas = self.faltas_pagina = 0

    def _quadro_livre(self):
        for q in range(self.n_quadros):
            if q not in self.quadros:
                return q
        # sem quadro livre: escolhe a vitima (primeiro da ordem) e remove o mapeamento
        q, vpn_vitima = next(iter(self.quadros.items()))
        del self.quadros[q]
        del self.tabela[vpn_vitima]
        self.tlb.pop(vpn_vitima, None)  # invalida a entrada da TLB
        return q

    def traduzir(self, va):
        vpn, offset = va // TAM_PAGINA, va % TAM_PAGINA
        evento = []
        if vpn in self.tlb:
            self.tlb_acertos += 1
            self.tlb.move_to_end(vpn)
            q = self.tlb[vpn]
            evento.append("TLB acerto")
        else:
            self.tlb_faltas += 1
            evento.append("TLB falta")
            if vpn not in self.tabela:                 # falta de pagina
                self.faltas_pagina += 1
                q = self._quadro_livre()
                self.tabela[vpn] = q
                self.quadros[q] = vpn
                evento.append("FALTA DE PAGINA")
            q = self.tabela[vpn]
            self.tlb[vpn] = q
            if len(self.tlb) > self.n_tlb:
                self.tlb.popitem(last=False)
        if self.politica == "LRU" and q in self.quadros:
            self.quadros.move_to_end(q)               # marca o quadro como recente
        return vpn, offset, q * TAM_PAGINA + offset, ", ".join(evento)

def eat(h_tlb, t_tlb, t_mem, niveis):
    """Tempo efetivo de acesso (ns) com tabela de 'niveis' niveis."""
    return h_tlb * (t_tlb + t_mem) + (1 - h_tlb) * (t_tlb + niveis * t_mem + t_mem)

if __name__ == "__main__":
    mv = MemoriaVirtual(n_quadros=3, n_tlb=2, politica="LRU")
    trilha = [0x00403A7C, 0x00403A80, 0x00001000, 0x00002FFC, 0x00403000,
              0x00005008, 0x00001004, 0x00002000, 0x00403A7C]
    print(f"{'VA':>10s}  {'VPN':>6s} {'off':>5s}  {'PA':>8s}  evento")
    for va in trilha:
        vpn, off, pa, ev = mv.traduzir(va)
        print(f"{va:#010x}  {vpn:#06x} {off:#05x}  {pa:#08x}  {ev}")
    n = len(trilha)
    print(f"\nTLB: {mv.tlb_acertos} acertos / {mv.tlb_faltas} faltas | faltas de pagina: {mv.faltas_pagina} de {n} acessos")
    print("\nEAT com tabela de 2 niveis (t_tlb = 1 ns, t_mem = 100 ns):")
    for h in (0.99, 0.90, 0.0):
        print(f"  h = {h:4.2f} -> {eat(h, 1, 100, 2):6.1f} ns")
    print("\nFIFO x LRU (sequencia classica, 3 quadros): faltas de pagina")
    seq = [7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1]
    for pol in ("FIFO", "LRU"):
        m = MemoriaVirtual(n_quadros=3, n_tlb=1, politica=pol)
        for p in seq:
            m.traduzir(p * TAM_PAGINA)
        print(f"  {pol}: {m.faltas_pagina}")
```

## Resultado esperado
Saída real da execução (conferida):
```text
        VA     VPN   off        PA  evento
0x00403a7c  0x0403 0xa7c  0x000a7c  TLB falta, FALTA DE PAGINA
0x00403a80  0x0403 0xa80  0x000a80  TLB acerto
0x00001000  0x0001 0x000  0x001000  TLB falta, FALTA DE PAGINA
0x00002ffc  0x0002 0xffc  0x002ffc  TLB falta, FALTA DE PAGINA
0x00403000  0x0403 0x000  0x000000  TLB falta
0x00005008  0x0005 0x008  0x001008  TLB falta, FALTA DE PAGINA
0x00001004  0x0001 0x004  0x002004  TLB falta, FALTA DE PAGINA
0x00002000  0x0002 0x000  0x000000  TLB falta, FALTA DE PAGINA
0x00403a7c  0x0403 0xa7c  0x001a7c  TLB falta, FALTA DE PAGINA

TLB: 1 acertos / 8 faltas | faltas de pagina: 7 de 9 acessos

EAT com tabela de 2 niveis (t_tlb = 1 ns, t_mem = 100 ns):
  h = 0.99 ->  103.0 ns
  h = 0.90 ->  121.0 ns
  h = 0.00 ->  301.0 ns

FIFO x LRU (sequencia classica, 3 quadros): faltas de pagina
  FIFO: 15
  LRU: 12
```

**Como interpretar:** o primeiro acesso a `0x403` causa falta de TLB **e** de página; o segundo (mesma página) acerta a TLB. A TLB de 2 entradas é pequena: ao voltar a `0x403` (5º acesso) ocorre falta de TLB **sem** falta de página (a página ainda está na memória). Com 3 quadros, páginas são expulsas e **a entrada correspondente da TLB é invalidada**. EAT: $103{,}0$ ns ($h=99\%$), $121{,}0$ ns ($90\%$), $301$ ns (sem TLB, tabela de 2 níveis) — igual a [[TLB]]. FIFO $=15$ faltas e LRU $=12$ ([[Falta de página e substituição de páginas]]).

## Desafio extra
- Troque a tabela plana por uma **tabela de 2 níveis (Sv32)**, contando os acessos à memória do *page walk* ([[Exemplo de tradução de endereço completa]]).
- Implemente **Clock (segunda chance)** com bit de referência e o algoritmo **ótimo (Belady)**; compare as faltas.
- Reproduza a **anomalia de Belady** com FIFO (`1 2 3 4 1 2 5 1 2 3 4 5`: 9 faltas com 3 quadros, 10 com 4).
- Adicione **bits de permissão (R/W/X)** e gere exceção em violação; inclua **bit sujo** e conte escritas ao disco.
- Meça a **taxa de thrashing**: varie o número de quadros e o *working set* do programa sintético.

## Conceitos relacionados
[[Conceito de memória virtual]] · [[Paginação - Arquitetura de Computadores]] · [[Tabelas de páginas]] · [[TLB]] · [[Falta de página e substituição de páginas]] · [[Políticas de substituição]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 08 - Simulador de pipeline e hazards]]
