---
titulo: "Projeto 09 - Mini emulador de CPU RISC-V em Python"
aliases:
  - "Mini emulador RISC-V"
  - "Emulador de CPU"
  - "Montador RISC-V em Python"
tags:
  - "arquiteturadecomputadores"
  - "riscv"
  - "processador"
tipo: "projeto"
nivel: "avancado"
criado: "2026-11-22"
relacionados:
  - "[[Formatos de instrução RISC-V]]"
  - "[[Caminho de dados monociclo]]"
  - "[[Projeto 04 - Programas em assembly RISC-V]]"
---

# Projeto 09 - Mini emulador de CPU RISC-V em Python

> [!info] Ficha do projeto
> **Nível:** avançado · **Tempo estimado:** 6 a 10 horas · **Ferramentas:** Python 3

## Objetivo
Construir um **montador de duas passagens** e um **emulador** para um subconjunto de **RV32I + `mul`**: codificar instruções em binário, decodificar os campos (`opcode`, `rd`, `rs1`, `rs2`, `funct3`, `funct7`, imediatos), executar programas (laço, recursão, memória) e coletar a **mistura de instruções** e o **CPI estimado**.

## Pré-requisitos
- Ler [[Formatos de instrução RISC-V]], [[Caminho de dados monociclo]], [[Unidade de controle e sinais de controle]], [[Pseudoinstruções e chamadas de sistema]] e [[Do assembly ao binário]].
- Projetos 01, 03 e 04 concluídos.

## Passo a passo
1. **Registradores:** tabela de nomes ABI → número (`zero`=0, `ra`=1, `sp`=2, `t0`=5, `a0`=10 …).
2. **Codificadores** por formato (R, I, S, B, J, U): monte a palavra de 32 bits com deslocamentos e máscaras ([[Formatos de instrução RISC-V]]).
3. **Montador, 1ª passagem:** percorra o texto, trate comentários (`#`) e rótulos, **expanda pseudoinstruções** (`li`, `mv`, `j`, `call`, `ret`, `bgt`…) e registre o endereço de cada rótulo.
4. **2ª passagem:** codifique cada instrução; para desvios e `jal`, o imediato é `endereço_do_rótulo − pc`.
5. **Valide** o montador com palavras conhecidas: `add x5,x6,x7 = 0x007302B3`, `addi x5,x6,-1 = 0xFFF30293`, `lw x5,8(x6) = 0x00832283` etc.
6. **Emulador:** memória `bytearray` little-endian; laço `buscar → decodificar → executar → atualizar PC`; `x0` sempre 0; `ecall` com `a7=1` (imprime inteiro) e `a7=10` (encerra).
7. **Estatísticas:** conte instruções por classe (`alu`, `mul`, `load`, `store`, `branch`, `jump`, `system`) e calcule o **CPI** com uma tabela de ciclos por classe.
8. Rode os três programas: soma $1..100$, fatorial recursivo e soma de quadrados (com `sw/lw` na pilha).

