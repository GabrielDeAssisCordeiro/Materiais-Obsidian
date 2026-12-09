---
titulo: "MOC - Modelos de Referência"
aliases:
  - "Modelos de Referência"
tags:
  - "redesdecomputadores"
  - "modelos-de-referencia"
tipo: "moc"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Modelo OSI]]"
  - "[[Modelo TCP-IP]]"
  - "[[Comparacao OSI vs TCP-IP]]"
  - "[[PDUs por camada]]"
  - "[[Home]]"
---

# MOC - Modelos de Referência

## Resumo
Mapa dos modelos de referência. Aqui você aprende a organizar a comunicação em camadas e a localizar cada protocolo.

## Conceitos-chave
Camadas, PDUs, encapsulamento e a diferença entre o modelo teórico (OSI) e o prático (TCP/IP).

## Como funciona
Ordem de estudo:

1. [[Modelo OSI]]: Sete camadas, funções, PDUs e exemplos
2. [[Modelo TCP-IP]]: A pilha usada na Internet e seu mapeamento
3. [[Comparacao OSI vs TCP-IP]]: Tabela comparativa e por que o TCP/IP venceu
4. [[PDUs por camada]]: Dados, segmento, pacote, quadro e bits
5. [[Encapsulamento e desencapsulamento passo a passo]]: Salto a salto, o que muda e o que permanece
6. [[Requisicao web atravessando as camadas]]: DNS, ARP, TCP, TLS e HTTP em uma captura

```mermaid
flowchart LR
  A[OSI] --> B[TCP/IP] --> C[Comparação] --> D[PDUs] --> E[Encapsulamento] --> F[Requisição web]
```

## Exemplo prático
> [!example] Meta
> Ao fim, você deve conseguir descrever, sem consultar, o caminho completo de uma requisição web e indicar o PDU em cada etapa.

## Boas práticas
- Revise as camadas antes de iniciar [[_MOC - Camada Fisica e Enlace]].
- Marque a semana 1 do [[Roteiro de estudos]].

## Erros comuns
> [!warning] Atenção
> Decorar só os nomes das camadas sem associar protocolos e PDUs rende pouco.

## Referências para aprofundar
- Kurose & Ross, cap. 1. Tanenbaum & Wetherall, cap. 1.

## Veja também
[[Home]] · [[_MOC - Fundamentos]] · [[_MOC - Camada Fisica e Enlace]]

