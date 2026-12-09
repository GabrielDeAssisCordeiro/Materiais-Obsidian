---
titulo: "Hardening de dispositivos de rede"
aliases:
  - "Hardening"
  - "Endurecimento"
  - "Segurança de roteadores"
  - "Plano de gerência"
  - "CoPP"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[SSH e Telnet]]"
  - "[[SNMP]]"
  - "[[Seguranca de camada 2]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# Hardening de dispositivos de rede

## Resumo
**Hardening** (endurecimento) é o conjunto de configurações que reduz a superfície de ataque de roteadores, switches, firewalls e APs. Equipamentos de rede costumam ser alvos valiosos: quem os controla enxerga e manipula todo o tráfego. A proteção se organiza em três **planos**: **gerência** (acesso administrativo), **controle** (protocolos de roteamento e CPU) e **dados** (tráfego que atravessa).

## Conceitos-chave
- **Plano de gerência:** SSH, SNMP, HTTPS, console, AAA, logs, NTP.
- **Plano de controle:** adjacências de roteamento, ARP, ICMP e demais pacotes enviados à CPU; protegido por **autenticação de protocolos de roteamento**, `passive-interface` e **CoPP** (*Control Plane Policing*).
- **Plano de dados:** ACLs, filtros anti-spoofing (**BCP 38/uRPF**), segurança de camada 2.
- **Gerência fora de banda (OOB):** rede dedicada para administração, separada do tráfego de produção.
- **AAA e TACACS+/RADIUS:** autenticação, autorização por comando e contabilidade.
- **Referências de configuração segura:** **CIS Benchmarks**, guias do fabricante, NSA/CISA.
- **Gestão do ciclo de vida:** patches de firmware, backup de configurações, controle de mudanças.

## Como funciona
Lista de verificação organizada por plano:

| Plano | Controles |
|---|---|
| Gerência | SSHv2 apenas, desativar Telnet/HTTP; ACL na VTY; MFA e AAA; senhas com hash forte; banner legal; *timeouts* e bloqueio por tentativas; SNMPv3; logs e NTP |
| Controle | Autenticação em OSPF/EIGRP/BGP; `passive-interface default`; limite de prefixos no BGP; CoPP; desativar serviços não usados (CDP/LLDP nas bordas) |
| Dados | ACLs, uRPF, `no ip source-route`, `no ip directed-broadcast`; port security, DHCP snooping e DAI; portas ociosas desligadas |
| Ciclo de vida | Inventário, firmware atualizado, backup versionado, janela de mudanças e *rollback* |

```mermaid
graph TD
  A[Inventário e linha de base segura] --> B[Aplicar configuração padronizada]
  B --> C[Validar com auditoria CIS]
  C --> D[Monitorar logs e mudanças]
  D --> E[Atualizar firmware e revisar periodicamente]
  E --> B
```

## Exemplo prático
```cisco
! Gerência segura (Cisco IOS)
hostname R1
ip domain-name exemplo.local
crypto key generate rsa modulus 2048
ip ssh version 2
ip ssh time-out 60
no ip http server
no ip http secure-server
no ip domain-lookup
no ip source-route
no cdp run                          ! ou desativar apenas nas interfaces de borda
service password-encryption         ! apenas ofuscação (tipo 7): NÃO substitui o hash forte
enable algorithm-type scrypt secret <SENHA-FORTE>
username admin privilege 15 algorithm-type scrypt secret <SENHA-FORTE>
login block-for 120 attempts 3 within 60
banner login ^Acesso restrito a pessoal autorizado. Atividades são monitoradas.^
access-list 10 permit 192.168.99.0 0.0.0.63
line vty 0 4
 access-class 10 in
 transport input ssh
 exec-timeout 10 0
 login local
line con 0
 exec-timeout 10 0
service timestamps log datetime msec
logging host 10.0.0.50
ntp server 200.160.0.8
snmp-server group MONITOR v3 priv
```
> [!example] Verificação rápida
> `show running-config | include http|telnet|snmp` revela serviços ativos que não deveriam estar; `show ip ssh` confirma a versão 2; `show users` lista sessões; `show login failures` mostra tentativas falhas.

## Boas práticas
- Padronize **templates** de configuração por tipo de dispositivo e aplique-os com automação (Ansible, Netmiko).
- Troque credenciais padrão e use contas nominais com AAA; revogue o acesso de quem sai da equipe.
- Faça **backup versionado** das configurações e compare as diferenças (*diff*) a cada mudança.
- Centralize logs e alarmes; alerte para mudanças de configuração e logins fora do horário.
- Atualize o firmware com base em avisos de segurança do fabricante e planeje o fim de vida (EoL).

## Erros comuns
> [!warning] Cuidado
> - Deixar Telnet, HTTP e SNMP v1/v2c abertos "só na rede interna".
> - Confiar no `service password-encryption` (tipo 7 é reversível).
> - Usar a mesma senha em todos os equipamentos.
> - Aplicar ACL na VTY sem permitir o próprio IP de gerência e ficar sem acesso (mantenha o console).
> - Esquecer equipamentos "esquecidos" (APs, impressoras, câmeras) fora do inventário.

## Referências para aprofundar
- CIS Benchmarks (Cisco IOS, Juniper, Palo Alto), NSA, *Network Infrastructure Security Guide*, NIST SP 800-53.
- RFC 3704 / BCP 84, RFC 2827 / BCP 38, RFC 7454 (BGP Operations and Security).

## Veja também
[[SSH e Telnet]] · [[SNMP]] · [[Seguranca de camada 2]] · [[Principios de seguranca CIA e ameacas]] · [[_MOC - Seguranca de Redes]]

