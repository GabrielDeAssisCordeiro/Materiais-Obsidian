---
titulo: "Subnetting e VLSM"
aliases:
  - "Sub-redes"
  - "Subnetting"
  - "VLSM"
  - "Variable Length Subnet Mask"
tags:
  - "redesdecomputadores"
  - "subnetting"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[Exercicios resolvidos de subnetting]]"
  - "[[IPv4 cabecalho]]"
  - "[[_MOC - Camada de Rede e Enderecamento]]"
---

# Subnetting e VLSM

## Resumo
**Subnetting** é dividir um bloco de endereços em sub-redes menores, "emprestando" bits da parte de host. **VLSM** (*Variable Length Subnet Mask*) permite usar **máscaras diferentes** na mesma rede-mãe, ajustando cada sub-rede ao número real de hosts e evitando desperdício. É a habilidade mais cobrada em provas e no planejamento real de redes.

## Conceitos-chave
- **Bits emprestados (b):** gera 2^b sub-redes de tamanho igual.
- **Hosts por sub-rede:** 2^(bits de host restantes) − 2.
- **Bloco (salto):** 256 − valor do octeto "interessante" da máscara.
- **Octeto interessante:** o octeto em que a máscara não é 0 nem 255.
- **VLSM:** aloque primeiro as sub-redes **maiores**, depois as menores, sem sobreposição.
- **Sub-rede zero e sub-rede de broadcast:** utilizáveis em redes modernas (CIDR).

## Como funciona
**Método para subnetting uniforme:**
1. Determine quantas sub-redes (S) ou hosts (H) são necessários.
2. Para S sub-redes: menor *b* tal que 2^b ≥ S. Para H hosts: menor *h* tal que 2^h − 2 ≥ H.
3. Calcule o novo prefixo (/n + b ou 32 − h) e o tamanho do bloco.
4. Liste as redes somando o bloco: rede, primeiro host, último host, broadcast.

**Método VLSM:**
1. Ordene as demandas da maior para a menor.
2. Para cada uma, escolha o menor prefixo que comporte os hosts (incluindo rede e broadcast).
3. Aloque sequencialmente a partir do primeiro endereço livre, **alinhado** ao tamanho do bloco.
4. Enlaces ponto a ponto recebem `/30` (ou `/31`).

```mermaid
graph TD
  A["192.168.50.0/24"] --> B["/25 : 192.168.50.0 (100 hosts)"]
  A --> C["/26 : 192.168.50.128 (50 hosts)"]
  A --> D["/27 : 192.168.50.192 (25 hosts)"]
  A --> E["/30 : 192.168.50.224 (enlace)"]
  A --> F["Livre: 192.168.50.228 a .255"]
```

## Exemplo prático
> [!example] VLSM completo
> Rede `192.168.50.0/24`; demandas: A = 100 hosts, B = 50, C = 25, D = enlace de 2 hosts.
>
> | Sub-rede | Hosts | Prefixo | Bloco | Rede | Faixa útil | Broadcast |
> |---|---|---|---|---|---|---|
> | A | 100 (2⁷−2 = 126) | /25 | 128 | 192.168.50.0 | .1 a .126 | .127 |
> | B | 50 (2⁶−2 = 62) | /26 | 64 | 192.168.50.128 | .129 a .190 | .191 |
> | C | 25 (2⁵−2 = 30) | /27 | 32 | 192.168.50.192 | .193 a .222 | .223 |
> | D | 2 (2²−2 = 2) | /30 | 4 | 192.168.50.224 | .225 e .226 | .227 |
>
> Sobram os endereços `.228` a `.255` para crescimento. Conferência: 128 + 64 + 32 + 4 = 228 endereços usados dos 256.

## Boas práticas
- Aloque blocos já pensando em **sumarização** por região ou função.
- Reserve espaço contíguo para expansão.
- Registre o plano em planilha ou IPAM.

## Erros comuns
> [!warning] Cuidado
> - Começar pela menor sub-rede: gera fragmentação e blocos desalinhados.
> - Esquecer que o bloco precisa começar em múltiplo do próprio tamanho (um /26 só pode iniciar em .0, .64, .128 ou .192).
> - Esquecer os endereços do gateway ao contar hosts.

## Referências para aprofundar
- RFC 1878 (tabela de sub-redes), RFC 4632.
- Cisco Networking Academy, módulo de subnetting.

## Veja também
[[IPv4 classes CIDR e mascaras]] · [[Exercicios resolvidos de subnetting]] · [[NAT e PAT e enderecos privados]] · [[_MOC - Camada de Rede e Enderecamento]]

