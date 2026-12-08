## Arquitetura de Computadores

Voltar ao índice: [[Índice - Arquitetura de Computadores]].

### Introdução e representação de dados

| Termo | Definição |
|---|---|
| **Bit** | Unidade básica de informação; assume 0 ou 1. Veja [[Unidades de informação]] |
| **Byte** | Conjunto de 8 bits. Veja [[Unidades de informação]] |
| **Complemento de dois** | Representação de inteiros com sinal mais usada. Veja [[Complemento de dois]] |
| **Endianness** | Ordem dos bytes de uma palavra na memória (little ou big endian). Veja [[Endianness]] |
| **IEEE 754** | Padrão de representação de ponto flutuante. Veja [[Ponto flutuante IEEE 754]] |
| **Mantissa (significando)** | Parte fracionária de um número em ponto flutuante. Veja [[Ponto flutuante IEEE 754]] |
| **von Neumann** | Modelo de programa armazenado com memória única. Veja [[Arquitetura de von Neumann]] |
| **Word (palavra)** | Unidade natural de dados da arquitetura (ex.: 32 ou 64 bits). Veja [[Unidades de informação]] |

### Lógica digital

| Termo | Definição |
|---|---|
| **ALU / ULA** | Unidade Lógica e Aritmética: circuito que realiza operações aritméticas e lógicas. Veja [[Unidade Lógica e Aritmética - ULA]] |
| **Flip-flop** | Elemento de memória de 1 bit controlado por clock. Veja [[Latches e flip-flops]] |

### ISA, linguagem de máquina e assembly

| Termo | Definição |
|---|---|
| **ARM** | Família de ISAs RISC licenciada, dominante em dispositivos móveis. Veja [[Arquitetura ARM]] |
| **Assembly** | Linguagem simbólica que representa instruções de máquina. Veja [[Do assembly ao binário]] |
| **CISC** | Conjunto de instruções complexo, com instruções de tamanho variável (ex.: x86). Veja [[CISC vs RISC]] |
| **ISA** | Arquitetura do conjunto de instruções: interface hardware/software. Veja [[O que é uma ISA]] |
| **Opcode** | Campo da instrução que identifica a operação. Veja [[Formatos de instrução RISC-V]] |
| **Pilha (stack)** | Região de memória LIFO para chamadas de função e variáveis locais. Veja [[Pilha e quadro de pilha]] |
| **Registrador** | Memória de poucos bytes dentro da CPU. Veja [[Registradores RISC-V e convenção ABI]] |
| **RISC** | Conjunto de instruções reduzido, de formato regular. Veja [[CISC vs RISC]] |
| **RISC-V** | ISA RISC aberta, nascida em Berkeley. Veja [[Arquitetura RISC-V]] |

### Processador e desempenho

| Termo | Definição |
|---|---|
| **Amdahl (lei de)** | Limite do speedup ao otimizar só uma fração do programa. Veja [[Lei de Amdahl]] |
| **Benchmark** | Programa padronizado usado para medir e comparar desempenho. Veja [[Benchmarks]] |
| **Caminho de dados** | Conjunto de unidades funcionais e conexões por onde fluem os dados na CPU. Veja [[Caminho de dados monociclo]] |
| **Clock** | Sinal periódico que sincroniza o hardware; sua frequência é medida em Hz. Veja [[Clock, potência e energia]] |
| **CPI** | Ciclos por instrução (média). Veja [[CPI e IPC]] |
| **CPU** | Unidade central de processamento. Veja [[Visão geral da CPU]] |
| **FLOPS** | Operações de ponto flutuante por segundo. Veja [[MIPS e FLOPS]] |
| **IPC** | Instruções por ciclo ($=1/CPI$). Veja [[CPI e IPC]] |
| **Microarquitetura** | Implementação interna de uma ISA. Veja [[Arquitetura vs Organização de Computadores]] |
| **Microprogramação** | Unidade de controle implementada por microinstruções. Veja [[Microprogramação]] |
| **PC** | Contador de programa: endereço da próxima instrução. Veja [[Ciclo busca-decodificação-execução]] |
| **Speedup** | Razão entre tempo antes e depois de uma melhoria. Veja [[Lei de Amdahl]] |
| **TDP** | Potência térmica de projeto. Veja [[Clock, potência e energia]] |
| **Throughput** | Trabalho concluído por unidade de tempo. Veja [[Métricas de desempenho]] |
| **Unidade de controle** | Gera os sinais que comandam o caminho de dados. Veja [[Unidade de controle e sinais de controle]] |

### Pipeline e paralelismo no nível de instrução

