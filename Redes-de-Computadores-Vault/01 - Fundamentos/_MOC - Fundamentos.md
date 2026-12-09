---
titulo: "MOC - Fundamentos"
aliases:
  - "Fundamentos"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[O que e uma rede]]"
  - "[[Historia e evolucao da Internet]]"
  - "[[Tipos de rede - PAN LAN MAN WAN]]"
  - "[[Topologias de rede]]"
  - "[[Home]]"
---

# MOC - Fundamentos

## Resumo
Pasta introdutória do vault. Apresenta o vocabulário e as ideias gerais que sustentam todos os demais assuntos: o que é uma rede, como ela evoluiu, como se classifica, como transporta dados e como se mede seu desempenho.

## Conceitos-chave
Comece pelos conceitos de rede, alcance e topologia, depois passe a comutação, meios físicos, desempenho e padronização.

## Como funciona
Notas da pasta, na ordem de estudo sugerida:

1. [[O que e uma rede]]: Definição de rede, componentes, borda, acesso e núcleo
2. [[Historia e evolucao da Internet]]: Da ARPANET à Internet atual, marcos e datas
3. [[Tipos de rede - PAN LAN MAN WAN]]: Classificação por alcance e exemplos
4. [[Topologias de rede]]: Barramento, estrela, anel, malha e híbrida
5. [[Comutacao de circuitos e de pacotes]]: Comutação de circuitos vs. pacotes, TDM e multiplexação estatística
6. [[Meios de transmissao]]: UTP, coaxial, fibra, rádio e satélite
7. [[Desempenho de redes]]: Largura de banda, throughput, latência, jitter, perda e cálculos
8. [[Encapsulamento - visao geral]]: PDUs, cabeçalhos e eficiência do quadro
9. [[Padronizacao - IETF IEEE ITU e RFCs]]: IETF, IEEE, ITU, RFCs e demais organismos

```mermaid
flowchart LR
  A[O que é uma rede] --> B[Tipos e topologias]
  B --> C[Comutação]
  C --> D[Meios de transmissão]
  D --> E[Desempenho]
  E --> F[Encapsulamento]
  F --> G[Padronização]
```

## Exemplo prático
> [!example] Meta da pasta
> Ao final, você deve ser capaz de calcular atrasos de transmissão e propagação, escolher um meio adequado para um enlace e explicar como um dado vira bits.

## Boas práticas
- Refaça à mão os cálculos de [[Desempenho de redes]] e [[Comutacao de circuitos e de pacotes]].
- Ao terminar, marque as caixas da semana 1 no [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Não pule esta pasta: confusões entre largura de banda e throughput ou entre switch e router atrapalham todo o resto.

## Referências para aprofundar
- Kurose & Ross, cap. 1. Tanenbaum & Wetherall, cap. 1.

## Veja também
[[Home]] · [[Roteiro de estudos]] · [[_MOC - Modelos de Referencia]]

