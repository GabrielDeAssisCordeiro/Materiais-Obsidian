---
titulo: "Segmentação e Zero Trust"
aliases:
  - "Zero Trust"
  - "Segmentação"
  - "Microssegmentação"
  - "ZTNA"
  - "NIST 800-207"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Firewalls]]"
  - "[[DMZ]]"
  - "[[802.1X e RADIUS]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# Segmentação e Zero Trust

## Resumo
A **segmentação** divide a rede em zonas menores, com controle de tráfego entre elas, para **limitar o movimento lateral** de um invasor e reduzir o impacto de falhas. O **Zero Trust** (confiança zero) vai além: abandona a ideia de "rede interna confiável" e exige **verificação contínua de identidade, dispositivo e contexto** para cada acesso, a cada recurso.

## Conceitos-chave
- **Tráfego norte-sul vs. leste-oeste:** o primeiro entra/sai da organização; o segundo ocorre entre servidores e usuários internos (onde o movimento lateral acontece).
- **Segmentação por VLAN/sub-rede, VRF e firewall interno:** cada segmento tem políticas entre si.
- **Microssegmentação:** políticas por **carga de trabalho** ou por aplicação (em hypervisors, containers e *security groups*), e não só por sub-rede.
- **Princípios do Zero Trust (NIST SP 800-207):** *nunca confie, sempre verifique*; **menor privilégio**; **assuma a violação**; autorize por sessão com base em identidade, postura do dispositivo e contexto.
- **Componentes:** **PDP/PEP** (ponto de decisão e de aplicação de política), provedor de identidade (IdP) com **MFA**, gestão de dispositivos (MDM/EDR), monitoramento contínuo.
- **ZTNA (Zero Trust Network Access):** acesso por aplicação, em vez de acesso à rede inteira (alternativa à VPN tradicional).
- **SASE/SSE:** serviços de segurança entregues pela nuvem.

## Como funciona
```mermaid
graph TD
  U[Usuário + dispositivo] --> PEP[Ponto de aplicação da política]
  PEP --> PDP[Motor de decisão: identidade, postura, risco]
  PDP --> IdP[Identidade e MFA]
  PDP --> EDR[Postura do dispositivo]
  PEP -->|permite apenas ao recurso solicitado| APP[Aplicação específica]
```

| Aspecto | Modelo de perímetro ("castelo e fosso") | Zero Trust |
|---|---|---|
| Confiança | Dentro da rede = confiável | Nenhuma por padrão |
| Acesso | Por localização na rede | Por identidade, dispositivo e contexto |
| Autorização | Ampla, no login | Por sessão e recurso, contínua |
| Movimento lateral | Fácil | Limitado por microssegmentação |
| Remoto | VPN para a rede inteira | ZTNA por aplicação |

Roteiro de adoção: (1) inventariar ativos e fluxos; (2) proteger as "joias" (dados e sistemas críticos); (3) fortalecer a identidade (MFA, SSO); (4) segmentar por criticidade; (5) aplicar políticas por aplicação; (6) monitorar e automatizar a resposta.

## Exemplo prático
> [!example] Reduzindo o raio de impacto
> **Rede plana /16:** um notebook infectado enxerga até 65.534 hosts.
> **Rede segmentada:** 8 segmentos /24 (usuários, servidores web, aplicação, banco, gerência, impressoras, IoT, convidados) com ACLs/firewall: a mesma máquina, no segmento de usuários, alcança no máximo 254 hosts do próprio segmento e apenas as portas explicitamente permitidas nos demais. Se houver microssegmentação, nem os hosts do mesmo segmento se alcançam sem política.

```cisco
! Segmentação por VLAN + política no switch L3
ip access-list extended USUARIOS-PARA-SERVIDORES
 permit tcp 192.168.10.0 0.0.0.255 host 10.0.0.10 eq 443
 deny   ip 192.168.10.0 0.0.0.255 10.0.0.0 0.0.0.255 log
 permit ip 192.168.10.0 0.0.0.255 any
```

## Boas práticas
- Comece pelos ativos mais críticos e pelos fluxos conhecidos (mapeamento de dependências).
- Imponha **MFA** em todos os acessos remotos e administrativos.
- Isole **IoT/OT**, convidados e gerência em segmentos próprios.
- Use logs e análise de comportamento para ajustar as políticas; aplique em modo "monitorar" antes do bloqueio.
- Adote o menor privilégio também para contas de serviço.

## Erros comuns
> [!warning] Cuidado
> - Considerar o Zero Trust um produto único: é uma estratégia e uma arquitetura.
> - Segmentar e liberar "any-any" entre os segmentos.
> - Esquecer dispositivos legados que não suportam autenticação moderna.
> - Aplicar bloqueio sem mapear dependências (derruba aplicações).

## Referências para aprofundar
- NIST SP 800-207 (*Zero Trust Architecture*); CISA, *Zero Trust Maturity Model*.
- Rose et al.; Cisco SAFE e documentação de ZTNA dos fabricantes.

## Veja também
[[Firewalls]] · [[DMZ]] · [[802.1X e RADIUS]] · [[VLANs e 802.1Q]] · [[_MOC - Seguranca de Redes]]

