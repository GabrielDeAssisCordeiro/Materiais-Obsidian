---
titulo: "Coerência de cache"
aliases:
  - "Cache coherence"
  - "MESI"
  - "Snooping"
  - "Diretório"
  - "Falso compartilhamento"
tags:
  - "arquiteturadecomputadores"
  - "cache"
  - "paralelismo"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Políticas de escrita]]"
  - "[[Tipos de faltas de cache]]"
  - "[[MOC 15 - Multiprocessadores e Paralelismo]]"
  - "[[False Sharing]]"
---

# Coerência de cache

## Definição
Em um sistema com vários núcleos, cada um com sua cache, **várias cópias** do mesmo bloco podem existir. **Coerência** garante que todos os núcleos vejam uma visão consistente **de cada endereço**: uma escrita se torna visível a todos, e as escritas ao mesmo endereço são vistas na mesma ordem.

> [!info] Coerência × consistência
> **Coerência**: um único endereço. **Consistência de memória**: a ordem relativa de acessos a **endereços diferentes** ([[MOC 15 - Multiprocessadores e Paralelismo]]).

## Como funciona
**Snooping:** todas as caches **monitoram** o barramento/interconexão; ao ver uma escrita em um bloco que possuem, **invalidam** (protocolo de invalidação) ou atualizam. **Diretório:** uma estrutura registra **quais caches** têm cada bloco e envia mensagens só a elas — escala para muitos núcleos.

**Protocolo MESI** (por linha):

| Estado | Significado |
|---|---|
| **M** (*Modified*) | Única cópia, **suja** (diferente da memória) |
| **E** (*Exclusive*) | Única cópia, limpa |
| **S** (*Shared*) | Possivelmente várias cópias, limpas |
| **I** (*Invalid*) | Sem dados válidos |

| Estado atual | Evento local | Próximo | Observação |
|---|---|---|---|
| I | leitura | E ou S | E se ninguém mais tem (BusRd) |
| I | escrita | M | BusRdX invalida as outras |
| E | escrita | M | silencioso (sem tráfego) |
| S | escrita | M | envia invalidação (BusUpgr) |
| M | outro lê | S | fornece o dado / write-back |
| M/E/S | outro escreve | I | — |

```mermaid
stateDiagram-v2
    [*] --> I
    I --> E: leitura (sem outros)
    I --> S: leitura (há outros)
    I --> M: escrita
    E --> M: escrita
    S --> M: escrita (invalida)
    M --> S: outro lê
    E --> S: outro lê
    S --> I: outro escreve
    E --> I: outro escreve
    M --> I: outro escreve
```
Variantes: **MOESI** (AMD), **MESIF** (Intel).

## Exemplo resolvido
Dois núcleos A e B; $X=5$ na memória.

| Passo | Operação | A | B | Transação |
|---|---|---|---|---|
| 1 | A lê X | E (5) | I | BusRd |
| 2 | B lê X | S (5) | S (5) | BusRd |
| 3 | A escreve X=7 | M (7) | I | BusUpgr (invalida B) |
| 4 | B lê X | S (7) | S (7) | BusRd; A fornece o dado (M→S) |
| 5 | B escreve X=9 | I | M (9) | BusUpgr (invalida A) |

**Falso compartilhamento:** duas threads incrementam `a[0]` e `a[1]` (variáveis diferentes, **mesma linha** de 64 B). Cada escrita invalida a linha na outra cache → a linha "pinga" entre os núcleos; cada transferência custa dezenas de ns (ordem de $50$–$100$ ns), contra $<1$ ns de um acesso local → lentidão de **centenas de vezes**. Correção: **alinhar/preencher** (*padding*) cada variável a $64$ B.

**Custo de diretório:** vetor de bits completo para $64$ núcleos e blocos de $64$ B $=64$ bits por bloco de $512$ bits → overhead $12{,}5\%$.

## Erros comuns
> [!warning] Cuidado
> - Confundir coerência com consistência.
> - Achar que write-through resolve coerência.
> - Ignorar o falso compartilhamento (dados diferentes na mesma linha).

## Dicas de prova
> [!question] Como cai
> Rastrear estados MESI para uma sequência de leituras/escritas de dois núcleos.

## Resumo
Invalidação via snooping/diretório mantém uma visão única por endereço; MESI rastreia M, E, S, I; falso compartilhamento prejudica desempenho.

## Veja também

- [[False Sharing]]

↩ [[MOC 11 - Memória Cache]] · Próximo: [[Otimizações de cache]]
