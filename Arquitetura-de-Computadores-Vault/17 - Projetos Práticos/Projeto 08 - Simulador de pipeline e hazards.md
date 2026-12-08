---
titulo: "Projeto 08 - Simulador de pipeline e hazards"
aliases:
  - "Simulador de pipeline"
  - "Hazards em Python"
tags:
  - "arquiteturadecomputadores"
  - "pipeline"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Hazards de dados]]"
  - "[[Forwarding]]"
  - "[[Exemplo de rastreio de pipeline]]"
---

# Projeto 08 - Simulador de pipeline e hazards

> [!info] Ficha do projeto
> **Nível:** avançado · **Tempo estimado:** 3 a 4 horas · **Ferramentas:** Python 3

## Objetivo
Simular um **pipeline de 5 estágios** (IF, ID, EX, MEM, WB) em ordem, detectando **hazards de dados** (com e sem *forwarding*), **load-use** e **desvios tomados**, e gerar o diagrama ciclo a ciclo com o CPI.

## Pré-requisitos
- Ler [[Pipeline de 5 estágios RISC-V]], [[Hazards de dados]], [[Forwarding]], [[Hazards de controle]] e [[Exemplo de rastreio de pipeline]].

## Passo a passo
1. Represente cada instrução com: texto, registrador escrito (`rd`), registradores lidos, tipo (`alu`, `load`, `store`, `branch`) e marcadores (`!T` = desvio tomado; `~` = instrução do caminho errado).
2. Modelo de temporização por instrução $i$ (ciclos): $IF_i=\max(IF_{i-1}+1,\ ID_{i-1})$; primeiro $ID_i=\max(IF_i+1,\ EX_{i-1})$; $EX_i=\max(ID_i+1,\ EX_{i-1}+1,\ \text{prontidão dos operandos})$; $MEM=EX+1$; $WB=EX+2$.
3. **Prontidão dos operandos:** com *forwarding*, a consumidora pode executar em $EX_p+1$ (produtora ALU) ou $EX_p+2$ (produtora `lw` → *load-use*). **Sem** forwarding, o ID da consumidora só lê após o WB da produtora: $EX_c\ge EX_p+3$.
4. **Desvio tomado:** o alvo é buscado em $EX_b+1$; as instruções seguintes buscadas no caminho errado são marcadas como descartadas (`xx`).
5. Imprima a tabela (`*` = ciclo de espera) e calcule o **CPI**.
6. Rode os quatro cenários: dependências sem/com forwarding, load-use + desvio, e o **escalonamento** do compilador.

