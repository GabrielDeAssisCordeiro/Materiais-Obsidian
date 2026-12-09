---
titulo: "Controle de jobs"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "processos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Processos e ps]]"
  - "[[Sinais e kill]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[MOC 02 - Terminal e Shell]]"
---

# Controle de jobs

## Objetivo
Executar comandos em segundo plano, pausá-los e retomá-los usando `&`, `jobs`, `fg`, `bg`, `disown`, `nohup` e `wait`.

## Conceito
Um **job** é um pipeline iniciado pelo shell e acompanhado por ele. O **controle de jobs** permite alternar entre execução em **primeiro plano** (*foreground*, ocupa o terminal) e **segundo plano** (*background*, o prompt fica livre).

- Está ativo em shells **interativos** (Bash, Zsh, Dash interativo). Em scripts não interativos, ele é desligado por padrão.
- Jobs são identificados por `%1`, `%2`, `%+` (atual), `%-` (anterior) e `%nome`.
- Ao fechar o terminal, o shell costuma enviar `SIGHUP` aos jobs, encerrando-os, a menos que sejam protegidos.

## Sintaxe / Exemplos comentados

```bash
sleep 300 &            # inicia em segundo plano; imprime [1] PID
sleep 400 &            # segundo job
jobs                   # lista os jobs
jobs -l                # inclui os PIDs

fg %1                  # traz o job 1 para o primeiro plano
# Pressione Ctrl+Z para pausá-lo (fica "Stopped")
bg %1                  # retoma o job 1 em segundo plano
kill %2                # envia SIGTERM ao job 2

echo "PID do último job em segundo plano: $!"
```

### Sobreviver ao fechamento do terminal
```bash
nohup sleep 600 > /tmp/lab-linux/nohup.out 2>&1 &   # ignora SIGHUP e redireciona a saída
sleep 700 &
disown %2                                           # remove o job da lista do shell (Bash/Zsh)
```

> [!tip] Alternativas robustas
> Para sessões longas, prefira `tmux` ou `screen`, ou ainda um serviço do `systemd`. `nohup` e `disown` são soluções rápidas.

### Esperar jobs terminarem
```bash
sleep 2 & sleep 3 &
wait                   # espera todos os jobs filhos
echo "todos terminaram"

sleep 2 &
pid=$!
wait "$pid"            # espera um PID específico
echo "saída do job: $?"
```

> [!example] Paralelismo simples em script
> ```bash
> for i in 1 2 3; do
>   ( sleep "$i"; echo "tarefa $i pronta" ) &
> done
> wait    # sem o wait, o script poderia terminar antes das tarefas
> ```

## Armadilhas comuns
- **Esquecer a saída em segundo plano:** o job ainda escreve no terminal; redirecione (`> arquivo 2>&1`).
- **`bg` com programa que lê do terminal:** o job é parado ao tentar ler a entrada (`SIGTTIN`).
- **`disown` e `jobs` não são POSIX:** `disown` é extensão do Bash/Zsh; `fg`, `bg`, `jobs` e `wait` são especificados pelo POSIX, mas só em modo interativo.
- **Sem `wait`**, scripts terminam deixando órfãos ou resultados incompletos.
- **`$!`** guarda apenas o PID do **último** job iniciado em segundo plano.

## Exercícios

1. Inicie `sleep 200` em segundo plano e depois traga-o ao primeiro plano.
2. Pause um job com `Ctrl+Z` e retome-o em segundo plano.
3. Como evitar que um comando morra ao fechar o terminal?
4. Escreva um trecho que inicie 3 tarefas em paralelo e espere todas terminarem.

> [!tip]- Gabarito
> 1. `sleep 200 &` e depois `fg %1` (ou `fg`).
> 2. `Ctrl+Z` e depois `bg`.
> 3. `nohup comando &` (ou `disown`, `tmux`, `screen`, serviço `systemd`).
> 4. `for i in 1 2 3; do ( sleep "$i" ) & done; wait`

## Veja também
- [[Processos e ps]]
- [[Sinais e kill]]
- [[MOC 02 - Terminal e Shell]]
- [[MOC 01 - Fundamentos de Linux]]
