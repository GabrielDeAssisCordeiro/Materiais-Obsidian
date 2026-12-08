---
titulo: "Proteção e compartilhamento de memória"
aliases:
  - "Proteção de memória"
  - "Copy-on-write"
  - "NX"
  - "W^X"
  - "Páginas compartilhadas"
  - "Guard page"
tags:
  - "arquiteturadecomputadores"
  - "memoria-virtual"
  - "seguranca"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Tabelas de páginas]]"
  - "[[Falta de página e substituição de páginas]]"
  - "[[Conceito de memória virtual]]"
---

# Proteção e compartilhamento de memória

## Definição
A MMU verifica **a cada acesso** os bits de permissão do PTE (**R, W, X, U**). Violações geram exceção. O mesmo mecanismo permite **compartilhar** páginas entre processos de forma controlada.

## Como funciona
- **Usuário × kernel**: o bit **U** impede que código de usuário acesse páginas do kernel.
- **W^X**: uma página é gravável **ou** executável, nunca ambos; o bit **NX** (x86) / ausência de X (RISC-V) impede executar dados → bloqueia injeção de código.
- **Compartilhamento**: vários processos mapeiam o **mesmo quadro físico** (bibliotecas, memória compartilhada) com permissões próprias.
- **Copy-on-write (COW)**: no `fork`, pai e filho compartilham páginas **somente leitura**; a primeira escrita gera falta de proteção e o SO **copia** a página.
- **ASLR**: randomiza a base de pilha, heap e bibliotecas para dificultar exploração.
- **Páginas de guarda**: páginas inacessíveis ao redor da pilha detectam estouro.
- **Bits A e D**: o hardware marca páginas acessadas/sujas, usados pela substituição e pelo *write-back* ao swap.

```mermaid
flowchart LR
    P1["Processo A\nVPN 5 (R)"] --> Q[("Quadro físico 0x2A")]
    P2["Processo B\nVPN 9 (R)"] --> Q
    P2 -- escreve --> F["falta de proteção"] --> C["SO copia o quadro\ne mapeia R/W para B"]
```

## Exemplo resolvido
`fork()` de um processo com $1$ GiB residente: sem COW, copiar $1$ GiB. Com COW, só se copiam as páginas que **alguém escreve**. Se o filho escreve $10$ MiB: $10\times2^{20}/4\,096 = 2\,560$ páginas copiadas ($\approx0{,}98\%$ do total).

**Violação:** código tenta escrever em uma página `R-X` (código): PTE com W=0 → exceção (RISC-V: *store page fault*, `mcause` = 15); o SO encerra o processo (*segmentation fault*).

## Erros comuns
> [!warning] Cuidado
> - Achar que ASLR impede qualquer ataque: só dificulta.
> - Esquecer que COW depende da exceção de proteção para disparar a cópia.
> - Deixar páginas `RWX`: abre a porta à execução de dados injetados.

## Dicas de prova
> [!question] Como cai
> "Como o `fork` é eficiente?" → COW. "Como evitar execução de dados?" → W^X/NX.

## Resumo
Permissões por página (R/W/X/U), compartilhamento controlado, COW, W^X e ASLR dão isolamento e eficiência.

↩ [[MOC 12 - Memória Virtual]] · Próximo: [[Exemplo de tradução de endereço completa]]
