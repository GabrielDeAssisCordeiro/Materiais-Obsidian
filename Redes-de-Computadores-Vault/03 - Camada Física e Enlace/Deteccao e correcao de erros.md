---
titulo: "Detecção e correção de erros"
aliases:
  - "CRC"
  - "Paridade"
  - "Checksum"
  - "Hamming"
  - "FCS"
tags:
  - "redesdecomputadores"
  - "enlace"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Quadro Ethernet]]"
  - "[[Padroes Ethernet]]"
  - "[[Sinais e codificacao]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Detecção e correção de erros

## Resumo
Sinais sofrem ruído e interferência, então alguns bits chegam trocados. A camada de enlace usa **redundância** para detectar (e, em alguns casos, corrigir) erros. Ethernet usa **CRC-32** para detecção e descarta quadros corrompidos; a recuperação fica a cargo de camadas superiores (TCP).

## Conceitos-chave
- **Detecção:** descobrir que houve erro (paridade, checksum, CRC).
- **Correção (FEC):** corrigir sem retransmissão (código de Hamming, Reed-Solomon, LDPC), usada em Wi-Fi, 5G, fibra e satélite.
- **Paridade:** um bit extra para deixar a quantidade de 1s par (ou ímpar). Detecta número ímpar de bits errados.
- **Checksum:** soma dos dados, usada em IP, TCP e UDP (soma de complemento de um, 16 bits).
- **CRC (Cyclic Redundancy Check):** resto da divisão polinomial módulo 2 dos dados por um polinômio gerador. Detecta erros em rajada.
- **Distância de Hamming:** número de posições em que duas palavras de código diferem; para detectar *d* erros é preciso distância ≥ d + 1, e para corrigir *t* erros, distância ≥ 2t + 1.

## Como funciona
No **CRC**, o emissor anexa *r* zeros (r = grau do gerador) aos dados, divide por G usando XOR e adiciona o **resto** ao final. O receptor divide o conjunto recebido por G: resto 0 significa quadro aceito. Ethernet usa CRC-32 (IEEE 802.3), com 32 bits: detecta todas as rajadas de erro de até 32 bits e, para erros mais longos, falha em apenas cerca de 1 em 2³² (≈ 0,00000002%) dos casos.

```mermaid
flowchart LR
  D[Dados] --> C[Calcula CRC] --> Q[Dados + CRC]
  Q --> R[Receptor recalcula]
  R -->|resto 0| OK[Aceita]
  R -->|resto ≠ 0| X[Descarta]
```

| Técnica | Overhead | Detecta | Corrige |
|---|---|---|---|
| Paridade simples | 1 bit | Erros em número ímpar de bits | Não |
| Checksum | 16 bits | Erros comuns em dados | Não |
| CRC-32 | 32 bits | Rajadas e múltiplos erros | Não |
| Hamming (7,4) | 3 bits para 4 | 2 bits | 1 bit |

## Exemplo prático
> [!example] Cálculos resolvidos
> **Paridade par.** Dados `1011001` têm 4 uns (par), então o bit de paridade é **0** → `10110010`. Se chegar `10110110` (5 uns), há erro detectado.
>
> **CRC.** Dados `1101`, gerador `1011` (x³ + x + 1, grau 3). Acrescente 3 zeros: `1101000`.
> 1. `1101000` XOR `1011` alinhado = `0110000`
> 2. `0110000` XOR `1011` (a partir do 2º bit) = `0011100`
> 3. `0011100` XOR `1011` (a partir do 3º bit) = `0001010`
> 4. `0001010` XOR `1011` (a partir do 4º bit) = `0000001`
> Resto = **001**. Quadro transmitido: `1101001`. Conferência: dividir `1101001` por `1011` dá resto 0.
>
> **Hamming (7,4).** Dados `1011` (d1=1, d2=0, d3=1, d4=1), posições `p1 p2 d1 p4 d2 d3 d4`. p1 = d1⊕d2⊕d4 = 0; p2 = d1⊕d3⊕d4 = 1; p4 = d2⊕d3⊕d4 = 0. Palavra: **0110011**. Se o bit 5 for invertido (`0110111`), a síndrome (s4 s2 s1) = 101 = 5, apontando a posição 5, que é então corrigida.

## Boas práticas
- Monitore contadores de **CRC errors** em interfaces: crescimento indica cabo, conector, SFP ou duplex mismatch.
- Substitua cabos e transceptores suspeitos antes de culpar o software.
- Em enlaces sem fio ou longos, habilite FEC quando disponível.

## Erros comuns
> [!warning] Cuidado
> - Achar que o CRC protege contra adulteração maliciosa: ele **não é criptográfico**, só detecta erros acidentais.
> - Esquecer que o Ethernet apenas **descarta** o quadro com erro; ele não solicita retransmissão.
> - Confundir o checksum do IP (só cabeçalho) com o do TCP/UDP (cabeçalho e dados).

## Referências para aprofundar
- IEEE 802.3 (cálculo do FCS) e RFC 1071 (checksum da Internet).
- Peterson & Davie, cap. 2 (detecção de erros).

## Veja também
[[Quadro Ethernet]] · [[Padroes Ethernet]] · [[Sinais e codificacao]] · [[_MOC - Camada Fisica e Enlace]]

