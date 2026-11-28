---
titulo: "MITRE ATT&CK"
aliases:
  - "MITRE ATT&CK - Integração"
  - "MITRE ATTACK"
  - "Matriz ATT&CK"
  - "Framework MITRE ATT&CK"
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
nome: "MITRE ATT&CK"
categoria: "Fundamentos/Padroes-e-Frameworks"
subcategoria: "Framework de Táticas e Técnicas de Ataque"
plataformas: ["Web"]
licenca: "Gratuito (MITRE)"
linguagem: "N/A"
mitre_attack: []
situacao: "ativo"
link_oficial: "https://attack.mitre.org/"
criado: 2026-10-26
relacionados:
  - "[[Modelagem de Ameaças - STRIDE e PASTA]]"
  - "[[Ferramentas de Detecção e Resposta - EDR SIEM SOAR]]"
  - "[[NIST CSF]]"
  - "[[MOC - Fundamentos - Automação]]"
  - "[[Regras Sigma - Automação]]"
  - "[[Testes de Detecção]]"
---

# MITRE ATT&CK

> [!info] Nota unificada
> Reúne o que antes eram notas separadas sobre o mesmo assunto, uma por parte do material: no arsenal, na integração de ferramentas, na automação de segurança.

## No Arsenal (catálogo)

> Base de conhecimento pública que cataloga táticas, técnicas e procedimentos (TTPs) reais usados por adversários.

### Como funciona
Organiza o conhecimento sobre comportamento adversário em uma matriz de 'táticas' (objetivos do atacante, como Acesso Inicial ou Persistência) e, dentro de cada tática, 'técnicas' específicas (métodos concretos para alcançar aquele objetivo, cada uma com um ID único como T1566 para Phishing), documentadas a partir de observações reais de grupos de ameaça e campanhas, servindo como linguagem comum entre ofensiva, defesa e inteligência de ameaça.

### Como usar
Usado para mapear ferramentas/técnicas usadas em um engajamento de red team a IDs específicos (facilitando comunicação com o blue team), para avaliar cobertura de detecção de um SIEM contra técnicas específicas, e para estruturar relatórios de threat intelligence referenciando os TTPs observados de um grupo de ameaça.

### Casos de uso
- Mapeamento de TTPs observados durante um incidente ou red team
- Avaliação de cobertura de detecção de um SOC contra técnicas conhecidas

### Alternativas
[[Cadeia de Ataque - Cyber Kill Chain|Cadeia de Ataque / Cyber Kill Chain]]

### Veja também
[[MITRE ATLAS]] (matriz equivalente para sistemas de IA)

### Categoria
[[MOC - Padrões e Frameworks]]

### Link oficial
https://attack.mitre.org/

## Na Integração de ferramentas

### Resumo

**MITRE ATT&CK** é uma base de conhecimento pública de táticas, técnicas e procedimentos (TTPs) de adversários, construída a partir de observações reais. Funciona como linguagem comum entre equipes de detecção, resposta e threat intelligence. Para quem integra ferramentas, o ATT&CK é o principal esquema de *enriquecimento*: um alerta ganha contexto ao ser mapeado a uma técnica (por exemplo, T1059 Command and Scripting Interpreter).

### Conceitos-chave

- **Tática:** o objetivo do adversário (ex.: Initial Access, Persistence, Exfiltration).
- **Técnica e sub-técnica:** como o objetivo é atingido (ex.: T1059.001 PowerShell).
- **Procedimento:** implementação específica observada em grupos ou malwares.
- **Matrizes:** Enterprise, Mobile e ICS.
- **Cobertura de detecção:** quais técnicas têm regra associada; visualizável no ATT&CK Navigator.
- **IDs estáveis:** permitem tags em regras Sigma, alertas de SIEM e objetos STIX.

### Como funciona

O ATT&CK é consumido de três modos: *planejamento* (priorizar técnicas relevantes ao seu cenário), *detecção* (marcar regras com técnicas) e *validação* (emular comportamento em laboratório para testar a cobertura).

```mermaid
flowchart LR
  I[Intel de ameaças] --> T[Técnicas priorizadas]
  T --> R[Regras de detecção]
  R --> A[Alertas com tag ATT&CK]
  A --> E[Enriquecimento e triagem]
  E --> M[Métrica de cobertura]
  M --> T
```

Os dados oficiais são distribuídos em formato STIX 2.1, o que permite automatizar a consulta.

### Exemplo prático

Mapeando um alerta para uma tática a partir de tags (Python):

