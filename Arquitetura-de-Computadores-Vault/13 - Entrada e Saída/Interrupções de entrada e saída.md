---
titulo: "Interrupções de entrada e saída"
aliases:
  - "IRQ"
  - "Vetor de interrupção"
  - "PLIC"
  - "APIC"
  - "Interrupt coalescing"
  - "NAPI"
  - "ISR"
  - "Interrupções de E/S"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Exceções e interrupções no processador]]"
  - "[[Entrada e saída programada e polling]]"
  - "[[DMA]]"
  - "[[Interrupções]]"
---

# Interrupções de entrada e saída

## Definição
O **dispositivo avisa** a CPU (sinal de interrupção, IRQ) quando precisa de atenção. A CPU interrompe o programa, executa a **rotina de tratamento (ISR)** e retoma. O mecanismo na CPU está detalhado em [[Exceções e interrupções no processador]].

## Como funciona
Etapas:
1. Dispositivo ativa a IRQ → o **controlador de interrupções** (PLIC em RISC-V; APIC em x86) escolhe a de maior **prioridade**.
2. A CPU conclui a instrução, salva o PC, entra no modo privilegiado e **salta ao vetor** da ISR.
3. A ISR salva registradores, atende o dispositivo (lê/escreve registradores) e **reconhece** a interrupção.
4. Retorna (`mret`/`iret`) e o programa continua.

- **Máscara**: permite desabilitar interrupções (seções críticas).
- **Prioridades e aninhamento**: interrupções mais urgentes interrompem as menos urgentes.
- **Metades** (*top/bottom half*): a ISR faz o mínimo e adia o resto.
- **MSI/MSI-X**: o dispositivo PCIe sinaliza com **escrita na memória**, sem linhas dedicadas.
- **Coalescência** / **NAPI**: agrupa várias ocorrências em uma interrupção (ou alterna para polling sob carga alta).

```mermaid
sequenceDiagram
    participant D as Dispositivo
    participant IC as Controlador de interrupções
    participant C as CPU
    D->>IC: IRQ
    IC->>C: interrupção + número do vetor
    C->>C: salva PC, vai à ISR
    C->>D: atende (lê dados, limpa a causa)
    C->>C: retorna ao programa
```

## Exemplo resolvido
CPU de $500$ MHz; cada interrupção custa $500$ ciclos (entrada, ISR e retorno).

- **Mouse** (só quando se move): desprezível.
- **Disco** a $4$ MB/s, 16 B por interrupção: $250\,000$ int/s $\times500 = 1{,}25\times10^{8}$ ciclos/s → **$25\%$ da CPU** — pior que polling ($20\%$) para um dispositivo **sempre ocupado**.

**Rede de 10 Gb/s** com pacotes de 1 500 B: $10^{10}/(1500\times8) = 833\,333$ pacotes/s. Se cada interrupção custa $2\ \mu s$: $833\,333\times2\ \mu s = 1{,}67$ s por segundo → **167%** da CPU: inviável. **Coalescendo 32 pacotes por interrupção:** $833\,333/32 \approx 26\,042$ int/s $\times 2\ \mu s \approx 5{,}2\%$.

## Erros comuns
> [!warning] Cuidado
> - Esquecer de **reconhecer** (limpar) a interrupção: ela dispara de novo.
> - ISR longa: aumenta a latência das demais; use *bottom half*.
> - Achar que interrupção é sempre mais eficiente que polling.

## Dicas de prova
> [!question] Como cai
> Comparar custo de polling × interrupção conforme a atividade do dispositivo.

## Resumo
Interrupção = dispositivo avisa; ótima para eventos raros; sob taxa alta, use coalescência, polling híbrido ou DMA.

## Veja também

- [[Interrupções]]

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[DMA]]
