---
titulo: "if e case"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Testes com test e colchetes]]"
  - "[[Laços for while e until]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# if e case

## Objetivo
Controlar o fluxo de scripts com `if`/`elif`/`else`, os operadores `&&` e `||`, e com `case` para múltiplas opções.

## Conceito
- `if` executa um **comando** e verifica o **código de saída** (`0` = verdadeiro). Qualquer comando serve de condição, não só `test`.
- `case` compara um valor contra vários **padrões glob** (não regex), ideal para menus e opções.
- `&&` executa o próximo comando se o anterior tiver sucesso; `||` se tiver falha.

```text
if condição; then
  ...
elif outra; then
  ...
else
  ...
fi

case valor in
  padrão1) ... ;;
  padrão2|padrão3) ... ;;
  *) ... ;;
esac
```

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# if com test
idade=20
if [ "$idade" -ge 18 ]; then
  echo "maior de idade"
elif [ "$idade" -ge 12 ]; then
  echo "adolescente"
else
  echo "criança"
fi

# if usando um comando como condição
if grep -q '^root:' /etc/passwd; then
  echo "usuário root existe"
fi

if ! command -v git >/dev/null 2>&1; then     # ! nega
  echo "git não instalado" >&2
fi

# if com [[ ]] e (( ))
arq=/etc/hostname
if [[ -f $arq && -s $arq ]]; then echo "existe e não está vazio"; fi
if (( idade % 2 == 0 )); then echo "par"; fi

# Uma linha: && e ||
[ -d /tmp ] && echo "tem /tmp"
[ -d /nada ] || echo "não tem /nada"
mkdir -p /tmp/lab-linux/x && cd /tmp/lab-linux/x || { echo "falhou"; exit 1; }
```

### case
```bash
#!/usr/bin/env bash
read -r -p "Opção (iniciar/parar/status): " acao

case "$acao" in
  iniciar|start)
    echo "iniciando..."
    ;;
  parar|stop)
    echo "parando..."
    ;;
  status)
    echo "tudo certo"
    ;;
  "")
    echo "nada informado" >&2
    ;;
  *)                       # padrão: qualquer outro valor
    echo "opção inválida: $acao" >&2
    exit 2
    ;;
esac
```

Padrões aceitos em `case`: `*`, `?`, `[a-z]`, e alternativas com `|`:

```bash
case "$arquivo" in
  *.jpg|*.jpeg|*.png) echo "imagem" ;;
  *.sh)               echo "script" ;;
  [0-9]*)             echo "começa com dígito" ;;
  *)                  echo "outro" ;;
esac
```

No Bash 4+, `;&` continua para o corpo seguinte e `;;&` testa os próximos padrões; não são POSIX.

> [!example] Verificação de argumentos
> ```bash
> if [ "$#" -ne 1 ]; then
>   echo "uso: $0 arquivo" >&2
>   exit 1
> fi
> if [ ! -r "$1" ]; then
>   echo "erro: não consigo ler '$1'" >&2
>   exit 1
> fi
> ```

> [!warning] `A && B || C` não é `if/else`
> Se `B` falhar, `C` também roda. Em `[ -f x ] && echo sim || echo não`, funciona porque `echo` quase nunca falha; mas `cmd1 && cmd2 || cmd3` com `cmd2` capaz de falhar pode executar `cmd3` indevidamente. Use `if` quando a lógica importa.

## Armadilhas comuns
- **Esquecer `then` ou `fi`:** erro de sintaxe; a indentação ajuda a conferir.
- **`;` ou nova linha antes de `then`:** `if [ ... ]; then` ou `then` na linha seguinte.
- **Esquecer o `;;`** em cada ramo do `case`.
- **Usar regex em `case`:** os padrões são globs.
- **Falta de aspas em `case "$x"`:** mantenha para legibilidade, embora o valor não sofra divisão.
- **Condição sobre comando que escreve na tela:** use `-q` (grep) ou redirecione para `/dev/null`.
- **Aninhar demais:** prefira *saídas antecipadas* (`[ ... ] || exit 1`) para scripts mais legíveis.

## Exercícios

1. Escreva um `if` que informe se um arquivo passado como `$1` existe.
2. Use `case` para classificar uma extensão: `.txt` → texto, `.png|.jpg` → imagem, outro → desconhecido.
3. Qual é o problema de `cmd1 && cmd2 || cmd3` como substituto de `if`?
4. Como usar `if` com `grep` sem imprimir nada?

> [!tip]- Gabarito
> 1. `if [ -e "$1" ]; then echo existe; else echo "não existe"; fi`
> 2. `case "$f" in *.txt) echo texto;; *.png|*.jpg) echo imagem;; *) echo desconhecido;; esac`
> 3. `cmd3` também roda se `cmd2` falhar.
> 4. `if grep -q padrão arquivo; then ...; fi`

## Veja também
- [[Testes com test e colchetes]]
- [[Laços for while e until]]
- [[Códigos de saída]]
- [[Funções - Linux Shell Bash]]
- [[MOC 04 - Bash Fundamentos]]
