---
titulo: "Home"
aliases:
  - "Início"
  - "Página inicial"
  - "MOC principal"
tags:
  - "redesdecomputadores"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Como usar este vault]]"
  - "[[Roteiro de estudos]]"
  - "[[_MOC - Modelos de Referencia]]"
  - "[[_MOC - Camada Fisica e Enlace]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
  - "[[_MOC - Roteamento e Comutacao]]"
  - "[[_MOC - Camada de Transporte]]"
  - "[[_MOC - Camada de Aplicacao e Servicos]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
  - "[[_MOC - Seguranca de Redes]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
  - "[[_MOC - Redes Modernas]]"
  - "[[_MOC - Laboratorios Praticos]]"
  - "[[_MOC - Revisao]]"
  - "[[_MOC - Fundamentos]]"
  - "[[_MOC - Glossario]]"
---

# Home

> [!tip] Bem-vindo
> Este vault reúne um curso completo de **Redes de Computadores**, do bit ao datacenter: teoria, protocolos, laboratórios, flashcards, questões e glossário. Comece por [[Como usar este vault]] e siga a trilha de 10 semanas em [[Roteiro de estudos]].

## Resumo
O vault está organizado em 14 pastas numeradas. Cada pasta tem um mapa de conteúdo (MOC) com a lista de notas e uma linha de descrição de cada uma. A ordem numérica sugere a ordem de estudo, mas você pode saltar conforme sua necessidade: quem já domina a camada de enlace pode ir direto para roteamento, por exemplo.

## Conceitos-chave
- **MOC (Map of Content):** nota-índice que organiza outras notas por tema.
- **Camadas:** a maior parte do conteúdo segue a pilha de protocolos, de baixo (física) para cima (aplicação).
- **Teoria + prática:** cada bloco teórico tem contrapartida nos laboratórios da pasta 12 e nos exercícios da pasta 13.

## Como funciona
Use o mapa abaixo para navegar. As pastas 01 a 07 formam o núcleo (da base até as aplicações), 08 a 11 aprofundam temas específicos e 12 a 14 consolidam o aprendizado.

| Pasta | MOC |
|---|---|
| 01 Fundamentos | [[_MOC - Fundamentos]] |
| 02 Modelos de Referencia | [[_MOC - Modelos de Referencia]] |
| 03 Camada Fisica e Enlace | [[_MOC - Camada Fisica e Enlace]] |
| 04 Camada de Rede e Enderecamento | [[_MOC - Camada de Rede e Enderecamento]] |
| 05 Roteamento e Comutacao | [[_MOC - Roteamento e Comutacao]] |
| 06 Camada de Transporte | [[_MOC - Camada de Transporte]] |
| 07 Camada de Aplicacao e Servicos | [[_MOC - Camada de Aplicacao e Servicos]] |
| 08 Redes Sem Fio e Moveis | [[_MOC - Redes Sem Fio e Moveis]] |
| 09 Seguranca de Redes | [[_MOC - Seguranca de Redes]] |
| 10 Gerenciamento e Troubleshooting | [[_MOC - Gerenciamento e Troubleshooting]] |
| 11 Redes Modernas | [[_MOC - Redes Modernas]] |
| 12 Laboratorios Praticos | [[_MOC - Laboratorios Praticos]] |
| 13 Revisao | [[_MOC - Revisao]] |
| 14 Glossario | [[_MOC - Glossario]] |

```mermaid
flowchart LR
    A[01 Fundamentos] --> B[02 Modelos]
    B --> C[03 Física e Enlace]
    C --> D[04 Rede e Endereçamento]
    D --> E[05 Roteamento e Comutação]
    E --> F[06 Transporte]
    F --> G[07 Aplicação]
    G --> H[08 Wireless]
    G --> I[09 Segurança]
    G --> J[10 Troubleshooting]
    J --> K[11 Redes Modernas]
    K --> L[12 Laboratórios]
    L --> M[13 Revisão]
    M --> N[14 Glossário]
```

## Exemplo prático
> [!example] Primeiro dia
> 1. Leia [[Como usar este vault]] (10 min).
> 2. Abra [[_MOC - Fundamentos]] e estude [[O que e uma rede]].
> 3. Marque a primeira caixa do [[Roteiro de estudos]].

## Boas práticas
- Estude com o roteiro aberto e marque o progresso.
- Atualize o campo `status` das notas (`a-estudar` → `estudando` → `revisado`).
- Refaça os flashcards em intervalos crescentes (repetição espaçada).

## Erros comuns
> [!warning] Cuidado
> Decorar siglas sem executar os laboratórios é a causa número um de esquecimento. Redes se aprende com pacotes reais.

## Referências para aprofundar
- Kurose & Ross, *Redes de Computadores e a Internet*.
- Tanenbaum & Wetherall, *Redes de Computadores*.
- Documentação oficial da Cisco, RFCs do IETF e padrões IEEE 802.

## Veja também
[[Como usar este vault]] · [[Roteiro de estudos]] · [[_MOC - Laboratorios Praticos]] · [[_MOC - Revisao]] · [[_MOC - Glossario]]

