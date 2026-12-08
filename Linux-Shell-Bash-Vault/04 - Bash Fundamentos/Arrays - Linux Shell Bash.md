---
titulo: "Arrays - Linux Shell Bash"
aliases: []
tags:
  - "linuxshellbash"
  - "scripting"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[Variáveis - Linux Shell Bash]]"
  - "[[Laços for while e until]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# Arrays - Linux Shell Bash

## Objetivo
Armazenar listas de valores com arrays indexados e associativos, percorrê-los e manipulá-los com segurança.

## Conceito
- **Array indexado:** lista numerada a partir de **0** (no Bash).
- **Array associativo:** pares chave → valor (Bash **4.0+**; o Bash 3.2 que acompanha o macOS **não** os suporta).
- Arrays **não existem no POSIX `sh`/Dash**. No **Zsh**, arrays indexados começam em **1** por padrão e a sintaxe tem diferenças.

| Operação | Sintaxe |
|---|---|
| Criar | `arr=(a b c)` |
| Elemento | `${arr[1]}` |
| Todos (cada um como palavra) | `"${arr[@]}"` |
| Todos (uma só string) | `"${arr[*]}"` |
| Quantidade | `${#arr[@]}` |
| Índices/chaves | `${!arr[@]}` |
| Anexar | `arr+=(d e)` |
| Fatia | `${arr[@]:1:2}` |
| Remover elemento | `unset 'arr[1]'` |
| Comprimento do elemento | `${#arr[1]}` |

> [!warning] `$arr` é só o primeiro elemento
> `echo "$arr"` equivale a `${arr[0]}`. Para todos os elementos use `"${arr[@]}"`.

## Sintaxe / Exemplos comentados

```bash
#!/usr/bin/env bash

# Indexado
frutas=(maçã banana "uva verde")        # aspas preservam espaços
echo "${frutas[0]}"                     # maçã
echo "${frutas[2]}"                     # uva verde
echo "Total: ${#frutas[@]}"             # 3
frutas+=(manga)                         # anexa
frutas[10]=kiwi                         # índices podem ter "buracos" (array esparso)
echo "${!frutas[@]}"                    # 0 1 2 3 10

# Percorrer — sempre com aspas e @
for f in "${frutas[@]}"; do
  echo "Fruta: $f"
done

# Percorrer por índice
for i in "${!frutas[@]}"; do
  echo "$i -> ${frutas[$i]}"
done

# Fatia e cópia
copia=("${frutas[@]}")
echo "${frutas[@]:1:2}"                 # banana, uva verde

# Remover
unset 'frutas[1]'                       # aspas evitam globbing em frutas[1]

# Juntar com um separador
nums=(1 2 3)
( IFS=,; echo "${nums[*]}" )            # 1,2,3 (subshell para não alterar IFS)

# Preencher a partir de comando/arquivo — preferível a $(...)
mapfile -t linhas < /etc/hostname       # Bash 4+: cada linha vira um elemento (-t remove \n)
echo "linhas: ${#linhas[@]}"
mapfile -t usuarios < <(cut -d: -f1 /etc/passwd)
echo "primeiro usuário: ${usuarios[0]}"

# Arrays e globbing seguro
shopt -s nullglob
arquivos=(/etc/*.conf)
echo "conf em /etc: ${#arquivos[@]}"
```

### Arrays associativos
```bash
declare -A idade                        # declaração obrigatória
idade[Ana]=31
idade[Bruno]=25
idade["Carla Dias"]=42

echo "${idade[Ana]}"                    # 31
echo "${#idade[@]}"                     # 3
for nome in "${!idade[@]}"; do          # chaves (ordem NÃO garantida)
  echo "$nome tem ${idade[$nome]} anos"
done

# Existência de chave
if [[ -v idade[Ana] ]]; then echo "tem Ana"; fi    # Bash 4.2+

# Inicialização compacta
declare -A cor=([maçã]=vermelha [banana]=amarela)

# Contador de palavras
declare -A cont
for p in a b a c a b; do
  (( cont[$p]++ ))
done
for k in "${!cont[@]}"; do echo "$k: ${cont[$k]}"; done | sort
```

> [!example] Passar argumentos para um comando
> ```bash
> opcoes=(-l -h -a)
> ls "${opcoes[@]}" /tmp/lab-linux
> ```
> Arrays são a forma correta de montar listas de argumentos com espaços (em vez de uma string que depois é dividida).

## Armadilhas comuns
- **`arr=($(comando))`:** divide por espaços e faz globbing; use `mapfile -t arr < <(comando)`.
- **`${arr[@]}` sem aspas:** divide os elementos que contêm espaços.
- **`arr=(1 2 3); echo $arr`** imprime só `1`.
- **Esquecer `declare -A`:** sem ele, o Bash trata a chave como expressão aritmética (e `idade[Ana]=31` atribui ao índice 0).
- **Ordem de chaves em associativos é indefinida;** ordene a saída com `sort`.
- **Bash 3.2 (macOS):** sem `declare -A`, `mapfile` nem `${var^^}`.
- **Arrays não são exportáveis** para o ambiente de processos filhos.
- **`unset arr[1]` sem aspas** pode ser interpretado como glob; use `unset 'arr[1]'`.
- **Zsh:** índices começam em 1; para o comportamento do Bash use `setopt KSH_ARRAYS`.

## Exercícios

1. Crie um array com 3 nomes e imprima cada um em uma linha.
2. Como obter o número de elementos de um array?
3. Use um array associativo para contar quantas vezes cada letra aparece em `banana`.
4. Por que `lista=($(ls))` é problemático?

> [!tip]- Gabarito
> 1. `nomes=(Ana Bia Caio); for n in "${nomes[@]}"; do echo "$n"; done`
> 2. `${#array[@]}`.
> 3. `declare -A c; s=banana; for ((i=0;i<${#s};i++)); do ((c[${s:i:1}]++)); done; for k in "${!c[@]}"; do echo "$k ${c[$k]}"; done`
> 4. Divide nomes com espaços e aplica globbing; use `mapfile -t` ou um glob direto (`lista=(*)`).

## Veja também
- [[Variáveis - Linux Shell Bash]]
- [[Laços for while e until]]
- [[Expansão de parâmetros]]
- [[read e leitura de arquivos]]
- [[MOC 04 - Bash Fundamentos]]
