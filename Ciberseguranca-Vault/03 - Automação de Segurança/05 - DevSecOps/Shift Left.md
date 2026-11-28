---
titulo: "Shift Left"
aliases:
  - "Security Gates e Shift-Left"
  - "Security gates"
  - "Shift-left"
  - "Quality gates"
  - "Shift-Left Security"
  - "Segurança Desde o Início"
tags:
  - ciberseguranca
  - integracao-de-ferramentas
  - conceito
  - devsecops
  - automacao-de-seguranca
tipo: conceito
nivel: iniciante
criado: 2026-10-26
relacionados:
  - "[[SDLC e SSDLC]]"
  - "[[Ferramentas de Teste de Aplicação - SAST DAST IAST SCA]]"
  - "[[GitHub Actions]]"
  - "[[MOC - DevSecOps]]"
  - "[[SAST]]"
  - "[[Segurança em Pipelines CI-CD]]"
  - "[[Secret Scanning]]"
---

# Shift Left

> [!info] Nota unificada
> Reúne o que antes eram notas separadas sobre o mesmo assunto, uma por parte do material: na integração de ferramentas, na automação de segurança.

## Na Integração de ferramentas

### Resumo

**Shift-left** é a prática de antecipar atividades de segurança para o início do ciclo de desenvolvimento, quando corrigir é mais barato e rápido. Um **security gate** é um ponto de decisão automatizado no pipeline: se o resultado de uma verificação violar um critério (por exemplo, "nenhuma vulnerabilidade crítica com correção disponível"), o fluxo é interrompido. Gates bem desenhados dão feedback rápido aos desenvolvedores, aplicam a política da organização de forma consistente e geram evidências para auditoria. Mal desenhados, viram obstáculo e são contornados.

### Conceitos-chave

- **Pontos de gate:** pre-commit, pull request, build, pré-deploy e pós-deploy.
- **Tipos de verificação:** segredos, SAST, SCA, IaC, imagem de container, DAST em staging, políticas de conformidade.
- **Critérios:** limiar de severidade, achados *novos* vs. legado, exceções aprovadas com prazo.
- **Modos de aplicação:** *informativo* (só reporta), *aviso* (comenta no PR) e *bloqueante* (falha o pipeline).
- **Feedback rápido:** gates lentos perdem adesão; mantenha verificações de PR em minutos.
- **Exceções (waivers):** processo formal com dono, justificativa e expiração.

### Como funciona

```mermaid
flowchart LR
  C[Commit] --> G1{Gate 1: segredos + lint}
  G1 --> PR[Pull Request]
  PR --> G2{Gate 2: SAST + SCA + IaC}
  G2 --> B[Build + imagem]
  B --> G3{Gate 3: scan de imagem + SBOM}
  G3 --> ST[Staging]
  ST --> G4{Gate 4: DAST + políticas}
  G4 --> P[Produção]
```

A estratégia de adoção é **gradual**: começar em modo informativo para medir o ruído, depois promover regras de alta confiança a bloqueantes e, por fim, expandir. Em cada estágio, mede-se a taxa de falsos positivos e o tempo para corrigir.

### Exemplo prático

Avaliador de gate em Python, com exceções que expiram:

```python
from datetime import date

ORDEM = {"baixa": 1, "media": 2, "alta": 3, "critica": 4}

def avaliar(achados, limiar="alta", excecoes=None):
    # excecoes: {id_do_achado: "2026-12-31"} (data de expiração)
    excecoes = excecoes or {}
    bloqueantes = []
    for a in achados:
        if ORDEM[a["severidade"]] < ORDEM[limiar]:
            continue
        validade = excecoes.get(a["id"])
        if validade and date.fromisoformat(validade) >= date.today():
            continue                       # exceção válida
        bloqueantes.append(a)
    return bloqueantes                      # lista vazia = gate aprovado
```

> [!example] Uso no CI
> O script retorna exit code `1` se `avaliar(...)` não estiver vazio; o pipeline falha e comenta no PR.

### Boas práticas

- Comece informativo, meça, depois bloqueie apenas o que tem alta confiança.
- Foque em achados **novos** no PR; trate a dívida antiga em backlog separado.
- Documente a política e o processo de exceção.
- Colete métricas: tempo de pipeline, taxa de bloqueio, falsos positivos, tempo de correção.

### Erros comuns

- Ativar todos os gates bloqueantes no primeiro dia.
- Exceções permanentes e sem dono.
- Gate que depende de serviço externo instável e derruba todos os pipelines.
- Permitir que o próprio autor do PR altere as regras do gate sem revisão.

