---
titulo: "Controladores de dispositivo e drivers"
aliases:
  - "Controlador de dispositivo"
  - "Device driver"
  - "UART"
  - "Registradores de dispositivo"
  - "MMIO em assembly"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "riscv"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Visão geral de entrada e saída]]"
  - "[[Entrada e saída programada e polling]]"
  - "[[Pseudoinstruções e chamadas de sistema]]"
  - "[[Drivers de Dispositivo]]"
---

# Controladores de dispositivo e drivers

## Definição
- **Controlador de dispositivo**: hardware que traduz comandos da CPU em ações do dispositivo físico e expõe **registradores** (status, controle, dados).
- **Driver**: software (em geral no kernel) que conhece esses registradores e oferece ao SO uma interface uniforme (ler, escrever, controlar).

## Como funciona
Pilha de E/S:

```mermaid
flowchart TB
    APP["Aplicação: printf / read"] --> SYS["Chamada de sistema (ecall)"] --> FS["Sistema de arquivos / camada genérica de E/S"] --> DRV["Driver do dispositivo"] --> CTRL["Controlador (registradores MMIO, DMA, interrupções)"] --> DEV["Dispositivo físico"]
```

Registradores típicos: **status** (pronto, ocupado, erro), **comando/controle**, **dados**, **máscara de interrupção**. O driver deve:
- Acessar registradores MMIO com **`volatile`** e, se necessário, **barreiras de memória** (ordem das escritas importa).
- Configurar regiões como **não cacheáveis**.
- Tratar **interrupções** e **DMA** (buffers, descritores).

**Exemplo: UART 16550** (usada, por exemplo, no emulador QEMU, máquina `virt`, em `0x10000000`):

| Offset | Registrador | Uso |
|---|---|---|
| 0 | THR / RBR | dado a transmitir / recebido |
| 5 | LSR | status; bit 5 (`0x20`) = transmissor pronto; bit 0 = dado recebido |

## Exemplo resolvido
**Enviar um caractere por polling em RISC-V:**
```asm
.equ UART_BASE, 0x10000000
putc:                       # a0 = caractere
    li   t0, UART_BASE
1:  lbu  t1, 5(t0)          # lê LSR
    andi t1, t1, 0x20       # THR vazio?
    beqz t1, 1b             # espera (polling)
    sb   a0, 0(t0)          # escreve em THR
    ret
```
Em C:
```c
volatile unsigned char *uart = (volatile unsigned char *)0x10000000;
void putc(char c) {
    while ((uart[5] & 0x20) == 0) { /* espera */ }
    uart[0] = c;
}
```
Sem `volatile`, o compilador poderia ler `uart[5]` **uma só vez**, tornando o laço infinito.

**Imprimir "OK":** `li a0, 'O'; call putc; li a0, 'K'; call putc` — envia os bytes `0x4F`, `0x4B`.

## Erros comuns
> [!warning] Cuidado
> - Esquecer `volatile`.
> - Usar o mapa de endereços de um sistema em outro (cada placa/emulador define o seu).
> - Reordenação de escritas por CPU/compilador sem barreira (`fence` em RISC-V).
> - Misturar o endereço do registrador (offset 5) com o valor do bit (`0x20`).

## Dicas de prova
> [!question] Como cai
> Escrever (em pseudocódigo ou assembly) o laço de polling de um dispositivo MMIO.

## Resumo
Controlador = hardware com registradores; driver = software que os usa; MMIO exige `volatile` e regiões não cacheáveis.

## Veja também

- [[Drivers de Dispositivo]]

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[Desempenho de entrada e saída]]
