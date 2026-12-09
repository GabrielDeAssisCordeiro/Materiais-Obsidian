---
titulo: "Sinais e kill"
aliases: []
tags:
  - "linuxshellbash"
  - "fundamentos"
  - "processos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Processos e ps]]"
  - "[[Controle de jobs]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[MOC 05 - Bash Avançado]]"
  - "[[Sinais]]"
---

# Sinais e kill

## Objetivo
Enviar sinais a processos com `kill`, `pkill` e `killall` e saber quando usar cada sinal.

## Conceito
**Sinais** são notificações assíncronas enviadas a um processo. O processo pode tratá-los, ignorá-los ou sofrer a ação padrão (geralmente terminar). `SIGKILL` e `SIGSTOP` **não** podem ser capturados nem ignorados.

| Sinal | Nº (x86/ARM) | Uso típico |
|---|---|---|
| `SIGHUP` | 1 | Terminal fechou; muitos daemons recarregam a configuração |
| `SIGINT` | 2 | Interrupção (`Ctrl+C`) |
| `SIGQUIT` | 3 | Sair com *core dump* (`Ctrl+\`) |
| `SIGKILL` | 9 | Encerramento forçado, sem limpeza |
| `SIGTERM` | 15 | Pedido educado de término (padrão do `kill`) |
| `SIGSTOP` | 19 | Pausa incondicional |
| `SIGTSTP` | 20 | Pausa pelo terminal (`Ctrl+Z`) |
| `SIGCONT` | 18 | Retoma um processo parado |
| `SIGUSR1/2` | 10/12 | Definidos pela aplicação |

> [!tip] Números dependem da arquitetura
> Alguns números variam entre arquiteturas (por exemplo, MIPS, SPARC). Prefira **nomes** (`kill -TERM`) a números, exceto os clássicos `-9` e `-15`.

### Ordem recomendada para encerrar um processo
1. `SIGTERM` (15): permite limpar arquivos temporários e fechar conexões.
2. Aguarde alguns segundos.
3. `SIGKILL` (9): só se o processo não responder.

## Sintaxe / Exemplos comentados

```bash
kill -l                      # lista os sinais disponíveis

sleep 300 &                  # processo de laboratório
pid=$!                       # $! guarda o PID do último processo em segundo plano

kill "$pid"                  # envia SIGTERM (padrão)
kill -TERM "$pid"            # equivalente, explícito
kill -0 "$pid" 2>/dev/null && echo "ainda vivo" || echo "encerrado"   # -0 só testa a existência

sleep 300 &
kill -STOP $!                # pausa
kill -CONT $!                # retoma
kill -KILL $!                # força o término

# Por nome
sleep 400 & sleep 400 &
pkill sleep                  # SIGTERM em todos os processos chamados "sleep" do seu usuário
pkill -f 'sleep 400'         # casa com a linha de comando completa
killall sleep                # por nome exato (comportamento diferente em Solaris/alguns Unix)
```

> [!warning] Cuidado com `pkill` e `killall`
> Eles atingem **todos** os processos que casarem com o padrão. Confira antes com `pgrep -a padrão`. Executados como root, podem encerrar serviços essenciais.

> [!example] Recarregar configuração sem reiniciar
> Muitos serviços recarregam a configuração com `SIGHUP`, por exemplo `sudo kill -HUP "$(cat /run/serviço.pid)"`. Verifique na documentação do serviço se é o procedimento previsto.

## Armadilhas comuns
- **Usar `kill -9` por reflexo:** o processo não limpa recursos (arquivos temporários, travas, memória compartilhada).
- **Sinal para o PID errado:** confirme com `ps -p PID -o pid,cmd`.
- **`kill` no Bash é um *builtin***; `/bin/kill` é um programa externo com pequenas diferenças de sintaxe.
- **Processos em estado `D`** não respondem nem a `SIGKILL` até a E/S terminar.
- **Matar o pai de zumbis** (não o zumbi) é a forma de eliminá-los.

## Exercícios

1. Qual é a diferença entre `SIGTERM` e `SIGKILL`?
2. Como testar se um PID existe sem afetá-lo?
3. Inicie dois `sleep 500` e encerre ambos com um único comando.
4. Qual atalho envia `SIGINT` e qual envia `SIGTSTP`?

> [!tip]- Gabarito
> 1. `SIGTERM` pode ser tratado e permite limpeza; `SIGKILL` encerra imediatamente e não pode ser capturado.
> 2. `kill -0 PID` (retorna 0 se existe e você tem permissão).
> 3. `sleep 500 & sleep 500 & pkill -f 'sleep 500'`.
> 4. `Ctrl+C` envia `SIGINT`; `Ctrl+Z` envia `SIGTSTP`.

## Veja também
- [[Processos e ps]]
- [[Controle de jobs]]
- [[MOC 05 - Bash Avançado]]
- [[MOC 01 - Fundamentos de Linux]]
- [[Sinais]]