> [!warning] Integridade do pipeline
> A configuração do pipeline é código crítico: exija revisão de segurança (CODEOWNERS) para alterá-la.

### Referências para aprofundar

- NIST SP 800-218 (SSDF); OWASP DevSecOps Guideline.

### Veja também

- [[SDLC e SSDLC]]
- [[Ferramentas de Teste de Aplicação - SAST DAST IAST SCA]]
- [[GitHub Actions]]
- [[GitLab CI e Jenkins]]
- [[MOC - DevSecOps e CI-CD]]

## Na Automação de segurança

### Objetivo
Entender o princípio de antecipar atividades de segurança para as fases iniciais do desenvolvimento, e aplicá-lo sem criar atrito excessivo. Mapa: [[MOC - DevSecOps]].

### Conceito
**Shift left** significa mover verificações de segurança para a esquerda da linha do tempo do desenvolvimento (projeto, código, build), em vez de concentrá-las no final (testes pré-lançamento) ou em produção. A lógica é econômica e técnica: quanto mais cedo uma falha é encontrada, mais barata e rápida é a correção, e menos contexto o desenvolvedor perde.

**Atividades por fase:**

| Fase | Controles | Notas |
|---|---|---|
| Projeto | Modelagem de ameaças, requisitos de segurança | Decisões de arquitetura |
| Codificação | Hooks de pré-commit, IDE, [[Secret Scanning]] | Feedback em segundos |
| Pull request | [[SAST]], [[SCA]], revisão de código | Foco no delta |
| Build | [[Scan de Containers]], [[SBOM]], assinatura | Artefato verificado |
| Teste | [[DAST]], testes de segurança automatizados | Ambiente efêmero |
| Implantação | [[Políticas como Código com OPA]], aprovação | Portões de segurança |
| Produção | Monitoramento, [[Varredura Contínua de Vulnerabilidades]] | Shift-left não elimina a direita |

**Shift left não é "jogar a responsabilidade ao desenvolvedor".** Requer ferramentas rápidas, resultados acionáveis, padrões seguros por padrão (templates, bibliotecas aprovadas) e apoio de uma equipe de segurança que atue como habilitadora (modelo de "Security Champions").

```mermaid
flowchart LR
    A[Projeto] --> B[Código] --> C[PR] --> D[Build] --> E[Teste] --> F[Deploy] --> G[Produção]
    A -. modelagem de ameaças .- A
    B -. hooks e segredos .- B
    C -. SAST e SCA .- C
    G -. detecção e resposta .- G
```

### Exemplo prático
> [!example] Caminho pavimentado
> Em vez de exigir que cada time configure segurança, a organização publica um modelo de repositório com pipeline pré-configurado (SAST, SCA, segredos, imagem), de modo que um novo serviço nasce já protegido. O custo de adoção para o time é praticamente zero.

```yaml
# template-servico/.github/workflows/seguranca.yml (trecho)
jobs:
  seguranca:
    uses: org/plataforma/.github/workflows/seguranca-padrao.yml@v3
```

### Boas práticas
- Priorize velocidade de feedback: verificações pesadas ficam fora do caminho crítico do commit.
- Comece pelo que é de alto sinal: segredos, dependências críticas, regras de alta confiança.
- Meça fricção (tempo de pipeline, falsos positivos) e adoção ([[Métricas - MTTD, MTTR, Falso Positivo e ROI]]).
- Forneça orientação de correção com cada achado.
- Mantenha controles à direita: shift-left complementa, não substitui, a detecção em produção.

### Erros comuns
- Ferramentas lentas e barulhentas que levam o time a contorná-las.
- Falta de dono para triagem de achados.
- Ignorar modelagem de ameaças, onde estão as falhas de arquitetura.
- Considerar que ter ferramentas equivale a ter segurança.

> [!tip] Segurança como habilitadora
> O melhor controle é o que o desenvolvedor nem precisa lembrar: está embutido no caminho padrão.

### Para revisar
> [!question] Perguntas
> 1. Por que corrigir mais cedo é mais barato?
> 2. Que controles se aplicam na fase de pull request?
> 3. O que significa "caminho pavimentado"?
> 4. Por que shift-left não elimina a segurança em produção?

### Links relacionados
[[Infrastructure as Code]], [[Compliance as Code]], [[Governança da Automação]], [[Níveis de Maturidade da Automação]].
