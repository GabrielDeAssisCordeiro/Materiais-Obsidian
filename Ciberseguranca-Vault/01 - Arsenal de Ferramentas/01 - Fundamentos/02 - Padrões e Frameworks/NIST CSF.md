---
titulo: "NIST CSF"
aliases:
  - "NIST Cybersecurity Framework"
  - "CSF 2.0"
  - "Framework NIST CSF"
tags:
  - ciberseguranca
  - padrao
  - fundamentos
  - arsenal-de-ferramentas
  - integracao-de-ferramentas
  - conceito
  - automacao-de-seguranca
tipo: padrao
nivel: intermediario
nome: "NIST Cybersecurity Framework"
categoria: "Fundamentos/Padroes-e-Frameworks"
subcategoria: "Framework de Gestão de Risco"
plataformas: ["N/A"]
licenca: "Gratuito (NIST)"
linguagem: "N/A"
mitre_attack: []
situacao: "ativo"
link_oficial: "https://www.nist.gov/cyberframework"
criado: 2026-10-26
relacionados:
  - "[[CIS Controls]]"
  - "[[Modelo CIA e Princípios de Segurança]]"
  - "[[MITRE ATT&CK]]"
  - "[[MOC - Fundamentos - Automação]]"
  - "[[Compliance as Code]]"
---

# NIST CSF

> [!info] Nota unificada
> Reúne o que antes eram notas separadas sobre o mesmo assunto, uma por parte do material: no arsenal, na integração de ferramentas, na automação de segurança.

## No Arsenal (catálogo)

> Framework voluntário do governo americano para gestão de risco de cibersegurança em nível organizacional.

### Como funciona
Organiza a gestão de cibersegurança em funções de alto nível (Identificar, Proteger, Detectar, Responder, Recuperar — e, na versão 2.0, também Governar), cada uma desdobrada em categorias e subcategorias de controles, permitindo que uma organização avalie sua maturidade atual contra um perfil-alvo desejado e priorize investimentos de forma estruturada, sem prescrever ferramentas ou tecnologias específicas.

### Como usar
Uma organização avalia seu estado atual em cada função/categoria, define um 'perfil-alvo' desejado e identifica as lacunas (gaps) a priorizar; auditorias e relatórios de maturidade frequentemente usam essa estrutura como esqueleto de avaliação.

### Casos de uso
- Avaliação de maturidade de um programa de cibersegurança
- Estruturação de roadmap de investimento em segurança por função

### Alternativas
[[ISO-IEC 27001|ISO/IEC 27001]]

### Categoria
[[MOC - Padrões e Frameworks]]

### Link oficial
https://www.nist.gov/cyberframework

## Na Integração de ferramentas

### Resumo

O **NIST Cybersecurity Framework (CSF)** é um arcabouço voluntário para gerenciar riscos de cibersegurança, organizado em funções de alto nível que descrevem o ciclo de gestão de risco. A versão 2.0 (2024) acrescentou a função **Govern** às cinco já conhecidas. Ele não prescreve tecnologias, e sim resultados desejados, o que o torna útil para alinhar equipes técnicas e executivas e para classificar onde cada ferramenta de segurança contribui.

### Conceitos-chave

Funções do CSF 2.0:

- **Govern (GV):** estratégia, papéis, políticas e supervisão de risco.
- **Identify (ID):** inventário de ativos, avaliação de riscos.
- **Protect (PR):** controle de acesso, treinamento, proteção de dados, plataformas seguras.
- **Detect (DE):** monitoramento contínuo e análise de eventos adversos.
- **Respond (RS):** gestão, análise, mitigação e comunicação de incidentes.
- **Recover (RC):** recuperação e comunicação pós-incidente.

Além disso: **Perfis** (atual e alvo) e **Níveis de implementação** (Tiers).

### Como funciona

O uso prático segue três passos: criar o *perfil atual*, definir o *perfil alvo* e planejar a lacuna entre eles. Ferramentas são mapeadas às funções: um scanner de vulnerabilidades apoia Identify; um WAF, Protect; um SIEM, Detect; um SOAR, Respond; backups e runbooks, Recover.

```mermaid
flowchart LR
  GV((Govern)) --> ID[Identify]
  GV --> PR[Protect]
  GV --> DE[Detect]
  GV --> RS[Respond]
  GV --> RC[Recover]
  ID --> PR --> DE --> RS --> RC
```

### Exemplo prático

Mapeamento de ferramentas a funções do CSF em Python, útil para gerar relatórios de cobertura:

