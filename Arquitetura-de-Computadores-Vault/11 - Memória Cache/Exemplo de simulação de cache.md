---
titulo: "Exemplo de simulação de cache"
aliases:
  - "Simulação de cache"
  - "Traço de acessos"
  - "Simulador de cache em Python"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "exemplo"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Cache de mapeamento direto]]"
  - "[[Cache associativa por conjunto]]"
  - "[[Políticas de substituição]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
---

# Exemplo de simulação de cache

## Definição
Rastreio manual (e em código) de uma sequência de acessos, indicando **acerto/falta** e o **conteúdo da cache**, para comparar organizações.

## Como funciona
Para cada endereço: $\text{bloco}=\lfloor\text{end}/\text{tam\_bloco}\rfloor$; $\text{conjunto}=\text{bloco}\bmod\text{conjuntos}$; $\text{tag}=\lfloor\text{bloco}/\text{conjuntos}\rfloor$. Procure a tag no conjunto; se faltar e o conjunto estiver cheio, expulse o LRU.

## Exemplo resolvido
**A) Sequência de blocos** $0,8,0,6,8$ em cache de **4 blocos**:

| Acesso | Direta (índice = bloco mod 4) | 2 vias (2 conjuntos, LRU) | Totalmente assoc. (LRU) |
|---|---|---|---|
| 0 | falta — [0] | falta — S0:[0] | falta — [0] |
| 8 | falta — [8] (expulsa 0) | falta — S0:[0,8] | falta — [0,8] |
| 0 | falta — [0] (expulsa 8) | **acerto** — S0:[8,0] | **acerto** — [8,0] |
| 6 | falta — idx2:[6] | falta — S0:[0,6] (expulsa 8) | falta — [8,0,6] |
| 8 | falta — idx0:[8] | falta — S0:[6,8] (expulsa 0) | **acerto** — [0,6,8] |
| **Faltas** | **5** | **4** | **3** |

**B) Endereços em bytes:** cache direta com $8$ blocos de $16$ B ($128$ B): offset 4 bits, índice 3 bits.

| Endereço | Tag | Índice | Offset | Resultado |
|---|---|---|---|---|
| `0x000` | 0 | 0 | 0 | falta |
| `0x004` | 0 | 0 | 4 | **acerto** (mesmo bloco) |
| `0x010` | 0 | 1 | 0 | falta |
| `0x084` | 1 | 0 | 4 | falta (conflito com `0x000`) |
| `0x008` | 0 | 0 | 8 | falta (conflito) |
| `0x090` | 1 | 1 | 0 | falta |
| `0x000` | 0 | 0 | 0 | **acerto** |
| `0x014` | 0 | 1 | 4 | falta (a linha 1 tem tag 1) |

Taxa de acertos $=2/8 = 25\%$. Com **2 vias** (mesma capacidade, 4 conjuntos): $4/8=50\%$. Com associatividade total: $4/8$ também (todas as faltas restantes são compulsórias: 4 blocos distintos).

**C) Código (Python) — `cache_sim.py`:**
```python
def simular(enderecos, n_blocos, vias, tam_bloco):
    n_conj = n_blocos // vias
    conjuntos = [[] for _ in range(n_conj)]   # cada conjunto: tags (LRU -> MRU)
    resultado = []
    for end in enderecos:
        bloco = end // tam_bloco
        conj, tag = bloco % n_conj, bloco // n_conj
        s = conjuntos[conj]
        if tag in s:
            s.remove(tag); s.append(tag); resultado.append("H")
        else:
            if len(s) == vias:
                s.pop(0)                       # expulsa o LRU
            s.append(tag); resultado.append("M")
    return resultado

seq = [0x000, 0x004, 0x010, 0x084, 0x008, 0x090, 0x000, 0x014]
print(simular(seq, 8, 1, 16))   # ['M','H','M','M','M','M','H','M'] -> 2 acertos
print(simular(seq, 8, 2, 16))   # ['M','H','M','M','H','M','H','H'] -> 4 acertos
```
(Executado e conferido; reaproveitado no projeto de simulação de cache — [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]].)

## Erros comuns
> [!warning] Cuidado
> - Esquecer de atualizar a ordem LRU em um **acerto**.
> - Usar o endereço em bytes como número do bloco (divida pelo tamanho do bloco).
> - Contar o segundo acesso ao mesmo bloco como falta (**localidade espacial** o torna acerto).

## Dicas de prova
> [!question] Como cai
> Dado um traço e uma organização, monte a tabela acima e informe a taxa de acertos; compare organizações.

## Resumo
Divida o endereço em bloco/conjunto/tag, rastreie o conteúdo e o LRU; mais associatividade reduz conflitos, mas as compulsórias permanecem.

↩ [[MOC 11 - Memória Cache]] · Próxima pasta: [[MOC 12 - Memória Virtual]]
