---
titulo: "Perfil README e portfólio"
aliases:
  - "Profile README"
  - "Portfólio no GitHub"
tags:
  - "gitgithub"
  - "github"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Criando conta e perfil no GitHub]]"
  - "[[README e Markdown no GitHub]]"
  - "[[GitHub Pages]]"
---
# Perfil README e portfólio

Seu perfil do GitHub é a **vitrine** do seu trabalho. Dois recursos ajudam: o **README do perfil** e os **repositórios fixados**.

## README do perfil
Um repositório **público** com **o mesmo nome do seu usuário** e um `README.md` faz o GitHub exibir esse arquivo no topo do seu perfil.

```bash
$ gh repo create anasouza --public --clone
$ cd anasouza
$ echo "# Olá, eu sou a Ana 👋" > README.md
$ git add README.md
$ git commit -m "Cria README do perfil"
$ git push -u origin main
```
Pela interface: **New repository** → nome igual ao seu usuário → o GitHub mostra "✨ *You found a secret!*" → marque **Add a README**.

### Modelo
```markdown
# Olá, eu sou a Ana 👋

Estudante de desenvolvimento de software, focada em Python e automação.

## 🔭 Agora
- Estudando Git, GitHub e CI/CD
- Construindo uma calculadora em Python

## 🛠️ Tecnologias
![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white)
![Git](https://img.shields.io/badge/-Git-F05032?logo=git&logoColor=white)

## 📫 Contato
[LinkedIn](https://www.linkedin.com/in/seu-perfil) · seu-email@exemplo.com
```

## Fixar repositórios (Pin)
No perfil: **Customize your pins** e escolha até **6** repositórios. Escolha os que têm:
- README claro com **descrição, instalação e exemplo de uso**
- Commits frequentes e mensagens boas
- Licença e `.gitignore`
- Algum **CI** (badge verde)

## Checklist de portfólio
- [ ] Foto, nome e bio preenchidos
- [ ] README do perfil
- [ ] 3 a 6 projetos fixados, com README caprichado
- [ ] Descrição e *topics* nos repositórios
- [ ] Um projeto com **GitHub Pages** no ar
- [ ] Contribuição (mesmo pequena) para um projeto de terceiros ([[Forks]])
- [ ] Nada sensível no histórico ([[MOC 13 - Segurança]])

## Dicas
> [!tip] Qualidade acima de quantidade
> Poucos projetos bem apresentados valem mais que dezenas de repositórios vazios.

> [!tip] Descrição e tópicos
> Na barra lateral do repositório (⚙️ ao lado de *About*) adicione descrição, site e **topics** (`python`, `cli`, `estudos`). Isso melhora a descoberta.

> [!warning] Cuidado com dados pessoais
> Evite telefone, endereço e documentos no perfil público.

Próximo: [[GitHub CLI - gh]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
