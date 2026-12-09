---
titulo: "CSMA/CA"
aliases:
  - "CSMA/CA"
  - "DCF"
  - "RTS/CTS"
  - "NAV"
  - "Nó oculto"
  - "WMM"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Padroes IEEE 802.11]]"
  - "[[CSMA-CD]]"
  - "[[Bandas e canais Wi-Fi]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# CSMA/CA

## Resumo
No Wi-Fi, uma estação **não consegue ouvir enquanto transmite** (o próprio sinal "ensurdece" o receptor), então a **detecção de colisão** do [[CSMA-CD]] é inviável. O 802.11 usa **CSMA/CA** (*Collision Avoidance*), na função de coordenação distribuída (**DCF**): **evita** colisões escutando o meio, aguardando intervalos e tempos aleatórios (*backoff*) e exigindo **ACK** a cada quadro unicast.

## Conceitos-chave
- **Carrier sense:** físico (energia no canal) e **virtual** (campo de duração do quadro, que atualiza o **NAV**, *Network Allocation Vector*).
- **SIFS (Short IFS):** menor intervalo, usado antes de ACK/CTS (10 µs em 2,4 GHz, 16 µs em 5 GHz).
- **DIFS:** `SIFS + 2 × slot`; o meio deve ficar livre por DIFS antes de iniciar a disputa.
- **Slot time:** 9 µs (OFDM) ou 20 µs (DSSS).
- **Backoff:** número aleatório de slots em `[0, CW]`; **CWmin = 15** e **CWmax = 1023** (dobra +1 a cada falha: 15 → 31 → 63 ...).
- **ACK:** sem ACK, o transmissor assume colisão ou perda e retransmite.
- **RTS/CTS:** troca opcional de quadros curtos para reservar o meio (útil com nós ocultos e quadros grandes).
- **EDCA/WMM:** QoS com quatro categorias de acesso: voz (AC_VO), vídeo (AC_VI), melhor esforço (AC_BE) e background (AC_BK).

## Como funciona
```mermaid
flowchart TD
  A[Quer transmitir] --> B{Meio livre por DIFS?}
  B -- Sim --> T[Transmite]
  B -- Não --> W[Espera o fim e sorteia backoff]
  W --> C[Decrementa o contador só com meio livre]
  C -->|chegou a 0| T
  T --> D{Recebeu ACK?}
  D -- Sim --> OK[Sucesso, CW = CWmin]
  D -- Não --> R[Dobra CW e tenta de novo]
  R --> W
```

**Problema do nó oculto:** A e C alcançam o AP, mas não ouvem um ao outro; ambos "acham" o meio livre e colidem no AP. **RTS/CTS** resolve: o AP responde com CTS, que A e C ouvem, e o NAV de C reserva o tempo para a transmissão de A.

```mermaid
sequenceDiagram
    participant A as Estação A
    participant AP as AP
    participant C as Estação C (oculta de A)
    A->>AP: RTS
    AP-->>A: CTS
    AP-->>C: CTS (C define NAV e espera)
    A->>AP: Dados
    AP-->>A: ACK
```

| Aspecto | CSMA/CD (Ethernet half-duplex) | CSMA/CA (Wi-Fi) |
|---|---|---|
| Colisão | Detecta e reage | Evita e infere pela ausência de ACK |
| Confirmação | Não há ACK na camada MAC | ACK obrigatório |
| Meio | Cabo | Rádio |
| Nó oculto | Não existe | Sim |

## Exemplo prático
> [!example] Cálculo
> Com OFDM: SIFS = 16 µs (5 GHz), slot = 9 µs → **DIFS = 16 + 2 × 9 = 34 µs**. Em 2,4 GHz (SIFS = 10 µs), DIFS = **28 µs**.
>
> **Backoff médio inicial:** CW = 15 → sorteio entre 0 e 15 → média 7,5 slots × 9 µs = **67,5 µs**. Após 3 colisões, CW = 127 (15 → 31 → 63 → 127), média 63,5 slots ≈ **571,5 µs** de espera antes da próxima tentativa.
>
> **Overhead:** mesmo com 1 estação, cada quadro exige DIFS + backoff + preâmbulo + SIFS + ACK, motivo pelo qual o throughput útil é menor que a taxa PHY.

## Boas práticas
- Use RTS/CTS apenas em cenários com muitos nós ocultos (a sobrecarga custa vazão).
- Habilite **WMM** para voz e vídeo e priorize pelo DSCP.
- Reduza o número de clientes por AP e elimine taxas legadas que consomem tempo de ar.
- No Wi-Fi 6, use OFDMA e **BSS Coloring** para melhorar a reutilização espacial.

## Erros comuns
> [!warning] Cuidado
> - Achar que Wi-Fi tem "colisão zero": colisões ocorrem e são tratadas por retransmissão.
> - Culpar a "velocidade" quando o problema é **tempo de ar** ocupado por clientes lentos.
> - Habilitar RTS/CTS em toda a rede sem necessidade.

## Referências para aprofundar
- IEEE 802.11-2020 (DCF e EDCA), Kurose & Ross, seção 7.3.
- Wi-Fi Alliance, programa WMM.

## Veja também
[[CSMA-CD]] · [[Padroes IEEE 802.11]] · [[Bandas e canais Wi-Fi]] · [[Desempenho de redes]] · [[_MOC - Redes Sem Fio e Moveis]]

