---
titulo: "MOC - Camada de Aplicação e Serviços"
aliases:
  - "Camada de Aplicação e Serviços"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "moc"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[DNS hierarquia e registros]]"
  - "[[DNS resolucao e cache]]"
  - "[[HTTP 1.1 HTTP 2 e HTTP 3]]"
  - "[[HTTPS]]"
  - "[[Home]]"
---

# MOC - Camada de Aplicação e Serviços

## Resumo
Mapa da camada de aplicação: os serviços que os usuários realmente usam (nomes, web, e-mail, arquivos, acesso remoto, tempo, gerência) e as arquiteturas que os distribuem (cliente-servidor, P2P, CDN, proxies e balanceadores).

## Conceitos-chave
Cliente, servidor, porta, nome de domínio, TLS, cache, TTL e balanceamento.

## Como funciona
Ordem de estudo:

1. [[DNS hierarquia e registros]]: Hierarquia, zonas e tipos de registro
2. [[DNS resolucao e cache]]: Resolução recursiva e iterativa, cache e TTL
3. [[HTTP 1.1 HTTP 2 e HTTP 3]]: Métodos, status e evolução do HTTP
4. [[HTTPS]]: TLS, certificados, HSTS e SNI
5. [[E-mail SMTP IMAP e POP3]]: SMTP, IMAP, POP3, SPF, DKIM e DMARC
6. [[FTP e SFTP]]: FTP ativo e passivo, FTPS e SFTP
7. [[SSH e Telnet]]: Acesso remoto seguro e Telnet
8. [[NTP]]: Sincronização de tempo e stratum
9. [[SNMP]]: Gerência de dispositivos com MIB e OID
10. [[SMB]]: Compartilhamento de arquivos Windows e Samba
11. [[Arquiteturas cliente-servidor e P2P]]: Cliente-servidor, P2P e tempo de distribuição
12. [[DHCP como servico de aplicacao]]: DHCP, relay, DDNS e PXE
13. [[CDN]]: Cache de borda e hit ratio
14. [[Proxies e load balancers]]: Forward e reverse proxy, balanceamento L4/L7

```mermaid
flowchart LR
  A[DNS] --> B[HTTP e HTTPS] --> C[E-mail] --> D[Arquivos e acesso remoto]
  D --> E[NTP e SNMP] --> F[Arquiteturas] --> G[CDN e Load balancers]
```

## Exemplo prático
> [!example] Meta
> Subir um servidor web com HTTPS, um nome DNS próprio e um proxy reverso balanceando duas instâncias, e confirmar o funcionamento por `dig`, `curl -v` e captura de pacotes.

## Boas práticas
- Associe cada serviço à sua porta e protocolo de transporte.
- Execute os laboratórios de DNS e de captura de tráfego na pasta de laboratórios.
- Marque as semanas 5 e 6 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Confundir "DNS não resolve" com "rede fora do ar" faz perder tempo de diagnóstico; separe resolução de nomes de conectividade IP.

## Referências para aprofundar
- Kurose & Ross, cap. 2. RFCs 1034, 9110, 5321, 4251.

## Veja também
[[Home]] · [[_MOC - Camada de Transporte]] · [[_MOC - Redes Sem Fio e Moveis]]

