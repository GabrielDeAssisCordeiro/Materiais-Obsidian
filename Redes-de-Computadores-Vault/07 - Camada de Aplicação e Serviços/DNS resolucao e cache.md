---
titulo: "DNS: resolução recursiva, iterativa e cache"
aliases:
  - "Resolução DNS"
  - "Resolvedor recursivo"
  - "Consulta iterativa"
  - "Cache DNS"
tags:
  - "redesdecomputadores"
  - "dns"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DNS hierarquia e registros]]"
  - "[[UDP]]"
  - "[[Requisicao web atravessando as camadas]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# DNS: resolução recursiva, iterativa e cache

## Resumo
Quando uma aplicação precisa de um IP, ela chama um **stub resolver** do sistema operacional, que envia uma **consulta recursiva** a um **resolvedor** (do provedor, da empresa ou público como `1.1.1.1`, `8.8.8.8`, `9.9.9.9`). O resolvedor faz o trabalho pesado: percorre a hierarquia com **consultas iterativas** (raiz, TLD, autoritativo), guarda as respostas em **cache** e devolve o resultado ao cliente.

## Conceitos-chave
- **Consulta recursiva:** "me entregue a resposta final". O cliente delega todo o trabalho.
- **Consulta iterativa:** "me diga o que souber"; o servidor responde com a resposta ou uma **referência** ao próximo servidor (registros NS).
- **Cache:** guarda respostas pelo TTL, reduzindo latência e carga. Existe também **cache negativo** (NXDOMAIN) com TTL próprio (campo mínimo do SOA).
- **Glue records:** IPs dos servidores de nomes que ficam dentro da própria zona, entregues pelo TLD para evitar dependência circular.
- **Respostas:** `NOERROR`, `NXDOMAIN` (nome não existe), `SERVFAIL` (falha), `REFUSED`.
- **Cache local:** do navegador, do SO (`systemd-resolved`, serviço DNS Client) e do resolvedor.

## Como funciona
Resolução de `www.exemplo.com.br` com cache vazio:

```mermaid
sequenceDiagram
    participant C as Cliente (stub)
    participant R as Resolvedor recursivo
    participant Root as Servidor raiz
    participant BR as Servidor .br
    participant A as Autoritativo exemplo.com.br
    C->>R: www.exemplo.com.br A? (recursiva)
    R->>Root: www.exemplo.com.br A?
    Root-->>R: Referência: servidores do .br
    R->>BR: www.exemplo.com.br A?
    BR-->>R: Referência: ns1.exemplo.com.br (+glue)
    R->>A: www.exemplo.com.br A?
    A-->>R: 203.0.113.10 (TTL 3600)
    R-->>C: 203.0.113.10
    Note over R: Guarda em cache por 3600 s
```

Na próxima consulta dentro do TTL, o resolvedor responde direto do cache (**resposta em ~1 ms**, em vez de dezenas de ms). O resolvedor também guarda os NS de `.br` e de `exemplo.com.br`, então consultas futuras a outros nomes do mesmo domínio pulam a raiz e o TLD.

| Aspecto | Recursiva | Iterativa |
|---|---|---|
| Quem faz o trabalho | O servidor consultado | O cliente (resolvedor) |
| Quem usa | Stub → resolvedor | Resolvedor → autoritativos |
| Resposta | Final | Final ou referência |

## Exemplo prático
```bash
dig +trace www.exemplo.com.br           # mostra cada etapa da hierarquia
dig @1.1.1.1 www.exemplo.com.br A       # consulta a um resolvedor específico
dig www.exemplo.com.br | grep -E "Query time|SERVER|ANSWER"
resolvectl status                        # Linux (systemd-resolved)
ipconfig /displaydns   &  ipconfig /flushdns     # Windows
```
> [!example] Leitura do TTL
> A primeira resposta vem com `TTL 3600`. Uma segunda consulta 10 minutos depois mostra `TTL 3000`: o contador do cache desce a cada segundo. Quando chega a 0, a entrada expira e o resolvedor consulta novamente o autoritativo.

## Boas práticas
- Configure **dois resolvedores** (primário e secundário) nos clientes.
- Em redes corporativas, use resolvedores internos com cache e *forwarding*, e registre consultas para auditoria.
- Valide DNSSEC no resolvedor; use portas de origem e IDs aleatórios (mitigação de envenenamento de cache).

## Erros comuns
> [!warning] Cuidado
> - Dizer "o DNS não propaga": o que "propaga" é a expiração de caches de diversos níveis.
> - Esquecer o cache do navegador e do SO ao testar mudanças.
> - Usar `ping` para testar DNS: o `ping` mistura resolução e ICMP; use `dig` ou `nslookup`.
> - **Envenenamento de cache** (resposta falsa aceita pelo resolvedor): mitigado com DNSSEC e randomização.

## Referências para aprofundar
- RFC 1034 (resolução), RFC 2308 (cache negativo), RFC 5452 (resistência a spoofing).
- DNSViz e Registro.br (tutoriais).

## Veja também
[[DNS hierarquia e registros]] · [[UDP]] · [[Requisicao web atravessando as camadas]] · [[_MOC - Camada de Aplicacao e Servicos]]

