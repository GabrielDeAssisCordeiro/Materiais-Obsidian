---
titulo: "Vazamento de segredos e credenciais"
aliases:
  - "Segredo vazado"
  - "Credenciais expostas"
  - "git filter-repo"
tags:
  - "gitgithub"
  - "seguranca"
tipo: "guia"
nivel: "intermediario"
criado: "2026-11-18"
relacionados:
  - "[[Tokens de acesso e credenciais]]"
  - "[[Arquivo gitignore]]"
  - "[[git commit]]"
  - "[[Reescrita segura do histórico]]"
  - "[[Secret Scanning]]"
  - "[[Gestão de Segredos]]"
---
# Vazamento de segredos e credenciais

> [!warning] Regra número 1
> Se um segredo (token, senha, chave de API, chave privada) foi commitado e enviado, considere-o **comprometido**. Remover do histórico **não desfaz o vazamento**: robôs varrem repositórios públicos em segundos. **Revogue primeiro. Limpe depois.**

## Plano de resposta
```mermaid
flowchart TD
    A[Segredo exposto] --> B["1. REVOGAR / ROTACIONAR<br/>(imediatamente)"]
    B --> C["2. Verificar uso indevido<br/>(logs, faturas, acessos)"]
    C --> D["3. Remover do código atual"]
    D --> E["4. Limpar o histórico<br/>(filter-repo / BFG)"]
    E --> F["5. Force push + avisar a equipe"]
    F --> G["6. Prevenir recorrência"]
```

### 1. Revogar e rotacionar
- **Token do GitHub:** *Settings → Developer settings* → revogar ([[Tokens de acesso e credenciais]]).
- **Chaves de nuvem/API:** desative e gere novas no provedor.
- **Senhas:** troque.
- O GitHub **revoga automaticamente** alguns tokens que detecta em repositórios públicos, mas **não conte com isso**.

### 2. Verificar abuso
Procure acessos estranhos em logs, faturamento e atividades.

### 3. Remover do código atual
```bash
$ git rm --cached .env
rm '.env'
$ echo ".env" >> .gitignore
$ git add .gitignore
$ git commit -m "Remove .env do rastreamento"
```
Isso **não** apaga das versões antigas.

### 4. Limpar o histórico com `git filter-repo`
Instalação: `pip install git-filter-repo` (ou pelo gerenciador de pacotes). Faça isso em um **clone novo** (*fresh clone*) e **com backup**.

**Apagar um arquivo de todo o histórico**
```bash
$ git clone --mirror git@github.com:anasouza/meu-projeto.git
$ cd meu-projeto.git
$ git filter-repo --invert-paths --path .env
Parsed 42 commits
New history written in 0.08 seconds; now repacking/cleaning...
Completely finished after 0.31 seconds.
```

**Substituir um texto secreto por outro em todos os arquivos/commits**
```bash
$ cat > substituicoes.txt << 'EOT'
ghp_AbCdEf123456SEGREDO==>***REMOVIDO***
EOT
$ git filter-repo --replace-text substituicoes.txt
```

> [!note] O `filter-repo` remove o remoto `origin`
> É uma proteção. Recoloque: `git remote add origin <url>`.

**Enviar o histórico reescrito**
```bash
$ git push --force --all
$ git push --force --tags
```
Isso exige desativar temporariamente proteções de force push na `main`, e deve ser comunicado: **todos precisam reclonar** (ou fazer `git fetch` e `git reset --hard origin/main`). Veja [[Reescrita segura do histórico]].

**Alternativa:** *BFG Repo-Cleaner* (`bfg --delete-files .env`), mais simples para casos básicos.

### 5. Caches do GitHub
Mesmo após a limpeza, o segredo pode continuar visível em **PRs, forks e visualizações em cache** (referências `refs/pull/*`). Para casos graves, abra um chamado com o **GitHub Support** pedindo a remoção de dados em cache e *sensitive data removal*.

## Prevenção

### `.gitignore` e arquivo de exemplo
```gitignore
.env
*.pem
*.key
secrets.*
```
Versione um `.env.example` **sem valores reais**:
```text
DATABASE_URL=postgres://usuario:senha@localhost/db
API_TOKEN=coloque-seu-token-aqui
```
Veja [[Arquivo gitignore]].

### Secret scanning e push protection (GitHub)
- **Secret scanning** procura padrões de tokens conhecidos no repositório e no histórico.
- **Push protection** **bloqueia o push** que contém um segredo detectado:
```text
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - GITHUB PUSH PROTECTION
remote:   Push cannot contain secrets
```
Ativar em **Settings → Code security**. Está disponível gratuitamente em repositórios públicos; em privados pode exigir recursos de segurança pagos.

### Varredura local com `gitleaks`
```bash
$ gitleaks detect --source . --verbose
```
Como *hook* de pré-commit (framework `pre-commit`):
`.pre-commit-config.yaml`
```yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.18.4
    hooks:
      - id: gitleaks
```
```bash
$ pip install pre-commit
$ pre-commit install
```
Hooks do Git em geral: [[MOC 14 - Git Avançado]].

### Boas práticas
- Segredos em **variáveis de ambiente**, **cofres** (Vault, AWS Secrets Manager, etc.) ou **GitHub Secrets**.
- **Nunca** em código, README, issues, capturas de tela ou mensagens de commit.
- Credenciais **curtas e com escopo mínimo**.
- Revisar o `git diff --staged` antes de commitar ([[git diff]]).

## Erros comuns
> [!warning] "Apaguei o arquivo no commit seguinte, então está seguro"
> O conteúdo continua em `git log -p` e nos commits antigos.

> [!warning] Limpei só a `main`
> Branches, tags e forks também podem conter o segredo. Use `--all`.

> [!warning] Não revoguei por já ter reescrito o histórico
> Quem clonou ou os robôs já podem ter o segredo. **Revogue sempre.**

## Veja também

- [[Secret Scanning]]
- [[Gestão de Segredos]]

Próximo: [[Dependabot e alertas de segurança]]

---
⬅️ Voltar ao MOC: [[MOC 13 - Segurança]]
