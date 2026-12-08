---
titulo: "Execução especulativa"
aliases:
  - "Especulação"
  - "Speculative execution"
  - "Spectre"
  - "Recuperação de desvio errado"
tags:
  - "arquiteturadecomputadores"
  - "ilp"
  - "seguranca"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Predição de desvios]]"
  - "[[Execução fora de ordem]]"
  - "[[Renomeação de registradores]]"
---

# Execução especulativa

## Definição
Executar instruções **antes de saber se elas devem mesmo ser executadas** (por exemplo, além de um desvio ainda não resolvido), com base em uma **predição**. Se a aposta estiver certa, o ganho é grande; se errada, o efeito arquitetural é desfeito.

## Como funciona
1. O preditor ([[Predição de desvios]]) escolhe o caminho.
2. Instruções especulativas são despachadas e executadas, mas seus resultados ficam **no ROB** (e em buffers de store), **sem alterar** o estado arquitetural.
3. Quando o desvio é resolvido:
   - **Acerto:** as instruções são efetivadas em ordem.
   - **Erro:** *flush*: descartam-se as entradas posteriores do ROB, restaura-se o mapa de renomeação e o PC passa ao caminho correto.
4. **Stores** só escrevem na memória após o commit; **loads** especulativos podem ler de buffers.
5. Também se especula: dependência de memória (load antes de store anterior) e valores.

```mermaid
flowchart LR
    B["Desvio previsto"] --> S["Instruções especulativas\n(no ROB)"] --> R{Resolvido?}
    R -- previsão correta --> C[Commit em ordem]
    R -- previsão errada --> F["Flush + restaura RAT + PC correto"]
```

> [!warning] Segurança
> Efeitos **microarquiteturais** (cache, preditores) não são desfeitos no flush. Os ataques **Spectre/Meltdown** (divulgados em 2018) exploram isso para vazar dados por canais laterais. Mitigações em software e hardware têm custo de desempenho.

## Exemplo resolvido
Janela de $200$ instruções com um desvio a cada $5$ → cerca de $40$ desvios em andamento. Para que **todos** estejam previstos corretamente:

$$P = a^{40}: \quad a = 0{,}95 \Rightarrow 0{,}95^{40} \approx 0{,}129,\qquad a = 0{,}99 \Rightarrow 0{,}99^{40} \approx 0{,}669$$

Com $95\%$ de acurácia, só $\approx13\%$ das janelas inteiras são úteis; com $99\%$, $\approx67\%$ — por isso a acurácia do preditor é **crítica** em núcleos de janela grande.

## Erros comuns
> [!warning] Cuidado
> - Achar que a especulação altera o resultado do programa: o estado arquitetural só muda no commit.
> - Esquecer que especulação **gasta energia** quando erra.
> - Achar que o flush limpa caches e preditores.

## Dicas de prova
> [!question] Como cai
> Explicar como o ROB permite recuperar de uma previsão errada; citar Spectre como risco.

## Resumo
Especular = executar com base em predição; ROB e renomeação permitem desfazer; acurácia alta é essencial; gera riscos de canal lateral.

↩ [[MOC 09 - Paralelismo no Nível de Instrução]] · Próximo: [[VLIW e EPIC]]
