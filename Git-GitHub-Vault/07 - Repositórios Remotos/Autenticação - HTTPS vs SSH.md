---
titulo: "Autenticação: HTTPS vs SSH"
aliases:
  - "HTTPS vs SSH"
  - "Autenticação no GitHub"
  - "Autenticação: HTTPS vs SSH"
tags:
  - "gitgithub"
  - "remoto"
  - "seguranca"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[git remote]]"
  - "[[git clone]]"
  - "[[MOC 13 - Segurança]]"
---
# Autenticação: HTTPS vs SSH

Para **enviar** (e, em repositórios privados, **baixar**) é preciso provar quem você é. O GitHub oferece dois caminhos.

| | **HTTPS** | **SSH** |
|---|---|---|
| URL | `https://github.com/usuario/repo.git` | `git@github.com:usuario/repo.git` |
| Credencial | **Token de acesso pessoal (PAT)** ou login via Git Credential Manager | **Par de chaves** (pública no GitHub, privada no seu PC) |
| Configuração inicial | Simples | Um pouco mais trabalhosa (uma vez) |
| Funciona atrás de firewalls restritivos | Geralmente sim | Nem sempre (porta 22) |
| Recomendado para | Começar rápido, CI | Uso diário em máquina pessoal |

> [!warning] Senha da conta não funciona
> Desde agosto de 2021, o GitHub **não aceita a senha da conta** em operações Git por HTTPS. Use um token ou o Git Credential Manager (que abre o navegador e guarda a credencial).

## Como saber qual está em uso
```bash
$ git remote -v
origin	https://github.com/anasouza/meu-projeto.git (fetch)   # HTTPS
origin	git@github.com:anasouza/meu-projeto.git (fetch)        # SSH
```

## Trocar de um para o outro
```bash
$ git remote set-url origin git@github.com:anasouza/meu-projeto.git
$ git remote set-url origin https://github.com/anasouza/meu-projeto.git
```

## Testando
**SSH**
```bash
$ ssh -T git@github.com
Hi anasouza! You've successfully authenticated, but GitHub does not provide shell access.
```
**HTTPS**
```bash
$ git ls-remote origin
```
Se pedir login, o gerenciador de credenciais será acionado.

## Erros típicos
| Mensagem | Causa provável |
|---|---|
| `Authentication failed for 'https://github.com/...'` | Senha usada no lugar de token; token expirado ou sem permissão `repo` |
| `Permission denied (publickey).` | Chave SSH não cadastrada ou não carregada no agente |
| `remote: Permission to X denied to Y.` | Autenticado com a conta errada |
| `Host key verification failed.` | Primeira conexão não confirmada; confira o fingerprint oficial do GitHub |

## Passo a passo completo
A criação de chaves SSH, tokens, assinatura de commits e 2FA estão em [[MOC 13 - Segurança]].

> [!tip] Cache de credenciais no HTTPS
> O Git Credential Manager (incluído no Git for Windows e disponível para macOS/Linux) guarda o token de forma segura; evite `credential.helper store`, que grava em texto puro.

> [!warning] Nunca coloque tokens na URL do remoto
> `https://TOKEN@github.com/...` fica salvo em `.git/config` em texto puro e pode vazar.

Próximo: [[Trabalhando com múltiplos remotos]]

---
⬅️ Voltar ao MOC: [[MOC 07 - Repositórios Remotos]]
