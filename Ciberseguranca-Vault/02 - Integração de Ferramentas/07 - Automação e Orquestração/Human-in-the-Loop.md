---
titulo: "Human-in-the-Loop"
aliases:
  - "HITL"
  - "Aprovação humana"
  - "Human in the Loop - Automação"
  - "Humano no Circuito"
tags:
  - ciberseguranca
  - integracao-de-ferramentas
  - conceito
  - automacao
  - automacao-de-seguranca
  - soc
tipo: conceito
nivel: intermediario
criado: 2026-10-26
relacionados:
  - "[[Automação de Resposta a Incidentes]]"
  - "[[Playbooks e Runbooks]]"
  - "[[Integração com Mensageria - Slack e Teams]]"
  - "[[MOC - SOC e Resposta a Incidentes]]"
  - "[[Contenção Automatizada]]"
  - "[[Governança da Automação]]"
  - "[[SOAR]]"
---

# Human-in-the-Loop

> [!info] Nota unificada
> Reúne o que antes eram notas separadas sobre o mesmo assunto, uma por parte do material: na integração de ferramentas, na automação de segurança.

## Na Integração de ferramentas

### Resumo

**Human-in-the-loop** (HITL) significa manter uma pessoa no circuito de decisão de ações automatizadas relevantes. Em segurança, nem tudo deve ser totalmente autônomo: uma contenção equivocada pode parar um sistema de produção, e decisões com impacto legal ou reputacional exigem julgamento humano. O desenho de HITL define **quais ações exigem aprovação**, **quem pode aprovar**, **como a aprovação é solicitada e registrada** e o que acontece se ninguém responde. É um equilíbrio entre velocidade e segurança, e também um controle de separação de funções.

### Conceitos-chave

- **Níveis de autonomia:** *sugere*, *executa com aprovação*, *executa e notifica*, *autônomo*.
- **Matriz de risco:** impacto × reversibilidade determina o nível.
- **Canal de aprovação:** botões em Slack/Teams, tela do SOAR, ticket.
- **Autenticação do aprovador:** identidade verificada, assinatura da requisição e autorização.
- **Timeout:** ação cancelada, escalada ou executada em modo seguro se ninguém responde.
- **Trilha de auditoria:** quem aprovou, quando, com qual contexto.
- **Dupla aprovação** (*four-eyes*) para ações críticas.

### Como funciona

```mermaid
sequenceDiagram
  participant P as Playbook
  participant S as Serviço de aprovação
  participant C as Slack/Teams
  participant A as Aprovador
  P->>S: Solicita aprovação (ação, alvo, risco, contexto)
  S->>C: Mensagem com botões e expiração
  A->>C: Aprova ou rejeita
  C->>S: Callback assinado
  S->>S: Valida assinatura, identidade, autorização
  S-->>P: Decisão registrada (ou timeout)
```

A decisão volta ao playbook, que prossegue ou desvia. No *timeout*, a política padrão deve ser **não executar** ações destrutivas e escalar a um segundo aprovador.

### Exemplo prático

Serviço de aprovação mínimo com expiração e autorização (Python):

```python
import secrets, time

PENDENTES: dict[str, dict] = {}
APROVADORES = {"ana@empresa.com", "joao@empresa.com"}

def solicitar(acao: str, alvo: str, ttl: int = 900) -> str:
    id_ = secrets.token_urlsafe(16)               # id imprevisível
    PENDENTES[id_] = {"acao": acao, "alvo": alvo, "expira": time.time() + ttl}
    return id_

def decidir(id_: str, usuario: str, aprovar: bool) -> str:
    p = PENDENTES.pop(id_, None)                   # consome: evita reuso
    if not p or time.time() > p["expira"]:
        return "expirado"
    if usuario not in APROVADORES:
        return "negado: usuario sem permissao"
    return "aprovado" if aprovar else "rejeitado"
```

> [!warning] Produção
> Em produção, a identidade do usuário vem de um callback assinado (veja [[Integração com Mensageria - Slack e Teams]]), nunca de um parâmetro livre.

### Boas práticas

- Classifique ações por risco e defina o nível de autonomia de cada uma.
- Apresente ao aprovador contexto suficiente (evidências, impacto estimado).
- Use expiração e registre todas as decisões.
- Revise periodicamente quais aprovações podem virar automáticas com segurança.

### Erros comuns

