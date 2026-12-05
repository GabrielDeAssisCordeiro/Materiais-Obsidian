---
titulo: "Terminal básico para Git"
aliases:
  - "Comandos de terminal"
tags:
  - "gitgithub"
  - "fundamentos"
tipo: "guia"
nivel: "iniciante"
criado: "2026-11-18"
relacionados:
  - "[[Instalar Git no Windows]]"
  - "[[Instalar Git no Linux]]"
  - "[[Instalar Git no macOS]]"
---
# Terminal básico para Git

O Git é usado principalmente pela linha de comando. Você só precisa de uns poucos comandos de terminal para começar.

## Qual terminal usar?
| Sistema | Opções |
|---|---|
| **Windows** | Git Bash (instalado com o Git), PowerShell, Windows Terminal, WSL |
| **Linux** | Terminal da distribuição (Bash ou Zsh) |
| **macOS** | Terminal ou iTerm2 (Zsh por padrão) |

## Comandos essenciais
| Ação | Bash (Linux, macOS, Git Bash) | PowerShell |
|---|---|---|
| Onde estou? | `pwd` | `Get-Location` (alias `pwd`) |
| Listar arquivos | `ls -la` | `Get-ChildItem` (alias `ls`, `dir`) |
| Entrar em uma pasta | `cd pasta` | `cd pasta` |
| Subir um nível | `cd ..` | `cd ..` |
| Ir para a pasta pessoal | `cd ~` | `cd ~` |
| Criar pasta | `mkdir nome` | `mkdir nome` |
| Criar arquivo vazio | `touch arq.txt` | `New-Item arq.txt` |
| Escrever em arquivo | `echo "texto" > arq.txt` | `"texto" > arq.txt` |
| Acrescentar texto | `echo "mais" >> arq.txt` | `"mais" >> arq.txt` |
| Ver conteúdo | `cat arq.txt` | `Get-Content arq.txt` (alias `cat`) |
| Copiar | `cp a.txt b.txt` | `Copy-Item a.txt b.txt` |
| Mover/renomear | `mv a.txt b.txt` | `Move-Item a.txt b.txt` |
| Apagar arquivo | `rm arq.txt` | `Remove-Item arq.txt` |
| Limpar a tela | `clear` | `clear` |

> [!example] Sessão de exemplo
> ```bash
> $ pwd
> /home/ana
> $ mkdir projetos
> $ cd projetos
> $ pwd
> /home/ana/projetos
> $ echo "Olá, Git" > ola.txt
> $ ls
> ola.txt
> $ cat ola.txt
> Olá, Git
> ```

## Atalhos que poupam tempo
- **Tab**: completa nomes de pastas, arquivos e comandos.
- **Seta para cima**: recupera o comando anterior.
- **Ctrl + C**: interrompe um comando em execução.
- **Ctrl + R** (Bash/Zsh): busca no histórico de comandos.

> [!warning] `rm` não tem lixeira
> Apagar com `rm` é definitivo. Nunca use `rm -rf` sem ter certeza do caminho. Dentro de um repositório Git, arquivos **commitados** podem ser recuperados; arquivos nunca commitados, não.

> [!tip] Espaços em nomes
> Use aspas para nomes com espaços: `cd "Meus Documentos"`.

Próximo: [[Instalar Git no Windows]], [[Instalar Git no Linux]] ou [[Instalar Git no macOS]]

---
⬅️ Voltar ao MOC: [[MOC 01 - Fundamentos]]