## Código completo
```python
"""Projeto 8 - Simulador de pipeline de 5 estagios (IF ID EX MEM WB) com hazards.
Modelo: em ordem, desvio resolvido em EX, previsao 'nao tomado'.
Convencoes da tabela: * = ciclo de espera (bolha), xx = instrucao descartada (flush)."""
import re

def analisar(linha):
    """Retorna dict com texto, rd, fontes, tipo, tomado e caminho_errado."""
    errado = linha.startswith("~")
    tomado = "!T" in linha
    texto = linha.lstrip("~").replace("!T", "").strip()
    op, _, resto = texto.partition(" ")
    args = [a.strip() for a in resto.split(",")] if resto else []
    rd, fontes, tipo = None, [], "alu"
    if op == "lw":
        tipo, rd = "load", args[0]
        fontes = [re.search(r"\((\w+)\)", args[1]).group(1)]
    elif op == "sw":
        tipo = "store"
        fontes = [args[0], re.search(r"\((\w+)\)", args[1]).group(1)]
    elif op in ("beq", "bne"):
        tipo, fontes = "branch", args[:2]
    else:                                    # add, sub, and, or, xor, addi ...
        rd = args[0]
        fontes = [a for a in args[1:] if re.fullmatch(r"x\d+|[a-z]\w*\d*", a)]
    if rd in ("x0", "zero"):
        rd = None
    fontes = [f for f in fontes if f not in ("x0", "zero")]
    return dict(texto=texto, rd=rd, fontes=fontes, tipo=tipo, tomado=tomado, errado=errado)

def simular(programa, forwarding=True):
    ins = [analisar(l) for l in programa]
    ok = [i for i in ins if not i["errado"]]
    ex_de = {}                                # id(instr) -> ciclo de EX
    ultimo_escritor = {}
    prev_ok = None
    prev_if = prev_idf = None                 # ciclos de IF e do 1o ID da instrucao anterior (qualquer caminho)
    prev_ex = 0
    for k, i in enumerate(ins):
        # IF: entra quando a anterior deixou o IF (foi para o ID)
        if k == 0:
            i["if"] = 1
        elif ins[k-1]["tomado"] and not i["errado"]:       # alvo do desvio tomado
            i["if"] = ins[k-1]["ex"] + 1
        else:
            i["if"] = max(prev_if + 1, prev_idf)
        i["idf"] = max(i["if"] + 1, prev_ex)               # ID livre quando a anterior vai para EX
        ex = max(i["idf"] + 1, prev_ex + 1)
        if not i["errado"]:
            for f in i["fontes"]:
                p = ultimo_escritor.get(f)
                if p is None:
                    continue
                if forwarding:
                    pronto = p["ex"] + (2 if p["tipo"] == "load" else 1)
                else:
                    pronto = p["ex"] + 3                    # ID so le apos o WB da produtora
                ex = max(ex, pronto)
        i["ex"] = ex
        if not i["errado"]:
            if i["rd"]:
                ultimo_escritor[i["rd"]] = i
        prev_if, prev_idf, prev_ex = i["if"], i["idf"], i["ex"]
    return ins

def mostrar(ins):
    uteis = [i for i in ins if not i["errado"]]
    ult = max(i["ex"] + 2 for i in uteis)
    print(f"{'instrucao':22s}" + "".join(f"{c:>5d}" for c in range(1, ult + 1)))
    sq = None
    for i in ins:
        if i["tomado"]:
            sq = i["ex"] + 1
    for i in ins:
        cel = {}
        if i["errado"]:
            for c in range(i["if"], i["idf"]):
                cel[c] = "IF*" if c > i["if"] else "IF"
            cel[i["idf"]] = "ID"
            cel = {c: v for c, v in cel.items() if c <= sq - 1}
            cel[sq] = "xx"
        else:
            for c in range(i["if"], i["idf"]):
                cel[c] = "IF*" if c > i["if"] else "IF"
            for c in range(i["idf"], i["ex"]):
                cel[c] = "ID*" if c > i["idf"] else "ID"
            cel[i["ex"]], cel[i["ex"] + 1], cel[i["ex"] + 2] = "EX", "MEM", "WB"
        print(f"{i['texto']:22s}" + "".join(f"{cel.get(c, ''):>5s}" for c in range(1, ult + 1)))
    n = len(uteis)
    print(f"ciclos = {ult} | instrucoes uteis = {n} | CPI = {ult/n:.2f} | bolhas/descartes = {ult - (n + 4)}")
    return ult

if __name__ == "__main__":
    dep = ["add x1, x2, x3", "sub x4, x1, x5", "and x6, x1, x7", "or x8, x1, x9"]
    print("== Dependencias RAW SEM forwarding"); mostrar(simular(dep, forwarding=False))
    print("\n== Mesmas instrucoes COM forwarding"); mostrar(simular(dep, forwarding=True))
    ex = ["lw x1, 0(x2)", "add x3, x1, x4", "sub x5, x3, x6", "beq x5, x0, ALVO !T",
          "~and x7, x8, x9", "~or x10, x11, x12", "xor x13, x14, x15"]
    print("\n== Load-use + desvio tomado (com forwarding)"); mostrar(simular(ex, forwarding=True))
    orig = ["lw t1, 0(s0)", "lw t2, 4(s0)", "add t3, t1, t2", "sw t3, 12(s0)",
            "lw t4, 8(s0)", "add t5, t1, t4", "sw t5, 16(s0)"]
    reord = ["lw t1, 0(s0)", "lw t2, 4(s0)", "lw t4, 8(s0)", "add t3, t1, t2",
             "sw t3, 12(s0)", "add t5, t1, t4", "sw t5, 16(s0)"]
    print("\n== Codigo original (2 load-use)"); a = mostrar(simular(orig))
    print("\n== Codigo reordenado pelo compilador"); b = mostrar(simular(reord))
    print(f"\nGanho do escalonamento: {a} -> {b} ciclos ({a/b:.2f}x)")
```

