---
titulo: "CIS Controls"
aliases:
  - "CIS Controls v8"
  - "Framework CIS Controls"
tags:
  - ciberseguranca
  - integracao-de-ferramentas
  - conceito
  - fundamentos
  - automacao-de-seguranca
tipo: conceito
nivel: intermediario
criado: 2026-10-26
relacionados:
  - "[[NIST CSF]]"
  - "[[Panorama de Ferramentas de Segurança]]"
  - "[[Modelo CIA e Princípios de Segurança]]"
  - "[[MOC - Fundamentos - Automação]]"
  - "[[Hardening com CIS Benchmarks]]"
  - "[[Inventário de Ativos]]"
---

# CIS Controls

> [!info] Nota unificada
> Reúne o que antes eram notas separadas sobre o mesmo assunto, uma por parte do material: na integração de ferramentas, na automação de segurança.

## Na Integração de ferramentas

### Resumo

Os **CIS Controls** são um conjunto priorizado de ações defensivas, mantido pelo Center for Internet Security, derivado de ataques observados. A versão 8 reúne 18 controles e define **Grupos de Implementação** (IG1, IG2, IG3) conforme o tamanho e a maturidade da organização. Diferente do [[NIST CSF]], que descreve resultados, os CIS Controls focam em *salvaguardas* concretas, o que os torna práticos para decidir quais ferramentas adquirir ou desenvolver primeiro.

### Conceitos-chave

Controles da v8 (resumo):

1. Inventário de ativos corporativos
2. Inventário de software
3. Proteção de dados
4. Configuração segura
5. Gestão de contas
6. Gestão de controle de acesso
7. Gestão contínua de vulnerabilidades
8. Gestão de logs de auditoria
9. Proteção de e-mail e navegador
10. Defesa contra malware
11. Recuperação de dados
12. Gestão da infraestrutura de rede
13. Monitoramento e defesa de rede
14. Conscientização e treinamento
15. Gestão de provedores de serviço
16. Segurança de aplicações
17. Gestão de resposta a incidentes
18. Testes de intrusão

**IG1** = higiene básica; **IG2** = organizações com mais ativos e equipes; **IG3** = ambientes de alto risco.

### Como funciona

Cada controle contém salvaguardas numeradas (ex.: 7.1 estabelecer processo de gestão de vulnerabilidades). A adoção segue a ordem dos grupos: complete o IG1 antes de avançar. Muitas salvaguardas podem ser **automatizadas por integração**: inventário alimentando o scanner, scanner alimentando o ticketing, logs alimentando o SIEM.

```mermaid
flowchart LR
  C1[1-2 Inventários] --> C7[7 Vulnerabilidades]
  C7 --> C8[8 Logs]
  C8 --> C13[13 Monitoramento]
  C13 --> C17[17 Resposta]
```

### Exemplo prático

Verificação automatizada de uma salvaguarda (inventário atualizado) em Python:

```python
from datetime import datetime, timedelta

def ativo_desatualizado(ativo: dict, dias: int = 30) -> bool:
    ultimo = datetime.fromisoformat(ativo["ultimo_scan"])
    return datetime.now() - ultimo > timedelta(days=dias)

ativos = [{"host": "srv-01", "ultimo_scan": "2026-08-01T10:00:00"}]
print([a["host"] for a in ativos if ativo_desatualizado(a)])
```

> [!example] Integração
> Esse tipo de verificação roda agendada e abre ticket para ativos sem scan recente.

### Boas práticas

- Comece pelo IG1 e meça progresso por salvaguarda.
- Automatize coleta de evidências.
- Revise a lista de ativos continuamente; sem inventário, nada mais é confiável.

### Erros comuns

- Implementar controles avançados sem inventário.
- Contar controles como "feitos" sem evidência.
- Ignorar o controle 16 ao desenvolver ferramentas internas.

### Referências para aprofundar

- cisecurity.org/controls e mapeamentos CIS ↔ NIST.

### Veja também

- [[NIST CSF]]
- [[Panorama de Ferramentas de Segurança]]
- [[Modelo CIA e Princípios de Segurança]]
- [[MOC - Fundamentos - Integração]]

## Na Automação de segurança

### Objetivo
Conhecer os CIS Controls v8 como conjunto priorizado de medidas defensivas e identificar quais são mais facilmente automatizáveis. Mapa: [[MOC - Fundamentos - Automação]].

### Conceito
Os CIS Critical Security Controls são um conjunto de práticas priorizadas, derivadas de ataques reais, voltado a reduzir risco de forma pragmática. A versão 8 reúne 18 controles, divididos em **Grupos de Implementação** (IG1, IG2, IG3), que escalam conforme o porte e a maturidade da organização. O IG1 representa a "higiene básica" e deve ser o primeiro objetivo.

Controles de maior potencial de automação:

| Controle | Tema | Automação típica |
|---|---|---|
| 1 | Inventário de ativos corporativos | Descoberta contínua ([[Inventário de Ativos]]) |
| 2 | Inventário de software | Coleta de SBOM e listas ([[SBOM]]) |
| 3 | Proteção de dados | Classificação e criptografia |
| 4 | Configuração segura | Baseline e desvio ([[Hardening com CIS Benchmarks]]) |
| 5 e 6 | Contas e controle de acesso | Revisão de acessos, rotação |
| 7 | Gestão contínua de vulnerabilidades | [[Varredura Contínua de Vulnerabilidades]] |
| 8 | Gestão de logs de auditoria | Centralização no [[SIEM]] |
| 17 | Resposta a incidentes | [[Playbook de Phishing|Playbooks]] |

Os **CIS Benchmarks** são guias de configuração segura por tecnologia, distintos dos Controls, e podem ser verificados automaticamente.

```mermaid
flowchart TD
    IG1[IG1 Higiene básica] --> IG2[IG2 Equipes com TI dedicada]
    IG2 --> IG3[IG3 Ambientes de alto risco]
```

### Exemplo prático
> [!example] Verificação do Controle 4
> Um job semanal executa um scanner de conformidade contra os servidores Linux, compara com o benchmark e publica o percentual de aderência no painel. Desvios geram tickets com o responsável do ativo. Veja [[Laboratório 03 - Verificação de Hardening]] e [[Compliance as Code]].

### Boas práticas
- Comece pelo IG1, concentrando-se nos controles 1 e 2: o que não se conhece não se protege.
- Gere evidências automaticamente para [[Auditoria Contínua]].
- Relacione cada controle a uma métrica ([[Métricas - MTTD, MTTR, Falso Positivo e ROI]]).
- Combine com [[NIST CSF]] para visão estratégica e [[MITRE ATT&CK]] para detecção.

### Erros comuns
- Tentar implementar os 18 controles de uma vez.
- Inventário desatualizado, que invalida os demais controles.
- Confundir pontuação de conformidade com segurança efetiva.
- Aplicar benchmark sem testar o impacto em produção.

> [!tip] Ordem de ataque
> Inventário, configuração segura e gestão de vulnerabilidades rendem o maior ganho por esforço e são excelentes alvos de automação.

### Para revisar
> [!question] Perguntas
> 1. O que diferencia IG1, IG2 e IG3?
> 2. Por que os controles 1 e 2 vêm primeiro?
> 3. Qual a diferença entre CIS Controls e CIS Benchmarks?
> 4. Dê dois controles com alto potencial de automação.

### Links relacionados
[[NIST CSF]], [[MITRE ATT&CK]], [[Patch Management Automatizado]], [[Níveis de Maturidade da Automação]].