## Código completo
```python
"""Projeto 9 - Mini emulador RISC-V (RV32I + mul) com montador de duas passagens."""
import re

ABI = "zero ra sp gp tp t0 t1 t2 s0 s1 a0 a1 a2 a3 a4 a5 a6 a7 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 t3 t4 t5 t6".split()
REG = {n: i for i, n in enumerate(ABI)}
REG["fp"] = 8
REG.update({f"x{i}": i for i in range(32)})

R_OPS = {"add": (0, 0), "sub": (0x20, 0), "sll": (0, 1), "slt": (0, 2), "sltu": (0, 3), "xor": (0, 4),
         "srl": (0, 5), "sra": (0x20, 5), "or": (0, 6), "and": (0, 7), "mul": (1, 0)}   # (funct7, funct3)
I_OPS = {"addi": 0, "slti": 2, "sltiu": 3, "xori": 4, "ori": 6, "andi": 7}
SH_OPS = {"slli": (0, 1), "srli": (0, 5), "srai": (0x20, 5)}
LOADS = {"lb": 0, "lh": 1, "lw": 2, "lbu": 4, "lhu": 5}
STORES = {"sb": 0, "sh": 1, "sw": 2}
BRANCHES = {"beq": 0, "bne": 1, "blt": 4, "bge": 5, "bltu": 6, "bgeu": 7}

def sext(v, bits):
    v &= (1 << bits) - 1
    return v - (1 << bits) if v >> (bits - 1) else v

# ----------------------------------------------------------------- montador
def expandir(op, a):
    """Expande pseudoinstrucoes em instrucoes reais (texto)."""
    if op == "nop":  return [("addi", ["zero", "zero", "0"])]
    if op == "mv":   return [("addi", [a[0], a[1], "0"])]
    if op == "not":  return [("xori", [a[0], a[1], "-1"])]
    if op == "neg":  return [("sub", [a[0], "zero", a[1]])]
    if op == "j":    return [("jal", ["zero", a[0]])]
    if op == "jr":   return [("jalr", ["zero", f"0({a[0]})"])]
    if op == "ret":  return [("jalr", ["zero", "0(ra)"])]
    if op == "call": return [("jal", ["ra", a[0]])]
    if op == "beqz": return [("beq", [a[0], "zero", a[1]])]
    if op == "bnez": return [("bne", [a[0], "zero", a[1]])]
    if op == "bgt":  return [("blt", [a[1], a[0], a[2]])]
    if op == "ble":  return [("bge", [a[1], a[0], a[2]])]
    if op == "li":
        imm = int(a[1], 0)
        if -2048 <= imm <= 2047:
            return [("addi", [a[0], "zero", str(imm)])]
        hi = ((imm + 0x800) >> 12) & 0xFFFFF
        lo = sext(imm, 12)
        return [("lui", [a[0], str(hi)]), ("addi", [a[0], a[0], str(lo)])]
    return [(op, a)]

def codificar(op, a, pc, rotulos):
    r = lambda s: REG[s]
    alvo = lambda s: (int(s, 0) if re.fullmatch(r"-?(0x[0-9a-fA-F]+|\d+)", s) else rotulos[s] - pc)
    if op in R_OPS:
        f7, f3 = R_OPS[op]
        return (f7 << 25) | (r(a[2]) << 20) | (r(a[1]) << 15) | (f3 << 12) | (r(a[0]) << 7) | 0x33
    if op in I_OPS:
        return ((int(a[2], 0) & 0xFFF) << 20) | (r(a[1]) << 15) | (I_OPS[op] << 12) | (r(a[0]) << 7) | 0x13
    if op in SH_OPS:
        f7, f3 = SH_OPS[op]
        return (f7 << 25) | ((int(a[2], 0) & 31) << 20) | (r(a[1]) << 15) | (f3 << 12) | (r(a[0]) << 7) | 0x13
    if op in LOADS or op in STORES:
        m = re.fullmatch(r"(-?\w+)\((\w+)\)", a[1]); imm, rs1 = int(m.group(1), 0) & 0xFFF, r(m.group(2))
        if op in LOADS:
            return (imm << 20) | (rs1 << 15) | (LOADS[op] << 12) | (r(a[0]) << 7) | 0x03
        return ((imm >> 5) << 25) | (r(a[0]) << 20) | (rs1 << 15) | (STORES[op] << 12) | ((imm & 31) << 7) | 0x23
    if op in BRANCHES:
        i = alvo(a[2]) & 0x1FFF
        return (((i >> 12) & 1) << 31) | (((i >> 5) & 0x3F) << 25) | (r(a[1]) << 20) | (r(a[0]) << 15) | \
               (BRANCHES[op] << 12) | (((i >> 1) & 0xF) << 8) | (((i >> 11) & 1) << 7) | 0x63
    if op == "jal":
        i = alvo(a[1]) & 0x1FFFFF
        return (((i >> 20) & 1) << 31) | (((i >> 1) & 0x3FF) << 21) | (((i >> 11) & 1) << 20) | \
               (((i >> 12) & 0xFF) << 12) | (r(a[0]) << 7) | 0x6F
    if op == "jalr":
        m = re.fullmatch(r"(-?\w+)\((\w+)\)", a[1])
        return ((int(m.group(1), 0) & 0xFFF) << 20) | (r(m.group(2)) << 15) | (r(a[0]) << 7) | 0x67
    if op == "lui":
        return ((int(a[1], 0) & 0xFFFFF) << 12) | (r(a[0]) << 7) | 0x37
    if op == "ecall":
        return 0x73
    raise ValueError(f"instrucao desconhecida: {op}")

def montar(fonte):
    """Duas passagens: (1) enderecos dos rotulos; (2) codificacao. Retorna lista de palavras."""
    instrs, rotulos = [], {}
    for linha in fonte.splitlines():
        linha = linha.split("#")[0].strip()
        while ":" in linha:
            rot, linha = linha.split(":", 1)
            rotulos[rot.strip()] = 4 * len(instrs)
            linha = linha.strip()
        if not linha:
            continue
        op, _, resto = linha.partition(" ")
        args = [x.strip() for x in resto.split(",")] if resto.strip() else []
        instrs.extend(expandir(op, args))
    return [codificar(op, a, 4 * k, rotulos) for k, (op, a) in enumerate(instrs)]

# ----------------------------------------------------------------- emulador
CPI_CLASSE = {"alu": 1, "mul": 3, "load": 2, "store": 2, "branch": 2, "jump": 2, "system": 1}

class CPU:
    def __init__(self, codigo, mem_tam=1 << 16):
        self.mem = bytearray(mem_tam)
        for k, w in enumerate(codigo):
            self.mem[4 * k:4 * k + 4] = w.to_bytes(4, "little")
        self.x = [0] * 32
        self.x[2] = mem_tam                      # sp no topo da memoria
        self.pc = 0
        self.saida, self.mix = [], {c: 0 for c in CPI_CLASSE}

    def ler(self, end, n, sinal=False):
        v = int.from_bytes(self.mem[end:end + n], "little")
        return sext(v, 8 * n) if sinal else v

    def gravar(self, end, n, v):
        self.mem[end:end + n] = (v & ((1 << (8 * n)) - 1)).to_bytes(n, "little")

    def passo(self):
        w = self.ler(self.pc, 4)
        opc, rd, f3 = w & 0x7F, (w >> 7) & 31, (w >> 12) & 7
        rs1, rs2, f7 = (w >> 15) & 31, (w >> 20) & 31, w >> 25
        x = self.x
        a, b = sext(x[rs1], 32), sext(x[rs2], 32)
        proximo, classe, res = self.pc + 4, "alu", None
        imm_i = sext(w >> 20, 12)
        if opc == 0x33:                          # tipo R
            classe = "mul" if f7 == 1 else "alu"
            if f7 == 1: res = a * b
            elif f3 == 0: res = a - b if f7 == 0x20 else a + b
            elif f3 == 1: res = a << (x[rs2] & 31)
            elif f3 == 2: res = int(a < b)
            elif f3 == 3: res = int(x[rs1] < x[rs2])
            elif f3 == 4: res = a ^ b
            elif f3 == 5: res = (a >> (x[rs2] & 31)) if f7 == 0x20 else (x[rs1] >> (x[rs2] & 31))
            elif f3 == 6: res = a | b
            else: res = a & b
        elif opc == 0x13:                        # tipo I aritmetico
            sh = rs2
            if f3 == 0: res = a + imm_i
            elif f3 == 2: res = int(a < imm_i)
            elif f3 == 3: res = int(x[rs1] < (imm_i & 0xFFFFFFFF))
            elif f3 == 4: res = a ^ imm_i
            elif f3 == 6: res = a | imm_i
            elif f3 == 7: res = a & imm_i
            elif f3 == 1: res = a << sh
            else: res = (a >> sh) if f7 == 0x20 else (x[rs1] >> sh)
        elif opc == 0x03:                        # loads
            classe = "load"
            n = {0: 1, 1: 2, 2: 4, 4: 1, 5: 2}[f3]
            res = self.ler((x[rs1] + imm_i) & 0xFFFFFFFF, n, sinal=f3 in (0, 1, 2))
        elif opc == 0x23:                        # stores
            classe = "store"
            imm_s = sext(((w >> 25) << 5) | ((w >> 7) & 31), 12)
            self.gravar((x[rs1] + imm_s) & 0xFFFFFFFF, {0: 1, 1: 2, 2: 4}[f3], x[rs2])
        elif opc == 0x63:                        # desvios
            classe = "branch"
            imm_b = sext(((w >> 31) << 12) | (((w >> 7) & 1) << 11) | (((w >> 25) & 0x3F) << 5) | (((w >> 8) & 0xF) << 1), 13)
            cond = {0: a == b, 1: a != b, 4: a < b, 5: a >= b,
                    6: x[rs1] < x[rs2], 7: x[rs1] >= x[rs2]}[f3]
            if cond: proximo = self.pc + imm_b
        elif opc == 0x6F:                        # jal
            classe = "jump"
            imm_j = sext(((w >> 31) << 20) | (((w >> 12) & 0xFF) << 12) | (((w >> 20) & 1) << 11) | (((w >> 21) & 0x3FF) << 1), 21)
            res, proximo = self.pc + 4, self.pc + imm_j
        elif opc == 0x67:                        # jalr
            classe = "jump"
            res, proximo = self.pc + 4, (x[rs1] + imm_i) & ~1
        elif opc == 0x37:                        # lui
            res = w & 0xFFFFF000
        elif opc == 0x73:                        # ecall: a7=1 imprime int, 11 char, 10 sai
            classe = "system"
            if x[17] == 1: self.saida.append(str(sext(x[10], 32)))
            elif x[17] == 11: self.saida.append(chr(x[10] & 0xFF))
            elif x[17] == 10:
                self.mix[classe] += 1
                return False
        else:
            raise RuntimeError(f"opcode invalido {opc:#x} em pc={self.pc:#x}")
        if res is not None and rd != 0:
            x[rd] = res & 0xFFFFFFFF
        self.mix[classe] += 1
        self.pc = proximo
        return True

    def executar(self, limite=1_000_000):
        passos = 0
        while passos < limite and self.passo():
            passos += 1
        return passos + 1

def relatorio(nome, fonte):
    codigo = montar(fonte)
    cpu = CPU(codigo)
    n = cpu.executar()
    cpi = sum(CPI_CLASSE[c] * k for c, k in cpu.mix.items()) / n
    mix = ", ".join(f"{c}={k}" for c, k in cpu.mix.items() if k)
    print(f"[{nome}] saida: {' '.join(cpu.saida)} | {len(codigo)} instrucoes de codigo | {n} executadas | CPI estimado = {cpi:.2f}")
    print(f"    mistura: {mix}")
    return codigo

SOMA = """
    li t0, 1
    li t1, 100
    li t2, 0
loop:
    bgt t0, t1, fim
    add t2, t2, t0
    addi t0, t0, 1
    j loop
fim:
    mv a0, t2
    li a7, 1
    ecall
    li a7, 10
    ecall
"""
FATORIAL = """
main:
    li a0, 6
    call fat
    li a7, 1
    ecall
    li a7, 10
    ecall
fat:
    addi sp, sp, -16
    sw ra, 12(sp)
    sw a0, 8(sp)
    li t0, 2
    blt a0, t0, base
    addi a0, a0, -1
    call fat
    lw t1, 8(sp)
    mul a0, a0, t1
    j epilogo
base:
    li a0, 1
epilogo:
    lw ra, 12(sp)
    addi sp, sp, 16
    ret
"""
QUADRADOS = """
    addi sp, sp, -32
    li t0, 0
    li t1, 6
grava:
    addi t2, t0, 1
    mul t3, t2, t2
    slli t4, t0, 2
    add t4, sp, t4
    sw t3, 0(t4)
    addi t0, t0, 1
    blt t0, t1, grava
    li t0, 0
    li t5, 0
soma:
    slli t4, t0, 2
    add t4, sp, t4
    lw t3, 0(t4)
    add t5, t5, t3
    addi t0, t0, 1
    blt t0, t1, soma
    mv a0, t5
    li a7, 1
    ecall
    li a7, 10
    ecall
"""

if __name__ == "__main__":
    testes = {
        "add x5, x6, x7": 0x007302B3, "sub x5, x6, x7": 0x407302B3, "addi x5, x6, -1": 0xFFF30293,
        "lw x5, 8(x6)": 0x00832283, "sw x5, 12(x6)": 0x00532623, "beq x5, x6, 16": 0x00628863,
        "jal x1, 2048": 0x001000EF, "lui x5, 0x12345": 0x123452B7, "ret": 0x00008067,
    }
    erros = [t for t, esperado in testes.items() if montar(t) != [esperado]]
    print("Testes de codificacao:", "todos OK" if not erros else f"FALHARAM: {erros}")
    print("li t0, 0x12345678 ->", [f"{w:08X}" for w in montar("li t0, 0x12345678")])
    print()
    cod = relatorio("soma 1..100", SOMA)
    print("    codigo de maquina (hex):", " ".join(f"{w:08X}" for w in cod[:4]), "...")
    relatorio("fatorial(6)", FATORIAL)
    relatorio("soma dos quadrados 1..6", QUADRADOS)
```

