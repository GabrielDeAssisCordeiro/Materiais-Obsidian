---
titulo: "ping e traceroute"
aliases:
  - "ping"
  - "traceroute"
  - "tracert"
  - "mtr"
  - "pathping"
tags:
  - "redesdecomputadores"
  - "troubleshooting"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[ICMP]]"
  - "[[Metodologias de troubleshooting]]"
  - "[[IPv4 cabecalho]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# ping e traceroute

## Resumo
`ping` e `traceroute` (`tracert` no Windows) são as duas ferramentas de diagnóstico mais usadas. O **ping** testa a alcançabilidade de um destino e mede **latência** e **perda**; o **traceroute** descobre o **caminho** (saltos) e onde o atraso ou a falha aparece. Ambos se baseiam no [[ICMP]] e no campo TTL do [[IPv4 cabecalho]].

## Conceitos-chave
- **Ping:** envia *Echo Request* (ICMP tipo 8) e espera *Echo Reply* (tipo 0). Mostra RTT por pacote, perda e estatísticas.
- **Traceroute:** envia pacotes com TTL crescente (1, 2, 3...); cada router que descarta o pacote responde *Time Exceeded* (tipo 11), revelando seu IP. Linux usa UDP por padrão (e ICMP com `-I`); Windows usa ICMP.
- **mtr / pathping:** combinam ping e traceroute, com estatísticas contínuas por salto.
- **Asteriscos (`* * *`):** o salto não respondeu (filtro ou limitação de taxa de ICMP), mas o tráfego pode passar normalmente.
- **TTL na resposta:** ajuda a estimar a distância (64, 128 ou 255 iniciais).
- **Jitter:** variação do RTT (no ping do Linux, aproximada pelo `mdev`).

## Como funciona
```mermaid
sequenceDiagram
    participant H as Host
    participant R1 as Router 1
    participant R2 as Router 2
    participant D as Destino
    H->>R1: TTL=1
    R1-->>H: Time Exceeded (R1)
    H->>R2: TTL=2
    R2-->>H: Time Exceeded (R2)
    H->>D: TTL=3
    D-->>H: Resposta (destino)
```

| Opção | Linux | Windows |
|---|---|---|
| Quantidade de pacotes | `ping -c 4 host` | `ping -n 4 host` |
| Contínuo | `ping host` | `ping -t host` |
| Tamanho dos dados | `-s 1472` | `-l 1472` |
| Não fragmentar | `-M do` | `-f` |
| Origem | `-I eth0` / `-I IP` | `-S IP` |
| Traçar caminho | `traceroute -n host` | `tracert -d host` |

## Exemplo prático
```text
$ ping -c 4 8.8.8.8
64 bytes from 8.8.8.8: icmp_seq=1 ttl=117 time=12.4 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=117 time=12.1 ms
64 bytes from 8.8.8.8: icmp_seq=3 ttl=117 time=13.1 ms
64 bytes from 8.8.8.8: icmp_seq=4 ttl=117 time=11.9 ms
4 packets transmitted, 4 received, 0% packet loss
rtt min/avg/max/mdev = 11.9/12.4/13.1/0.5 ms

$ traceroute -n 8.8.8.8
 1  192.168.1.1     1.1 ms   1.0 ms   1.1 ms
 2  200.100.0.1     8.3 ms   8.1 ms   8.4 ms
 3  * * *
 4  72.14.1.5      11.9 ms  12.0 ms  11.8 ms
 5  8.8.8.8        12.3 ms  12.2 ms  12.5 ms
```
> [!example] Leitura
> **Perda 0%**, RTT médio 12,4 ms e jitter ≈ 0,5 ms: caminho saudável. No traceroute, o salto 3 não respondeu, mas os seguintes sim, então **não é uma falha** (apenas filtro ICMP). Se houvesse salto com RTT altíssimo **e** os seguintes também altos, o gargalo estaria nesse salto; se só **um** salto intermediário está alto e os seguintes normais, é limitação de resposta ICMP daquele router.
>
> **Descobrir o MTU:** `ping -M do -s 1472 8.8.8.8` (1.472 + 28 de cabeçalhos = 1.500). Se falhar, reduza o valor até funcionar.

```bash
# monitoramento simples de perda
ping -c 100 -i 0.2 192.168.1.1 | tail -2
mtr -rwzc 50 8.8.8.8            # relatório de 50 ciclos
```

## Boas práticas
- Teste em ordem: loopback → gateway → IP externo → nome.
- Use `-n`/`-d` para evitar a resolução de nomes (mais rápido, sem confusão com DNS).
- Faça testes por períodos longos e em horários diferentes para detectar intermitência.
- Compare o caminho de ida e de volta (podem ser assimétricos).

## Erros comuns
> [!warning] Cuidado
> - Concluir "host fora do ar" porque o ping falhou (ICMP pode estar filtrado).
> - Interpretar perda no salto intermediário como perda real do enlace, se os saltos seguintes não mostram perda.
> - Ignorar a assimetria de rotas.
> - Usar ping com pacotes muito grandes e sem necessidade.

## Referências para aprofundar
- RFC 792, RFC 1191; manuais `ping(8)`, `traceroute(8)` e `mtr(8)`.
- Documentação do Microsoft `pathping`.

## Veja também
[[ICMP]] · [[Metodologias de troubleshooting]] · [[Comandos de interface e resolucao]] · [[IPv4 cabecalho]] · [[_MOC - Gerenciamento e Troubleshooting]]

