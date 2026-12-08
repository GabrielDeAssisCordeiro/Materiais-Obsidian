---
titulo: "{{title}}"
aliases: []
tags:
  - "linuxshellbash"
  - "flashcards"
tipo: "conceito"
nivel: "iniciante"
---

# {{title}}

## Objetivo
Revisar com repetição espaçada os conceitos deste tema.

## Conceito
Os cartões usam o formato `pergunta::resposta` (uma linha por cartão), compatível com o plugin comunitário **Spaced Repetition**. Adicione a tag `#flashcards` para que o plugin os encontre.

## Sintaxe / Exemplos comentados

Cartão de uma linha (frente::verso):

```markdown
Qual comando lista o conteúdo de um diretório?::`ls`
```

Cartão bidirecional (use `:::`):

```markdown
Descritor de arquivo 2:::stderr
```

Cartão de várias linhas (separador `?` em linha própria):

```markdown
Como redirecionar stdout e stderr para o mesmo arquivo no Bash?
?
`comando > arquivo 2>&1` ou `comando &> arquivo`
```

#flashcards

Qual é o código de saída que indica sucesso?::`0`
O que o operador `|` faz?::Liga a saída padrão de um comando à entrada padrão do próximo.

## Armadilhas comuns
- Perguntas longas demais: prefira uma ideia por cartão.
- Respostas ambíguas: seja específico para facilitar a autoavaliação.
- Esquecer a linguagem: indique "no Bash" quando a resposta diferir em POSIX `sh` ou Zsh.

## Exercícios

1. Escreva três cartões sobre redirecionamento.
2. Reescreva um cartão longo em dois cartões menores.

> [!tip]- Gabarito
> 1. Exemplo: `Qual operador anexa stdout a um arquivo?::>>`
> 2. Separe a pergunta em uma definição e uma aplicação prática.

## Veja também
- [[Home - Linux Shell Bash]]
