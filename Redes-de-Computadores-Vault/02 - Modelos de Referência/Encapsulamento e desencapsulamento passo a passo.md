---
titulo: "Encapsulamento e desencapsulamento passo a passo"
aliases:
  - "Encapsulamento passo a passo"
  - "Desencapsulamento"
  - "Salto a salto"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[PDUs por camada]]"
  - "[[Modelo TCP-IP]]"
  - "[[Requisicao web atravessando as camadas]]"
  - "[[_MOC - Modelos de Referencia]]"
---

# Encapsulamento e desencapsulamento passo a passo

## Resumo
Esta nota acompanha, **passo a passo**, um dado indo de um host A a um servidor em outra rede, atravessando um switch e um router. O ponto central: os endereços **IP** permanecem do início ao fim, enquanto os endereços **MAC** são trocados a cada salto, porque o quadro só vale dentro do enlace local.

## Conceitos-chave
- **Encapsulamento (origem):** de cima para baixo; cada camada adiciona seu cabeçalho.
- **Desencapsulamento (destino):** de baixo para cima; cada camada remove seu cabeçalho e entrega o conteúdo à de cima.
- **Gateway padrão:** router da rede local para onde o host envia tudo que não é local.
- **Decisão local ou remota:** o host compara o IP de destino com sua máscara para decidir se envia direto ou ao gateway.
- **TTL:** campo do IP decrementado a cada router; ao chegar a 0, o pacote é descartado.

## Como funciona
Cenário: PC A (`192.168.1.10`, MAC `AA`) envia dados ao servidor S (`203.0.113.10`) via router R (interface LAN `192.168.1.1`, MAC `R1`; interface WAN com MAC `R2`).

```mermaid
sequenceDiagram
    participant A as PC A
    participant SW as Switch
    participant R as Router
    participant S as Servidor
    A->>SW: Quadro: MAC dst=R1, src=AA | IP 192.168.1.10→203.0.113.10 | TCP | Dados
    SW->>R: Encaminha pelo MAC R1 (L2 apenas)
    Note over R: Remove o quadro, lê o IP, consulta a tabela de rotas, TTL-1
    R->>S: Novo quadro: MAC dst=S, src=R2 | mesmo IP | TCP | Dados
    Note over S: Desencapsula Ethernet, IP, TCP e entrega à aplicação
```

1. **Aplicação (A):** gera os dados (ex.: requisição HTTP).
2. **Transporte (A):** adiciona cabeçalho TCP (porta origem 49152, destino 80).
3. **Rede (A):** adiciona cabeçalho IP (origem `192.168.1.10`, destino `203.0.113.10`). O destino não está na sub-rede `/24`, então será enviado ao gateway.
4. **Enlace (A):** descobre o MAC do gateway por ARP e monta o quadro com destino **MAC de R**.
5. **Switch:** consulta a tabela MAC e encaminha o quadro pela porta correta, sem alterar nada.
6. **Router:** desencapsula até o IP, decide o próximo salto, decrementa o TTL, **recria** o cabeçalho de enlace e envia.
7. **Destino (S):** desencapsula o quadro, o pacote e o segmento; entrega os dados à porta 80.

| Campo | Muda a cada salto? |
|---|---|
| MAC origem e destino | **Sim** |
| TTL do IP | **Sim** (−1) |
| IP origem e destino | Não (exceto com NAT) |
| Portas TCP | Não (exceto com PAT) |

## Exemplo prático
> [!example] Tamanho final
> Dados de 500 bytes → segmento de 520 → pacote de 540 → quadro de 558 bytes (14 de cabeçalho Ethernet + 540 + 4 de FCS). Se o enlace do router para o servidor fosse PPP ou outro, o quadro teria formato e tamanho diferentes, mas o pacote IP seria o mesmo.

## Boas práticas
- No Wireshark, confira os MACs de cada lado do router para comprovar que mudam.
- Verifique o gateway padrão quando "a rede local funciona mas a Internet não".

## Erros comuns
> [!warning] Cuidado
> - Achar que o MAC do destino final aparece no quadro enviado ao gateway: aparece o MAC do **gateway**.
> - Esquecer o ARP: sem resolver o MAC do gateway, o primeiro pacote fica na espera.
> - Ignorar o NAT: ele altera IP e porta de origem ao sair para a Internet.

## Referências para aprofundar
- RFC 1122 (envio local vs. remoto) e RFC 826 (ARP).
- Kurose & Ross, seção 1.5.

## Veja também
[[PDUs por camada]] · [[Modelo TCP-IP]] · [[Requisicao web atravessando as camadas]] · [[Encapsulamento - visao geral]] · [[_MOC - Modelos de Referencia]]

