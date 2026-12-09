---
titulo: "STP e RSTP"
aliases:
  - "Spanning Tree"
  - "802.1D"
  - "802.1w"
  - "RSTP"
  - "Loop de camada 2"
tags:
  - "redesdecomputadores"
  - "switching"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Switches e tabela MAC]]"
  - "[[Trunking]]"
  - "[[Agregacao de links LACP]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
---

# STP e RSTP

## Resumo
Redundância física entre switches é desejável, mas cria **loops** de camada 2. Como quadros Ethernet não têm TTL, um loop provoca **tempestade de broadcast**, instabilidade da tabela MAC e queda da rede. O **STP** (*Spanning Tree Protocol*, IEEE 802.1D) bloqueia logicamente os enlaces redundantes, criando uma topologia **sem laços** (uma árvore), e reativa um enlace bloqueado quando outro falha. O **RSTP** (802.1w, incorporado ao 802.1D-2004) faz isso em segundos.

## Conceitos-chave
- **BPDU (Bridge Protocol Data Unit):** quadro de controle trocado entre switches (a cada 2 s) para eleger o root e manter a árvore. Destino multicast `01:80:C2:00:00:00`.
- **Bridge ID:** prioridade (padrão 32768, múltiplos de 4096) + VLAN (extended system ID) + MAC.
- **Root bridge:** switch com o **menor** Bridge ID; é a raiz da árvore.
- **Custo do caminho:** soma dos custos das portas até o root. Valores usuais (padrão curto): 10 Mbps = 100, 100 Mbps = 19, 1 Gbps = 4, 10 Gbps = 2.
- **Papéis de porta:** **root** (melhor caminho ao root), **designated** (melhor caminho de um segmento), **blocked/alternate** (redundante, bloqueada).
- **Estados (802.1D):** blocking → listening → learning → forwarding (+ disabled). **Estados (RSTP):** discarding, learning, forwarding.
- **PortFast:** porta de borda vai direto a forwarding. **BPDU Guard:** desativa a porta de borda que receber BPDU.

## Como funciona
1. **Eleição do root:** todos os switches se anunciam como root; o de menor Bridge ID vence (desempate pelo menor MAC).
2. **Portas root:** cada switch não raiz escolhe a porta de menor custo até o root.
3. **Portas designated:** em cada segmento, a porta com melhor custo ao root é a designada.
4. **Bloqueio:** as demais portas ficam bloqueadas.

```mermaid
graph TD
  R[SW1 Root] ---|designated / root| A[SW2]
  R ---|designated / root| B[SW3]
  A -. porta bloqueada .- B
```

| Característica | STP 802.1D | RSTP 802.1w |
|---|---|---|
| Convergência | 30 a 50 s (max age 20 + listening 15 + learning 15) | Normalmente < 1 a 3 s |
| Estados | 5 | 3 |
| Papéis extras | — | Alternate e Backup |
| Mecanismo | Temporizadores | Proposal/Agreement |
| Portas de borda | PortFast (Cisco) | Edge port nativo |

Na Cisco, o padrão é o **PVST+** (uma instância por VLAN) e a variante rápida, **Rapid-PVST+**; o **MSTP** (802.1s) agrupa VLANs em instâncias.

## Exemplo prático
```cisco
Switch(config)# spanning-tree mode rapid-pvst
Switch(config)# spanning-tree vlan 10,20 priority 4096
Switch(config)# interface range fastEthernet 0/1 - 12
Switch(config-if-range)# spanning-tree portfast
Switch(config-if-range)# spanning-tree bpduguard enable
Switch# show spanning-tree vlan 10
```
> [!example] Eleição simples
> Três switches com prioridade 32768 e MACs `0000.0000.0001`, `0000.0000.0002` e `0000.0000.0003`: todos empatam na prioridade, então vence o **menor MAC** (`...0001`). Para forçar outro switch como root, reduza a prioridade (ex.: 4096) no switch desejado.

## Boas práticas
- Defina **manualmente** o root primário e o secundário (prioridades 4096 e 8192).
- Use Rapid-PVST+ ou MSTP; habilite PortFast + BPDU Guard nas portas de acesso e **Root Guard** nas portas voltadas para fora do domínio.
- Mantenha topologias simples e bem documentadas.

## Erros comuns
> [!warning] Cuidado
> - Deixar o root ser eleito automaticamente: um switch antigo e lento pode virar o root.
> - Habilitar PortFast em uma porta que liga outro switch: risco de loop.
> - Desativar o STP "para melhorar a velocidade": um loop derruba a rede inteira.

## Referências para aprofundar
- IEEE 802.1D-2004, 802.1w e 802.1s (agora no 802.1Q-2022).
- Perlman, *Interconnections*.

## Veja também
[[Switches e tabela MAC]] · [[Trunking]] · [[Agregacao de links LACP]] · [[VLANs e 802.1Q]] · [[_MOC - Camada Fisica e Enlace]]

