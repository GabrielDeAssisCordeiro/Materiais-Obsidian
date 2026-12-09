---
titulo: "SSH e Telnet"
aliases:
  - "SSH"
  - "Telnet"
  - "Acesso remoto"
  - "OpenSSH"
  - "Port forwarding"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[FTP e SFTP]]"
  - "[[TCP cabecalho]]"
  - "[[Portas e sockets]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# SSH e Telnet

## Resumo
**Telnet** (RFC 854, porta TCP **23**) e **SSH** (*Secure Shell*, RFC 4251 a 4254, porta TCP **22**) permitem controlar remotamente um equipamento por linha de comando. O Telnet envia tudo, inclusive senhas, em **texto claro**; o SSH **cifra** toda a sessão e autentica o servidor, portanto o Telnet só deve aparecer em laboratório ou em redes isoladas muito antigas.

## Conceitos-chave
- **Chave do host:** o servidor se identifica por uma chave pública; o cliente guarda a impressão digital em `known_hosts` (alerta quando muda).
- **Autenticação:** por **senha** ou, melhor, por **chave pública** (`ssh-keygen -t ed25519`). Pode haver múltiplos fatores.
- **Canal seguro:** troca de chaves (Diffie-Hellman), criptografia simétrica e verificação de integridade (MAC).
- **Port forwarding / túneis:** `-L` (local), `-R` (remoto) e `-D` (SOCKS dinâmico).
- **Subsistemas:** SFTP e SCP rodam sobre SSH.
- **Versões:** SSH-2 é o padrão; a versão 1 é insegura.

## Como funciona
```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor SSH (22)
    C->>S: TCP handshake
    C->>S: Versões e algoritmos suportados
    S-->>C: Chave do host + parâmetros de troca de chaves
    Note over C,S: Chave de sessão acordada: tudo passa a ser cifrado
    C->>S: Autenticação (chave pública ou senha)
    S-->>C: Sessão interativa, SFTP ou túnel
```

| Característica | Telnet | SSH |
|---|---|---|
| Porta | TCP 23 | TCP 22 |
| Criptografia | Nenhuma | Sim |
| Autenticação do servidor | Não | Sim (chave do host) |
| Autenticação do usuário | Senha em claro | Senha cifrada ou chave pública |
| Túneis e transferência de arquivos | Não | Sim (SFTP, SCP, forwarding) |
| Uso hoje | Quase só em laboratório | Padrão universal |

## Exemplo prático
```bash
ssh-keygen -t ed25519 -C "ana@notebook"
ssh-copy-id ana@servidor.exemplo.com
ssh ana@servidor.exemplo.com
ssh -L 8080:intranet.local:80 ana@bastiao.exemplo.com   # túnel local
ssh -J bastiao ana@servidor-interno                      # salto por bastião
```
```cisco
! Habilitar SSH em um roteador/switch Cisco
Router(config)# hostname R1
Router(config)# ip domain-name exemplo.local
Router(config)# crypto key generate rsa modulus 2048
Router(config)# ip ssh version 2
Router(config)# username admin privilege 15 secret SenhaForte!2026
Router(config)# line vty 0 4
Router(config-line)# transport input ssh
Router(config-line)# login local
```
> [!example] Verificação
> `show ip ssh` confirma versão 2 habilitada; `show ssh` lista sessões ativas. Com `transport input ssh`, tentativas via Telnet são recusadas.

## Boas práticas
- Desative login por senha e login direto do `root` no servidor; use chaves e MFA.
- Mude a exposição: restrinja SSH por ACL/firewall a origens conhecidas e use **bastion host**.
- Mantenha o software atualizado e registre logs (fail2ban ou equivalente).
- Use ACL em `line vty` (`access-class`) nos equipamentos de rede.

## Erros comuns
> [!warning] Cuidado
> - Ignorar o alerta "host key changed": pode ser reinstalação, mas também interceptação.
> - Chave privada sem passphrase e com permissões abertas (`chmod 600`).
> - Deixar Telnet habilitado "por conveniência".
> - Expor SSH com senha fraca para a Internet: alvo constante de tentativas automáticas.

## Referências para aprofundar
- RFC 4251 a 4254 (SSH), RFC 854 (Telnet); documentação do OpenSSH.
- NIST, *Security of Interactive and Automated Access Management Using SSH* (NISTIR 7966).

## Veja também
[[FTP e SFTP]] · [[TCP cabecalho]] · [[Portas e sockets]] · [[SNMP]] · [[_MOC - Camada de Aplicacao e Servicos]]

