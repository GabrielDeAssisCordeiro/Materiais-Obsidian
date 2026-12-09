---
titulo: "DMZ"
aliases:
  - "DMZ"
  - "Zona desmilitarizada"
  - "Screened subnet"
  - "Segmento de perímetro"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Firewalls]]"
  - "[[ACLs]]"
  - "[[Segmentacao e Zero Trust]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# DMZ

## Resumo
A **DMZ** (*demilitarized zone*, também chamada de *screened subnet*) é uma sub-rede intermediária entre a Internet e a rede interna, onde ficam os serviços que precisam ser **acessíveis externamente** (servidores web, de e-mail, DNS público, *reverse proxies*). Se um desses servidores for comprometido, o atacante encontra uma barreira adicional antes da rede interna.

## Conceitos-chave
- **Serviços na DMZ:** web, relay de e-mail, DNS autoritativo, VPN gateway, proxy reverso, balanceador.
- **Modelos:** **firewall de três pernas** (uma única interface para DMZ, uma para a rede interna e uma para a Internet) e **dois firewalls** (externo e interno, idealmente de fornecedores distintos).
- **Fluxos típicos:** Internet → DMZ (apenas portas específicas); Interna → DMZ (administração e acesso a serviços); DMZ → Interna (**negado**, exceto fluxos estritos); DMZ → Internet (mínimo necessário, como atualizações).
- **Hardening:** servidores da DMZ com o mínimo de serviços, patches em dia, contas restritas e logs externos.
- **NAT estático:** publica o IP interno do servidor da DMZ em um IP público.
- **Princípio:** assumir que o servidor da DMZ **pode ser comprometido**.

## Como funciona
```mermaid
graph LR
  I((Internet)) --> FW1[Firewall externo]
  FW1 --> DMZ["DMZ 172.16.10.0/24: Web, Proxy reverso, DNS"]
  FW1 --> FW2[Firewall interno]
  DMZ --> FW2
  FW2 --> LAN["Rede interna: usuários e servidores de dados"]
```

Matriz de política (exemplo):

| Origem → Destino | Internet | DMZ | Interna |
|---|---|---|---|
| **Internet** | — | Permite 80/443 (web) e 25 (e-mail) | **Nega** |
| **DMZ** | Permite atualizações específicas | — | Nega (exceto app → banco em porta definida) |
| **Interna** | Permite via proxy | Permite (gerência e uso) | — |

Quando a aplicação na DMZ precisa de dados internos (por exemplo, web → banco de dados), cria-se uma regra **estreita**: apenas o IP do servidor web, para o IP do banco, na porta do banco (e idealmente via camada intermediária de API).

## Exemplo prático
```cisco
! Regras de entrada na interface externa (Internet → DMZ)
ip access-list extended INTERNET-IN
 permit tcp any host 172.16.10.10 eq 443        ! servidor web
 permit tcp any host 172.16.10.11 eq 25         ! relay de e-mail
 deny   ip any any log
! Regras DMZ → interna
ip access-list extended DMZ-IN
 permit tcp host 172.16.10.10 host 10.0.0.30 eq 5432   ! web → banco (exceção estrita)
 deny   ip 172.16.10.0 0.0.0.255 10.0.0.0 0.255.255.255 log
 permit ip 172.16.10.0 0.0.0.255 any            ! saída restrita à Internet
```
> [!example] Contenção
> O servidor web é explorado por uma falha. Sem DMZ, o atacante estaria na rede interna. Com DMZ e a regra "DMZ → interna negada", ele só alcança o servidor de banco pela porta 5432 e não consegue varrer a LAN de usuários; o log registra as tentativas negadas, permitindo a detecção.

## Boas práticas
- Prefira **dois firewalls** (ou zonas separadas em um firewall robusto) e fornecedores diferentes em ambientes críticos.
- Não coloque na DMZ servidores com dados sensíveis; mantenha bancos de dados na rede interna.
- Use **proxy reverso/WAF** na frente das aplicações e TLS.
- Monitore o tráfego DMZ → interna como indicador de comprometimento.
- Em nuvem, o equivalente são **sub-redes públicas e privadas** com *security groups*.

## Erros comuns
> [!warning] Cuidado
> - Permitir "DMZ → interna: any" por conveniência (anula o propósito).
> - Servidor na DMZ com credenciais de domínio da rede interna.
> - Falta de atualização dos servidores da DMZ.
> - Administrar servidores da DMZ de uma estação comum e sem VPN/bastião.

## Referências para aprofundar
- NIST SP 800-41 r1, SP 800-95; Cisco SAFE.
- Zwicky et al., *Building Internet Firewalls*.

## Veja também
[[Firewalls]] · [[ACLs]] · [[Segmentacao e Zero Trust]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Seguranca de Redes]]

