---
titulo: "Distância administrativa e métricas"
aliases:
  - "Administrative distance"
  - "AD"
  - "Métrica"
  - "Seleção de rotas"
tags:
  - "redesdecomputadores"
  - "roteamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Tabela de roteamento]]"
  - "[[Rotas estaticas e rota padrao]]"
  - "[[Redistribuicao de rotas]]"
  - "[[_MOC - Roteamento e Comutacao]]"
---

# Distância administrativa e métricas

## Resumo
Quando um router conhece **o mesmo prefixo** por fontes diferentes (por exemplo, OSPF e RIP), precisa decidir qual instalar. A **distância administrativa (AD)** mede a **confiabilidade da fonte** (menor = mais confiável); a **métrica** compara caminhos **dentro do mesmo protocolo**. Métricas de protocolos diferentes **não são comparáveis**.

## Conceitos-chave
- **Ordem de decisão:** (1) maior prefixo (longest match); (2) menor AD; (3) menor métrica; (4) balanceamento de carga entre rotas iguais (ECMP).
- **Métrica RIP:** saltos. **OSPF:** custo = largura de banda de referência ÷ largura do enlace. **EIGRP:** banda e atraso (e opcionalmente carga e confiabilidade). **BGP:** atributos de política (não é uma métrica simples).
- **ECMP:** várias rotas de custo igual instaladas juntas.
- **Rota flutuante:** estática com AD ajustada para ser backup.

## Como funciona
Distâncias administrativas padrão (Cisco):

| Origem da rota | AD |
|---|---|
| Interface conectada | 0 |
| Rota estática | 1 |
| EIGRP (resumo) | 5 |
| eBGP | 20 |
| EIGRP interno | 90 |
| OSPF | 110 |
| IS-IS | 115 |
| RIP | 120 |
| EIGRP externo | 170 |
| iBGP | 200 |
| Desconhecida / inalcançável | 255 |

```mermaid
flowchart TD
  A[Mesmo destino, várias rotas] --> B{Prefixos diferentes?}
  B -- Sim --> C[Maior prefixo vence]
  B -- Não --> D{ADs diferentes?}
  D -- Sim --> E[Menor AD vence]
  D -- Não --> F{Métricas diferentes?}
  F -- Sim --> G[Menor métrica vence]
  F -- Não --> H[ECMP]
```

**Custo OSPF:** custo = referência / banda. Com a referência padrão de 100 Mbps: FastEthernet = 1; Gigabit = 1 (arredondado); 10 Mbps = 10. Com `auto-cost reference-bandwidth 10000` (10 Gbps): 10 Mbps = 1.000; 100 Mbps = 100; 1 Gbps = **10**; 10 Gbps = **1**.

## Exemplo prático
> [!example] Disputa por prefixo
> O prefixo `172.20.0.0/16` é aprendido por **OSPF** (AD 110, custo 20) e por **RIP** (AD 120, 2 saltos). Vence o **OSPF**, pois a AD é menor, mesmo que a métrica do RIP "pareça" menor.
>
> **Rota flutuante:** para servir de backup do OSPF (AD 110), a estática precisa ter AD maior que 110, como em `ip route 172.20.0.0 255.255.0.0 10.9.9.2 130`. Ela só entra na tabela se o OSPF deixar de anunciar o prefixo. Se o RIP (AD 120) também anunciar, ele assume antes da estática de AD 130.

## Boas práticas
- Altere ADs somente com motivo claro e documente.
- Ajuste a banda de referência do OSPF em redes com links de 10 Gbps ou mais.
- Use `show ip route <prefixo>` para ver AD e métrica juntas.

## Erros comuns
> [!warning] Cuidado
> - Comparar métrica de OSPF com a de EIGRP.
> - Esquecer que a AD é **local** ao router (não é anunciada a vizinhos).
> - Valores iguais de custo em links diferentes por causa da referência padrão.

## Referências para aprofundar
- Documentação Cisco: *What Is Administrative Distance?*
- RFC 2328 (custo OSPF).

## Veja também
[[Tabela de roteamento]] · [[Rotas estaticas e rota padrao]] · [[Redistribuicao de rotas]] · [[OSPF]] · [[_MOC - Roteamento e Comutacao]]

