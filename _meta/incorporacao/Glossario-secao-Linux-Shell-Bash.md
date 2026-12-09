## Linux Shell Bash

Voltar ao índice: [[Índice - Linux Shell Bash]].

### Linux, Unix e sistema de arquivos

| Termo | Definição |
|---|---|
| **Distribuição (distro)** | Kernel Linux mais um conjunto de software, ferramentas de pacotes e configurações. Veja [[MOC 01 - Fundamentos de Linux]] |
| **FHS** | *Filesystem Hierarchy Standard*, padrão que define a organização dos diretórios (`/etc`, `/var`, `/usr`…). Veja [[Hierarquia de diretórios FHS]] |
| **GNU** | Projeto que fornece grande parte das ferramentas de userland usadas em sistemas Linux. |
| **Home (diretório pessoal)** | Diretório pessoal do usuário (`~`). |
| **Inode** | Estrutura do sistema de arquivos que guarda metadados de um arquivo (dono, permissões, blocos); o nome fica no diretório. |
| **Kernel** | Núcleo do sistema operacional: gerencia CPU, memória, dispositivos e processos. Veja [[Kernel vs distribuição]] |
| **Link simbólico** | Arquivo especial que aponta para outro caminho (`ln -s`). |
| **Montagem (mount)** | Ato de anexar um sistema de arquivos a um ponto da árvore de diretórios. Veja [[Discos e sistemas de arquivos]] |
| **POSIX** | Conjunto de padrões que define interfaces e comportamento de sistemas Unix-like, inclusive o shell `sh`. Veja [[Portabilidade de scripts]] |
| **Root** | Superusuário (UID 0) com privilégios totais. Veja [[Usuários e grupos]] |
| **sudo** | Executa um comando com privilégios de outro usuário, geralmente root. Veja [[sudo e privilégios]] |
| **umask** | Máscara que define as permissões padrão removidas de arquivos novos. Veja [[Permissões de arquivos - Linux Shell Bash]] |
| **Unix-like** | Sistema que segue a filosofia e as interfaces do Unix (Linux, BSD, macOS). Veja [[História e filosofia Unix]] |

### Terminal, shell e ambiente

| Termo | Definição |
|---|---|
| **Alias** | Apelido para um comando ou sequência de comandos (`alias ll='ls -l'`). Veja [[MOC 02 - Terminal e Shell]] |
| **Bash** | *Bourne Again SHell*, o shell do projeto GNU; superconjunto do POSIX `sh` com recursos extras (`[[ ]]`, arrays, etc.). Veja [[Tipos de shell]] |
| **Comando interno (builtin)** | Comando implementado dentro do próprio shell, como `cd` e `read`. |
| **Dash** | Shell leve e rápido, compatível com POSIX; costuma ser o `/bin/sh` no Debian e no Ubuntu. Veja [[Tipos de shell]] |
| **Login shell** | Shell iniciado em um login; lê `/etc/profile` e `~/.profile` (ou equivalentes). Veja [[Arquivos de inicialização]] |
| **PATH** | Variável com a lista de diretórios onde o shell procura executáveis. Veja [[PATH e execução de comandos]] |
| **Shell** | Interpretador de comandos que faz a interface entre o usuário e o sistema. Veja [[Terminal vs shell vs console]] |
| **Terminal** | Emulador ou dispositivo que exibe a interface de texto; não é o mesmo que shell. Veja [[Terminal vs shell vs console]] |
| **Variável de ambiente** | Variável exportada que é herdada por processos filhos (`export VAR=valor`). Veja [[Variáveis de ambiente]] |
| **Zsh** | Shell moderno, quase compatível com o Bash, com globbing e *completion* avançados; padrão no macOS. Veja [[Tipos de shell]] |

### Processos, sinais e jobs

| Termo | Definição |
|---|---|
| **Código de saída (exit status)** | Número de 0 a 255 retornado por um processo; `0` indica sucesso. Fica em `$?`. Veja [[Códigos de saída]] |
| **Daemon** | Processo que roda em segundo plano, normalmente como serviço do sistema. |
| **Job** | Processo ou pipeline controlado pelo shell (`jobs`, `fg`, `bg`). Veja [[Controle de jobs]] |
| **Processo** | Instância de um programa em execução, identificada por um PID. Veja [[Processos e ps]] |
| **Sinal (signal)** | Notificação assíncrona enviada a um processo (`SIGTERM`, `SIGKILL`, `SIGINT`). Veja [[MOC 01 - Fundamentos de Linux]] |
| **Subshell** | Cópia do shell criada para executar `( ... )`, substituições de comando e pipelines. Veja [[Subshells e escopo]] |
| **Trap** | Mecanismo do Bash para executar um comando ao receber um sinal ou ao sair. Veja [[trap e limpeza]] |

### Expansões, quoting e redirecionamento

| Termo | Definição |
|---|---|
| **ANSI-C quoting** | Forma `$'...'` do Bash que interpreta sequências como `\n` e `\t`. |
| **Brace expansion** | Expansão de chaves, como `{a,b,c}` ou `{1..5}`, feita pelo shell antes de executar o comando. Veja [[Aritmética, substituição de comandos e chaves]] |
| **BRE / ERE** | *Basic* e *Extended Regular Expressions*, os dois dialetos de regex do POSIX. Veja [[MOC 03 - Processamento de Texto]] |
| **Descritor de arquivo (file descriptor)** | Número que identifica um fluxo aberto: `0` stdin, `1` stdout, `2` stderr. Veja [[Redirecionamento]] |
| **Expansão** | Substituição feita pelo shell antes da execução (parâmetros, comandos, aritmética, chaves, til, nomes de arquivo). Veja [[Expansão de parâmetros]] |
| **Globbing** | Expansão de padrões de nome de arquivo com `*`, `?` e `[...]`. Veja [[Globbing]] |
| **Here-doc / here-string** | Formas de enviar texto literal à entrada padrão de um comando (`<<EOF` e `<<<`). Veja [[MOC 05 - Bash Avançado]] |
| **Pipe** | Operador `\|` que liga a saída padrão de um comando à entrada padrão do próximo. Veja [[Pipes - Linux Shell Bash]] |
| **Redirecionamento** | Desvio de stdin, stdout ou stderr para arquivos ou outros fluxos (`>`, `>>`, `<`, `2>`). Veja [[Redirecionamento]] |

### Bash: scripts e controle de fluxo

| Termo | Definição |
|---|---|
| **Argumento** | Valor passado a um comando ou script (`$1`, `$2`, …). Veja [[MOC 04 - Bash Fundamentos]] |
| **Array** | Variável que guarda vários valores; no Bash pode ser indexado ou associativo. Veja [[Arrays - Linux Shell Bash]] |
| **Idempotência** | Propriedade de uma operação que produz o mesmo resultado se for executada uma ou várias vezes. Veja [[Projeto 05 - Instalador idempotente]] |
| **Shebang** | Primeira linha `#!/caminho/do/interpretador` que indica qual programa executa o script. Veja [[Shebang e execução de scripts]] |

### Administração do sistema

| Termo | Definição |
|---|---|
| **Cron** | Serviço que executa tarefas agendadas. Veja [[MOC 06 - Administração]] |
| **journald / journalctl** | Serviço de logs do `systemd` e a ferramenta para consultá-lo. Veja [[systemd e journalctl]] |
| **Pacote** | Unidade de distribuição de software gerenciada por `apt`, `dnf`, `pacman` etc. Veja [[MOC 06 - Administração]] |
| **systemd** | Gerenciador de sistema e serviços adotado pela maioria das distribuições. Veja [[systemd e journalctl]] |
