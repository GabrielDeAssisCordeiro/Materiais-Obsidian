---
titulo: "Roteiro de estudos"
aliases:
  - "Trilha de 10 semanas"
  - "Plano de estudos"
tags:
  - "redesdecomputadores"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Home]]"
  - "[[Como usar este vault]]"
  - "[[_MOC - Modelos de Referencia]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# Roteiro de estudos

## Resumo
Trilha de **10 semanas** com cerca de 6 a 8 horas de estudo por semana (teoria, prática e revisão). Marque as caixas conforme avançar. O plano parte de [[Home]]; se precisar de ajuda com o ambiente, leia [[Como usar este vault]].

## Conceitos-chave
- **Ritmo:** 3 sessões de teoria, 1 de laboratório e 1 de revisão por semana.
- **Regra dos 80%:** só avance se acertar pelo menos 80% das questões do bloco.
- **Revisão espaçada:** refaça flashcards em 1, 3, 7 e 14 dias.

## Como funciona

### Semana 1 - Fundamentos e modelos de referência

MOCs da semana: [[_MOC - Fundamentos]] · [[_MOC - Modelos de Referencia]]

- [ ] [[O que e uma rede]]
- [ ] [[Historia e evolucao da Internet]]
- [ ] [[Tipos de rede - PAN LAN MAN WAN]]
- [ ] [[Topologias de rede]]
- [ ] [[Comutacao de circuitos e de pacotes]]
- [ ] [[Meios de transmissao]]
- [ ] [[Desempenho de redes]]
- [ ] [[Encapsulamento - visao geral]]
- [ ] [[Padronizacao - IETF IEEE ITU e RFCs]]
- [ ] Modelo OSI e TCP/IP, PDUs, encapsulamento passo a passo
- [ ] Revisar flashcards e questões da semana

### Semana 2 - Camada física e enlace

MOCs da semana: [[_MOC - Camada Fisica e Enlace]]

- [ ] Sinais, codificação e cabeamento
- [ ] Ethernet, MAC e quadro Ethernet
- [ ] Detecção de erros (CRC, paridade) e CSMA/CD
- [ ] Switch e tabela MAC
- [ ] VLANs, 802.1Q e trunking
- [ ] STP/RSTP, LACP e ARP
- [ ] Revisar flashcards e questões da semana

### Semana 3 - Camada de rede e endereçamento

MOCs da semana: [[_MOC - Camada de Rede e Enderecamento]]

- [ ] IPv4: cabeçalho, classes, CIDR e máscaras
- [ ] Subnetting e VLSM (exercícios resolvidos)
- [ ] Endereços privados, NAT e PAT
- [ ] IPv6: formato, tipos, SLAAC e transição
- [ ] ICMP, fragmentação e MTU
- [ ] DHCP e DHCPv6
- [ ] Revisar flashcards e questões da semana

### Semana 4 - Roteamento e comutação

MOCs da semana: [[_MOC - Roteamento e Comutacao]]

- [ ] Tabela de roteamento, rotas estáticas e padrão
- [ ] Vetor de distância vs. estado de enlace
- [ ] RIP, OSPF, EIGRP e BGP
- [ ] Distância administrativa, métricas e redistribuição
- [ ] Roteamento entre VLANs, HSRP/VRRP e QoS
- [ ] Revisar flashcards e questões da semana

### Semana 5 - Transporte e início de aplicação

MOCs da semana: [[_MOC - Camada de Transporte]] · [[_MOC - Camada de Aplicacao e Servicos]]

- [ ] Portas, sockets e multiplexação
- [ ] UDP e TCP (handshake, janela, congestionamento)
- [ ] QUIC e comparação TCP vs. UDP
- [ ] DNS: hierarquia, registros e resolução
- [ ] Revisar flashcards e questões da semana

### Semana 6 - Aplicação e redes sem fio

MOCs da semana: [[_MOC - Camada de Aplicacao e Servicos]] · [[_MOC - Redes Sem Fio e Moveis]]

