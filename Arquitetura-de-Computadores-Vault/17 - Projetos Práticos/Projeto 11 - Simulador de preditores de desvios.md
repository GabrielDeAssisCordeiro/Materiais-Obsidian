---
titulo: "Projeto 11 (extra) - Simulador de preditores de desvios"
aliases:
  - "Preditor de desvios"
  - "Branch predictor"
  - "gshare em Python"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Predição de desvios]]"
  - "[[Hazards de controle]]"
  - "[[Execução especulativa]]"
---

# Projeto 11 (extra) - Simulador de preditores de desvios

> [!info] Ficha do projeto
> **Nível:** avançado · **Tempo estimado:** 2 a 3 horas · **Ferramentas:** Python 3

## Objetivo
Comparar **preditores de 1 bit, 2 bits e gshare** em trilhas de desvios (laço, alternado, aleatório) e converter a **acurácia em CPI** para um pipeline com penalidade de 15 ciclos.

## Pré-requisitos
- Ler [[Hazards de controle]], [[Predição de desvios]] e [[Execução especulativa]].

## Passo a passo
1. Implemente `Um_bit` (último resultado), `Dois_bits` (contador saturante 0–3; prevê tomado se $\ge2$) e `Gshare` (índice $=PC\oplus\text{histórico global}$ em uma tabela de contadores de 2 bits).
2. Crie trilhas: **laço** com 9 desvios tomados e 1 não-tomado, **alternado** T,N,T,N, e **aleatórios** com 90% e 50% de tomados.
3. `avaliar` percorre a trilha: prevê, compara, **atualiza** o preditor e o **histórico global**.
4. Compare as taxas de acerto e converta em CPI: $CPI=1+f_{desvios}\times(1-a)\times\text{penalidade}$ (aqui $0{,}20$ e $15$).
5. Explique os resultados (ver abaixo).

## Código completo
```python
"""Projeto 11 (extra) - Simulador de preditores de desvios: 1 bit, 2 bits e gshare."""
import random

class Um_bit:
    def __init__(self): self.estado = {}
    def prever(self, pc, hist): return self.estado.get(pc, 0) == 1
    def atualizar(self, pc, hist, tomado): self.estado[pc] = int(tomado)

class Dois_bits:
    def __init__(self): self.c = {}                     # contador saturante 0..3
    def prever(self, pc, hist): return self.c.get(pc, 1) >= 2
    def atualizar(self, pc, hist, tomado):
        v = self.c.get(pc, 1)
        self.c[pc] = min(3, v + 1) if tomado else max(0, v - 1)

class Gshare:
    def __init__(self, bits_hist=4):
        self.m, self.c = (1 << bits_hist) - 1, {}
    def _idx(self, pc, hist): return (pc ^ hist) & self.m
    def prever(self, pc, hist): return self.c.get(self._idx(pc, hist), 1) >= 2
    def atualizar(self, pc, hist, tomado):
        i = self._idx(pc, hist)
        v = self.c.get(i, 1)
        self.c[i] = min(3, v + 1) if tomado else max(0, v - 1)

def avaliar(preditor, trilha, bits_hist=4):
    """trilha: lista de (pc, tomado). Retorna a taxa de acerto."""
    hist, acertos = 0, 0
    for pc, tomado in trilha:
        acertos += preditor.prever(pc, hist) == tomado
        preditor.atualizar(pc, hist, tomado)
        hist = ((hist << 1) | int(tomado)) & ((1 << bits_hist) - 1)
    return acertos / len(trilha)

def laco(n_iter, repeticoes, pc=0x40):          # n_iter-1 tomados e 1 nao-tomado, repetido
    return [(pc, i < n_iter - 1) for _ in range(repeticoes) for i in range(n_iter)]

def alternado(n, pc=0x80):
    return [(pc, i % 2 == 0) for i in range(n)]

def aleatorio(n, p, pc=0xC0, semente=1):
    rng = random.Random(semente)
    return [(pc, rng.random() < p) for _ in range(n)]

if __name__ == "__main__":
    trilhas = {
        "laco de 10 (9T,1N)":   laco(10, 200),
        "alternado T,N,T,N":    alternado(2000),
        "aleatorio (90% T)":    aleatorio(2000, 0.90),
        "aleatorio (50% T)":    aleatorio(2000, 0.50),
    }
    print(f"{'trilha':22s} {'1 bit':>7s} {'2 bits':>7s} {'gshare(4)':>10s}")
    for nome, tr in trilhas.items():
        r = [avaliar(P(), tr) for P in (Um_bit, Dois_bits, Gshare)]
        print(f"{nome:22s} " + " ".join(f"{100*x:6.1f}%" for x in r[:2]) + f" {100*r[2]:9.1f}%")
    # custo em CPI: 20% de desvios, penalidade de 15 ciclos
    print("\nCPI = 1 + 0,20 x (1 - acerto) x 15, para o laco de 10:")
    for nome, P in (("1 bit", Um_bit), ("2 bits", Dois_bits), ("gshare(4)", Gshare)):
        a = avaliar(P(), trilhas["laco de 10 (9T,1N)"])
        print(f"  {nome:10s} acerto {100*a:5.1f}% -> CPI = {1 + 0.20*(1-a)*15:.2f}")
```

## Resultado esperado
Saída real da execução (conferida):
```text
trilha                   1 bit  2 bits  gshare(4)
laco de 10 (9T,1N)       80.0%   90.0%      89.6%
alternado T,N,T,N         0.0%    0.0%      99.9%
aleatorio (90% T)        82.3%   89.1%      88.2%
aleatorio (50% T)        51.3%   50.6%      50.4%

CPI = 1 + 0,20 x (1 - acerto) x 15, para o laco de 10:
  1 bit      acerto  80.0% -> CPI = 1.60
  2 bits     acerto  90.0% -> CPI = 1.30
  gshare(4)  acerto  89.6% -> CPI = 1.31
```

**Como interpretar:** no laço, $1$ bit acerta $80\%$ (erra na entrada **e** na saída) e $2$ bits $90\%$ (erra só na saída) — igual a [[Predição de desvios]]. No padrão **alternado**, os contadores de 1 e 2 bits ficam **sempre errados** (0%), enquanto o **gshare** aprende a correlação com o histórico ($\approx100\%$). Em desvios **aleatórios a 50%** nada funciona (≈50%). O gshare de 4 bits não "enxerga" o fim de um laço de 10 iterações (precisa de histórico $\ge 9$–$10$ bits).

## Desafio extra
- Varie o **histórico do gshare** (4, 8, 10, 12 bits) no laço de 10: com 10–12 bits o acerto chega a $\approx99\%$; com 8 bits cai a $\approx79\%$ — explique (aliasing e treinamento).
- Implemente um preditor **local** (histórico por desvio) e um **torneio** que escolhe entre dois preditores.
- Adicione uma **BTB** para prever o **alvo** e meça o acerto de alvo.
- Integre o preditor ao **Projeto 08** (só aplique a penalidade em erros).
- Gere trilhas reais com o emulador do Projeto 09 e compare.

## Conceitos relacionados
[[Hazards de controle]] · [[Predição de desvios]] · [[Execução especulativa]] · [[Desempenho do pipeline]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Fim da trilha de projetos — volte ao MOC e escolha o próximo desafio
