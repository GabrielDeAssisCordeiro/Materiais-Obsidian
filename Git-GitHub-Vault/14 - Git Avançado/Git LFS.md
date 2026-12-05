---
titulo: "Git LFS"
aliases:
  - "Large File Storage"
  - "git lfs"
tags:
  - "gitgithub"
  - "git-avancado"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-18"
relacionados:
  - "[[git add]]"
  - "[[git push]]"
  - "[[Arquivos de saúde da comunidade]]"
  - "[[Sparse-checkout e clones parciais]]"
---
# Git LFS

> [!info] Para que serve
> **Git LFS (Large File Storage)** permite versionar **arquivos grandes** (imagens, vídeos, modelos, binários) guardando no repositório apenas **ponteiros** (arquivos de texto pequenos); o conteúdo real fica em um **armazenamento separado**.

```mermaid
flowchart LR
    A["modelo.psd<br/>(200 MB)"] -- git add --> P["Ponteiro de texto<br/>no repositório"]
    A -- git push --> L[("Servidor LFS<br/>conteúdo real")]
    P -. "referencia (oid)" .-> L
```

## Por que não commitar arquivos grandes direto?
- O histórico guarda **todas as versões** de cada arquivo; clones ficam enormes e lentos.
- O GitHub **bloqueia** arquivos acima de **100 MB** e avisa acima de 50 MB.
- Binários não têm *diff* útil.

## Sintaxe
```bash
git lfs install
git lfs track "<padrão>"
git lfs ls-files | status | pull | fetch | prune
git lfs migrate import --include="<padrão>" [--everything]
```

## Instalação
| Sistema | Comando |
|---|---|
| Windows / macOS (instalador do Git) | Já incluído no Git for Windows; macOS: `brew install git-lfs` |
| Debian/Ubuntu | `sudo apt install git-lfs` |
| Fedora | `sudo dnf install git-lfs` |

```bash
$ git lfs install
Updated Git hooks.
Git LFS initialized.
$ git lfs --version
git-lfs/3.5.1 (GitHub; linux amd64; go 1.21.4)
```
`git lfs install` é feito **uma vez por usuário**.

## Exemplos reais (uso)
**1. Dizer quais arquivos usam LFS**
```bash
$ git lfs track "*.psd"
Tracking "*.psd"
$ git lfs track "assets/videos/**"
$ cat .gitattributes
*.psd filter=lfs diff=lfs merge=lfs -text
assets/videos/** filter=lfs diff=lfs merge=lfs -text
```
**2. Commitar o `.gitattributes` primeiro**
```bash
$ git add .gitattributes
$ git commit -m "Configura Git LFS para PSD e vídeos"
```
**3. Usar normalmente**
```bash
$ git add banner.psd
$ git commit -m "Adiciona banner"
$ git push
Uploading LFS objects: 100% (1/1), 215 MB | 12 MB/s, done.
```

## Comandos úteis
| Comando | O que faz |
|---|---|
| `git lfs track` | Lista os padrões rastreados |
| `git lfs ls-files` | Lista arquivos geridos pelo LFS |
| `git lfs status` | Estado dos arquivos LFS |
| `git lfs pull` | Baixa o conteúdo LFS da branch atual |
| `git lfs fetch --all` | Baixa tudo |
| `git lfs prune` | Remove objetos LFS locais antigos |
| `git lfs migrate import` | Converte arquivos **já commitados** (reescreve o histórico) |

```bash
$ git lfs ls-files
4d7a5b1c2e * banner.psd
```

**Como é o ponteiro** (o que o Git realmente guarda):
```text
version https://git-lfs.github.com/spec/v1
oid sha256:4d7a5b1c2e8f9a0b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b
size 225443840
```

## Migrar arquivos que já estão no histórico
```bash
$ git lfs migrate import --include="*.zip,*.psd" --everything
```
> [!warning] Reescreve o histórico
> Todos os hashes mudam; é preciso `push --force` e a equipe deve reclonar ([[Reescrita segura do histórico]]). Faça backup.

## Limites e custos
- O GitHub oferece uma **cota** de armazenamento e de **banda** para LFS; acima dela, é cobrado (ou o acesso é bloqueado). Consulte os limites atuais em [docs.github.com](https://docs.github.com/repositories/working-with-files/managing-large-files).
- Cada `clone`/`pull` de arquivos LFS consome **banda**.
- Forks e CI também baixam objetos LFS.

## Erros comuns
> [!warning] Arquivo aparece com 130 bytes de texto
> Você abriu o **ponteiro**, não o arquivo. Rode `git lfs install` e `git lfs pull`.

> [!warning] `remote: error: File x is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB`
> O arquivo foi commitado **sem** LFS. Use `git lfs migrate import` ou remova do histórico.

> [!warning] `.gitattributes` não foi commitado
> Sem ele, os colegas não sabem que o padrão usa LFS.

> [!warning] `This repository is over its data quota`
> Cota de armazenamento/banda estourada. Compre mais, limpe objetos antigos ou reavalie o uso.

## Dicas
> [!tip] Alternativas
> Para artefatos de build, use **Releases** ou **artefatos de CI**; para dados muito grandes, armazenamento de objetos (S3 etc.) ou ferramentas como DVC.

Próximo: [[git blame e busca no histórico]]

---
⬅️ Voltar ao MOC: [[MOC 14 - Git Avançado]]
