---
titulo: "Navegação e manipulação de arquivos"
aliases: []
tags:
  - "linuxshellbash"
  - "arquivos"
tipo: "conceito"
nivel: "iniciante"
relacionados:
  - "[[Globbing]]"
  - "[[Hierarquia de diretórios FHS]]"
  - "[[MOC 02 - Terminal e Shell]]"
  - "[[Redirecionamento]]"
  - "[[Permissões de arquivos - Linux Shell Bash]]"
---

# Navegação e manipulação de arquivos

## Objetivo
Navegar pelo sistema de arquivos e criar, copiar, mover, renomear e remover arquivos e diretórios com segurança.

## Conceito
Os comandos básicos operam sobre **caminhos** (absolutos ou relativos; veja [[Hierarquia de diretórios FHS]]). A maioria é "silenciosa em caso de sucesso": nenhuma saída significa que deu certo.

| Comando | Função |
|---|---|
| `pwd` | Mostra o diretório atual |
| `cd` | Muda de diretório |
| `ls` | Lista conteúdo |
| `mkdir` / `rmdir` | Cria / remove diretório vazio |
| `touch` | Cria arquivo vazio ou atualiza a data |
| `cp` | Copia |
| `mv` | Move ou renomeia |
| `rm` | Remove |
| `cat`, `stat`, `file` | Exibe, mostra metadados, identifica tipo |

## Sintaxe / Exemplos comentados

```bash
# Laboratório descartável
mkdir -p /tmp/lab-linux/nav && cd /tmp/lab-linux/nav || exit 1
pwd

# Criação
mkdir -p projetos/{docs,src,tmp}       # -p cria os pais; {} é expansão de chaves
touch projetos/docs/leia-me.txt projetos/src/main.sh
ls -R projetos                         # lista recursivamente

# Listagem
ls -l          # formato longo
ls -a          # inclui ocultos (nomes iniciados por ponto)
ls -lh         # tamanhos legíveis (KB, MB)
ls -lt         # ordena por data de modificação (mais recente primeiro)
ls -ld projetos   # o diretório em si, não o conteúdo

# Cópia
cp projetos/docs/leia-me.txt projetos/docs/copia.txt
cp -r projetos projetos-backup         # -r para diretórios
cp -a projetos projetos-exato          # -a preserva permissões, datas e links
cp -i origem destino                   # pergunta antes de sobrescrever

# Mover e renomear
mv projetos/docs/copia.txt projetos/docs/renomeado.txt
mv projetos/src/main.sh .              # move para o diretório atual
mv -n a b                              # -n não sobrescreve

# Remoção
rm projetos/docs/renomeado.txt
rmdir projetos/tmp                     # só funciona se estiver vazio
rm -ri projetos-backup                 # -i pergunta a cada item
```

> [!warning] `rm` não tem lixeira
> A remoção é definitiva. `rm -rf` não pergunta nada e apaga recursivamente. Nunca execute `rm -rf` com variáveis que possam estar vazias (por exemplo, `rm -rf "$DIR"/*` com `DIR` vazio vira `rm -rf /*`). Em scripts, valide a variável ou use `${DIR:?}`.

```bash
# Nomes com espaços exigem aspas
mkdir "meu diretório"
touch "meu diretório/arquivo com espaço.txt"

# Nomes que começam com "-" exigem "--" (fim das opções)
touch -- -estranho.txt
rm -- -estranho.txt

# Ver conteúdo e metadados
cat projetos/docs/leia-me.txt
stat projetos/docs/leia-me.txt
file main.sh
```

## Armadilhas comuns
- **`cp -r origem/ destino` varia entre sistemas:** com barra final e destino existente, o GNU copia `origem` **para dentro** de `destino`; use `origem/.` para copiar apenas o conteúdo.
- **`mv` sobrescreve sem avisar:** use `-i` ou `-n`.
- **Esquecer aspas em nomes com espaços:** o shell separa o nome em vários argumentos.
- **`ls` em scripts:** não analise a saída do `ls`; use [[Globbing]] ou `find`.
- **`rm *` em diretório errado:** confira com `pwd` e `ls` antes.

## Exercícios

1. Crie a estrutura `a/b/c` com um único comando.
2. Copie um diretório preservando permissões e datas.
3. Como remover um arquivo chamado `-x`?
4. Por que `rm -rf "$DIR"/*` pode ser perigoso em um script?

> [!tip]- Gabarito
> 1. `mkdir -p a/b/c`.
> 2. `cp -a origem destino`.
> 3. `rm -- -x` (ou `rm ./-x`).
> 4. Se `DIR` estiver vazia ou indefinida, vira `rm -rf /*`; use `${DIR:?}` ou valide antes.

## Veja também
- [[Globbing]]
- [[Redirecionamento]]
- [[Permissões de arquivos - Linux Shell Bash]]
- [[MOC 02 - Terminal e Shell]]
