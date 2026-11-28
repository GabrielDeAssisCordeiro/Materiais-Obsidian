---
titulo: "Trilha de aprendizado - Rust"
tags: [rust, inicio, trilha, roteiro]
aliases: ["Trilha", "Roadmap Rust"]
tipo: trilha
nivel: iniciante
criado: 2026-10-24
relacionados: ["[[Roteiro de Estudo - Rust]]", "[[Checklist de progresso]]", "[[Trilha de Aprendizado em Rust.canvas]]", "[[Livros, cursos e comunidades]]"]
---

# Trilha de aprendizado - Rust

A trilha tem **cinco etapas**. Cada etapa termina com um marco prático: só avance quando conseguir cumpri-lo sem consultar o gabarito.

```mermaid
flowchart LR
    E1["1. Primeiros passos<br/>Fundamentos + Básico"] --> E2["2. O coração do Rust<br/>Ownership + Tipos"]
    E2 --> E3["3. Código de verdade<br/>Módulos, coleções, erros, traits"]
    E3 --> E4["4. Sistemas e ecossistema<br/>Memória, concorrência, async, testes, crates"]
    E4 --> E5["5. Especialização<br/>Macros, unsafe, áreas, performance"]
    E1 -.-> P1(["Projeto 1 e 2"])
    E3 -.-> P2(["Projetos 3 e 4"])
    E4 -.-> P3(["Projetos 5 a 7"])
    E5 -.-> P4(["Projeto 8"])
```

## Etapa 1 — Primeiros passos (≈ 2 a 3 semanas)

- [[MOC - Fundamentos - Rust]]: o que é Rust, instalação, Cargo básico.
- [[MOC - Básico da Linguagem]]: variáveis, tipos, funções, controle de fluxo, strings.
- **Marco:** [[Projeto 01 - Jogo de adivinhação]] e [[Exercícios de fundamentos]].

## Etapa 2 — O coração do Rust (≈ 2 a 3 semanas)

- [[MOC - Ownership e Lifetimes]]: ownership, borrowing, lifetimes.
- [[MOC - Tipos Customizados]]: structs, enums, `Option`, `Result`, pattern matching.
- **Marco:** [[Exercícios de ownership]], [[Exercícios de tipos e pattern matching]] e [[Projeto 02 - CLI de tarefas]].

> [!tip] Se travar aqui, é normal
> Releia [[Cheat Sheet - ownership]] e [[Erros comuns do borrow checker]]. Quase todo mundo precisa passar pelo borrow checker algumas vezes antes de ele "clicar".

## Etapa 3 — Código de verdade (≈ 3 semanas)

- [[MOC - Módulos e Cargo]], [[MOC - Coleções e Iteradores]], [[MOC - Erros]], [[MOC - Traits e Genéricos]].
- **Marco:** [[Exercícios de coleções e iteradores]], [[Exercícios de erros, traits e genéricos]], [[Projeto 03 - Minigrep]] e [[Projeto 04 - Calculadora com parser]].

## Etapa 4 — Sistemas e ecossistema (≈ 3 a 4 semanas)

- [[MOC - Memória e Ponteiros]], [[MOC - Concorrência]], [[MOC - Async]].
- [[MOC - Testes e Qualidade]], [[MOC - Crates]].
- **Marco:** [[Exercícios de concorrência]], [[Projeto 05 - Servidor HTTP com thread pool]], [[Projeto 06 - API REST com banco de dados]] e [[Projeto 07 - Chat assíncrono com Tokio]].

## Etapa 5 — Especialização (contínua)

- [[MOC - Macros]], [[MOC - Unsafe e FFI]], [[MOC - Áreas de Aplicação]], [[MOC - Avançado e Performance]].
- **Marco:** [[Projeto 08 - Interpretador simples]] e um projeto próprio em uma área à sua escolha.

## Em paralelo, o tempo todo

| Hábito | Onde |
|---|---|
| Consultar | [[MOC - Referência - Rust]] |
| Revisar | [[Flashcards - fundamentos e ownership]], [[Flashcards - traits, erros e concorrência]], [[Flashcards - Cargo, async e avançado]] |
| Marcar progresso | [[Checklist de progresso]] |
| Ler mais | [[Livros, cursos e comunidades]] |

Visão gráfica: [[Trilha de Aprendizado em Rust.canvas]].

## Veja também

- [[Roteiro de Estudo - Rust]]
- [[Checklist de progresso]]
- [[Trilha de Aprendizado em Rust.canvas]]
- [[Livros, cursos e comunidades]]
