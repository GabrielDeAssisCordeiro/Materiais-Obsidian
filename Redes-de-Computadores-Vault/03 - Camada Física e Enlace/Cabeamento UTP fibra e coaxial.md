---
titulo: "Cabeamento: UTP, fibra óptica e coaxial"
aliases:
  - "UTP"
  - "Fibra óptica"
  - "Coaxial"
  - "T568A"
  - "T568B"
  - "PoE"
  - "SFP"
tags:
  - "redesdecomputadores"
  - "camada-fisica"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Sinais e codificacao]]"
  - "[[Padroes Ethernet]]"
  - "[[Meios de transmissao]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# Cabeamento: UTP, fibra óptica e coaxial

## Resumo
Esta nota aprofunda o cabeamento usado em LANs: categorias de **UTP**, pinagem **T568A/B**, tipos de **fibra** e conectores, **coaxial** residual e alimentação por **PoE**. Para a visão geral de meios, veja [[Meios de transmissao]].

## Conceitos-chave
- **UTP:** 4 pares trançados, conector RJ-45. As categorias (Cat5e, Cat6, Cat6a, Cat8) definem a frequência e, portanto, a velocidade suportada.
- **Pinagem T568A e T568B:** duas sequências de cores aceitas; use a **mesma nas duas pontas** para cabo direto (*straight-through*).
- **Cabo crossover:** liga pares de transmissão a pares de recepção; hoje desnecessário, graças à **Auto-MDIX**.
- **Fibra multimodo (MMF):** núcleo de 50 ou 62,5 µm; curtas distâncias. **Monomodo (SMF):** núcleo de ~9 µm; longas distâncias.
- **Conectores de fibra:** LC (pequeno, mais comum), SC, ST, MPO (múltiplas fibras).
- **Transceptores:** SFP (1G), SFP+ (10G), SFP28 (25G), QSFP+ (40G), QSFP28 (100G).
- **PoE:** energia pelo cabo de dados: 802.3af (15,4 W), 802.3at (30 W), 802.3bt (60 a 90 W).

## Como funciona
Pinagem **T568B** (a mais comum no Brasil):

| Pino | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Cor | Branco/laranja | Laranja | Branco/verde | Azul | Branco/azul | Verde | Branco/marrom | Marrom |

Na **T568A**, trocam-se as posições dos pares verde e laranja (pinos 1 e 2 ficam branco/verde e verde; pinos 3 e 6, branco/laranja e laranja). Em Fast Ethernet (100BASE-TX) usam-se apenas os pinos **1-2 (TX)** e **3-6 (RX)**; em Gigabit, os quatro pares trabalham simultaneamente nos dois sentidos.

| Categoria | Frequência | Velocidade típica |
|---|---|---|
| Cat5e | 100 MHz | 1 Gbps |
| Cat6 | 250 MHz | 1 Gbps (10 Gbps até ~55 m) |
| Cat6a | 500 MHz | 10 Gbps a 100 m |
| Cat8 | 2.000 MHz | 25/40 Gbps até 30 m |

```mermaid
graph LR
  PC[PC] -- UTP Cat6 até 100 m --> SW[Switch]
  SW -- Fibra OM4 até 400 m --> SW2[Switch do prédio B]
  SW2 -- Fibra monomodo 10 km --> POP[Provedor]
```

## Exemplo prático
> [!example] Montando um cabo direto
> Descasque 2 cm da capa, destrance os pares, alinhe as cores na ordem T568B, corte as pontas em linha reta, insira no RJ-45 até o fundo e crimpe. Repita na outra ponta com a **mesma** ordem. Teste com um *cable tester* que verifique continuidade pino a pino e pares trocados.

## Boas práticas
- Limite horizontal: 90 m de cabo fixo + 10 m de patch cords (total 100 m).
- Respeite o raio de curvatura: cerca de 4 vezes o diâmetro do UTP e 10 vezes o da fibra, no mínimo.
- Mantenha UTP afastado de cabos de energia e de lâmpadas fluorescentes.
- Limpe os conectores ópticos antes de cada conexão.

## Erros comuns
> [!warning] Cuidado
> - **Par dividido (split pair):** respeitar as cores mas não o trançado dos pares (pinos 3-6 e 4-5 em pares diferentes). O link sobe, mas há *crosstalk* e perda de pacotes.
> - Usar cabo CCA (alumínio revestido de cobre) em PoE: aquece e falha.
> - Ligar fibra monomodo em porta multimodo sem verificar o transceptor.

## Referências para aprofundar
- ANSI/TIA-568 e ABNT NBR 14565.
- IEEE 802.3af, at e bt (PoE).

## Veja também
[[Sinais e codificacao]] · [[Padroes Ethernet]] · [[Meios de transmissao]] · [[_MOC - Camada Fisica e Enlace]]

