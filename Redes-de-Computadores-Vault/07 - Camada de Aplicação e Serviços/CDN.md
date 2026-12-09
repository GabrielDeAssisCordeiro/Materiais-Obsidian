---
titulo: "CDN"
aliases:
  - "CDN"
  - "Content Delivery Network"
  - "Edge cache"
  - "Anycast"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[HTTP 1.1 HTTP 2 e HTTP 3]]"
  - "[[DNS resolucao e cache]]"
  - "[[Proxies e load balancers]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# CDN

## Resumo
Uma **CDN** (*Content Delivery Network*) é uma rede geograficamente distribuída de servidores de borda (*edge*) que guardam **cópias em cache** do conteúdo e o entregam ao usuário a partir do ponto mais próximo. Reduz a **latência**, alivia o servidor de origem, absorve picos de acesso e ajuda a mitigar ataques de negação de serviço. Provedores conhecidos: Cloudflare, Akamai, Fastly e Amazon CloudFront.

## Conceitos-chave
- **Origem (origin):** servidor que contém o conteúdo original.
- **Edge / PoP (ponto de presença):** servidor ou datacenter da CDN próximo ao usuário.
- **Cache hit / miss:** *hit* = o edge já tem o objeto; *miss* = precisa buscar na origem.
- **Cache hit ratio:** percentual de acertos; quanto maior, melhor o desempenho.
- **TTL e `Cache-Control`:** definem por quanto tempo o conteúdo fica em cache (`max-age`, `s-maxage`, `no-store`).
- **Roteamento do usuário ao edge:** por **DNS** (o resolvedor devolve o IP do edge mais próximo) ou por **anycast** (mesmo IP anunciado de vários locais via BGP).
- **Purge/invalidação:** remove objetos antes de expirar. **Origin shield:** camada intermediária que reduz acessos à origem.
- **Conteúdo estático vs. dinâmico:** estáticos (imagens, JS, CSS, vídeos) são ótimos para cache; dinâmicos podem usar aceleração de conexão e cache curto.

## Como funciona
```mermaid
sequenceDiagram
    participant U as Usuário (São Paulo)
    participant E as Edge da CDN (São Paulo)
    participant O as Origem (Virgínia, EUA)
    U->>E: GET /logo.png
    alt Cache hit
        E-->>U: 200 OK do cache (rápido)
    else Cache miss
        E->>O: GET /logo.png
        O-->>E: 200 OK + Cache-Control
        E-->>U: 200 OK (e guarda em cache)
    end
```

Além de cache, o edge geralmente faz **terminação TLS** próxima ao cliente (o handshake leva 1 RTT curto), mantém conexões persistentes com a origem, comprime (brotli/gzip), suporta HTTP/2 e HTTP/3 e oferece **WAF** e proteção DDoS.

## Exemplo prático
> [!example] Latência média com CDN
> RTT usuário→edge = 15 ms; edge→origem = 150 ms. Com **hit ratio de 90%**:
> - Hit: 15 ms (90% das requisições).
> - Miss: 15 + 150 = 165 ms (10%).
> - Média = 0,9 × 15 + 0,1 × 165 = 13,5 + 16,5 = **30 ms**.
> Sem CDN, todas as requisições custariam ≈ 150 ms: a CDN reduz a latência média em **80%**. Cada 1 ponto percentual a mais no hit ratio reduz ainda mais o valor médio (1,5 ms nesse cenário).

```bash
curl -sI https://exemplo.com/logo.png | grep -iE "cache|age|server|via"
# Cabeçalhos típicos: Cache-Control: public, max-age=86400 / X-Cache: HIT / Age: 1234
dig exemplo.com +short       # IPs diferentes conforme a localização do resolvedor
```

## Boas práticas
- Use nomes de arquivo com **hash/versão** (`app.3f9a.js`) e TTL longo; invalide apenas o HTML.
- Configure `Vary` com cuidado e normalize chaves de cache (query strings desnecessárias reduzem o hit ratio).
- Proteja a origem: aceite conexões apenas dos IPs da CDN e use HTTPS entre CDN e origem.
- Monitore hit ratio, latência por região e custo de saída.

## Erros comuns
> [!warning] Cuidado
> - Cachear conteúdo personalizado (carrinho, dados de usuário) e entregá-lo a outro usuário.
> - Esquecer o *purge* após uma publicação urgente.
> - Deixar a origem acessível diretamente, o que permite contornar a proteção da CDN.
> - Cookies em todos os recursos estáticos, que impedem o cache.

## Referências para aprofundar
- RFC 9111 (cache HTTP), RFC 7234 (anterior).
- Documentação de Cloudflare, Fastly e CloudFront.

## Veja também
[[HTTP 1.1 HTTP 2 e HTTP 3]] · [[DNS resolucao e cache]] · [[Proxies e load balancers]] · [[Arquiteturas cliente-servidor e P2P]] · [[_MOC - Camada de Aplicacao e Servicos]]

