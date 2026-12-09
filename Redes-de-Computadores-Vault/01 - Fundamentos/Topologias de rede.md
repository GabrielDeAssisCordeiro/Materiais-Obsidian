---
titulo: "Topologias de rede"
aliases:
  - "Topologia"
  - "Barramento"
  - "Estrela"
  - "Anel"
  - "Malha"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Tipos de rede - PAN LAN MAN WAN]]"
  - "[[Meios de transmissao]]"
  - "[[O que e uma rede]]"
  - "[[_MOC - Fundamentos]]"
---

# Topologias de rede

## Resumo
**Topologia** descreve como os dispositivos de uma rede estão conectados. Há a topologia **física** (cabos e equipamentos no local) e a **lógica** (como os dados realmente circulam). Hoje, a LAN cabeada é quase sempre uma **estrela física**, mesmo que logicamente se comporte como barramento (Ethernet clássica).

## Conceitos-chave
- **Nó:** qualquer dispositivo conectado. **Enlace:** conexão entre dois nós.
- **Barramento:** todos compartilham um cabo único (coaxial). Barato, mas uma falha derruba toda a rede.
- **Estrela:** cada nó se liga a um dispositivo central (switch). Fácil de gerenciar, mas o central é ponto único de falha.
- **Anel:** cada nó liga-se a dois vizinhos, formando um círculo (Token Ring, FDDI, anéis metropolitanos de fibra).
- **Malha (mesh):** nós com múltiplas conexões. *Full mesh* liga todos a todos; *partial mesh* liga somente os necessários.
- **Híbrida:** combinação, como estrela de estrelas (árvore) ou núcleo em malha com acesso em estrela.

## Como funciona
```mermaid
graph TD
  subgraph Estrela
    S((Switch)) --- A1[PC1]
    S --- A2[PC2]
    S --- A3[PC3]
    S --- A4[PC4]
  end
  subgraph Anel
    R1[N1] --- R2[N2] --- R3[N3] --- R4[N4] --- R1
  end
  subgraph Malha parcial
    M1[R1] --- M2[R2]
    M1 --- M3[R3]
    M2 --- M3
    M2 --- M4[R4]
    M3 --- M4
  end
```

| Topologia | Vantagens | Desvantagens | Uso atual |
|---|---|---|---|
| Barramento | Pouco cabo, simples | Falha única derruba tudo, colisões | Histórica (10BASE2) |
| Estrela | Gerência fácil, isolamento de falha por porta | Ponto central crítico | LANs Ethernet e Wi-Fi |
| Anel | Desempenho previsível, redundância em anel duplo | Quebra afeta o anel (sem proteção) | Metro, SONET/SDH |
| Malha | Alta redundância e disponibilidade | Custo e complexidade | Núcleo, WAN, spine-leaf |
| Híbrida | Equilíbrio entre custo e resiliência | Projeto mais complexo | Redes corporativas |

**Número de enlaces em full mesh:** com *n* nós, são necessários n(n−1)/2 enlaces. Isso cresce rapidamente, motivo pelo qual malha completa é restrita a poucos nós.

## Exemplo prático
> [!example] Cálculo de enlaces
> Quantos enlaces tem uma malha completa de 6 roteadores?
> 1. Aplique n(n−1)/2 com n = 6.
> 2. 6 × 5 = 30.
> 3. 30 / 2 = **15 enlaces**.
> Conferência: cada roteador tem 5 vizinhos (6 − 1); 6 × 5 = 30 pontas de enlace; cada enlace tem 2 pontas, logo 15. Para 10 roteadores seriam 45 enlaces.

## Boas práticas
- Em LANs, use estrela hierárquica (acesso, distribuição, núcleo) com **uplinks redundantes** e STP/RSTP para evitar loops.
- Em WAN, adote malha parcial com pelo menos dois caminhos independentes para cada site.
- Mantenha um diagrama atualizado (físico e lógico).

## Erros comuns
> [!warning] Cuidado
> - Redundância física sem controle de loop (sem STP) gera **tempestade de broadcast**.
> - Confundir topologia física com lógica: um hub cria uma estrela física, mas um barramento lógico.
> - Dois cabos "redundantes" que passam pelo mesmo duto não são redundância real.

## Referências para aprofundar
- Tanenbaum & Wetherall, seções sobre topologias.
- Cisco Press, modelo hierárquico de três camadas (campus).

## Veja também
[[Tipos de rede - PAN LAN MAN WAN]] · [[Meios de transmissao]] · [[Comutacao de circuitos e de pacotes]] · [[_MOC - Fundamentos]]

