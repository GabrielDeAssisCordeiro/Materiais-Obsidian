---
titulo: "SMB"
aliases:
  - "SMB"
  - "CIFS"
  - "Samba"
  - "Compartilhamento de arquivos"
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

# SMB

## Resumo
O **SMB** (*Server Message Block*) é o protocolo de compartilhamento de arquivos, impressoras e recursos do mundo **Windows** (e do **Samba** em Linux/macOS). Funciona sobre **TCP porta 445** e permite que um cliente acesse caminhos como `\\servidor\compartilhamento` como se fossem discos locais. Também é a base de serviços do Active Directory (autenticação, pipes nomeados e DFS).

## Conceitos-chave
- **Versões:** SMB 1 (CIFS; **obsoleto e inseguro**), SMB 2.x (Windows Vista/2008), **SMB 3.x** (Windows 8/2012 em diante, com criptografia e multicanal).
- **Compartilhamento (share):** pasta exposta pelo servidor, com **permissões de compartilhamento** e **permissões NTFS/POSIX**; vale a mais restritiva.
- **Autenticação:** **Kerberos** (em domínio) ou **NTLM** (fallback).
- **SMB Signing:** assina mensagens para impedir adulteração (e *relay*).
- **SMB Encryption (3.x):** AES-128/256 por compartilhamento ou servidor.
- **Multichannel e SMB Direct:** usam várias interfaces e RDMA para desempenho.
- **Samba:** implementação aberta que também pode atuar como controlador de domínio.
- **Comparação:** NFS é o equivalente em ambientes Unix.

## Como funciona
O cliente abre uma conexão TCP 445, **negocia** a versão do dialeto (Negotiate), autentica (Session Setup), conecta ao compartilhamento (Tree Connect) e então abre, lê e grava arquivos (Create, Read, Write, Close).

```mermaid
sequenceDiagram
    participant C as Cliente
    participant S as Servidor SMB (445)
    C->>S: TCP 445
    C->>S: Negotiate (dialetos 2.1, 3.0, 3.1.1)
    S-->>C: Dialeto escolhido (3.1.1)
    C->>S: Session Setup (Kerberos ou NTLM)
    C->>S: Tree Connect \\srv\dados
    C->>S: Create / Read / Write
```

| Versão | Lançamento típico | Observações |
|---|---|---|
| SMB 1 / CIFS | Anos 1990 | Desabilitar; vulnerabilidades graves exploradas por ransomware |
| SMB 2.x | 2006 a 2009 | Menos "conversa", pipeline de requisições |
| SMB 3.0 / 3.02 | 2012 / 2013 | Criptografia, multicanal |
| SMB 3.1.1 | 2015 | Negociação protegida, AES-128-GCM |

## Exemplo prático
```text
:: Windows
net use Z: \\srv01\dados /user:EMPRESA\ana
Get-SmbConnection
Get-SmbServerConfiguration | Select EnableSMB1Protocol, RequireSecuritySignature
```
```bash
# Linux
smbclient -L //srv01 -U ana
sudo mount -t cifs //srv01/dados /mnt/dados -o username=ana,vers=3.1.1
```
> [!example] Permissões efetivas
> Compartilhamento com "Todos: Leitura" e NTFS "Ana: Modificar". O acesso efetivo da Ana é **Leitura**, pois prevalece a mais restritiva entre as duas camadas de permissão.

## Boas práticas
- **Desative o SMB 1** e exija SMB 3 com assinatura/criptografia onde possível.
- **Nunca exponha a porta 445 à Internet**; bloqueie-a no perímetro e entre segmentos que não precisam dela.
- Aplique o princípio do menor privilégio com grupos, e não com usuários individuais.
- Mantenha servidores atualizados e audite acessos.

## Erros comuns
> [!warning] Cuidado
> - Deixar SMB1 habilitado "por compatibilidade com um equipamento antigo".
> - Compartilhar com "Todos: Controle total".
> - Confundir NetBIOS (portas 137 a 139) com SMB direto sobre TCP (445).
> - Mapear unidades com credenciais salvas em máquinas compartilhadas.

## Referências para aprofundar
- Microsoft, [MS-SMB2]: *Server Message Block (SMB) Protocol Versions 2 and 3*.
- Documentação do Samba (samba.org).

## Veja também
[[FTP e SFTP]] · [[TCP cabecalho]] · [[Portas e sockets]] · [[SSH e Telnet]] · [[_MOC - Camada de Aplicacao e Servicos]]

