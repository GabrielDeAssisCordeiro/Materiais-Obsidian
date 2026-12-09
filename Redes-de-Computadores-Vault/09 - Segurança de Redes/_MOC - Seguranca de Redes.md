---
titulo: "MOC - Segurança de Redes"
aliases:
  - "Segurança de Redes"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "moc"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Principios de seguranca CIA e ameacas]]"
  - "[[Firewalls]]"
  - "[[ACLs]]"
  - "[[DMZ]]"
  - "[[Home]]"
---

# MOC - Segurança de Redes

## Resumo
Mapa de segurança de redes com foco **defensivo**: princípios, controles de perímetro e internos, criptografia e identidade, proteção da camada 2 e endurecimento dos próprios equipamentos de rede.

## Conceitos-chave
CIA, defesa em profundidade, default deny, menor privilégio, segmentação, TLS, PKI e AAA.

## Como funciona
Ordem de estudo:

1. [[Principios de seguranca CIA e ameacas]]: Tríade CIA, ameaças conceituais e defesa em profundidade
2. [[Firewalls]]: Stateless, stateful, NGFW e WAF
3. [[ACLs]]: ACLs padrão e estendidas, wildcard e ordem
4. [[DMZ]]: Zona desmilitarizada e políticas entre zonas
5. [[IDS e IPS]]: Detecção e prevenção de intrusão, tuning
6. [[VPN IPsec SSL e WireGuard]]: Túneis seguros com IPsec, TLS e WireGuard
7. [[TLS certificados e PKI]]: Criptografia, certificados X.509 e cadeias de confiança
8. [[802.1X e RADIUS]]: Controle de acesso por porta, EAP e RADIUS
9. [[Segmentacao e Zero Trust]]: Microssegmentação e confiança zero
10. [[Seguranca de camada 2]]: Port security, DHCP snooping, DAI e guardas do STP
11. [[Hardening de dispositivos de rede]]: Endurecimento dos planos de gerência, controle e dados

```mermaid
flowchart LR
  A[Princípios] --> B[Firewall e ACL] --> C[DMZ] --> D[IDS/IPS] --> E[VPN] --> F[TLS e PKI]
  F --> G[802.1X] --> H[Zero Trust] --> I[Camada 2] --> J[Hardening]
```

## Exemplo prático
> [!example] Meta
> Projetar a proteção de uma rede de pequena empresa: firewall com DMZ, ACLs entre VLANs, VPN para filiais, 802.1X no acesso e hardening dos equipamentos.

## Boas práticas
- Aplique as configurações em laboratório antes de produção.
- Execute os laboratórios de firewall/ACLs e de VPN com WireGuard.
- Marque a semana 7 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Testar ou varrer sistemas sem autorização formal pode ser ilegal; pratique apenas em laboratório próprio.

## Referências para aprofundar
- NIST SP 800-53, CIS Controls, Stallings, *Network Security Essentials*.

## Veja também
[[Home]] · [[_MOC - Redes Sem Fio e Moveis]] · [[_MOC - Gerenciamento e Troubleshooting]]

