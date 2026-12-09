---
titulo: "Modelo OSI"
aliases:
  - "OSI"
  - "Open Systems Interconnection"
  - "Modelo de 7 camadas"
  - "ISO 7498"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Modelo TCP-IP]]"
  - "[[Comparacao OSI vs TCP-IP]]"
  - "[[PDUs por camada]]"
  - "[[_MOC - Modelos de Referencia]]"
---

# Modelo OSI

## Resumo
O **modelo OSI** (*Open Systems Interconnection*, ISO 7498) divide a comunicação em rede em **sete camadas**, cada uma com uma responsabilidade bem definida. Ele não é implementado como pilha de produção, mas é a **linguagem comum** de quem trabalha com redes: falamos em "problema de camada 2", "firewall de camada 7" ou "switch L3".

## Conceitos-chave
- **Camada:** conjunto de funções que presta serviço à camada acima e usa o serviço da camada abaixo.
- **Interface e protocolo:** a *interface* liga camadas adjacentes no mesmo dispositivo; o *protocolo* define a conversa entre camadas **pares** em dispositivos distintos.
- **Independência:** é possível trocar a tecnologia de uma camada (Wi-Fi no lugar de Ethernet) sem alterar as demais.
- **Mnemônico (de cima para baixo):** *Ainda Preciso Sempre Tomar Remédio Evitando Fadiga* (Aplicação, Apresentação, Sessão, Transporte, Rede, Enlace, Física).

## Como funciona
| Nº | Camada | Função principal | PDU | Exemplos |
|---|---|---|---|---|
| 7 | Aplicação | Interface com o usuário e serviços de rede | Dados | HTTP, DNS, SMTP, SSH |
| 6 | Apresentação | Formato, compressão, criptografia | Dados | TLS (na prática), JPEG, UTF-8 |
| 5 | Sessão | Abrir, manter e encerrar diálogos | Dados | RPC, NetBIOS, sessões |
| 4 | Transporte | Comunicação processo a processo, confiabilidade | Segmento / datagrama | TCP, UDP, QUIC |
| 3 | Rede | Endereçamento lógico e roteamento | Pacote | IP, ICMP, OSPF |
| 2 | Enlace | Entrega no mesmo enlace, endereços MAC, detecção de erros | Quadro | Ethernet, Wi-Fi, PPP |
| 1 | Física | Transmissão de bits no meio | Bits | Cabos, fibra, rádio, hubs |

```mermaid
flowchart TB
  L7[7 Aplicação] --- L6[6 Apresentação] --- L5[5 Sessão] --- L4[4 Transporte] --- L3[3 Rede] --- L2[2 Enlace] --- L1[1 Física]
```

As camadas 1 a 3 são chamadas de **camadas de rede** (ou do meio) e as camadas 4 a 7 de **camadas de host**. Dispositivos também se classificam por camada: hub (L1), switch (L2), router e switch L3 (L3), firewall de aplicação e load balancer (L4 a L7).

## Exemplo prático
> [!example] Troubleshooting por camadas
> O site não abre. Siga de baixo para cima: **L1** o cabo está conectado e o link sobe? **L2** o switch aprendeu o MAC do host (VLAN correta)? **L3** o host tem IP e consegue dar `ping` no gateway? **L4** a porta 443 do servidor está acessível? **L7** o serviço HTTP responde corretamente? Cada resposta "não" delimita o problema.

## Boas práticas
- Use o OSI como **mapa mental** para localizar falhas e conversar com a equipe.
- Associe cada protocolo à sua camada; protocolos como TLS e ARP não se encaixam perfeitamente, mas a associação aproximada ajuda.

## Erros comuns
> [!warning] Cuidado
> - Pensar que a Internet "usa" o OSI. Ela usa o [[Modelo TCP-IP]]; o OSI é referência didática.
> - Tentar encaixar cada protocolo em exatamente uma camada: apresentação e sessão são, na prática, absorvidas pela aplicação.
> - Confundir camada 2 (MAC, local) com camada 3 (IP, fim a fim).

## Referências para aprofundar
- ISO/IEC 7498-1 e ITU-T X.200.
- Kurose & Ross, seção 1.5.

## Veja também
[[Modelo TCP-IP]] · [[Comparacao OSI vs TCP-IP]] · [[PDUs por camada]] · [[Encapsulamento - visao geral]] · [[_MOC - Modelos de Referencia]]

