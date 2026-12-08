---
titulo: "Exercícios Avançado 4 - Sistemas modernos e análise"
aliases:
  - "Exercícios Avançado 4 - Sistemas modernos e análise"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "exercicio"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[MOC 16 - Arquiteturas Modernas]]"
---

# Exercícios Avançado 4 - Sistemas modernos e análise

> [!info] Como usar
> Tente resolver **sem olhar** o gabarito (clique para expandir). Compare o raciocínio, não só o resultado. 
> **Nível:** avançado · **Tema:** Sistemas modernos, nuvem, IA e análise · **Exercícios:** 10

> [!tip] Revise antes
> Notas: [[Chiplets e empacotamento avançado]], [[TPU e NPUs]], [[Aceleradores e arquiteturas de domínio específico]], [[Computação em nuvem e datacenters]], [[Computação quântica em visão geral]], [[Sistemas em um chip - SoC]], [[Tendências e futuro da arquitetura de computadores]].

### Exercício 1 — Chiplets

Área total de silício $800$ mm², $D_0=0{,}1$ defeitos/cm². Compare o silício fabricado por produto bom: monolítico × 4 chiplets de $200$ mm² ($Y=e^{-AD_0}$).

> [!success]- Gabarito e resolução
> Monolítico: $Y=e^{-0{,}8}=0{,}449$ → $800/0{,}449\approx\mathbf{1\,780}$ mm².
> Chiplets: $Y=e^{-0{,}2}=0{,}819$ → $4\times200/0{,}819\approx\mathbf{977}$ mm² → **45% menos** silício (antes do custo de empacotamento).

### Exercício 2 — Pico de uma TPU

Arranjo sistólico de $128\times128$ MACs a $940$ MHz (INT8). Qual o pico em TOPS?

> [!success]- Gabarito e resolução
> $128\times128\times2\times940\times10^{6}=\mathbf{30{,}8}$ TOPS.

### Exercício 3 — Geração de tokens

Modelo de $13$ bilhões de parâmetros; memória com $1$ TB/s. Limite superior de tokens/s se cada token lê todos os pesos, em FP16 e em INT4.

> [!success]- Gabarito e resolução
> FP16: $13\times10^{9}\times2=26$ GB → $10^{12}/26\times10^{9}\approx\mathbf{38{,}5}$ tokens/s.
> INT4: $6{,}5$ GB → $\approx\mathbf{153{,}8}$ tokens/s ($4\times$): quantização alivia a **banda**, o gargalo da geração.

### Exercício 4 — PUE e custo

Datacenter com $5$ MW de TI. Compare PUE $1{,}15$ e $1{,}5$: potência total, energia extra por ano e custo a $60$ US\$/MWh.

> [!success]- Gabarito e resolução
> Totais: $5{,}75$ MW e $7{,}5$ MW; diferença $1{,}75$ MW $\times8\,760$ h $=\mathbf{15\,330}$ MWh/ano $\times60=\mathbf{US\$\,919\,800}$/ano.

### Exercício 5 — SLA em série e redundância

Um serviço depende de 3 componentes em série, cada um com disponibilidade $99{,}95\%$. Calcule a disponibilidade e o downtime/ano; depois com 2 réplicas independentes por componente.

> [!success]- Gabarito e resolução
> Série: $0{,}9995^3=\mathbf{99{,}85\%}$ → $(1-0{,}998501)\times525\,600\approx\mathbf{788}$ min ($\approx13{,}1$ h)/ano.
> Com 2 réplicas: componente $=1-(0{,}0005)^2=0{,}99999975$; sistema $=(0{,}99999975)^3\approx0{,}99999925$ → $\approx\mathbf{0{,}39}$ min/ano.

### Exercício 6 — Quântica

(a) Memória para simular 40 qubits (`complex128`, 16 B/amplitude). (b) Consultas do Grover para $N=2^{40}$ contra a média clássica.

