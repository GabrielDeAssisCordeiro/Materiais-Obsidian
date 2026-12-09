---
titulo: "Proxies e load balancers"
aliases:
  - "Proxy"
  - "Reverse proxy"
  - "Load balancer"
  - "Balanceador de carga"
  - "Nginx"
  - "HAProxy"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[CDN]]"
  - "[[HTTPS]]"
  - "[[Arquiteturas cliente-servidor e P2P]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# Proxies e load balancers

## Resumo
Um **proxy** é um intermediário que recebe requisições e as encaminha em nome de outro. O **forward proxy** age pelos **clientes** (controle de saída, cache, filtro); o **reverse proxy** age pelos **servidores** (protege, distribui e acelera). Um **load balancer** (balanceador de carga) distribui as requisições entre vários servidores para aumentar a capacidade e a disponibilidade; na prática, é um tipo de reverse proxy (L7) ou de dispositivo de camada 4.

## Conceitos-chave
- **Forward proxy:** clientes configurados para sair por ele (Squid). Aplica políticas, cache e autenticação. **Proxy transparente:** intercepta o tráfego sem configuração no cliente.
- **Reverse proxy:** fica na frente dos servidores (Nginx, HAProxy, Envoy). Termina TLS, faz cache e roteia por URL ou host.
- **Balanceador L4:** decide por IP e porta (TCP/UDP), muito rápido, sem ler o conteúdo.
- **Balanceador L7:** entende HTTP e decide por URL, cabeçalhos ou cookies.
- **Algoritmos:** round-robin, **round-robin ponderado**, **menos conexões**, hash de IP (afinidade) e menor latência.
- **Health checks:** testes periódicos que retiram servidores com falha do pool.
- **Persistência de sessão (sticky):** mantém o cliente no mesmo servidor (cookie ou hash).
- **Cabeçalhos de repasse:** `X-Forwarded-For` e `X-Forwarded-Proto` preservam o IP original do cliente.
- **Alta disponibilidade do próprio balanceador:** par ativo/passivo com VRRP (keepalived) ou anycast.

## Como funciona
```mermaid
graph LR
  C1[Cliente] --> LB["Load balancer / reverse proxy VIP 203.0.113.10"]
  C2[Cliente] --> LB
  LB --> S1["Servidor 1 10.0.0.11"]
  LB --> S2["Servidor 2 10.0.0.12"]
  LB --> S3["Servidor 3 10.0.0.13"]
```

| Algoritmo | Como escolhe | Quando usar |
|---|---|---|
| Round-robin | Em sequência | Servidores iguais, requisições parecidas |
| Ponderado | Proporcional ao peso | Servidores de capacidades diferentes |
| Menos conexões | Servidor com menos conexões ativas | Requisições longas ou desiguais |
| Hash do IP | Mesmo IP, mesmo servidor | Afinidade simples |

| Aspecto | L4 | L7 |
|---|---|---|
| Decisão | IP e porta | URL, cabeçalhos, cookies |
| Velocidade | Muito alta | Alta (mais processamento) |
| Terminação TLS | Normalmente não | Sim |
| Recursos | Simples | Roteamento por conteúdo, WAF, reescrita |

## Exemplo prático
```nginx
upstream app {
    least_conn;
    server 10.0.0.11:8080 weight=2 max_fails=3 fail_timeout=10s;
    server 10.0.0.12:8080;
    server 10.0.0.13:8080 backup;
}
server {
    listen 443 ssl;
    server_name exemplo.com;
    ssl_certificate     /etc/ssl/fullchain.pem;
    ssl_certificate_key /etc/ssl/key.pem;
    location / {
        proxy_pass http://app;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```
> [!example] Peso e capacidade
> Servidor 1 com `weight=2` recebe o dobro de requisições do servidor 2. Em 300 requisições: S1 = 200 e S2 = 100 (o servidor 3, marcado como `backup`, só entra se os outros falharem).

## Boas práticas
- Faça **health checks** que testem a aplicação (ex.: `/saude`), e não só a porta.
- Garanta redundância do próprio balanceador e capacidade de reserva (N+1).
- Centralize a **terminação TLS** e registre `X-Forwarded-For` nos logs da aplicação.
- Limite taxa e tamanho de requisição no proxy.

## Erros comuns
> [!warning] Cuidado
> - Perder o IP real do cliente (todos aparecem com o IP do balanceador).
> - Sessões em memória sem persistência ou sem sessão compartilhada: usuários "deslogam" ao trocar de servidor.
> - Confiar em `X-Forwarded-For` vindo de clientes não confiáveis (falsificável).
> - Balanceador como ponto único de falha.

## Referências para aprofundar
- Documentação do Nginx, HAProxy e Envoy.
- Squid Cache Wiki.

## Veja também
[[CDN]] · [[HTTPS]] · [[Arquiteturas cliente-servidor e P2P]] · [[HTTP 1.1 HTTP 2 e HTTP 3]] · [[_MOC - Camada de Aplicacao e Servicos]]

