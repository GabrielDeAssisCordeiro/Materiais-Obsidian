---
titulo: "Exercícios resolvidos de subnetting"
aliases:
  - "Exercícios de subnetting"
  - "Prática de VLSM"
  - "Sumarização"
tags:
  - "redesdecomputadores"
  - "subnetting"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[Subnetting e VLSM]]"
  - "[[IPv4 cabecalho]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# Exercícios resolvidos de subnetting

## Resumo
Coleção de exercícios com cálculo passo a passo, **conferidos** antes de entrar neste vault. Tente resolver à mão antes de ler a solução. Revise a teoria em [[IPv4 classes CIDR e mascaras]] e [[Subnetting e VLSM]].

## Conceitos-chave
- Rede = IP AND máscara; broadcast = rede com todos os bits de host em 1.
- Hosts = 2^h − 2. Bloco = 256 − octeto da máscara.
- Sumarização: menor prefixo comum aos blocos, desde que alinhados.

## Como funciona
Método rápido de cinco passos: (1) converta o prefixo em máscara; (2) ache o octeto interessante e o bloco; (3) o múltiplo do bloco imediatamente menor ou igual ao valor do IP é a rede; (4) rede + bloco − 1 é o broadcast; (5) hosts úteis entre os dois.

```mermaid
flowchart LR
  A[IP e prefixo] --> B[Máscara] --> C[Bloco] --> D[Rede = múltiplo do bloco] --> E[Broadcast] --> F[Faixa de hosts]
```

## Exemplo prático
> [!example] Exercício 1: rede, broadcast e hosts
> Dado `192.168.10.77/26`, ache rede, broadcast e quantidade de hosts.
> - /26 → máscara 255.255.255.192; bloco = 256 − 192 = 64.
> - Múltiplos de 64: 0, 64, 128, 192. O maior ≤ 77 é **64** → rede `192.168.10.64`.
> - Broadcast = 64 + 64 − 1 = 127 → `192.168.10.127`.
> - Hosts: `.65` a `.126` → 2⁶ − 2 = **62**.

> [!example] Exercício 2: dividir em 4 sub-redes iguais
> Divida `192.168.1.0/24` em 4 sub-redes.
> - 2^b ≥ 4 → b = 2 → novo prefixo /26, bloco 64, 62 hosts cada.
> - Redes: `192.168.1.0/26`, `192.168.1.64/26`, `192.168.1.128/26`, `192.168.1.192/26`.

> [!example] Exercício 3: octeto no meio
> Dado `172.16.45.200/20`: máscara 255.255.240.0; bloco no 3º octeto = 256 − 240 = 16.
> - Múltiplos de 16 ≤ 45: 32 → rede `172.16.32.0`.
> - Broadcast: 32 + 16 − 1 = 47 → `172.16.47.255`.
> - Hosts: 12 bits → 2¹² − 2 = **4.094**; faixa `172.16.32.1` a `172.16.47.254`.

> [!example] Exercício 4: quantos hosts exigem /23?
> Uma filial precisa de 500 hosts. 2⁹ = 512 → 2⁹ − 2 = 510 ≥ 500, logo 9 bits de host → prefixo 32 − 9 = **/23** (máscara 255.255.254.0). Com /24 só haveria 254.

> [!example] Exercício 5: sumarização
> Sumarize `192.168.0.0/24`, `192.168.1.0/24`, `192.168.2.0/24` e `192.168.3.0/24`.
> - 3º octeto: 0, 1, 2, 3 = `00000000` a `00000011`. Os 6 primeiros bits são comuns, os 2 últimos variam.
> - Prefixo = 16 + 6 = **/22** → `192.168.0.0/22` (máscara 255.255.252.0).
> - Se fossem `192.168.1.0` a `192.168.4.0`, **não** seria possível um único /22, pois o bloco não está alinhado.

> [!example] Exercício 6: mesma sub-rede?
> `10.10.10.14/27` e `10.10.10.33/27` estão na mesma rede? Bloco = 32. Para .14 → rede .0 (faixa .0 a .31). Para .33 → rede .32 (faixa .32 a .63). **Não**, redes diferentes: precisam de um router.

> [!example] Exercício 7: VLSM
> Veja a tabela completa na nota [[Subnetting e VLSM]] (A = /25, B = /26, C = /27, D = /30 dentro de `192.168.50.0/24`).

## Boas práticas
- Memorize as potências de 2 até 2¹⁶ e a tabela de /24 a /30.
- Valide resultados com `ipcalc` (Linux) ou `python3 -c "import ipaddress"`.

```python
import ipaddress
n = ipaddress.ip_interface("192.168.10.77/26").network
print(n, n.broadcast_address, n.num_addresses - 2)
# 192.168.10.64/26 192.168.10.127 62
```

## Erros comuns
> [!warning] Cuidado
> - Esquecer o −2 nos hosts.
> - Errar o alinhamento do bloco ao sumarizar.
> - Trocar o octeto interessante (em /20, o 3º octeto, não o 4º).

## Referências para aprofundar
- RFC 1878 e a documentação do módulo `ipaddress` do Python.
- Questões de subnetting na pasta de revisão.

## Veja também
[[IPv4 classes CIDR e mascaras]] · [[Subnetting e VLSM]] · [[IPv4 cabecalho]] · [[_MOC - Camada de Rede e Enderecamento]]

