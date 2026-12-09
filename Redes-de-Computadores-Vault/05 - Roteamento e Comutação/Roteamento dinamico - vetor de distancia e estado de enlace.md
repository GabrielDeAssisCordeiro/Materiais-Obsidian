---
titulo: "Roteamento dinâmico: vetor de distância e estado de enlace"
aliases:
  - "Distance vector"
  - "Link state"
  - "Bellman-Ford"
  - "Dijkstra"
  - "IGP"
  - "EGP"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[RIP]]"
  - "[[OSPF]]"
  - "[[EIGRP]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# Roteamento dinâmico: vetor de distância e estado de enlace

## Resumo
Protocolos de **roteamento dinâmico** permitem que routers descubram redes remotas e se adaptem a falhas automaticamente. Dividem-se em **IGPs** (dentro de um sistema autônomo: RIP, OSPF, EIGRP, IS-IS) e **EGPs** (entre sistemas autônomos: BGP). Quanto ao algoritmo, os principais modelos são **vetor de distância** e **estado de enlace**.

## Conceitos-chave
- **Vetor de distância (DV):** cada router informa aos vizinhos sua tabela (destino e distância). Baseado em **Bellman-Ford**. "Roteamento por boato". Exemplos: RIP e EIGRP (híbrido avançado).
- **Estado de enlace (LS):** cada router anuncia o estado dos próprios enlaces a **todos** os routers da área; cada um monta o mapa completo e roda **Dijkstra (SPF)**. Exemplos: OSPF, IS-IS.
- **Vetor de caminhos (path vector):** BGP; anuncia o caminho completo de sistemas autônomos.
- **Convergência:** tempo até todos os routers terem tabelas consistentes após uma mudança.
- **Classful vs. classless:** classless carrega a máscara nas atualizações (VLSM, CIDR).
- **Loop de roteamento e contagem ao infinito:** problemas do DV, mitigados por *split horizon*, *route poisoning* e *hold-down*.

## Como funciona
| Característica | Vetor de distância | Estado de enlace |
|---|---|---|
| Visão da rede | Somente vizinhos | Mapa completo da área |
| Algoritmo | Bellman-Ford | Dijkstra |
| Atualizações | Periódicas (tabela inteira) | Disparadas por evento (só mudanças) |
| Convergência | Lenta (RIP) | Rápida |
| CPU e memória | Baixo | Mais altos |
| Risco de loop | Maior | Menor |
| Escala | Pequena | Grande (com áreas) |
| Exemplos | RIP, EIGRP | OSPF, IS-IS |

```mermaid
graph LR
  A((A)) -- 2 --- B((B))
  A -- 5 --- C((C))
  B -- 1 --- C
  B -- 4 --- D((D))
  C -- 1 --- D
```

## Exemplo prático
> [!example] Dijkstra a partir de A (custos do grafo acima)
> 1. Iniciar: A = 0; B, C, D = ∞.
> 2. Vizinhos de A: B = 2; C = 5.
> 3. Menor não visitado: B (2). Via B: C = 2 + 1 = 3 (melhor que 5); D = 2 + 4 = 6.
> 4. Próximo: C (3). Via C: D = 3 + 1 = **4** (melhor que 6).
> 5. Resultado: A→B = 2 (direto); A→C = 3 (via B); A→D = **4** (via B e C).
>
> **Contagem ao infinito (DV):** se a rede X cai, dois routers podem trocar informações antigas e aumentar a distância indefinidamente. O **split horizon** impede anunciar uma rota de volta pela interface em que foi aprendida; o **poison reverse** anuncia a rota com métrica infinita (16 no RIP).

## Boas práticas
- Escolha o protocolo pela escala e pelos requisitos: OSPF em redes corporativas multivendor, EIGRP em ambientes Cisco, BGP para Internet e grandes WANs.
- Use **autenticação** nas adjacências e **passive-interface** nas portas de usuário.
- Divida redes grandes em áreas e sumarize nas fronteiras.

## Erros comuns
> [!warning] Cuidado
> - Usar RIP em redes onde o limite de 15 saltos é insuficiente.
> - Anunciar redes de usuários e aceitar adjacências em portas de acesso.
> - Misturar métricas entre protocolos sem considerar a distância administrativa.

## Referências para aprofundar
- Kurose & Ross, seção 5.2 (algoritmos de roteamento).
- RFC 1058 (RIP), RFC 2328 (OSPF), RFC 4271 (BGP).

## Veja também
[[RIP]] · [[OSPF]] · [[EIGRP]] · [[BGP e sistemas autonomos]] · [[Tabela de roteamento]] · [[_MOC - Roteamento e Comutacao]]

