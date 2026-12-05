---
titulo: "Autenticação em dois fatores - 2FA"
aliases:
  - "2FA"
  - "Autenticação de dois fatores"
  - "Passkeys"
  - "Autenticação em dois fatores (2FA)"
tags:
  - "gitgithub"
  - "seguranca"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Visão geral de segurança no Git e GitHub]]"
  - "[[Criando conta e perfil no GitHub]]"
  - "[[Tokens de acesso e credenciais]]"
---
# Autenticação em dois fatores - 2FA

> [!info] O que é
> Além da **senha** (algo que você sabe), a 2FA exige um **segundo fator** (algo que você tem ou é). Mesmo que a senha vaze, a conta continua protegida. O GitHub exige 2FA de quem contribui com código na plataforma.

## Opções de segundo fator
| Método | Segurança | Observação |
|---|---|---|
| **Chave de segurança (FIDO2/WebAuthn)** | ⭐⭐⭐ Muito alta | Resistente a *phishing* (ex.: YubiKey) |
| **Passkey** | ⭐⭐⭐ Muito alta | Credencial no dispositivo/gerenciador, biometria |
| **App autenticador (TOTP)** | ⭐⭐ Alta | Google Authenticator, Authy, 1Password etc. |
| **GitHub Mobile** | ⭐⭐ Alta | Aprovar o login no celular |
| **SMS** | ⭐ Básica | Vulnerável a troca de chip (SIM swap); prefira outros |

## Ativando
1. **Settings → Password and authentication → Two-factor authentication → Enable**.
2. Escolha **app autenticador** e escaneie o QR code (ou use a chave de configuração).
3. Digite o código de 6 dígitos para confirmar.
4. **Baixe e guarde os códigos de recuperação.**
5. Adicione um **segundo método** (chave de segurança/passkey) como reserva.

## Códigos de recuperação
Dez códigos de uso único que permitem entrar se você perder o dispositivo.
- Guarde em um **gerenciador de senhas** ou impressos em local seguro.
- Não os deixe em e-mail, nuvem sem proteção ou no próprio repositório.
- Você pode **gerar novos** (invalida os antigos).

## Depois de ativar
| Contexto | O que muda |
|---|---|
| **Site** | Pede o segundo fator no login |
| **Git por HTTPS** | Use **token (PAT)** ou Git Credential Manager no lugar da senha ([[Tokens de acesso e credenciais]]) |
| **Git por SSH** | Funciona com a chave; 2FA protege o cadastro de novas chaves |
| **GitHub CLI** | Login via navegador (`gh auth login`) |

## Boas práticas
- Prefira **chave de segurança/passkey**; use TOTP como reserva.
- Tenha **pelo menos dois métodos** cadastrados.
- Revise **Settings → Sessions** e **Security log** regularmente.
- Use um **gerenciador de senhas** com senha única e longa.
- Mantenha o e-mail da conta também protegido com 2FA.
- Em organizações, **exija 2FA** de todos os membros.

## Erros comuns
> [!warning] Perdi o celular e os códigos de recuperação
> Sem segundo fator e sem códigos, a recuperação passa por verificação do GitHub e pode demorar ou falhar. Por isso: reservas e cópias seguras.

> [!warning] Código TOTP sempre "inválido"
> Confira a **hora do dispositivo** (sincronização automática). Códigos dependem do relógio.

> [!warning] Cuidado com *phishing*
> Páginas falsas pedem o código em tempo real. Confira o endereço `github.com` e prefira chaves FIDO2, que só funcionam no domínio verdadeiro.

Próximo: [[Chaves SSH]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
