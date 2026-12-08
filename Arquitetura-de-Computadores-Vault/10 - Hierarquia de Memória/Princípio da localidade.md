---
titulo: "Princípio da localidade"
aliases:
  - "Localidade temporal"
  - "Localidade espacial"
  - "Locality of reference"
tags:
  - "arquiteturadecomputadores"
  - "memoria"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-22"
relacionados:
  - "[[Hierarquia de memória]]"
  - "[[Conceitos básicos de cache]]"
  - "[[Otimizações de cache]]"
  - "[[Cache e Localidade de Dados]]"
---

# Princípio da localidade

## Definição
Programas tendem a reutilizar **dados e instruções recentes** e a acessar **endereços próximos**.
- **Localidade temporal**: um item acessado agora provavelmente será acessado de novo em breve (variáveis de laço, instruções de um laço).
- **Localidade espacial**: itens próximos a um item acessado tendem a ser acessados em seguida (vetores, instruções sequenciais).

## Como funciona
- **Temporal** → manter o item em um nível mais rápido (cache).
- **Espacial** → trazer **blocos** (linhas) inteiros em vez de uma palavra.

```mermaid
flowchart LR
    T["Temporal: repetição"] --> C["Manter em cache"]
    S["Espacial: vizinhança"] --> B["Buscar blocos"]
```

Exemplo em C (matriz em **ordem de linha**, *row-major*):
```c
int A[1024][1024];
// (a) por linhas — boa localidade espacial
for (i = 0; i < 1024; i++) for (j = 0; j < 1024; j++) soma += A[i][j];
// (b) por colunas — má localidade espacial
for (j = 0; j < 1024; j++) for (i = 0; i < 1024; i++) soma += A[i][j];
```

## Exemplo resolvido
`int` de 4 B; bloco de cache de 64 B → $64/4 = 16$ inteiros por bloco; elementos consecutivos de uma linha ficam no mesmo bloco.

- (a) Varredura por linhas: 1 falta (compulsória) por bloco → taxa de faltas $= 1/16 = 6{,}25\%$.
- (b) Varredura por colunas: o passo entre acessos consecutivos é $1024\times4 = 4\,096$ B → cada acesso cai em **outro bloco**; se a coluna não cabe na cache, a taxa de faltas se aproxima de $100\%$ → até $16\times$ mais faltas que (a).

Código: as instruções de um laço têm alta localidade temporal e espacial (instruções sequenciais) → caches de instruções têm taxas de acerto muito altas.

## Erros comuns
> [!warning] Cuidado
> - Esquecer a ordem de armazenamento: C é *row-major*; Fortran e MATLAB são *column-major*.
> - Achar que localidade é propriedade do hardware: é do **programa**; o hardware a explora.
> - Confundir temporal com espacial.

## Dicas de prova
> [!question] Como cai
> Classificar um acesso como localidade temporal/espacial e indicar qual ordem de laço é melhor.

## Resumo
Temporal = reutilização; espacial = vizinhança. Caches exploram a primeira mantendo itens e a segunda trazendo blocos.

## Veja também

- [[Cache e Localidade de Dados]]

↩ [[MOC 10 - Hierarquia de Memória]] · Próximo: [[SRAM e DRAM]]
