---
titulo: "TPU e NPUs"
aliases:
  - "TPU"
  - "NPU"
  - "Tensor Processing Unit"
  - "Arranjo sistólico"
  - "bfloat16"
  - "Quantização"
  - "Neural Engine"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Aceleradores e arquiteturas de domínio específico]]"
  - "[[Ponto flutuante IEEE 754]]"
  - "[[Desempenho paralelo e modelo Roofline]]"
---

# TPU e NPUs

## Definição
- **TPU** (*Tensor Processing Unit*, Google): acelerador para **redes neurais**, centrado em um **arranjo sistólico** de multiplicadores-acumuladores (MAC). A TPU v1 (implantada em 2015; artigo de 2017) fazia **inferência**; versões posteriores adicionaram **treino**, HBM e bfloat16.
- **NPU** (*Neural Processing Unit*): acelerador de IA embutido em SoCs (ex.: Apple Neural Engine) para inferência no dispositivo com baixo consumo.

## Como funciona
O núcleo das redes neurais é a **multiplicação de matrizes** (e convoluções): $N^3$ MACs para matrizes $N\times N$.

**Arranjo sistólico:** grade de **PEs** (elementos de processamento); cada PE faz $acc \leftarrow acc + a\times w$ e **passa** os dados aos vizinhos a cada ciclo. Os operandos são buscados **uma vez** da memória e reutilizados por toda a grade → pouca energia de memória.

```mermaid
flowchart LR
    ACT["Ativações (entram pela esquerda)"] --> PE1["PE"] --> PE2["PE"] --> PE3["PE"]
    W["Pesos (parados em cada PE)"] --> PE1
    PE1 -. "soma parcial ↓" .-> PE4["PE"]
    PE2 -. ↓ .-> PE5["PE"]
```

**Precisão reduzida** (menos bits = menos energia e mais banda efetiva):

| Formato | Sinal / Expoente / Fração | Observação |
|---|---|---|
| FP32 | 1 / 8 / 23 | Referência ([[Ponto flutuante IEEE 754]]) |
| FP16 | 1 / 5 / 10 | Faixa menor |
| **BF16** | 1 / 8 / 7 | Mesma faixa do FP32, menos precisão |
| FP8 | 1 / 4–5 / 2–3 | Treino e inferência recentes |
| INT8 / INT4 | — | **Quantização** (inferência) |

## Exemplo resolvido
**TPU v1:** matriz de $256\times256 = 65\,536$ MACs a $700$ MHz; cada MAC $=2$ operações:

$$65\,536\times2\times700\times10^{6}\approx 91{,}8\ \text{TOPS} \;(\approx92)$$

Multiplicar duas matrizes $256\times256$: $256^3 = 16{,}8$ M MACs; com $65\,536$ MACs/ciclo → $256$ ciclos (ideal, sem contar enchimento/esvaziamento).

**Utilização:** matriz $100\times100$ numa grade $256\times256$: $10^4/65\,536\approx15{,}3\%$ dos PEs — por isso o *mapeamento* de camadas importa.

**Produto pequeno:** $\begin{bmatrix}1&2\\3&4\end{bmatrix}\times\begin{bmatrix}5&6\\7&8\end{bmatrix}=\begin{bmatrix}19&22\\43&50\end{bmatrix}$ — $2^3=8$ MACs.

**Memória de um modelo de 7 bilhões de parâmetros:** FP16: $7\times10^{9}\times2=14$ GB; INT8: $7$ GB; INT4: $3{,}5$ GB. Na **geração de texto**, cada token lê todos os pesos: com HBM de $900$ GB/s e modelo FP16 de $14$ GB, o limite superior é $900/14\approx64$ tokens/s (limitado por **banda**, como no [[Desempenho paralelo e modelo Roofline|Roofline]]).

## Erros comuns
> [!warning] Cuidado
> - Confundir TOPS (operações inteiras, geralmente INT8) com TFLOPS (ponto flutuante).
> - Comparar picos sem considerar a precisão e a utilização.
> - Achar que menos bits sempre mantém a acurácia: exige calibração/quantização cuidadosa.
> - Esquecer que o **gargalo** costuma ser memória, não MACs.

## Dicas de prova
> [!question] Como cai
> Explicar o arranjo sistólico e por que reduz acessos à memória; calcular o pico em TOPS; comparar FP16 × BF16.

## Resumo
TPU/NPU: arranjo sistólico de MACs, precisão reduzida e reuso de dados → alta eficiência; pico $=\text{PEs}\times2\times f$; limitadas por banda na prática.

↩ [[MOC 16 - Arquiteturas Modernas]] · Próximo: [[Computação em nuvem e datacenters]]
