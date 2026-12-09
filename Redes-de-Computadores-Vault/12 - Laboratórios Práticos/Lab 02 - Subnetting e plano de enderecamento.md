---
titulo: "Lab 02: Subnetting e plano de endereçamento"
aliases:
  - "Lab 02"
tags:
  - "redesdecomputadores"
  - "laboratorios"
tipo: "laboratorio"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Subnetting e VLSM]]"
  - "[[Exercicios resolvidos de subnetting]]"
  - "[[IPv4 classes CIDR e mascaras]]"
---

# Lab 02: Subnetting e plano de endereçamento

## Resumo
**Objetivo:** Elaborar um plano de endereçamento VLSM para uma empresa a partir de um bloco `/22` e validá-lo com um script Python.

**Pré-requisitos:** Saber converter prefixo ↔ máscara e calcular hosts (notas [[Subnetting e VLSM]] e [[Exercicios resolvidos de subnetting]]); Python 3 instalado.

**Duração estimada:** 45 a 90 minutos.

## Conceitos-chave
- **Ferramentas:** papel ou planilha e o módulo `ipaddress` do Python.
- **Cenário:** bloco `172.16.0.0/22` (1.024 endereços) para as redes: Vendas (300 hosts), TI (120), RH (50), Visitantes (25) e 3 enlaces ponto a ponto entre routers.

## Como funciona
### Topologia
```mermaid
graph TD
  A["172.16.0.0/22"] --> B["Vendas /23: 172.16.0.0"]
  A --> C["TI /25: 172.16.2.0"]
  A --> D["RH /26: 172.16.2.128"]
  A --> E["Visitantes /27: 172.16.2.192"]
  A --> F["Enlaces /30: 172.16.2.224, .228, .232"]
  A --> G["Livre: 172.16.2.236 a 172.16.3.255"]
```

### Passo a passo
1. **Dimensione cada rede** (hosts + 2 ≤ 2^n):
   - Vendas: 300 hosts → 2⁹ = 512 ≥ 302 → **/23** (510 hosts).
   - TI: 120 → 2⁷ = 128 ≥ 122 → **/25** (126 hosts).
   - RH: 50 → 2⁶ = 64 ≥ 52 → **/26** (62 hosts).
   - Visitantes: 25 → 2⁵ = 32 ≥ 27 → **/27** (30 hosts).
   - Enlaces: 2 hosts → **/30** (2 hosts) cada um.
2. **Ordene da maior para a menor** e aloque em sequência, respeitando o alinhamento: Vendas `172.16.0.0/23` (0.0 a 1.255); TI `172.16.2.0/25`; RH `172.16.2.128/26`; Visitantes `172.16.2.192/27`; enlaces `172.16.2.224/30`, `172.16.2.228/30`, `172.16.2.232/30`.
3. **Preencha a tabela** (rede, máscara, primeiro e último host, broadcast).
4. **Valide com Python:**
```python
import ipaddress as ip
plano = [("Vendas", 300, "172.16.0.0/23"), ("TI", 120, "172.16.2.0/25"),
         ("RH", 50, "172.16.2.128/26"), ("Visitantes", 25, "172.16.2.192/27"),
         ("P2P-1", 2, "172.16.2.224/30"), ("P2P-2", 2, "172.16.2.228/30"),
         ("P2P-3", 2, "172.16.2.232/30")]
base = ip.ip_network("172.16.0.0/22")
anterior = None
for nome, hosts, cidr in plano:
    r = ip.ip_network(cidr)
    assert r.subnet_of(base), f"{nome} fora do bloco"
    assert r.num_addresses - 2 >= hosts, f"{nome} pequena"
    if anterior: assert r.network_address > anterior.broadcast_address, f"{nome} sobrepõe"
    anterior = r
    print(f"{nome:11} {cidr:18} máscara {r.netmask}  hosts úteis {r.num_addresses-2:4}  broadcast {r.broadcast_address}")
```
5. **Sumarização:** quais prefixos o router do núcleo anuncia? As redes de 172.16.0.0 a 172.16.2.235 cabem no `/22` inteiro, que é a rota de sumarização.

## Exemplo prático
> [!example] Resultado esperado
> | Rede | Prefixo | Máscara | Faixa de hosts | Broadcast |
> |---|---|---|---|---|
> | Vendas | 172.16.0.0/23 | 255.255.254.0 | .0.1 a .1.254 | 172.16.1.255 |
> | TI | 172.16.2.0/25 | 255.255.255.128 | .2.1 a .2.126 | 172.16.2.127 |
> | RH | 172.16.2.128/26 | 255.255.255.192 | .2.129 a .2.190 | 172.16.2.191 |
> | Visitantes | 172.16.2.192/27 | 255.255.255.224 | .2.193 a .2.222 | 172.16.2.223 |
> | P2P-1 | 172.16.2.224/30 | 255.255.255.252 | .2.225 e .2.226 | 172.16.2.227 |
> | P2P-2 | 172.16.2.228/30 | 255.255.255.252 | .2.229 e .2.230 | 172.16.2.231 |
> | P2P-3 | 172.16.2.232/30 | 255.255.255.252 | .2.233 e .2.234 | 172.16.2.235 |
>
> O script não gera erros (`assert`) e imprime a mesma tabela. Endereços usados: 512 + 128 + 64 + 32 + 12 = 748 de 1.024; **restam 276** para crescimento (172.16.2.236 a 172.16.3.255).

## Boas práticas
- Reserve o primeiro ou o último endereço útil de cada sub-rede para o gateway e padronize.
- Mantenha espaço contíguo livre para expansão e documente tudo em um IPAM.
- Valide sempre por script antes de implantar.

## Erros comuns
> [!warning] Troubleshooting do laboratório
> - **`AssertionError` de sobreposição:** blocos mal alinhados (um `/26` só pode começar em múltiplos de 64 no último octeto).
> - **Rede "pequena" demais:** esqueceu de somar rede e broadcast (+2) ou de prever crescimento.
> - **Sumarização impossível:** blocos não contíguos.

> [!question] Desafio extra
> 1. Acrescente uma rede de 200 hosts (Produção). Onde ela fica? Será preciso reorganizar?
> 2. Refaça o plano com `/21` e deixe espaço para 4 filiais com `/24` cada.
> 3. Implemente o plano no Packet Tracer com 3 routers e rotas estáticas.
> 4. Gere o plano equivalente em **IPv6** (`/48` com `/64` por VLAN).

## Referências para aprofundar
- RFC 4632 (CIDR), RFC 1878; documentação do módulo `ipaddress`.
- Cisco Networking Academy, módulo de subnetting.

## Veja também
[[Subnetting e VLSM]] · [[Exercicios resolvidos de subnetting]] · [[IPv4 classes CIDR e mascaras]] · [[Documentacao de rede]] · [[_MOC - Laboratorios Praticos]]