## Resultado esperado
Saída real da execução (conferida):
```text
Testes de codificacao: todos OK
li t0, 0x12345678 -> ['123452B7', '67828293']

[soma 1..100] saida: 5050 | 12 instrucoes de codigo | 409 executadas | CPI estimado = 1.49
    mistura: alu=206, branch=101, jump=100, system=2
    codigo de maquina (hex): 00100293 06400313 00000393 00534863 ...
[fatorial(6)] saida: 720 | 20 instrucoes de codigo | 80 executadas | CPI estimado = 1.70
    mistura: alu=27, mul=5, load=11, store=12, branch=6, jump=17, system=2
[soma dos quadrados 1..6] saida: 91 | 23 instrucoes de codigo | 88 executadas | CPI estimado = 1.41
    mistura: alu=56, mul=6, load=6, store=6, branch=12, system=2
```

**Como interpretar:** os nove testes de codificação conferem com os valores calculados em [[Formatos de instrução RISC-V]]; `li t0, 0x12345678` vira `lui` + `addi` (`0x123452B7`, `0x67828293`). Os resultados — **5050**, **720** e **91** — batem com os exemplos de [[Exemplos de programas em RISC-V]] e [[Recursão em assembly]]. O CPI estimado ($\sum CPI_{classe}\times\text{contagem}/\text{total}$) aplica [[CPI e IPC]]: loops com mais `mul`, `load` e desvios têm CPI maior.

