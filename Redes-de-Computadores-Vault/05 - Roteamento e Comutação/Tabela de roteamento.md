---
titulo: "Tabela de roteamento"
aliases:
  - "Routing table"
  - "RIB"
  - "FIB"
  - "Longest prefix match"
  - "show ip route"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Rotas estaticas e rota padrao]]"
  - "[[Roteamento dinamico - vetor de distancia e estado de enlace]]"
  - "[[Distancia administrativa e metricas]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# Tabela de roteamento

## Resumo
A **tabela de roteamento** é o banco de dados que o router consulta para decidir por qual interface e para qual próximo salto enviar cada pacote. Cada entrada associa um **prefixo de destino** a um **next hop** e/ou interface de saída, com informações de origem, métrica e distância administrativa. A regra de decisão central é o **maior prefixo correspondente** (*longest prefix match*).

## Conceitos-chave
- **Plano de controle:** constrói a tabela (protocolos de roteamento, rotas estáticas). **Plano de dados:** encaminha pacotes usando a tabela (FIB).
- **Origens de rotas:** *conectadas* (`C`), *locais* (`L`, o /32 da própria interface), *estáticas* (`S`), *dinâmicas* (`O` OSPF, `D` EIGRP, `R` RIP, `B` BGP).
- **Next hop:** endereço IP do próximo router; **interface de saída:** porta por onde enviar.
- **Rota padrão:** `0.0.0.0/0`, usada quando nenhum prefixo mais específico casa.
- **Lookup recursivo:** se o next hop não é diretamente conectado, o router resolve-o por outra entrada da tabela.
- **Rota "gateway of last resort":** indicação da rota padrão no `show ip route`.

## Como funciona
Para cada pacote, o router (1) lê o IP de destino; (2) procura todas as entradas cujo prefixo contém esse endereço; (3) escolhe a de **maior comprimento de prefixo**; (4) aplica a rota (resolve o MAC do next hop via ARP e reencapsula). Se o empate persistir, usam-se **distância administrativa** e **métrica** (ver [[Distancia administrativa e metricas]]). Sem entrada correspondente, o pacote é descartado e pode ser enviado um ICMP *Destination Unreachable*.

```mermaid
flowchart TD
  P[Pacote chega] --> L[Lê IP de destino]
  L --> M[Procura prefixos que casam]
  M --> S{Algum casou?}
  S -- Não --> D[Descarta e ICMP inalcançável]
  S -- Sim --> LP[Escolhe o maior prefixo]
  LP --> N[Resolve next hop e encaminha]
```

## Exemplo prático
```text
R1# show ip route
Gateway of last resort is 192.168.12.2 to network 0.0.0.0
S*    0.0.0.0/0 [1/0] via 192.168.12.2
      10.0.0.0/8 is variably subnetted, 4 subnets, 3 masks
O        10.0.0.0/8 [110/20] via 192.168.12.2, 00:05:10, GigabitEthernet0/1
O        10.1.0.0/16 [110/30] via 192.168.13.3, 00:05:10, GigabitEthernet0/2
O        10.1.2.0/24 [110/40] via 192.168.14.4, 00:05:10, GigabitEthernet0/3
C        192.168.12.0/24 is directly connected, GigabitEthernet0/1
L        192.168.12.1/32 is directly connected, GigabitEthernet0/1
```
> [!example] Lookup
> Destino `10.1.2.77`. Casam: `10.0.0.0/8`, `10.1.0.0/16`, `10.1.2.0/24` e `0.0.0.0/0`. O mais longo é **/24** → saída por Gi0/3 via `192.168.14.4`.
> Destino `10.1.9.5`: casam `/8`, `/16` e `0/0`; vence o **/16** → via `192.168.13.3`.
> Destino `8.8.8.8`: só casa a rota padrão → via `192.168.12.2`.

## Boas práticas
- Use `show ip route`, `show ip route <destino>` e `show ip cef` para verificar a decisão real.
- Sumarize rotas para manter a tabela pequena.
- Documente a origem esperada de cada prefixo.

## Erros comuns
> [!warning] Cuidado
> - Achar que a rota com a **menor métrica** vence sempre; antes vem o prefixo mais longo e depois a distância administrativa.
> - Esquecer a rota de **retorno**: o ping falha porque a resposta não encontra caminho.
> - Next hop inalcançável: a rota estática entra na configuração, mas não na tabela.

## Referências para aprofundar
- RFC 1812 (requisitos de routers IPv4), RFC 4632.
- Doyle & Carroll, *Routing TCP/IP*.

## Veja também
[[Rotas estaticas e rota padrao]] · [[Roteamento dinamico - vetor de distancia e estado de enlace]] · [[Distancia administrativa e metricas]] · [[IPv4 cabecalho]] · [[_MOC - Roteamento e Comutacao]]

