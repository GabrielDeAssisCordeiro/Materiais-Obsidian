---
titulo: "Arquiteturas cliente-servidor e P2P"
aliases:
  - "Cliente-servidor"
  - "P2P"
  - "Peer-to-peer"
  - "Arquiteturas de aplicação"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[CDN]]"
  - "[[Proxies e load balancers]]"
  - "[[HTTP 1.1 HTTP 2 e HTTP 3]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# Arquiteturas cliente-servidor e P2P

## Resumo
Aplicações de rede seguem, em geral, uma de duas arquiteturas. No modelo **cliente-servidor**, um servidor sempre ativo, com endereço fixo, atende pedidos de muitos clientes. No modelo **peer-to-peer (P2P)**, cada participante age como cliente e servidor, compartilhando recursos diretamente com outros pares. Existem também **híbridos**, como a mensageria que usa servidor para descoberta e P2P para a transferência.

## Conceitos-chave
- **Cliente:** inicia a comunicação, não precisa estar sempre ligado, pode ter IP dinâmico.
- **Servidor:** espera pedidos, tem IP fixo (ou nome DNS) e deve ser altamente disponível.
- **Escalabilidade:** o servidor único é gargalo; usa-se **data center, balanceamento de carga e CDN**.
- **P2P:** autoescalável (mais pares = mais capacidade), mas difícil de gerenciar e de proteger. Exemplos: BitTorrent, blockchain, parte de videoconferência (WebRTC).
- **Arquitetura em camadas (n-tier):** apresentação, lógica de negócio e dados (web + aplicação + banco).
- **Microsserviços:** aplicação dividida em serviços pequenos que se comunicam por API (HTTP/gRPC).
- **Pub/sub e filas:** modelos assíncronos (MQTT, Kafka, RabbitMQ).

## Como funciona
```mermaid
graph TD
  subgraph "Cliente-servidor"
    C1[Cliente] --> S[Servidor]
    C2[Cliente] --> S
    C3[Cliente] --> S
  end
  subgraph "P2P"
    P1[Par] --- P2[Par]
    P2 --- P3[Par]
    P3 --- P1
    P1 --- P4[Par]
  end
```

| Aspecto | Cliente-servidor | P2P |
|---|---|---|
| Controle | Centralizado | Distribuído |
| Escalabilidade | Exige expansão do servidor | Cresce com os pares |
| Ponto único de falha | Sim (sem redundância) | Não |
| Segurança e gestão | Mais simples | Mais complexa |
| Exemplos | Web, e-mail, bancos de dados | BitTorrent, blockchain |

**Tempo de distribuição** de um arquivo de tamanho *F* para *N* pares (modelo de Kurose & Ross): no cliente-servidor, `D_cs ≥ max{ N·F / u_s , F / d_min }`; no P2P, `D_p2p ≥ max{ F / u_s , F / d_min , N·F / (u_s + Σu_i) }`, em que *u_s* é a banda de upload do servidor, *u_i* a de cada par e *d_min* a menor banda de download.

## Exemplo prático
> [!example] Distribuindo um arquivo de 15 Gbit
> Dados: F = 15.000 Mbit; servidor u_s = 30 Mbps; cada par u = 2 Mbps; d_min = 10 Mbps.
>
> **N = 10:**
> - Cliente-servidor: N·F / u_s = 10 × 15.000 / 30 = 5.000 s; F / d_min = 1.500 s → **5.000 s**.
> - P2P: F / u_s = 500 s; F / d_min = 1.500 s; N·F / (u_s + Σu) = 150.000 / (30 + 20) = 3.000 s → **3.000 s**.
>
> **N = 100:**
> - Cliente-servidor: 100 × 15.000 / 30 = **50.000 s**.
> - P2P: 1.500.000 / (30 + 200) ≈ **6.522 s**.
>
> Com 10 vezes mais pares, o tempo cliente-servidor aumenta 10 vezes; o P2P, pouco mais que dobra.

## Boas práticas
- Escolha a arquitetura pelo requisito: controle e simplicidade → cliente-servidor; distribuição massiva de conteúdo → P2P ou CDN.
- Projete servidores com **redundância** (múltiplas instâncias e balanceamento).
- Aplique autenticação e limite de taxa em APIs; trate clientes como não confiáveis.

## Erros comuns
> [!warning] Cuidado
> - Confundir "servidor" (papel de software) com "máquina grande": um notebook pode ser servidor.
> - Achar que P2P é sinônimo de ilegal: é uma arquitetura legítima (blockchain, WebRTC, atualizações distribuídas).
> - Esquecer o NAT: pares atrás de NAT exigem técnicas de travessia (STUN, ICE).

## Referências para aprofundar
- Kurose & Ross, seções 2.1 e 2.5 (P2P).
- Tanenbaum & van Steen, *Distributed Systems*.

## Veja também
[[CDN]] · [[Proxies e load balancers]] · [[HTTP 1.1 HTTP 2 e HTTP 3]] · [[_MOC - Camada de Aplicacao e Servicos]]

