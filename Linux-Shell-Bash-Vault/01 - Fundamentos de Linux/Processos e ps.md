---
titulo: "Processos e ps"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "processos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Sinais e kill]]"
  - "[[Controle de jobs]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[Usuários e grupos]]"
  - "[[Processos]]"
  - "[[ps]]"
---

# Processos e ps

## Objetivo
Inspecionar processos em execução com `ps`, `pgrep`, `pstree` e `top`, entendendo PID, PPID e estados.

## Conceito
Um **processo** é uma instância de um programa em execução. Cada um possui:

- **PID:** identificador único; **PPID:** PID do processo pai.
- **UID efetivo** (dono), uso de CPU/memória e um **estado**.
- Processos nascem por `fork` e passam a executar outro programa por `exec`. O processo `1` (geralmente `systemd`) é o ancestral de todos.

### Estados comuns (coluna STAT)
| Código | Significado |
|---|---|
| `R` | Executando ou pronto para executar |
| `S` | Dormindo (espera interrompível) |
| `D` | Espera ininterrompível (normalmente E/S) |
| `T` | Parado (por sinal ou job control) |
| `Z` | Zumbi: terminou, mas o pai ainda não coletou o status |

## Sintaxe / Exemplos comentados

```bash
ps                      # processos do terminal atual
ps aux                  # todos os processos (estilo BSD)
ps -ef                  # todos os processos (estilo POSIX, mostra PPID)
ps -o pid,ppid,user,stat,%cpu,%mem,cmd -p $$    # colunas escolhidas; $$ = PID do shell
ps -eo pid,ppid,cmd --sort=-%mem | head -n 5    # maiores consumidores de memória (ps do procps)

pstree -p | head        # árvore de processos (pode exigir o pacote psmisc)
pgrep -a bash           # busca por nome e mostra a linha de comando
echo "PID deste shell: $$"
echo "PPID: $PPID"

# Informações do kernel sobre o processo atual
ls /proc/$$ | head
cat /proc/$$/status | head -n 5
```

### top
```bash
top                     # visão interativa e atualizada
top -b -n 1 | head -n 15    # modo "batch": uma amostra, útil em scripts
```

Teclas úteis dentro do `top`: `q` sai, `M` ordena por memória, `P` por CPU, `k` envia sinal a um PID, `1` mostra cada CPU, `h` ajuda.

> [!tip] htop
> `htop` é uma alternativa mais amigável, disponível nos repositórios da maioria das distribuições, mas não faz parte da instalação mínima.

> [!example] Encontrar um processo sem pegar o próprio `grep`
> ```bash
> sleep 120 &                 # processo de laboratório em segundo plano
> ps aux | grep '[s]leep'     # o truque [s] evita casar com o próprio grep
> pgrep -a sleep              # forma mais simples e robusta
> ```

## Armadilhas comuns
- **`ps aux | grep nome` retorna o próprio `grep`:** use `pgrep` ou o truque `[n]ome`.
- **Opções de `ps` variam:** GNU `ps` aceita estilos BSD (sem hífen) e POSIX (com hífen) com significados diferentes; macOS/BSD têm opções distintas.
- **Zumbis não podem ser mortos com `kill`:** o problema está no processo pai.
- **`%CPU` do `ps` é a média de vida do processo**, enquanto o `top` mostra o uso recente.

## Exercícios

1. Mostre o PID e o PPID do seu shell atual.
2. Liste os 5 processos que mais usam memória.
3. Inicie `sleep 200 &` e localize-o com `pgrep`.
4. O que indica o estado `Z`?

> [!tip]- Gabarito
> 1. `echo "$$ $PPID"` ou `ps -o pid,ppid -p $$`.
> 2. `ps -eo pid,user,%mem,cmd --sort=-%mem | head -n 6` (cabeçalho + 5).
> 3. `sleep 200 & pgrep -a sleep`.
> 4. Processo zumbi: terminou, mas seu pai ainda não leu o código de saída.

## Veja também
- [[Sinais e kill]]
- [[Controle de jobs]]
- [[Usuários e grupos]]
- [[MOC 01 - Fundamentos de Linux]]
- [[Processos]]
- [[ps]]
