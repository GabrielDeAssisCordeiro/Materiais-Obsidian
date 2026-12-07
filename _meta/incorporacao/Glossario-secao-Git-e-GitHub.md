## Git e GitHub

Voltar ao índice: [[Índice - Git e GitHub]].

### Fundamentos e objetos do Git

| Termo | Definição |
|---|---|
| **Bare repository (repositório nu)** | Repositório sem diretório de trabalho, só com o conteúdo de `.git`. Usado em servidores (ex.: `git init --bare`). Veja [[git init]] |
| **Blob** | Objeto Git que armazena o conteúdo de um arquivo (sem o nome). Veja [[Anatomia da pasta .git]] |
| **Commit** | Snapshot do projeto registrado no histórico, com autor, data, mensagem e referência ao(s) commit(s) pai(s). Veja [[git commit]] |
| **Diff** | Diferença entre dois estados (arquivos, commits, branches). Comando: `git diff`. Veja [[git diff]] |
| **Hash (SHA)** | Identificador único de um objeto Git, calculado a partir do conteúdo (40 caracteres hexadecimais em SHA-1). Veja [[Hashes SHA e integridade]] |
| **HEAD** | Ponteiro para o commit (normalmente via branch) em que você está trabalhando agora. Veja [[HEAD e detached HEAD]] |
| **Index (staging area)** | Área intermediária onde você monta o próximo commit com `git add`. Veja [[As três áreas do Git]] |
| **Ref (referência)** | Nome legível (branch, tag, `HEAD`) que aponta para um commit. Veja [[Anatomia da pasta .git]] |
| **Repositório** | Projeto versionado: arquivos + histórico (pasta `.git`). Veja [[Repositório local e remoto]] |
| **Staging** | Ato de selecionar mudanças para o próximo commit (`git add`). Veja [[As três áreas do Git]] |
| **Tree** | Objeto Git que representa um diretório (lista de blobs e outras trees). Veja [[Anatomia da pasta .git]] |
| **Untracked** | Arquivo que o Git ainda não acompanha. Veja [[git status]] |
| **Working tree (diretório de trabalho)** | Os arquivos como você os vê e edita no disco. Veja [[As três áreas do Git]] |

### Branches, merge e rebase

| Termo | Definição |
|---|---|
| **Branch (ramificação)** | Ponteiro móvel para um commit; permite trabalhar em linhas de desenvolvimento independentes. Veja [[git branch]] |
| **Checkout** | Ação de trocar de branch/commit ou restaurar arquivos. Hoje `git switch` e `git restore` são preferidos para cada uso. Veja [[git checkout - legado]] |
| **Cherry-pick** | Copia o efeito de um commit específico para a branch atual. Veja [[git cherry-pick]] |
| **Conflito (de merge)** | Situação em que o Git não consegue combinar automaticamente alterações concorrentes na mesma região de um arquivo. Veja [[Resolvendo conflitos de merge]] |
| **Detached HEAD** | Estado em que `HEAD` aponta diretamente para um commit, e não para uma branch. Veja [[HEAD e detached HEAD]] |
| **Fast-forward** | Merge que apenas move o ponteiro da branch para frente, sem criar commit de merge. Veja [[Fast-forward vs merge commit]] |
| **Merge** | Combina o histórico de duas branches. Veja [[git merge]] |
| **Merge commit** | Commit com dois (ou mais) pais, criado por um merge que não é fast-forward. Veja [[Fast-forward vs merge commit]] |
| **Rebase** | Reaplica commits sobre outra base, reescrevendo o histórico. Veja [[git rebase]] |
| **Squash** | Combinar vários commits em um só. Veja [[Squash e fixup]] |
| **Switch** | Comando moderno para trocar de branch (`git switch`). Veja [[git switch]] |
| **Trunk-based development** | Estilo de trabalho com branches curtíssimas e integração frequente na branch principal. Veja [[Trunk-based development]] |

### Histórico e desfazer mudanças

| Termo | Definição |
|---|---|
| **Annotated tag (tag anotada)** | Tag que guarda autor, data e mensagem como um objeto próprio. Indicada para releases. Veja [[git tag]] |
| **Bisect** | Busca binária no histórico para descobrir qual commit introduziu um bug (`git bisect`). Veja [[git bisect]] |
| **Conventional Commits** | Convenção de mensagens de commit (`feat:`, `fix:`, etc.) que facilita changelogs e versionamento automático. Veja [[Conventional Commits]] |
| **Reflog** | Registro local de por onde `HEAD` e as branches passaram; salva commits "perdidos". Veja [[git reflog]] |
| **Reset** | Move a branch atual para outro commit e, conforme o modo, ajusta o index e os arquivos. Veja [[git reset]] |
| **Restore** | Restaura arquivos do diretório de trabalho ou do index (`git restore`). Veja [[git restore]] |
| **Revert** | Cria um novo commit que desfaz o efeito de um commit anterior, sem reescrever o histórico. Veja [[git revert]] |
| **Stash** | Guarda temporariamente mudanças não commitadas para limpar o diretório de trabalho. Veja [[git stash]] |
| **Tag** | Rótulo fixo em um commit, geralmente usado para versões (ex.: `v1.0.0`). Veja [[git tag]] |