## Desafio extra
- Acrescente `.data`, `.word`, `.asciz`, `la`, `lbu/sb` e rode o `strlen` de [[Exemplos de programas em RISC-V]].
- Implemente **exceções** (`mepc`, `mcause`, `mtvec`, `mret`) e a **instrução ilegal** ([[Exceções e interrupções no processador]]).
- Conecte o emulador a uma **cache** simulada (Projeto 06) e conte acertos de instruções e dados.
- Alimente o **simulador de pipeline** (Projeto 08) com a trilha de instruções executadas.
- Escreva um **depurador** (passo a passo, *breakpoints*, impressão dos registradores) e uma saída em formato de trilha (`pc, instrução, rd, valor`).
- Estenda para **RV32M completo** (`div`, `rem`, `mulh`) e **A** (`lr/sc`, `amoswap`).

## Conceitos relacionados
[[Formatos de instrução RISC-V]] · [[Do assembly ao binário]] · [[Pseudoinstruções e chamadas de sistema]] · [[Caminho de dados monociclo]] · [[Unidade de controle e sinais de controle]] · [[Ciclo busca-decodificação-execução]]

↩ [[MOC 17 - Projetos Práticos - Arquitetura de Computadores]] · Próximo: [[Projeto 10 - Análise de benchmarks e comparação de processadores]]
