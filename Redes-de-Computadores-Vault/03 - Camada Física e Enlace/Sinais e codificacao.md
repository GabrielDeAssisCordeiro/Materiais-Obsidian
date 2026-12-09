---
titulo: "Sinais e codificação"
aliases:
  - "Codificação de linha"
  - "Modulação"
  - "Nyquist"
  - "Shannon"
  - "Manchester"
tags:
  - "redesdecomputadores"
  - "camada-fisica"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Cabeamento UTP fibra e coaxial]]"
  - "[[Padroes Ethernet]]"
  - "[[Meios de transmissao]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Sinais e codificação

## Resumo
A camada física transforma bits em **sinais** (elétricos, ópticos ou de rádio) e vice-versa. Duas questões dominam: **como representar** os bits (codificação de linha e modulação) e **quão rápido** é possível transmitir (limites de Nyquist e Shannon).

## Conceitos-chave
- **Sinal analógico vs. digital:** contínuo vs. discreto. Os dados digitais podem viajar em sinais digitais (banda base) ou analógicos (modulação).
- **Baud (taxa de símbolos) vs. bps:** baud é o número de símbolos por segundo; bps = baud × bits por símbolo.
- **Codificação de linha:** NRZ, Manchester, 4B/5B, 8b/10b, 64b/66b.
- **Modulação:** ASK (amplitude), FSK (frequência), PSK (fase) e **QAM** (amplitude + fase), base do Wi-Fi, DOCSIS e 5G.
- **Sincronização de clock:** o receptor precisa saber onde cada bit começa. Codificações com transições frequentes (Manchester) permitem recuperar o clock.
- **Atenuação, ruído (SNR), distorção:** degradam o sinal.

## Como funciona
**NRZ** usa um nível para 0 e outro para 1: simples, mas longas sequências iguais perdem a sincronia. **Manchester** (10BASE-T) tem uma transição no meio de cada bit; sincroniza bem, mas dobra a largura de banda necessária (a convenção de qual transição representa 0 ou 1 varia). **4B/5B** (100BASE-TX) mapeia 4 bits em 5 para garantir transições, com eficiência de 80%. **64b/66b** (10 Gigabit) tem eficiência de ~97%.

```mermaid
graph LR
  B[Bits] --> C[Codificação de linha]
  C --> M[Modulação opcional]
  M --> S[Sinal no meio]
  S --> D[Demodulação]
  D --> B2[Bits]
```

**Limites teóricos:**
- **Nyquist** (canal sem ruído): C = 2 · B · log₂(M), com B em Hz e M níveis de sinal.
- **Shannon** (canal com ruído): C = B · log₂(1 + SNR), com SNR linear (SNR_dB = 10 · log₁₀ SNR).

| Técnica | Bits por símbolo | Uso típico |
|---|---|---|
| BPSK | 1 | Enlaces robustos |
| QPSK | 2 | Celular, satélite |
| 16-QAM | 4 | Wi-Fi, DOCSIS |
| 256-QAM | 8 | Wi-Fi 5 |
| 1024-QAM | 10 | Wi-Fi 6 |

## Exemplo prático
> [!example] Cálculos resolvidos
> **Nyquist:** canal de 3.000 Hz com 4 níveis de sinal: C = 2 × 3.000 × log₂4 = 2 × 3.000 × 2 = **12.000 bps**.
>
> **Shannon:** canal de 3.000 Hz com SNR de 30 dB. SNR linear = 10^(30/10) = 1.000. C = 3.000 × log₂(1 + 1.000) = 3.000 × log₂(1.001) ≈ 3.000 × 9,97 ≈ **29,9 kbps**. Esse é o teto teórico dos modems de linha telefônica.
>
> **Eficiência 4B/5B:** 100 Mbps de dados exigem 125 Mbaud no meio: 100 × 5/4 = **125 Mbps de sinalização**.

## Boas práticas
- Em projeto, a **menor** das capacidades (Nyquist ou Shannon) é o limite real.
- Mantenha SNR adequado (cabos de qualidade, distância dentro do limite, sem interferência).

## Erros comuns
> [!warning] Cuidado
> - Confundir **baud** com **bps**.
> - Usar dB como se fosse razão linear na fórmula de Shannon.
> - Achar que dobrar a potência dobra a capacidade: o ganho é logarítmico.

## Referências para aprofundar
- Tanenbaum & Wetherall, cap. 2 (camada física).
- IEEE 802.3 (cláusulas de codificação).

## Veja também
[[Cabeamento UTP fibra e coaxial]] · [[Padroes Ethernet]] · [[Meios de transmissao]] · [[_MOC - Camada Fisica e Enlace]]

