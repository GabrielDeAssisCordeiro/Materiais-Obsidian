---
titulo: "Licenças de código aberto"
aliases:
  - "LICENSE"
  - "Licença MIT"
  - "Open source license"
tags:
  - "gitgithub"
  - "github"
  - "open-source"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Criando um repositório no GitHub]]"
  - "[[Arquivos de saúde da comunidade]]"
  - "[[Forks]]"
---
# Licenças de código aberto

> [!warning] Sem licença = nenhum direito de uso
> Se um repositório **público** não tem licença, por padrão **todos os direitos são reservados** ao autor: ninguém pode legalmente copiar, modificar ou distribuir o código, mesmo estando visível. Para permitir uso, escolha uma licença.

## As mais comuns
| Licença | Tipo | Em resumo |
|---|---|---|
| **MIT** | Permissiva | Faça quase tudo; mantenha o aviso de copyright. Simples e muito popular |
| **Apache-2.0** | Permissiva | Como a MIT, com **concessão explícita de patentes** e aviso de mudanças |
| **BSD-3-Clause** | Permissiva | Parecida com a MIT; proíbe usar o nome do autor para promover derivados |
| **GPL-3.0** | *Copyleft* forte | Derivados distribuídos devem usar a **mesma licença** e abrir o código |
| **LGPL-3.0** | *Copyleft* fraco | Permite usar a biblioteca em software de outra licença |
| **MPL-2.0** | *Copyleft* por arquivo | Mudanças nos arquivos da licença precisam ser abertas |
| **AGPL-3.0** | *Copyleft* de rede | Como a GPL, inclusive para software oferecido como serviço |
| **Unlicense / CC0** | Domínio público | Abre mão dos direitos o máximo possível |

```mermaid
flowchart TD
    A{Quer que derivados<br/>também sejam abertos?} -- Não --> B{Precisa de cláusula<br/>de patentes?}
    B -- Sim --> C[Apache-2.0]
    B -- Não --> D[MIT]
    A -- Sim --> E{Foco?}
    E -- Aplicação --> F[GPL-3.0 / AGPL-3.0]
    E -- Biblioteca --> G[LGPL-3.0 / MPL-2.0]
```

## Como adicionar
**Ao criar o repositório:** campo **Choose a license**.

**Depois:** crie um arquivo `LICENSE` na raiz → **Add file → Create new file**, digite `LICENSE` e use **Choose a license template**.

```bash
$ ls
LICENSE  README.md  calc.py
$ head -3 LICENSE
MIT License

Copyright (c) 2026 Ana Souza
```
O GitHub reconhece o tipo e o exibe na barra lateral.

## Contribuindo para projetos de terceiros
Ao contribuir, o seu trabalho normalmente fica sob a licença do projeto. Leia o `LICENSE` e o `CONTRIBUTING.md`.

## Boas práticas
- Escolha a licença **antes** de aceitar contribuições externas.
- Mantenha o texto do `LICENSE` sem alterações.
- Em projetos de empresa, **consulte o jurídico**.
- Dependências têm suas próprias licenças: verifique compatibilidade.

> [!info] Ajuda para escolher
> [choosealicense.com](https://choosealicense.com) (mantido pelo GitHub) compara as licenças. Este material não é aconselhamento jurídico.

Próximo: [[Arquivos de saúde da comunidade]]

---
⬅️ Voltar ao MOC: [[MOC 08 - GitHub Fundamentos]]