- [ ] HTTP/1.1, HTTP/2, HTTP/3 e HTTPS
- [ ] E-mail, FTP/SFTP, SSH, NTP, SNMP e SMB
- [ ] CDN, proxies e load balancers
- [ ] Wi-Fi 802.11, canais, CSMA/CA e segurança
- [ ] Bluetooth, celular 4G/5G e IoT
- [ ] Revisar flashcards e questões da semana

### Semana 7 - Segurança de redes

MOCs da semana: [[_MOC - Seguranca de Redes]]

- [ ] Princípios CIA e ameaças em nível conceitual
- [ ] Firewalls, ACLs e DMZ
- [ ] IDS/IPS, VPN, TLS e PKI
- [ ] 802.1X/RADIUS, Zero Trust e segmentação
- [ ] Port security, DHCP snooping, DAI e hardening
- [ ] Revisar flashcards e questões da semana

### Semana 8 - Gerenciamento e troubleshooting

MOCs da semana: [[_MOC - Gerenciamento e Troubleshooting]]

- [ ] Metodologias de troubleshooting
- [ ] ping, traceroute, dig, ip, ss, arp e nmap defensivo
- [ ] Wireshark e tcpdump
- [ ] SNMP, syslog, NetFlow e monitoramento
- [ ] Documentação e gestão de mudanças
- [ ] Revisar flashcards e questões da semana

### Semana 9 - Redes modernas

MOCs da semana: [[_MOC - Redes Modernas]] · [[_MOC - Laboratorios Praticos]]

- [ ] Virtualização, SDN, OpenFlow e NFV
- [ ] SD-WAN e redes em nuvem
- [ ] Spine-leaf e VXLAN
- [ ] Automação (Ansible, Netmiko, NETCONF/YANG)
- [ ] Containers, Kubernetes CNI, edge e IPv6 em produção
- [ ] Revisar flashcards e questões da semana

### Semana 10 - Laboratórios e revisão geral

MOCs da semana: [[_MOC - Laboratorios Praticos]] · [[_MOC - Revisao]] · [[_MOC - Glossario]]

- [ ] Concluir os 8 laboratórios práticos
- [ ] Revisar todos os flashcards
- [ ] Resolver as 60 questões e refazer as erradas
- [ ] Consultar o glossário nos pontos fracos
- [ ] Simulado final cronometrado
- [ ] Revisar flashcards e questões da semana

```mermaid
gantt
    title Trilha de 10 semanas
    dateFormat  YYYY-MM-DD
    axisFormat  S%W
    section Núcleo
    Fundamentos e modelos       :a1, 2026-01-05, 7d
    Física e enlace             :a2, after a1, 7d
    Rede e endereçamento        :a3, after a2, 7d
    Roteamento e comutação      :a4, after a3, 7d
    Transporte e aplicação      :a5, after a4, 14d
    section Especialização
    Segurança                   :b1, after a5, 7d
    Troubleshooting             :b2, after b1, 7d
    Redes modernas              :b3, after b2, 7d
    section Consolidação
    Labs e revisão              :c1, after b3, 7d
```

## Exemplo prático
> [!example] Semana típica
> Segunda a quarta: leitura e exercícios de uma pasta. Quinta: um laboratório. Sexta: flashcards e questões. Fim de semana: registrar dúvidas em uma nota baseada em [[Template - Nota diaria de estudo]].

## Boas práticas
> [!tip] Mantenha o ritmo
> Seis horas semanais constantes rendem mais que um maratona no fim de semana. Se atrasar uma semana, estenda o plano em vez de pular conteúdo.

## Erros comuns
> [!warning] Armadilha
> Fazer só leitura. Subnetting, OSPF e Wireshark só ficam sólidos com prática repetida.

## Referências para aprofundar
- Trilhas de certificação CCNA (200-301) como guia de profundidade.
- Cursos gratuitos Cisco Networking Academy.

## Veja também
[[Home]] · [[Como usar este vault]] · [[_MOC - Revisao]]