```python
def extrair_tecnicas(tags: list[str]) -> list[str]:
    # Tags no padrão attack.t1059 ou attack.t1059.001
    return [t.split(".", 1)[1].upper()
            for t in tags if t.lower().startswith("attack.t")]

alerta = {"regra": "Execução suspeita de PowerShell",
          "tags": ["attack.execution", "attack.t1059.001"]}
print(extrair_tecnicas(alerta["tags"]))  # ['T1059.001']
```

> [!example] Uso em integração
> O enriquecedor de alertas anexa nome, tática e mitigações da técnica ao ticket aberto.

### Boas práticas

- Use ATT&CK como mapa de cobertura, não como checklist de conformidade.
- Priorize técnicas com base em ameaças reais ao seu setor.
- Valide as regras com testes de emulação em laboratório.
- Versione o dataset utilizado, pois o ATT&CK evolui.

### Erros comuns

- Perseguir 100% de cobertura sem considerar qualidade da detecção.
- Confundir tática com técnica.
- Taguear regras sem verificar se realmente detectam a técnica.

> [!warning] Atenção
> Cobertura numérica alta pode esconder regras frágeis e fáceis de contornar.

### Referências para aprofundar

- attack.mitre.org e ATT&CK Navigator.
- Repositório `mitre-attack/attack-stix-data`.

### Veja também

- [[Modelagem de Ameaças - STRIDE e PASTA]]
- [[Ferramentas de Detecção e Resposta - EDR SIEM SOAR]]
- [[NIST CSF]]
- [[MOC - Fundamentos - Integração]]

## Na Automação de segurança

### Objetivo
Usar o ATT&CK como linguagem comum para mapear detecções, medir cobertura e priorizar automações defensivas. Mapa: [[MOC - Fundamentos - Automação]].

### Conceito
O MITRE ATT&CK é uma base de conhecimento de táticas, técnicas e procedimentos (TTPs) observados em ataques reais. Organiza-se em **táticas** (o objetivo do adversário, como Acesso Inicial, Execução, Persistência, Escalada de Privilégios, Evasão de Defesa, Acesso a Credenciais, Descoberta, Movimentação Lateral, Coleta, Comando e Controle, Exfiltração e Impacto), **técnicas** e **subtécnicas** (por exemplo, T1566 Phishing e T1566.001 Spearphishing Attachment).

Para a defesa, o valor está em três usos:

1. **Mapeamento de cobertura:** associar cada regra de detecção a técnicas e visualizar lacunas (a camada do ATT&CK Navigator).
2. **Priorização:** focar nas técnicas mais usadas por adversários relevantes ao seu setor.
3. **Linguagem comum:** enriquecer alertas e casos com identificadores de técnica, o que facilita triagem e relatórios.

```mermaid
flowchart LR
    A[Inteligência de ameaças] --> B[Técnicas relevantes]
    B --> C[Regras de detecção]
    C --> D[Teste de detecção]
    D --> E[Mapa de cobertura]
    E --> B
```

### Exemplo prático
> [!example] Marcação de regra
> Uma regra [[Regras Sigma - Automação|Sigma]] recebe tags de técnica, e o pipeline publica a cobertura automaticamente.

```yaml
title: Execução suspeita de PowerShell codificado
status: experimental
tags:
  - attack.execution
  - attack.t1059.001
logsource:
  product: windows
  category: process_creation
```

O pipeline de [[Detection as Code]] lê as tags, gera a camada do Navigator e destaca técnicas sem regra associada.

### Boas práticas
- Mapeie detecções em nível de subtécnica quando possível.
- Valide cobertura com [[Testes de Detecção]] e [[Emulação de Adversário para Validação Defensiva]], e não apenas com a existência da regra.
- Atualize o mapeamento a cada release do ATT&CK.
- Enriquecimento de alertas com técnica ajuda a [[Triagem Automática de Alertas]].

### Erros comuns
- Perseguir 100% de cobertura: é irreal e ignora a priorização por risco.
- Contar uma regra como cobertura sem verificar se ela dispara de fato.
- Confundir técnica com ferramenta; um mesmo malware usa várias técnicas.
- Esquecer as fontes de log necessárias: sem telemetria não há detecção.

> [!warning] Escopo defensivo
> Este vault usa o ATT&CK somente para detecção e resposta. Não descreve execução de técnicas ofensivas.

### Para revisar
> [!question] Perguntas
> 1. Qual a diferença entre tática, técnica e subtécnica?
> 2. Como o ATT&CK apoia a medição de cobertura?
> 3. Por que a existência de uma regra não garante cobertura?
> 4. Como marcar uma regra Sigma com uma técnica?

### Links relacionados
[[NIST CSF]], [[CIS Controls]], [[Threat Hunting Automatizado]], [[Feeds de Inteligência de Ameaças]].