### Repositórios remotos

| Termo | Definição |
|---|---|
| **Clone** | Cópia completa de um repositório remoto, incluindo todo o histórico. Veja [[git clone]] |
| **Fetch** | Baixa objetos e referências do remoto **sem** alterar sua branch atual. Veja [[git fetch]] |
| **Origin** | Nome convencional do remoto de onde o repositório foi clonado. Veja [[git remote]] |
| **Pull** | Atalho para `fetch` + integração (merge ou rebase) das mudanças remotas na branch atual. Veja [[git pull]] |
| **Push** | Envia seus commits locais para o repositório remoto. Veja [[git push]] |
| **Remote (remoto)** | Repositório hospedado em outro lugar, configurado com um nome (ex.: `origin`). Veja [[git remote]] |
| **Tracking branch** | Branch local associada a uma branch remota (upstream). Veja [[Branches de rastreamento e upstream]] |
| **Upstream** | Branch remota que a sua branch local acompanha (ou o repositório original de um fork). Veja [[Branches de rastreamento e upstream]] |

### GitHub: colaboração

| Termo | Definição |
|---|---|
| **CODEOWNERS** | Arquivo do GitHub que define quem é responsável (e revisor automático) por cada parte do código. Veja [[CODEOWNERS]] |
| **Fork** | Cópia de um repositório para a sua conta no GitHub, usada para contribuir com projetos de terceiros. Veja [[Forks]] |
| **GitHub Pages** | Serviço de hospedagem de sites estáticos a partir de um repositório. Veja [[GitHub Pages]] |
| **Issue** | Item de acompanhamento no GitHub: bug, tarefa ou ideia. Veja [[Issues]] |
| **Milestone** | Marco no GitHub que agrupa issues/PRs com uma meta ou data. Veja [[Milestones]] |
| **Pull Request (PR)** | Proposta de integração de uma branch em outra, com revisão e discussão no GitHub. Veja [[Pull Requests - conceito e fluxo]] |

### GitHub Actions e automação

| Termo | Definição |
|---|---|
| **CI/CD** | Integração Contínua / Entrega (ou Implantação) Contínua: automação de testes, build e deploy a cada alteração. Veja [[CI na prática - testes e lint]] |
| **GitHub Actions** | Plataforma de automação do GitHub baseada em workflows definidos em YAML. Veja [[O que é GitHub Actions]] |
| **Runner** | Máquina que executa os jobs de um workflow do GitHub Actions. Veja [[Jobs, steps e runners]] |
| **Workflow** | Arquivo YAML em `.github/workflows/` que define automações no GitHub Actions. Veja [[Anatomia de um workflow]] |

### Segurança e autenticação

| Termo | Definição |
|---|---|
| **Dependabot** | Recurso do GitHub que alerta sobre dependências vulneráveis e abre PRs de atualização. Veja [[Dependabot e alertas de segurança]] |
| **GPG** | GNU Privacy Guard: ferramenta de criptografia usada para assinar commits e tags. Veja [[Commits assinados com GPG]] |
| **PAT (Personal Access Token)** | Token de acesso pessoal usado no lugar de senha para autenticar via HTTPS. Veja [[Tokens de acesso e credenciais]] |
| **SSH** | Protocolo seguro; usado com par de chaves para autenticar no GitHub sem digitar senha. Veja [[Chaves SSH]] |

### Git avançado

| Termo | Definição |
|---|---|
| **Git LFS** | Large File Storage: extensão para versionar arquivos grandes guardando apenas ponteiros no repositório. Veja [[Git LFS]] |
| **Hook** | Script executado automaticamente em eventos do Git (ex.: `pre-commit`). Veja [[Git hooks]] |
| **Submodule** | Repositório Git incluído dentro de outro em uma versão específica. Veja [[Submódulos do Git]] |
| **Worktree** | Segundo (ou terceiro) diretório de trabalho ligado ao mesmo repositório (`git worktree`). Veja [[git worktree]] |

**Veja também:** [[Cheat Sheet - Comandos essenciais]] · [[Referência de comandos Git - A-Z]] · [[Guia de diagnóstico]]