```python
COBERTURA = {
    "Identify": ["Nessus", "OpenVAS", "inventário de ativos"],
    "Protect":  ["WAF", "Vault", "gitleaks"],
    "Detect":   ["Wazuh", "Splunk", "Suricata"],
    "Respond":  ["Shuffle", "TheHive"],
    "Recover":  ["backup", "runbooks"],
}

lacunas = [f for f, ferramentas in COBERTURA.items() if not ferramentas]
print("Funções sem cobertura:", lacunas)
```

> [!tip] Perfil
> Comece com um perfil alvo pequeno e realista, ligado a riscos do negócio.

### Boas práticas

- Envolva a gestão desde a função Govern.
- Use o CSF para priorizar, não para "tirar nota".
- Relacione cada controle técnico a um resultado do framework.
- Combine com [[CIS Controls]] para ações concretas.

### Erros comuns

- Ver o CSF como certificação.
- Investir apenas em Detect e esquecer Recover.
- Não atualizar o perfil após mudanças relevantes.

### Referências para aprofundar

- nist.gov/cyberframework e guias de implementação rápida (Quick Start Guides).

### Veja também

- [[CIS Controls]]
- [[Modelo CIA e Princípios de Segurança]]
- [[MITRE ATT&CK]]
- [[MOC - Fundamentos - Integração]]

## Na Automação de segurança

### Objetivo
Usar o NIST Cybersecurity Framework como espinha dorsal para organizar e priorizar automações de segurança. Mapa: [[MOC - Fundamentos - Automação]].

### Conceito
O NIST CSF é um framework voluntário que descreve resultados de segurança em funções de alto nível. A versão 2.0 organiza-se em seis funções:

- **Govern (GV):** estratégia, papéis, políticas e gestão de risco da cadeia de suprimentos.
- **Identify (ID):** inventário de ativos, avaliação de riscos e melhoria.
- **Protect (PR):** controle de acesso, treinamento, proteção de dados e plataforma.
- **Detect (DE):** monitoramento contínuo e análise de eventos adversos.
- **Respond (RS):** gestão de incidentes, análise, comunicação e mitigação.
- **Recover (RC):** execução do plano de recuperação e comunicação.

A utilidade para automação é mapear cada fluxo a um resultado esperado. Isso evidencia lacunas e justifica investimento para a diretoria.

| Função | Exemplos de automação | Notas |
|---|---|---|
| Govern | Evidências de política, relatórios | [[Governança da Automação]] |
| Identify | Descoberta de ativos, varredura | [[Inventário de Ativos]], [[Varredura Contínua de Vulnerabilidades]] |
| Protect | Hardening, rotação de segredos | [[Hardening com CIS Benchmarks]], [[Gestão de Segredos]] |
| Detect | Regras, caça, correlação | [[SIEM]], [[Regras Sigma - Automação]] |
| Respond | Playbooks, contenção | [[Contenção Automatizada]] |
| Recover | Restauração e verificação | [[Rollback]] |

```mermaid
flowchart LR
    GV[Govern] --- ID[Identify]
    ID --> PR[Protect] --> DE[Detect] --> RS[Respond] --> RC[Recover]
    RC --> ID
```

### Exemplo prático
> [!example] Mapa de cobertura
> Uma equipe lista suas 30 automações e as classifica por função. O resultado mostra 18 em Detect e Respond, 2 em Recover e nenhuma em Govern. O plano passa a incluir coleta automática de evidências de conformidade ([[Compliance as Code]]) e testes periódicos de restauração.

### Boas práticas
- Use os Perfis (atual e alvo) para definir o roteiro de melhoria.
- Associe cada automação a uma categoria do framework no frontmatter ou em tags.
- Combine com o [[MITRE ATT&CK]] para cobertura de técnicas e com o [[CIS Controls]] para medidas concretas.
- Revise o mapeamento sempre que houver nova ferramenta.

### Erros comuns
- Tratar o CSF como checklist de certificação; ele descreve resultados, não exige produtos.
- Concentrar toda automação em Detect e Respond, esquecendo Identify e Recover.
- Não ter dono para a função Govern.

> [!tip] Comunicação
> O CSF fornece vocabulário comum para conversar com gestão e auditoria sem entrar em detalhes técnicos.

### Para revisar
> [!question] Perguntas
> 1. Quais são as seis funções do CSF 2.0?
> 2. Qual função foi adicionada na versão 2.0?
> 3. Como o CSF ajuda a revelar lacunas de automação?
> 4. Qual a diferença entre perfil atual e perfil alvo?

### Links relacionados
[[MITRE ATT&CK]], [[CIS Controls]], [[Níveis de Maturidade da Automação]], [[Auditoria Contínua]].