> [!success]- Gabarito e resolução
> (a) $2^{40}\times16=2^{44}$ B $=\mathbf{16}$ TiB. (b) Grover: $\frac{\pi}{4}\sqrt{2^{40}}=\frac{\pi}{4}\,2^{20}\approx\mathbf{8{,}2\times10^{5}}$; clássico: $\sim2^{39}\approx5{,}5\times10^{11}$ → ganho **quadrático** ($\approx6{,}7\times10^{5}$ vezes menos consultas), não exponencial.

### Exercício 7 — Energia por operação

Uma multiplicação FP32 custa $3{,}7$ pJ, uma leitura de DRAM $640$ pJ e de SRAM local $5$ pJ. Um algoritmo faz 1 operação por palavra lida da DRAM. Se cada palavra for reutilizada $50$ vezes a partir da SRAM, quanto cai a energia por operação?

> [!success]- Gabarito e resolução
> Sem reuso: $3{,}7+640=643{,}7$ pJ (a DRAM é $99{,}4\%$).
> Com reuso: $3{,}7+640/50+5=3{,}7+12{,}8+5=\mathbf{21{,}5}$ pJ → **$\approx30\times$ menos** energia por operação.

### Exercício 8 — Memória unificada

Um tensor de $4$ GB é copiado da CPU para a GPU por PCIe Gen 4 x16 ($31{,}5$ GB/s) a cada quadro de um sistema a $60$ quadros/s. Viável? E em um SoC com memória unificada?

> [!success]- Gabarito e resolução
> Cópia: $4/31{,}5\approx\mathbf{127}$ ms por quadro; $60\times127$ ms $=7{,}6$ s por segundo → **inviável** (apenas $\approx7$ quadros/s). Em um SoC com memória unificada, a GPU lê **no lugar** (*zero-copy*): o custo de cópia desaparece.

### Exercício 9 — Dimensionar uma NPU

Um dispositivo de borda precisa de $20$ TOPS (INT8) em um orçamento de $5$ W. Quantos MACs a $1$ GHz? Qual a eficiência exigida em TOPS/W? Que arranjo sistólico aproximado?

> [!success]- Gabarito e resolução
> $20\times10^{12}/(2\times10^{9})=\mathbf{10\,000}$ MACs → arranjo de $\approx100\times100$. Eficiência: $20/5=\mathbf{4}$ TOPS/W (exige INT8, reuso de dados em SRAM local e baixa tensão; a DRAM do [[Aceleradores e arquiteturas de domínio específico|acelerador]] deve ser raramente acessada).

### Exercício 10 — Questão de projeto

Uma câmera inteligente precisa detectar pessoas em vídeo a $30$ quadros/s, com $5$ W, sem enviar imagens à nuvem. Proponha a arquitetura e justifique (SoC, aceleradores, memória, precisão, E/S).

> [!success]- Gabarito e resolução
> **Resposta-modelo:** um **SoC** com
> - **ISP** (processamento de imagem em hardware) e **codec de vídeo** de função fixa;
> - **NPU** com arranjo sistólico INT8 para a rede de detecção (eficiência em TOPS/W);
> - poucos **núcleos CPU eficientes** (controle, rede, SO) — **ARM ou RISC-V**;
> - **memória unificada LPDDR** (sem cópias entre blocos) e **SRAM local** na NPU (reuso de dados);
> - **quantização INT8** do modelo; *clock/power gating* por bloco; DVFS;
> - E/S: MIPI-CSI (sensor), Ethernet/PoE ou Wi-Fi.
> Critério de verificação: $\text{TOPS necessários}=\text{FLOPs por quadro}\times30$; energia por quadro $=5\ \text{W}/30\approx167$ mJ; checar o *Roofline* da NPU (banda LPDDR vs intensidade aritmética da rede).

---

> [!question] Autoavaliação
> Quantos acertou sem consultar? **10/10**: avance de nível. **70–90%**: revise as notas indicadas. **< 70%**: releia as notas e refaça.

↩ [[MOC 18 - Exercícios - Arquitetura de Computadores]] · Próximo: Fim da trilha — volte ao [[MOC 18 - Exercícios - Arquitetura de Computadores]]
