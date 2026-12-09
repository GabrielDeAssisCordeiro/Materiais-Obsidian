---
titulo: "Meios de transmissão"
aliases:
  - "Meios físicos"
  - "Cabo UTP"
  - "Fibra óptica"
  - "Wireless"
tags:
  - "redesdecomputadores"
  - "camada-fisica"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Tipos de rede - PAN LAN MAN WAN]]"
  - "[[Topologias de rede]]"
  - "[[Desempenho de redes]]"
  - "[[_MOC - Fundamentos]]"
---

# Meios de transmissão

## Resumo
O **meio de transmissão** é o caminho físico pelo qual os sinais viajam. Pode ser **guiado** (cobre ou fibra) ou **não guiado** (rádio, micro-ondas, satélite). A escolha afeta velocidade, alcance, custo, imunidade a interferência e segurança.

## Conceitos-chave
- **Par trançado (UTP/STP):** pares de fios de cobre trançados para reduzir interferência. Conector RJ-45. Alcance padrão de **100 m** por segmento em Ethernet.
- **Cabo coaxial:** condutor central com blindagem. Usado em TV a cabo e acesso DOCSIS; obsoleto em LANs.
- **Fibra óptica:** transmite luz por núcleo de vidro. **Multimodo** (curtas distâncias, LEDs/VCSEL) e **monomodo** (longas distâncias, laser).
- **Rádio e micro-ondas:** Wi-Fi, celular, enlaces ponto a ponto.
- **Satélite:** GEO (~35.786 km, RTT de centenas de ms) e LEO (centenas de km, dezenas de ms).
- **Atenuação, ruído e interferência:** reduzem a qualidade do sinal e limitam o alcance.

## Como funciona
| Meio | Velocidade típica | Alcance típico | Observações |
|---|---|---|---|
| UTP Cat5e | até 1 Gbps | 100 m | Padrão legado comum |
| UTP Cat6 | 1 Gbps (10 Gbps até ~55 m) | 100 m | Mais blindagem interna |
| UTP Cat6a | 10 Gbps | 100 m | Padrão atual para 10GBASE-T |
| Fibra multimodo OM3/OM4 | 10 Gbps | 300 m / 400 m | Datacenter e backbone de prédio |
| Fibra monomodo | 10 Gbps a 400 Gbps | 10 km a 80+ km | Longa distância |
| Wi-Fi 6 (802.11ax) | até ~9,6 Gbps teóricos | dezenas de metros | Meio compartilhado |

A velocidade de propagação do sinal em cobre e em fibra é de cerca de **2 × 10⁸ m/s** (aproximadamente 2/3 da velocidade da luz no vácuo). Por isso, a latência de propagação é de aproximadamente **5 µs por km** de cabo. O **UTP** usa sinalização diferencial: o cancelamento de interferência é feito comparando os dois fios do par.

```mermaid
graph LR
  A[Meios] --> B[Guiados]
  A --> C[Não guiados]
  B --> B1[UTP/STP]
  B --> B2[Coaxial]
  B --> B3[Fibra]
  C --> C1[Rádio Wi-Fi/celular]
  C --> C2[Micro-ondas]
  C --> C3[Satélite]
```

## Exemplo prático
> [!example] Escolhendo o meio
> Ligar dois prédios do mesmo campus a 400 m de distância: o UTP é inviável (limite de 100 m) e há risco de surtos elétricos entre prédios. **Fibra óptica** monomodo ou multimodo OM4 resolve com isolamento elétrico completo. Já para conectar um PC a 30 m do switch, o **UTP Cat6** é suficiente.
>
> Cálculo da latência de propagação em 400 m de fibra: 400 / (2 × 10⁸) = 2 × 10⁻⁶ s = **2 µs**.

## Boas práticas
- Respeite o limite de 100 m (90 m de cabeamento horizontal + 10 m de patch cords).
- Siga a norma de cabeamento estruturado (TIA/EIA-568 e ABNT NBR 14565).
- Teste e certifique os cabos; etiquete as pontas.
- Evite curvar fibras além do raio mínimo e evite passar UTP junto a cabos de energia.

## Erros comuns
> [!warning] Cuidado
> - Conectores sujos em fibra causam grande atenuação; limpe antes de conectar.
> - Misturar fibra multimodo com monomodo no mesmo enlace.
> - Achar que Wi-Fi tem a mesma garantia de desempenho de um cabo: o meio é compartilhado.

## Referências para aprofundar
- TIA/EIA-568 e ABNT NBR 14565.
- IEEE 802.3 (Ethernet) e 802.11 (Wi-Fi).

## Veja também
[[Tipos de rede - PAN LAN MAN WAN]] · [[Topologias de rede]] · [[Desempenho de redes]] · [[_MOC - Fundamentos]]

