---
titulo: "Exemplo de tradução de endereço completa"
aliases:
  - "Tradução de endereço"
  - "Page walk Sv32"
  - "Exemplo de memória virtual"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
  - "exemplo"
  - "calculo"
  - "riscv"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Tabelas de páginas]]"
  - "[[TLB]]"
  - "[[Paginação - Arquitetura de Computadores]]"
  - "[[MOC 17 - Projetos Práticos - Arquitetura de Computadores]]"
---

# Exemplo de tradução de endereço completa

## Definição
Tradução passo a passo de um endereço virtual em RISC-V **Sv32** (2 níveis, páginas de 4 KiB), incluindo TLB, *page walk* e acesso ao dado.

## Como funciona
Divisão do VA de 32 bits: $\text{VPN}[1]$ (bits 31–22, 10 bits) $|$ $\text{VPN}[0]$ (bits 21–12, 10 bits) $|$ offset (bits 11–0).

```mermaid
flowchart TB
    VA["VA 0x00403A7C"] --> T{"TLB: VPN 0x403?"}
    T -- acerto --> PA["PA = PFN|offset"]
    T -- falta --> W1["Nível 1: lê PTE em raiz + VPN1×4"] --> W0["Nível 0: lê PTE em tabela + VPN0×4"] --> TL["Preenche a TLB"] --> PA
    PA --> M[("Acesso ao dado")]
```

## Exemplo resolvido
**VA** $=\text{0x00403A7C}$ ($\text{satp}$ aponta a raiz no quadro `0x80` → tabela em `0x80000`).

1. **Campos:** $\text{VPN}[1] = \text{VA}\gg22 = 1$; $\text{VPN}[0] = (\text{VA}\gg12)\,\&\,\text{0x3FF} = \text{0x403}\,\&\,\text{0x3FF} = 3$; offset $=\text{0xA7C}$ (VPN completa $=\text{0x403}$).
2. **TLB:** não há entrada para a VPN `0x403` → **falta de TLB**.
3. **Nível 1:** PTE em $\text{0x80000}+1\times4 = \text{0x80004}$ → conteúdo: V=1, R=W=X=0 (ponteiro) para a tabela de nível 0 no quadro `0x81` ⇒ base `0x81000`. *(1º acesso à memória)*
4. **Nível 0:** PTE em $\text{0x81000}+3\times4 = \text{0x8100C}$ → V=1, R=1, W=1, U=1, A=1, D=1, **PFN `0x1F2`**. *(2º acesso)*
5. **PA:** $\text{0x1F2}\times\text{0x1000}+\text{0xA7C} = \text{0x1F2A7C}$.
6. **Dado:** lê a memória em `0x1F2A7C` *(3º acesso)*; a TLB guarda $\text{0x403}\to\text{0x1F2}$ (com permissões e ASID).

| Cenário | Acessos à memória |
|---|---|
| Falta de TLB (acima) | 3 (2 de walk + 1 de dado) |
| Acerto na TLB (próximo acesso à mesma página) | 1 |
| Falta de TLB em x86-64 (4 níveis) | 5 |

**Se o PTE do passo 4 tivesse V=0:** exceção de falta de página → o SO traz a página do disco, atualiza o PTE e reexecuta a instrução ([[Falta de página e substituição de páginas]]).

**Verificação de permissão:** um `sw` em página com W=0 gera exceção de proteção, mesmo com V=1.

## Erros comuns
> [!warning] Cuidado
> - Indexar a tabela de nível 0 com VPN completa (use apenas $\text{VPN}[0]$).
> - Multiplicar o índice por 4 (tamanho do PTE do Sv32), não por 8.
> - Esquecer que cada nível é **um acesso** à memória.
> - Esquecer o offset na composição do PA.

## Dicas de prova
> [!question] Como cai
> Dado o VA e as tabelas, ache VPN[1], VPN[0], os endereços dos PTEs e o PA final; conte acessos à memória com e sem TLB.

## Resumo
VA → (VPN1, VPN0, offset) → 2 PTEs → PFN → PA; TLB reduz de 3 acessos para 1.

↩ [[MOC 12 - Memória Virtual]] · Próxima pasta: [[MOC 13 - Entrada e Saída]]