- Aprovação por link sem autenticação.
- *Alert fatigue* em aprovações: aprovar tudo por reflexo.
- Sem timeout, deixando ações pendentes indefinidamente.
- Mesmo usuário solicita e aprova (sem separação de funções).

> [!tip] Métrica
> Acompanhe taxa de aprovação e tempo de resposta; 100% de aprovação indica que a etapa talvez seja desnecessária.

### Referências para aprofundar

- Publicações do NIST sobre automação e IA em segurança; ISO/IEC 27001 (separação de funções).

### Veja também

- [[Automação de Resposta a Incidentes]]
- [[Playbooks e Runbooks]]
- [[Integração com Mensageria - Slack e Teams]]
- [[Enriquecimento de Alertas e Escalonamento]]
- [[MOC - Automação e Orquestração]]

## Na Automação de segurança

### Objetivo
Definir onde, quando e como inserir decisão humana em fluxos automatizados, equilibrando velocidade e controle. Mapa: [[MOC - SOC e Resposta a Incidentes]].

### Conceito
**Human-in-the-loop (HITL)** significa que o fluxo pausa em pontos definidos e aguarda confirmação de uma pessoa antes de agir. Variantes relacionadas:

- **Human-in-the-loop:** o humano aprova cada ação crítica.
- **Human-on-the-loop:** a automação age e o humano supervisiona, podendo intervir ou reverter.
- **Human-out-of-the-loop:** totalmente automático, reservado a ações de baixo risco e reversíveis.

A escolha depende de **impacto**, **confiança** e **reversibilidade** ([[Contenção Automatizada]]). Um bom desenho de aprovação evita dois extremos: aprovar tudo (gargalo) e aprovar nada (risco).

**Elementos de um pedido de aprovação bem feito:**

1. **Contexto resumido:** o que aconteceu e por que o fluxo recomenda a ação.
2. **Evidências:** dados de enriquecimento e escore, com explicação.
3. **Ação proposta e impacto:** o que será afetado, em quantos ativos.
4. **Opções:** aprovar, rejeitar, modificar ou escalar.
5. **Prazo e padrão:** o que ocorre se ninguém responder (normalmente, não agir ou escalar).
6. **Registro:** quem aprovou, quando e com qual justificativa ([[Trilha de Auditoria]]).

```mermaid
sequenceDiagram
    participant P as Playbook
    participant A as Analista
    participant S as Sistema alvo
    P->>A: Pedido de aprovação com contexto
    alt Aprovado
        A-->>P: Aprovar com justificativa
        P->>S: Executar ação
        P->>P: Registrar na trilha
    else Rejeitado ou sem resposta
        A-->>P: Rejeitar
        P->>P: Registrar e escalar
    end
```

### Exemplo prático
> [!example] Aprovação com expiração
> Um pedido para isolar um servidor expira em 15 minutos. Sem resposta, o fluxo escala ao plantonista em vez de agir sozinho.

```python
def aguardar_aprovacao(pedido, timeout_min=15):
    resposta = pedido.esperar(timeout=timeout_min * 60)
    if resposta is None:
        escalar_para_plantao(pedido)
        return "escalado"
    registrar_decisao(pedido, resposta.usuario, resposta.justificativa)
    return "aprovado" if resposta.aprovou else "rejeitado"
```

### Boas práticas
- Aprovadores devem ter autoridade e treinamento, e ser distintos de quem escreveu a automação ([[Segregação de Funções]]).
- Mostre evidências, não apenas um botão.
- Meça tempo de aprovação e taxa de rejeição para calibrar.
- Mova ações com histórico de acerto para níveis menos restritivos, de forma controlada.
- Previna "fadiga de aprovação": poucas aprovações, bem escolhidas.

### Erros comuns
- Pedidos sem contexto, aprovados no automático.
- Sem timeout, deixando o incidente parado.
- Aprovação por canais inseguros ou sem registro.
- Ação padrão perigosa quando não há resposta.

> [!warning] Aprovação cega
> Se quase tudo é aprovado em segundos, o controle é só aparente. Revise o desenho do pedido.

### Para revisar
> [!question] Perguntas
> 1. Diferencie in-the-loop, on-the-loop e out-of-the-loop.
> 2. O que deve constar em um pedido de aprovação?
> 3. Qual deve ser o padrão se ninguém responder?
> 4. O que é fadiga de aprovação?

### Links relacionados
[[Playbook de Conta Comprometida]], [[Playbook de Exfiltração de Dados]], [[Runbooks]], [[IA e LLMs na Automação de Segurança]].
