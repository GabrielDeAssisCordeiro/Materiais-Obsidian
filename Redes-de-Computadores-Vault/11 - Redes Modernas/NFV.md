---
titulo: "NFV"
aliases:
  - "NFV"
  - "VNF"
  - "MANO"
  - "Virtualização de funções de rede"
  - "DPDK"
tags:
  - "redesdecomputadores"
  - "virtualizacao"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Virtualizacao de redes]]"
  - "[[SDN e OpenFlow]]"
  - "[[Firewalls]]"
  - "[[_MOC - Redes Modernas]]"
---

# NFV

## Resumo
A **NFV** (*Network Functions Virtualization*) substitui equipamentos de rede de propósito específico (firewalls, routers, balanceadores, IDS, DPI, núcleos celulares) por **funções de rede virtualizadas (VNFs)**, executadas como software em servidores comuns (COTS) com virtualização ou containers. É um conceito complementar à SDN: a SDN separa o controle do encaminhamento; a NFV move as **funções** do hardware dedicado para software.

## Conceitos-chave
- **VNF:** função de rede em software (vRouter, vFirewall, vLB, vEPC). **CNF:** função em formato de container (*cloud-native*).
- **NFVI (NFV Infrastructure):** hardware (computação, armazenamento, rede) e a camada de virtualização.
- **MANO (Management and Orchestration):** gestão e orquestração: **NFVO** (orquestrador), **VNFM** (gerente das VNFs) e **VIM** (gerente da infraestrutura, como OpenStack).
- **Service Function Chaining (SFC):** encadeamento de funções em sequência (por exemplo, firewall → IPS → balanceador).
- **Aceleração:** **DPDK**, **SR-IOV**, SmartNICs e *hugepages* para desempenho próximo ao hardware.
- **ETSI NFV:** arquitetura de referência.
- **Benefícios:** agilidade, redução de CAPEX, escalabilidade elástica, automação. **Desafios:** desempenho, licenciamento, complexidade operacional.

## Como funciona
```mermaid
graph TD
  OSS[OSS/BSS e serviços] --> MANO[MANO: NFVO, VNFM, VIM]
  MANO --> VNF1[VNF: vFirewall]
  MANO --> VNF2[VNF: vRouter]
  MANO --> VNF3[VNF: vLB]
  VNF1 --> NFVI[NFVI: servidores x86, hypervisor/containers, rede virtual]
  VNF2 --> NFVI
  VNF3 --> NFVI
```

Cadeia de serviços típica de uma filial virtualizada (*virtual CPE*): tráfego → vRouter → vFirewall → vWAN optimizer → Internet. Um orquestrador cria, escala (mais instâncias em picos) e remove VNFs conforme a demanda.

| Aspecto | Appliance dedicado | VNF/CNF |
|---|---|---|
| Hardware | Próprio do fabricante | Servidor padrão (x86/ARM) |
| Implantação | Semanas (compra, instalação) | Minutos (software) |
| Escala | Troca de equipamento | Mais instâncias |
| Desempenho | Alto (ASIC) | Depende de otimização (DPDK, SR-IOV) |
| Custo | CAPEX alto | Licenças e infraestrutura compartilhada |

## Exemplo prático
> [!example] Dimensionando um vRouter
> Um enlace de 10 Gbps com quadros mínimos de 64 bytes: cada quadro ocupa 64 + 8 (preâmbulo) + 12 (IFG) = 84 bytes = 672 bits no fio. Taxa de pacotes = 10 × 10⁹ / 672 ≈ **14,88 milhões de pacotes por segundo (Mpps)**. Um núcleo de CPU com a pilha de rede do kernel processa na faixa de 1 a 2 Mpps; com **DPDK** (processamento em espaço de usuário), pode chegar a 10 a 20 Mpps por núcleo. Logo, para 10 Gbps de tráfego pequeno, um vRouter com DPDK precisa de poucos núcleos dedicados; sem DPDK, de muitos mais.

```bash
# Verificar suporte de SR-IOV e hugepages no host
lspci | grep -i ethernet
grep -i hugepages /proc/meminfo
sudo ip link show enp3s0f0         # vfs (virtual functions) se SR-IOV estiver habilitado
```

## Boas práticas
- Defina requisitos de desempenho (throughput, pps, latência) antes de escolher a técnica de aceleração.
- Fixe (*pin*) CPUs e use NUMA-awareness em VNFs de alto desempenho.
- Automatize o ciclo de vida (implantar, escalar, atualizar) via orquestração e IaC.
- Aplique os mesmos controles de segurança e monitoramento das funções físicas.

## Erros comuns
> [!warning] Cuidado
> - Esperar que uma VNF genérica, sem aceleração, tenha o desempenho de um ASIC.
> - Ignorar o licenciamento por capacidade ou por instância.
> - Concentrar todas as VNFs críticas em um único host (ponto único de falha).
> - Complexidade operacional subestimada (a equipe precisa de habilidades de redes **e** de nuvem).

## Referências para aprofundar
- ETSI GS NFV 002/003 (arquitetura); documentação do DPDK, OpenStack e OSM (Open Source MANO).
- Mijumbi et al., *Network Function Virtualization: State-of-the-Art and Research Challenges*.

## Veja também
[[SDN e OpenFlow]] · [[Virtualizacao de redes]] · [[Firewalls]] · [[SD-WAN]] · [[_MOC - Redes Modernas]]

