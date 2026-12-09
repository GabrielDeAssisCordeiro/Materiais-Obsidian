---
titulo: "MOC 02 - Terminal e Shell"
aliases:
  - "MOC Terminal e Shell"
tags:
  - "linuxshellbash"
  - "terminal"
tipo: "moc"
nivel: "iniciante"
relacionados:
  - "[[Home - Linux Shell Bash]]"
  - "[[Trilha de aprendizado - Linux Shell Bash]]"
  - "[[MOC 01 - Fundamentos de Linux]]"
  - "[[MOC 03 - Processamento de Texto]]"
  - "[[MOC 04 - Bash Fundamentos]]"
---

# MOC 02 - Terminal e Shell

## Objetivo
Reunir as notas sobre o terminal e o shell: conceitos, navegação, ajuda, expansão, fluxos de entrada e saída, ambiente e produtividade.

## Conceito
Este módulo transforma o terminal em uma ferramenta de trabalho. As notas seguem uma ordem pedagógica: primeiro o que são as peças, depois como usá-las, e por fim como personalizar o ambiente.

## Sintaxe / Exemplos comentados

### Conceitos
1. [[Terminal vs shell vs console]]
2. [[Tipos de shell]]

### Trabalhando com arquivos e comandos
3. [[Navegação e manipulação de arquivos]]
4. [[Obtendo ajuda man help info type e which]]
5. [[Globbing]]

### Fluxos de entrada e saída
6. [[Redirecionamento]]
7. [[Pipes - Linux Shell Bash]]

### Ambiente e personalização
8. [[Variáveis de ambiente]]
9. [[PATH e execução de comandos]]
10. [[Arquivos de inicialização]]
11. [[Aliases - Linux Shell Bash]]
12. [[Histórico e atalhos]]

> [!tip] Próximo módulo
> Com o terminal dominado, avance para [[MOC 03 - Processamento de Texto]].

## Armadilhas comuns
- Decorar comandos sem entender **quem** faz cada expansão (o shell ou o programa).
- Editar arquivos de inicialização sem backup.
- Misturar recursos do Bash com `sh` sem perceber.

## Exercícios

1. Explique, em uma frase cada, o que fazem o terminal, o shell e o kernel quando você executa `ls | wc -l`.
2. Qual nota consultar se um comando "não é encontrado" logo após ser instalado?

> [!tip]- Gabarito
> 1. Terminal: exibe o texto e envia as teclas; shell: interpreta a linha, cria o pipe e inicia os processos; kernel: executa os processos e gerencia o pipe e a E/S.
> 2. [[PATH e execução de comandos]] (cache com `hash -r`, conferência do `PATH`).

## Veja também
- [[Home - Linux Shell Bash]]
- [[Trilha de aprendizado - Linux Shell Bash]]
- [[MOC 01 - Fundamentos de Linux]]
- [[MOC 03 - Processamento de Texto]]
- [[MOC 04 - Bash Fundamentos]]