| Termo | Definição |
|---|---|
| **Forwarding** | Encaminhamento de resultados entre estágios para evitar bolhas. Veja [[Forwarding]] |
| **Hazard** | Situação que impede a próxima instrução de executar no ciclo previsto no pipeline. Veja [[Hazards de dados]], [[Hazards de controle]] e [[Hazards estruturais]] |
| **ILP** | Paralelismo no nível de instrução. Veja [[ILP e dependências]] |
| **Out-of-order** | Execução fora de ordem do programa, preservando a semântica. Veja [[Execução fora de ordem]] |
| **Pipeline** | Execução sobreposta de instruções em estágios. Veja [[Conceito de pipeline]] |
| **Predição de desvios** | Técnica que adivinha o resultado de um desvio. Veja [[Predição de desvios]] |
| **SMT** | Multithreading simultâneo: várias threads por núcleo. Veja [[Multithreading e SMT]] |
| **Superescalar** | Processador que emite várias instruções por ciclo. Veja [[Processadores superescalares]] |
| **VLIW** | Palavra de instrução muito longa; o compilador agenda o paralelismo. Veja [[VLIW e EPIC]] |

### Hierarquia de memória e cache

| Termo | Definição |
|---|---|
| **AMAT** | Tempo médio de acesso à memória: $T_{acerto} + \text{taxa de faltas}\times \text{penalidade}$. Veja [[AMAT e caches multinível]] |
| **Cache** | Memória pequena e rápida que guarda cópias de dados frequentes. Veja [[Conceitos básicos de cache]] |
| **DRAM** | Memória dinâmica; usa capacitores e precisa de refresh. Veja [[SRAM e DRAM]] |
| **Hit / Miss** | Acerto ou falta no acesso a uma cache. Veja [[Conceitos básicos de cache]] |
| **Largura de banda** | Quantidade de dados transferidos por unidade de tempo. Veja [[Evolução da DRAM e largura de banda]] |
| **Latência** | Tempo entre a requisição e a resposta. Veja [[Hierarquia de memória]] |
| **Localidade** | Tendência de acessar o mesmo dado (temporal) ou vizinhos (espacial). Veja [[Princípio da localidade]] |
| **SRAM** | Memória estática, rápida; usada em caches. Veja [[SRAM e DRAM]] |
| **Write-back / Write-through** | Políticas de escrita da cache. Veja [[Políticas de escrita]] |

### Memória virtual

| Termo | Definição |
|---|---|
| **Memória virtual** | Abstração que dá a cada processo um espaço de endereçamento próprio. Veja [[Conceito de memória virtual]] |
| **MMU** | Unidade de gerenciamento de memória; traduz endereços virtuais. Veja [[Conceito de memória virtual]] |
| **Página** | Bloco de tamanho fixo da memória virtual (ex.: 4 KiB). Veja [[Paginação - Arquitetura de Computadores]] |
| **Tabela de páginas** | Estrutura que mapeia páginas virtuais a quadros físicos. Veja [[Tabelas de páginas]] |
| **TLB** | Cache de traduções de endereço. Veja [[TLB]] |

### Entrada, saída e armazenamento

| Termo | Definição |
|---|---|
| **Barramento** | Conjunto de linhas que interliga componentes (endereços, dados, controle). Veja [[Barramentos]] |
| **DMA** | Acesso direto à memória: transferência de dados sem passar pela CPU a cada palavra. Veja [[DMA]] |
| **HDD** | Disco rígido magnético. Veja [[HDD]] |
| **Interrupção** | Sinal que desvia a CPU para tratar um evento. Veja [[Interrupções de entrada e saída]] |
| **PCIe** | Barramento serial de alta velocidade ponto a ponto. Veja [[PCIe]] |
| **RAID** | Conjunto redundante de discos independentes. Veja [[RAID]] |
| **SSD** | Armazenamento de estado sólido baseado em memória flash. Veja [[SSD]] |
| **USB** | Barramento serial universal para periféricos. Veja [[USB]] |

### Multiprocessadores e arquiteturas modernas

| Termo | Definição |
|---|---|
| **GPU** | Processador massivamente paralelo, originalmente para gráficos. Veja [[GPUs]] |
| **MIMD / SIMD** | Classes de Flynn: múltiplas instruções/dados e uma instrução/múltiplos dados. Veja [[Taxonomia de Flynn]] |
| **Multicore** | Vários núcleos de processamento em um chip. Veja [[Multicore, SMP e NUMA]] |
| **NPU** | Unidade de processamento neural. Veja [[TPU e NPUs]] |
| **SoC** | Sistema em um chip. Veja [[Sistemas em um chip - SoC]] |
