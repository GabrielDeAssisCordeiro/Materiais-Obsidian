---
titulo: "Computação quântica em visão geral"
aliases:
  - "Computação quântica"
  - "Qubit"
  - "Superposição"
  - "Emaranhamento"
  - "Porta Hadamard"
  - "CNOT"
  - "Shor"
  - "Grover"
  - "NISQ"
tags:
  - "arquiteturadecomputadores"
  - "arquiteturas-modernas"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Aceleradores e arquiteturas de domínio específico]]"
  - "[[Portas lógicas]]"
  - "[[Tendências e futuro da arquitetura de computadores]]"
---

# Computação quântica em visão geral

## Definição
Um **computador quântico** usa fenômenos da mecânica quântica para processar informação. Em vez de bits (0 ou 1), usa **qubits**, que podem estar em **superposição**:

$$|\psi\rangle=\alpha|0\rangle+\beta|1\rangle,\qquad |\alpha|^2+|\beta|^2=1$$

A **medição** devolve 0 com probabilidade $|\alpha|^2$ e 1 com $|\beta|^2$, destruindo a superposição. **Emaranhamento** liga qubits de modo que seus estados não são independentes.

## Como funciona
- Um registrador de $n$ qubits tem $2^n$ **amplitudes** complexas.
- **Portas quânticas** são operações unitárias (reversíveis), análogas às [[Portas lógicas|portas lógicas]]: **Hadamard (H)**, **Pauli X/Y/Z**, **CNOT** (porta de 2 qubits).
- Um **circuito quântico** = sequência de portas + medição; algoritmos usam **interferência** para amplificar respostas corretas.
- **Algoritmos notáveis:** **Shor** (fatoração em tempo polinomial → ameaça à criptografia RSA/ECC), **Grover** (busca com ganho quadrático $\sim\sqrt N$), **simulação quântica** (química/materiais).
- **Desafios:** **decoerência** (os qubits perdem o estado em µs–ms), erros de portas ($\sim10^{-3}$ a $10^{-4}$), necessidade de **correção de erros** (muitos qubits físicos por qubit lógico; estimativas de centenas a milhares) e, em supercondutores, refrigeração a **milikelvins**.
- Tecnologias: supercondutores, íons aprisionados, átomos neutros, fotônica. Era atual: **NISQ** (*noisy intermediate-scale quantum*).
- **Arquitetura:** a QPU é um **acelerador** controlado por um computador clássico (compilação, eletrônica de controle, correção de erros); algoritmos híbridos (VQE, QAOA).

```mermaid
flowchart LR
    CLA["Computador clássico\n(compila, controla)"] --> CTL["Eletrônica de controle"] --> QPU["QPU (qubits, criogenia)"] --> M["Medição (bits clássicos)"] --> CLA
```

## Exemplo resolvido
**Porta H:** $H|0\rangle=\dfrac{|0\rangle+|1\rangle}{\sqrt2}$ → ao medir: $50\%$ de 0 e $50\%$ de 1 ($|1/\sqrt2|^2=1/2$).

**Estado de Bell:** H no qubit 0 e depois CNOT (controle q0, alvo q1) sobre $|00\rangle$:
$$|00\rangle\xrightarrow{H}\tfrac{|00\rangle+|10\rangle}{\sqrt2}\xrightarrow{CNOT}\tfrac{|00\rangle+|11\rangle}{\sqrt2}$$
Medições: $50\%$ `00` e $50\%$ `11`; `01` e `10` nunca ocorrem (correlação perfeita).

**Custo de simular classicamente** (vetor de estado em `complex128` $=16$ B/amplitude): $n=30$ → $2^{30}\times16 = 16$ GiB; $n=50$ → $2^{50}\times16=2^{54}$ B $=16$ PiB ($\approx1{,}8\times10^{16}$ B) — por isso 50+ qubits não são simuláveis por força bruta em geral.

**Grover:** $N=10^6$ itens: clássico $\sim N/2=500\,000$ consultas em média; Grover $\approx\dfrac{\pi}{4}\sqrt N\approx785$ consultas ($\sim600\times$ menos, mas **não** é exponencial).

> [!info] Atualidade
> A área evolui rápido (número de qubits, taxas de erro, correção de erros). Para números atuais, consulte fontes recentes. A resposta de segurança é a **criptografia pós-quântica** (padrões do NIST publicados a partir de 2024).

## Erros comuns
> [!warning] Cuidado
> - Dizer que um computador quântico "testa todas as possibilidades ao mesmo tempo": a medição retorna **um** resultado; o ganho vem da interferência.
> - Achar que computadores quânticos substituirão CPUs: serão aceleradores para problemas específicos.
> - Confundir qubits **físicos** com **lógicos**.
> - Esperar ganho exponencial em qualquer problema.

## Dicas de prova
> [!question] Como cai
> Definir qubit, superposição, emaranhamento; explicar por que $n$ qubits ≠ $n$ bits; citar Shor e Grover.

## Resumo
Qubits em superposição, portas unitárias e medição probabilística; ganhos em problemas específicos (Shor, Grover, simulação); limitada por decoerência e erros; funciona como acelerador de um computador clássico.

↩ [[MOC 16 - Arquiteturas Modernas]] · Próximo: [[Tendências e futuro da arquitetura de computadores]]
