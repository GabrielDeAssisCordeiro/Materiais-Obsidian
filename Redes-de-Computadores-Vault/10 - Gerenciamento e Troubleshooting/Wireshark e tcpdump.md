---
titulo: "Wireshark e tcpdump"
aliases:
  - "Wireshark"
  - "tcpdump"
  - "Captura de pacotes"
  - "Filtros BPF"
  - "pcap"
tags:
  - "redesdecomputadores"
  - "troubleshooting"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Metodologias de troubleshooting]]"
  - "[[TCP handshake e encerramento de conexao]]"
  - "[[TCP cabecalho]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Wireshark e tcpdump

## Resumo
**Wireshark** (interface gráfica) e **tcpdump** (linha de comando) capturam e analisam pacotes que passam por uma interface. A captura mostra a **verdade da rede**: o que realmente foi enviado e recebido, em cada camada. É a ferramenta final quando os comandos simples não explicam o problema. Capture **somente** em redes sob sua responsabilidade e respeitando privacidade e legislação (LGPD).

## Conceitos-chave
- **Captura (pcap/pcapng):** arquivo com os pacotes brutos; pode ser aberto em outra máquina.
- **Filtro de captura (BPF):** limita **o que é gravado** (sintaxe do tcpdump). Reduz volume.
- **Filtro de exibição (Wireshark):** esconde pacotes já capturados; sintaxe própria e mais rica.
- **Modo promíscuo / monitor:** a placa aceita quadros não destinados a ela; em redes com switches, só se veem o tráfego do próprio host, de broadcast, ou de um espelhamento.
- **Posicionamento:** **SPAN/port mirroring** no switch, **TAP** de rede ou captura no próprio host/servidor.
- **Ferramentas do Wireshark:** *Follow TCP Stream*, *Conversations*, *I/O Graphs*, **Expert Information** (retransmissões, janelas zero, duplicatas).
- **TLS:** o conteúdo HTTPS é cifrado; para depuração própria, use `SSLKEYLOGFILE` no navegador/cliente e carregue o log no Wireshark.

## Como funciona
```mermaid
graph LR
  A[Host ou servidor] -->|Tráfego| SW[Switch com SPAN]
  SW -->|Cópia| M[Máquina de análise: Wireshark]
  M --> F[Filtros e estatísticas]
```

**Filtros de captura (BPF / tcpdump):**

| Objetivo | Filtro |
|---|---|
| Um host | `host 192.168.1.10` |
| Uma porta | `port 443` |
| Rede | `net 10.0.0.0/8` |
| Só TCP SYN | `tcp[tcpflags] & tcp-syn != 0` |
| Excluir SSH | `not port 22` |
| ICMP | `icmp` |

**Filtros de exibição (Wireshark):**

| Objetivo | Filtro |
|---|---|
| IP | `ip.addr == 192.168.1.10` |
| Handshakes iniciais | `tcp.flags.syn == 1 && tcp.flags.ack == 0` |
| Retransmissões | `tcp.analysis.retransmission` |
| Janela zero | `tcp.analysis.zero_window` |
| DNS de um nome | `dns.qry.name contains "exemplo"` |
| ClientHello TLS | `tls.handshake.type == 1` |
| Respostas HTTP 5xx | `http.response.code >= 500` |
| Atrasos > 1 s | `frame.time_delta > 1` |
| ARP | `arp` |

## Exemplo prático
```bash
# Captura: tráfego HTTPS de um host, salvando em arquivo, sem resolver nomes
sudo tcpdump -i eth0 -nn -s 0 -w captura.pcap 'host 192.168.1.10 and port 443'
# Leitura posterior (e filtros extras)
tcpdump -nn -r captura.pcap 'tcp[tcpflags] & tcp-syn != 0' | head
# Captura rotativa (evita encher o disco): 10 arquivos de 100 MB
sudo tcpdump -i eth0 -nn -w cap-%F.pcap -C 100 -W 10
```
> [!example] Diagnosticando lentidão
> 1. Abra a captura e use **Statistics → Conversations → TCP** e ordene por *Duration*/*Bytes*.
> 2. Aplique `tcp.analysis.retransmission`: **muitas retransmissões** apontam perda (cabo, Wi-Fi, congestionamento).
> 3. Em **Statistics → TCP Stream Graphs → Round Trip Time**, veja se o RTT cresce (fila).
> 4. Se `tcp.analysis.zero_window` aparece, o **receptor** está sobrecarregado ([[TCP sequencia ACK e janela deslizante]]).
> 5. Se o tempo entre o `SYN` e o `SYN+ACK` é alto, a lentidão está na rede/servidor; se o *GET* demora a ser respondido, no servidor de aplicação.

## Boas práticas
- Capture o mínimo necessário (filtro de captura, `-s` adequado) e proteja os arquivos: podem conter dados sensíveis.
- Sincronize o horário (NTP) das máquinas ao correlacionar capturas de pontos diferentes.
- Capture **nos dois lados** do problema para saber onde o pacote se perde.
- Use perfis do Wireshark e colunas personalizadas (TCP stream, delta de tempo).
- Anonimize ou apague capturas após o uso, conforme a política da empresa.

## Erros comuns
> [!warning] Cuidado
> - Capturar tráfego de terceiros ou sem autorização.
> - Esperar ver o tráfego de outros hosts em uma porta comum de switch (sem SPAN).
> - Esquecer o *checksum offload*: a placa calcula o checksum depois da captura e o Wireshark mostra "incorreto" falsamente.
> - Disco cheio por captura contínua sem rotação.

## Referências para aprofundar
- wireshark.org (guia do usuário), `tcpdump(8)` e `pcap-filter(7)`.
- Chappell, *Wireshark Network Analysis*.

## Veja também
[[TCP handshake e encerramento de conexao]] · [[TCP cabecalho]] · [[Metodologias de troubleshooting]] · [[Modelo OSI]] · [[_MOC - Gerenciamento e Troubleshooting]]

