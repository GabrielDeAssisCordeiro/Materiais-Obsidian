---
titulo: "FTP e SFTP"
aliases:
  - "FTP"
  - "SFTP"
  - "FTPS"
  - "TFTP"
  - "Transferência de arquivos"
tags:
  - "redesdecomputadores"
  - "aplicacao"
tipo: "protocolo"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[SSH e Telnet]]"
  - "[[TCP cabecalho]]"
  - "[[Portas e sockets]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
---

# FTP e SFTP

## Resumo
O **FTP** (*File Transfer Protocol*, RFC 959) é um dos protocolos mais antigos da Internet para transferir arquivos. Usa **duas conexões TCP**: uma de **controle** (porta 21, comandos) e uma de **dados** (porta 20 ou portas dinâmicas). Como transmite usuário, senha e dados **em texto claro**, deve ser substituído por **SFTP** (sobre SSH) ou **FTPS** (FTP sobre TLS).

## Conceitos-chave
- **Canal de controle (21):** comandos (`USER`, `PASS`, `LIST`, `RETR`, `STOR`, `QUIT`) e respostas numéricas (220, 230, 226, 550).
- **Canal de dados:** transporta listagens e arquivos; aberto a cada transferência.
- **Modo ativo:** o **servidor** abre a conexão de dados *para o cliente* (a partir da porta 20). Problemático com NAT e firewalls.
- **Modo passivo:** o **cliente** abre a conexão de dados para uma porta alta indicada pelo servidor (`PASV`). É o padrão atual.
- **SFTP (SSH File Transfer Protocol):** subsistema do SSH, porta **22**, conexão única e criptografada. *Não* é "FTP seguro": é outro protocolo.
- **FTPS:** FTP com TLS (porta 21 explícito ou 990 implícito).
- **TFTP:** versão mínima sobre UDP/69, sem autenticação; usada em boot de rede e backup de configurações.

## Como funciona
```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor FTP
    C->>S: Conexão de controle (TCP 21)
    S-->>C: 220 Pronto
    C->>S: USER ana / PASS ****
    S-->>C: 230 Autenticado
    C->>S: PASV
    S-->>C: 227 Entrando em modo passivo (porta 50123)
    C->>S: Conexão de dados (TCP 50123)
    C->>S: RETR relatorio.pdf
    S-->>C: 150 Abrindo canal de dados
    S-->>C: Dados do arquivo
    S-->>C: 226 Transferência completa
```

| Característica | FTP | FTPS | SFTP |
|---|---|---|---|
| Base | TCP 21 + dados | FTP + TLS | SSH (TCP 22) |
| Criptografia | Nenhuma | Sim | Sim |
| Conexões | Duas | Duas | Uma |
| Firewall/NAT | Difícil | Difícil | Fácil |
| Autenticação | Usuário e senha | Usuário e senha + certificado | Senha ou chave SSH |

## Exemplo prático
```bash
sftp usuario@servidor.exemplo.com
sftp> put relatorio.pdf
sftp> get backup.tar.gz
scp -i ~/.ssh/id_ed25519 arquivo.txt usuario@servidor:/dados/
```
```text
# Roteador Cisco: copiar configuração por TFTP
Router# copy running-config tftp://192.168.1.50/R1-config.txt
```
> [!example] Por que o modo ativo falha
> O cliente está atrás de NAT em `192.168.1.10`. No modo ativo, o servidor tenta abrir uma conexão **para** esse IP privado e falha. No modo passivo, o cliente é quem abre as duas conexões, e o NAT as deixa passar normalmente.

## Boas práticas
- Prefira **SFTP** (ou FTPS) a FTP puro; desative o FTP anônimo.
- Fixe e libere a faixa de portas passivas no firewall.
- Use autenticação por chave e *chroot* para isolar usuários.
- Em equipamentos de rede, prefira SCP/SFTP para backups.

## Erros comuns
> [!warning] Cuidado
> - Usar FTP sobre a Internet: as credenciais podem ser lidas por qualquer um no caminho.
> - Confundir FTPS com SFTP.
> - Esquecer o modo binário em arquivos não texto (arquivos corrompidos).
> - Deixar TFTP aberto à Internet.

## Referências para aprofundar
- RFC 959, RFC 4217 (FTP sobre TLS), RFC 1350 (TFTP); draft IETF do SFTP.
- Documentação do OpenSSH e do vsftpd.

## Veja também
[[SSH e Telnet]] · [[TCP cabecalho]] · [[Portas e sockets]] · [[SMB]] · [[_MOC - Camada de Aplicacao e Servicos]]

