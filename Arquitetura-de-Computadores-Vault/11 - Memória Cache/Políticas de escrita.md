---
titulo: "Políticas de escrita"
aliases:
  - "Write-through"
  - "Write-back"
  - "Write-allocate"
  - "No-write-allocate"
  - "Write buffer"
  - "Bit sujo"
tags:
  - "arquiteturadecomputadores"
  - "cache"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Conceitos básicos de cache]]"
  - "[[Coerência de cache]]"
  - "[[AMAT e caches multinível]]"
---

# Políticas de escrita

## Definição
Como tratar **escritas** para manter cache e memória consistentes:
- **Write-through**: toda escrita atualiza a cache **e** o nível inferior.
- **Write-back**: escreve só na cache e marca a linha como **suja** (*dirty*); o bloco vai à memória apenas quando for **expulso**.

Em **falta de escrita**:
- **Write-allocate**: traz o bloco para a cache e depois escreve.
- **No-write-allocate**: escreve direto no nível inferior, sem alocar.
Combinações usuais: write-back + write-allocate; write-through + no-write-allocate.

## Como funciona
| | Write-through | Write-back |
|---|---|---|
| Tráfego para memória | Alto (cada escrita) | Baixo (só blocos sujos expulsos) |
| Consistência com memória | Sempre | Só após a expulsão |
| Complexidade | Simples (**write buffer**) | Bit sujo, escrita de blocos |
| Uso | L1 em alguns projetos, sistemas simples | Maioria das caches atuais |

**Write buffer:** fila entre a cache e a memória; a CPU não espera a escrita terminar (a menos que o buffer encha).

```mermaid
flowchart LR
    CPU -- escrita --> C["Cache"]
    C -- write-through: imediato --> WB["Write buffer"] --> MEM[(Memória)]
    C -- write-back: ao expulsar linha suja --> MEM
```

## Exemplo resolvido
Laço que escreve $100$ vezes na **mesma** palavra (já na cache):
- Write-through: $100$ escritas na memória.
- Write-back: $1$ escrita (quando a linha for expulsa) — $100\times$ menos tráfego.

**Expulsão:** linha suja de $64$ B expulsa → escreve $64$ B na memória; linha limpa é só descartada. Se $40\%$ das expulsões são de linhas sujas, o tráfego de escrita é $0{,}4\times$ o das expulsões totais.

## Erros comuns
> [!warning] Cuidado
> - Esquecer de escrever a linha suja antes de substituí-la (perda de dados).
> - Achar que write-through elimina problemas de coerência em multiprocessadores: não elimina ([[Coerência de cache]]).
> - Confundir política de escrita (hit) com política de alocação (miss).

## Dicas de prova
> [!question] Como cai
> Comparar tráfego de memória de write-through × write-back para uma sequência de escritas.

## Resumo
Write-through: simples, tráfego alto. Write-back: bit sujo, tráfego baixo. Write-allocate traz o bloco na falta de escrita.

↩ [[MOC 11 - Memória Cache]] · Próximo: [[AMAT e caches multinível]]
