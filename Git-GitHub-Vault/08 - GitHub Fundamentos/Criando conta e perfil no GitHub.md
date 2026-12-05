---
titulo: "Criando conta e perfil no GitHub"
aliases:
  - "Conta GitHub"
  - "Criar conta no GitHub"
tags:
  - "gitgithub"
  - "github"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Criando um repositório no GitHub]]"
  - "[[Perfil README e portfólio]]"
  - "[[MOC 13 - Segurança]]"
---
# Criando conta e perfil no GitHub

> [!info] Aviso
> A interface do GitHub muda com frequência. Os nomes dos menus abaixo servem de guia; se algo estiver em outro lugar, use a busca de configurações (*Settings*) ou a documentação oficial em [docs.github.com](https://docs.github.com).

## 1. Criar a conta
1. Acesse [github.com](https://github.com) e clique em **Sign up**.
2. Informe e-mail, senha e **nome de usuário**.
3. Confirme o e-mail (código enviado para a caixa de entrada).
4. Escolha o plano **Free**: ele atende a este material inteiro.

> [!tip] Escolha o nome de usuário com cuidado
> Ele aparece na URL do seu perfil (`github.com/seu-usuario`), no endereço do GitHub Pages e nos seus commits. Prefira algo profissional e estável; é possível trocar depois, mas links antigos quebram.

## 2. Ativar a autenticação em dois fatores (2FA)
Faça isso **logo no início**. O GitHub exige 2FA de quem contribui com código na plataforma, e ela protege contra roubo de conta.
- **Settings → Password and authentication → Two-factor authentication**
- Opções: aplicativo autenticador (TOTP), chave de segurança (FIDO2) ou passkey.
- **Guarde os códigos de recuperação** em local seguro (gerenciador de senhas).

Detalhes em [[MOC 13 - Segurança]].

## 3. Preencher o perfil
**Settings → Public profile**
| Campo | Sugestão |
|---|---|
| Foto (avatar) | Uma imagem reconhecível |
| Nome | Seu nome real ou profissional |
| Bio | 1 linha: o que faz e o que estuda |
| Empresa / local / site | Opcionais |
| Pronomes e status | Opcionais |

## 4. Ligar commits à sua conta
Os commits são atribuídos pelo **e-mail** configurado no Git ([[Configurar identidade]]).
- **Settings → Emails**: adicione e **verifique** o e-mail usado nos commits.
- Para não expor o e-mail, marque **Keep my email addresses private** e use o endereço `ID+usuario@users.noreply.github.com` no `user.email`.

```bash
$ git config --global user.email "12345678+anasouza@users.noreply.github.com"
```

## 5. Conhecendo a interface
| Elemento | Para que serve |
|---|---|
| Barra de busca | Procura repositórios, código, issues, usuários |
| **+** (menu) | Novo repositório, importar, novo gist, nova organização |
| Notificações (sino) | Menções, pedidos de revisão, resultados de CI |
| Avatar → *Your repositories* | Lista dos seus projetos |
| Abas do repositório | **Code**, **Issues**, **Pull requests**, **Actions**, **Projects**, **Security**, **Insights**, **Settings** |
| ⭐ **Star** | Marca um projeto como favorito |
| 👁 **Watch** | Recebe notificações do projeto |
| **Fork** | Cria uma cópia do projeto na sua conta |

## 6. Gráfico de contribuições
O quadro verde do perfil conta commits, PRs, issues e revisões. Para que os commits entrem nele, o e-mail precisa estar associado à conta e o commit estar na branch padrão (ou em um fork/PR aceito).

> [!tip] Estudante?
> O *GitHub Student Developer Pack* oferece benefícios a estudantes verificados. Veja em [education.github.com](https://education.github.com).

Próximo: [[Criando um repositório no GitHub]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
