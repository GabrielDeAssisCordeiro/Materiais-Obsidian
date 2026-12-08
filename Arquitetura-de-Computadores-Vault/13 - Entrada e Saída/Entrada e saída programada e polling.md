---
titulo: "Entrada e saída programada e polling"
aliases:
  - "E/S programada"
  - "Busy waiting"
  - "Espera ocupada"
tags:
  - "arquiteturadecomputadores"
  - "entrada-saida"
  - "calculo"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-22"
relacionados:
  - "[[Interrupções de entrada e saída]]"
  - "[[DMA]]"
  - "[[Controladores de dispositivo e drivers]]"
---

# Entrada e saída programada e polling

## Definição
Na **E/S programada**, a CPU **consulta repetidamente** um registrador de status do dispositivo (*polling*) e executa ela mesma a transferência de cada dado. A espera ativa chama-se *busy waiting*.

## Como funciona
Laço típico:
1. Ler o registrador de **status**.
2. Se "pronto" ≠ 1, voltar ao passo 1.
3. Ler/escrever o registrador de **dados**.
4. Repetir para o próximo dado.

```mermaid
flowchart LR
    S["Lê status"] --> Q{"Pronto?"}
    Q -- não --> S
    Q -- sim --> T["Transfere o dado"] --> N{"Mais dados?"}
    N -- sim --> S
```

Vantagens: simples, previsível, sem sobrecarga de interrupção (bom em sistemas embarcados e para dispositivos muito rápidos e sempre ocupados). Desvantagem: **desperdiça ciclos** quando o dispositivo é lento.

## Exemplo resolvido
CPU de $500$ MHz; cada *poll* custa $400$ ciclos (incluindo a verificação).

- **Mouse**, consultado $30$ vezes/s: $30\times400 = 12\,000$ ciclos/s → $12\,000/500\times10^{6} = 0{,}0024\%$ da CPU. Aceitável.
- **Disco** transferindo $4$ MB/s em blocos de $16$ B: $4\times10^6/16 = 250\,000$ polls/s → $250\,000\times400 = 10^{8}$ ciclos/s → **$20\%$** da CPU. Já pesado.
- **Rede de 1 Gb/s** em pacotes de 1 500 B: ~$83\,000$ pacotes/s; só o polling consumiria uma fração enorme da CPU → usa-se DMA + interrupções.

## Erros comuns
> [!warning] Cuidado
> - Esquecer de ler o status **antes** de escrever dados (perda de caracteres).
> - Não declarar o registrador como `volatile` em C: o compilador pode otimizar o laço para infinito.
> - Achar que polling é sempre ruim: em dispositivos sempre prontos, é mais barato que interrupções.

## Dicas de prova
> [!question] Como cai
> Calcular a fração de CPU gasta com polling dados taxa de polling e ciclos por poll.

## Resumo
CPU pergunta e transfere; simples, mas custa ciclos proporcionais à taxa de consultas.

↩ [[MOC 13 - Entrada e Saída]] · Próximo: [[Interrupções de entrada e saída]]
