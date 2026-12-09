---
titulo: "Gestão de mudanças"
aliases:
  - "Gestão de mudanças"
  - "Change management"
  - "CAB"
  - "Janela de manutenção"
  - "Plano de retorno"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[Documentacao de rede]]"
  - "[[Metodologias de troubleshooting]]"
  - "[[Hardening de dispositivos de rede]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Gestão de mudanças

## Resumo
Boa parte das indisponibilidades de rede é causada por **mudanças** mal planejadas. A **gestão de mudanças** é o processo que avalia, aprova, executa e registra alterações, equilibrando **agilidade** e **risco**. Seu objetivo é fazer cada mudança de forma previsível, reversível e documentada.

## Conceitos-chave
- **Tipos de mudança (ITIL):** **padrão** (rotineira e de baixo risco, pré-aprovada), **normal** (avaliada e aprovada) e **emergencial** (correção urgente, com aprovação acelerada e revisão posterior).
- **RFC (*Request for Change*):** solicitação formal da mudança (não confundir com as RFCs do IETF).
- **CAB (*Change Advisory Board*):** comitê que avalia mudanças de maior risco.
- **Janela de manutenção:** período acordado, de menor impacto, para executar a mudança.
- **Análise de risco e impacto:** quem e o que é afetado, probabilidade de falha.
- **Plano de implantação, de testes e de retorno (*backout/rollback*).**
- **Pré-check e pós-check:** estado antes e depois (rotas, vizinhanças, interfaces).
- **Revisão pós-implementação (PIR):** verifica se a mudança atingiu o objetivo e quais lições surgiram.

## Como funciona
```mermaid
flowchart TD
  A[1. Solicitar: RFC com justificativa] --> B[2. Avaliar risco e impacto]
  B --> C[3. Aprovar: padrão, normal ou CAB]
  C --> D[4. Planejar: passos, testes, retorno, janela]
  D --> E[5. Comunicar as partes afetadas]
  E --> F[6. Executar com pré e pós-check]
  F --> G{Sucesso?}
  G -- Não --> R[Executar plano de retorno]
  G -- Sim --> H[7. Atualizar documentação e fechar]
  R --> H
  H --> I[8. Revisão pós-implementação]
```

Modelo de registro de mudança:

| Campo | Exemplo |
|---|---|
| Título | Habilitar OSPF na filial RJ |
| Justificativa | Substituir rotas estáticas |
| Risco / Impacto | Médio / queda de 1 a 2 min na filial |
| Janela | Sábado, 22h às 23h |
| Passos | 1) Backup, 2) Configurar OSPF, 3) Validar vizinhança, 4) Remover estáticas |
| Testes | `show ip ospf neighbor`, ping entre filiais |
| Retorno | Restaurar a configuração salva `RJ-pre-mudanca.cfg` |
| Responsável / Aprovador | Equipe de redes / CAB |

## Exemplo prático
> [!example] Rede de segurança no equipamento
> Antes de uma mudança remota arriscada (ex.: ACL na interface de gerência), agende um **reinício automático** e cancele-o se tudo estiver bem:
> ```cisco
> Router# copy running-config flash:pre-mudanca.cfg
> Router# reload in 10                 ! se perder o acesso, reinicia e volta à config salva
> Router(config)# ... (aplica a mudança)
> Router# show ip ospf neighbor        ! valida
> Router# reload cancel                ! sucesso: cancela o reinício
> Router# write memory
> ```
> Em equipamentos com *commit confirmed* (Junos, IOS-XR), a mudança é revertida sozinha se não for confirmada no prazo.

```bash
# Mudanças versionadas: configuração em Git, revisão por pares (merge request)
git checkout -b mudanca/ospf-rj
git add configs/rj-borda-rt02.cfg && git commit -m "OSPF area 0 na filial RJ"
```

## Boas práticas
- **Toda mudança tem plano de retorno** testado em laboratório sempre que possível.
- Faça **backup** e pré-check antes; pós-check e atualização da documentação depois.
- Evite mudanças simultâneas que interagem entre si e evite sextas-feiras e véspera de feriado.
- Use **automação** e revisão por pares (CI/CD de rede) para reduzir erro humano.
- Mantenha uma agenda comum de mudanças e comunique as áreas afetadas.

## Erros comuns
> [!warning] Cuidado
> - "Mudança rápida" sem registro, que depois ninguém consegue correlacionar a uma falha.
> - Plano de retorno apenas na teoria (nunca testado).
> - Aplicar a mudança sem acesso de console/OOB de contingência.
> - Não atualizar a documentação, deixando o ambiente real diferente do registrado.

## Referências para aprofundar
- ITIL 4 (*Change Enablement*); ISO/IEC 20000; NIST SP 800-128 (gestão de configuração).
- Guias de *network automation* e CI/CD para redes.

## Veja também
[[Documentacao de rede]] · [[Metodologias de troubleshooting]] · [[Hardening de dispositivos de rede]] · [[FCAPS e gerenciamento de redes]] · [[_MOC - Gerenciamento e Troubleshooting]]