## Resultado esperado
Saída real da execução (conferida):
```text
== Dependencias RAW SEM forwarding
instrucao                 1    2    3    4    5    6    7    8    9   10
add x1, x2, x3           IF   ID   EX  MEM   WB                         
sub x4, x1, x5                IF   ID  ID*  ID*   EX  MEM   WB          
and x6, x1, x7                     IF  IF*  IF*   ID   EX  MEM   WB     
or x8, x1, x9                                     IF   ID   EX  MEM   WB
ciclos = 10 | instrucoes uteis = 4 | CPI = 2.50 | bolhas/descartes = 2

== Mesmas instrucoes COM forwarding
instrucao                 1    2    3    4    5    6    7    8
add x1, x2, x3           IF   ID   EX  MEM   WB               
sub x4, x1, x5                IF   ID   EX  MEM   WB          
and x6, x1, x7                     IF   ID   EX  MEM   WB     
or x8, x1, x9                           IF   ID   EX  MEM   WB
ciclos = 8 | instrucoes uteis = 4 | CPI = 2.00 | bolhas/descartes = 0

== Load-use + desvio tomado (com forwarding)
instrucao                 1    2    3    4    5    6    7    8    9   10   11   12
lw x1, 0(x2)             IF   ID   EX  MEM   WB                                   
add x3, x1, x4                IF   ID  ID*   EX  MEM   WB                         
sub x5, x3, x6                     IF  IF*   ID   EX  MEM   WB                    
beq x5, x0, ALVO                             IF   ID   EX  MEM   WB               
and x7, x8, x9                                    IF   ID   xx                    
or x10, x11, x12                                       IF   xx                    
xor x13, x14, x15                                           IF   ID   EX  MEM   WB
ciclos = 12 | instrucoes uteis = 5 | CPI = 2.40 | bolhas/descartes = 3

== Codigo original (2 load-use)
instrucao                 1    2    3    4    5    6    7    8    9   10   11   12   13
lw t1, 0(s0)             IF   ID   EX  MEM   WB                                        
lw t2, 4(s0)                  IF   ID   EX  MEM   WB                                   
add t3, t1, t2                     IF   ID  ID*   EX  MEM   WB                         
sw t3, 12(s0)                           IF  IF*   ID   EX  MEM   WB                    
lw t4, 8(s0)                                      IF   ID   EX  MEM   WB               
add t5, t1, t4                                         IF   ID  ID*   EX  MEM   WB     
sw t5, 16(s0)                                               IF  IF*   ID   EX  MEM   WB
ciclos = 13 | instrucoes uteis = 7 | CPI = 1.86 | bolhas/descartes = 2

== Codigo reordenado pelo compilador
instrucao                 1    2    3    4    5    6    7    8    9   10   11
lw t1, 0(s0)             IF   ID   EX  MEM   WB                              
lw t2, 4(s0)                  IF   ID   EX  MEM   WB                         
lw t4, 8(s0)                       IF   ID   EX  MEM   WB                    
add t3, t1, t2                          IF   ID   EX  MEM   WB               
sw t3, 12(s0)                                IF   ID   EX  MEM   WB          
add t5, t1, t4                                    IF   ID   EX  MEM   WB     
sw t5, 16(s0)                                          IF   ID   EX  MEM   WB
ciclos = 11 | instrucoes uteis = 7 | CPI = 1.57 | bolhas/descartes = 0

Ganho do escalonamento: 13 -> 11 ciclos (1.18x)
```

**Conferência com o vault:** sem forwarding as dependências RAW custam **2 bolhas** ($10$ ciclos); com forwarding, **0** ($8$ ciclos) — [[Forwarding]]. O cenário *load-use + desvio* reproduz exatamente o diagrama de [[Exemplo de rastreio de pipeline]] (1 bolha de load-use + 2 descartes). Reordenar o código tira os dois load-use: $13\to11$ ciclos ($1{,}18\times$) — [[Hazards de dados]]. (Nota: o CPI impresso inclui o enchimento do pipeline; em programas longos tende a $1+\text{stalls}$.)

## Desafio extra
- Modele o desvio resolvido em **ID** (penalidade de 1 ciclo) e compare.
- Adicione um **preditor** (1 bit ou 2 bits, Projeto 11) e só aplique a penalidade em erros.
- Acrescente **hazard estrutural** (memória única) e meça o CPI.
- Faça o simulador ler o **código de máquina** produzido pelo Projeto 09 em vez de texto.
- Implemente **superescalar de 2 vias em ordem** (emite 2 instruções independentes por ciclo) e calcule o IPC.

## Conceitos relacionados
[[Conceito de pipeline]] · [[Pipeline de 5 estágios RISC-V]] · [[Hazards estruturais]] · [[Hazards de dados]] · [[Forwarding]] · [[Hazards de controle]] · [[Desempenho do pipeline]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 09 - Mini emulador de CPU RISC-V em Python]]
