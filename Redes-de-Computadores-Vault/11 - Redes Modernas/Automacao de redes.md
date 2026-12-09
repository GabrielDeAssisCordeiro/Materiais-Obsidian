---
titulo: "Automação de redes: Ansible e Netmiko"
aliases:
  - "Automação de redes"
  - "Ansible"
  - "Netmiko"
  - "NAPALM"
  - "Nornir"
  - "Python"
tags:
  - "redesdecomputadores"
  - "automacao"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[NETCONF YANG e Infrastructure as Code]]"
  - "[[SSH e Telnet]]"
  - "[[Gestao de mudancas]]"
  - "[[_MOC - Redes Modernas]]"
---

# Automação de redes: Ansible e Netmiko

## Resumo
Configurar dezenas ou centenas de equipamentos manualmente por CLI é lento e propenso a erros. A **automação de redes** usa scripts e ferramentas para executar tarefas repetitivas (backups, mudanças em massa, auditoria de conformidade) de forma **padronizada, rápida e repetível**. As ferramentas mais comuns são o **Ansible** (declarativo, em YAML) e bibliotecas **Python** como **Netmiko**, NAPALM e Nornir.

## Conceitos-chave
- **Idempotência:** aplicar a mesma configuração várias vezes resulta no mesmo estado, sem efeitos colaterais.
- **Ansible:** sem agentes (usa SSH/API); **inventário** (hosts e grupos), **playbooks** (YAML), **módulos** (`cisco.ios.ios_config`, `ios_command`), **variáveis** e templates **Jinja2**.
- **Netmiko:** biblioteca Python que abstrai o SSH para dezenas de fabricantes (`send_command`, `send_config_set`).
- **NAPALM:** API unificada multi-fabricante (`get_facts`, `load_merge_candidate`, `compare_config`, `commit_config`).
- **Nornir:** *framework* Python de automação, com execução paralela.
- **Fonte de verdade (*source of truth*):** repositório (NetBox, Git) com os dados desejados da rede.
- **Teste e validação:** *dry-run* (`--check`, `--diff`), pyATS, Batfish.
- **Segredos:** nunca em texto claro: `ansible-vault`, variáveis de ambiente, cofre de senhas.

## Como funciona
```mermaid
flowchart LR
  A[Fonte de verdade: Git/NetBox] --> B[Templates Jinja2 + variáveis]
  B --> C[Ansible / Python]
  C -->|SSH, NETCONF ou API| D[Equipamentos]
  D --> E[Validação: show, diff]
  E --> F[Registro e relatório]
```

| Ferramenta | Estilo | Curva de aprendizado | Uso ideal |
|---|---|---|---|
| Ansible | Declarativo (YAML) | Baixa a média | Mudanças em massa, conformidade |
| Netmiko | Imperativo (Python) | Média | Scripts personalizados via CLI |
| NAPALM | Imperativo, multi-fabricante | Média | Coleta e mudanças com *diff* |
| Nornir | Python + inventário | Média/alta | Fluxos complexos e paralelos |

## Exemplo prático
```python
# Netmiko: coletar e configurar (credenciais por variável de ambiente)
import os
from netmiko import ConnectHandler

sw = {"device_type": "cisco_ios", "host": "10.0.99.11",
      "username": os.environ["NET_USER"], "password": os.environ["NET_PASS"]}

with ConnectHandler(**sw) as conn:
    print(conn.send_command("show ip interface brief"))
    conn.send_config_set(["interface g0/5", "description ESTACAO-FINANCEIRO",
                          "switchport mode access", "switchport access vlan 10"])
    conn.save_config()
```
```yaml
# Ansible: criar VLANs em um grupo de switches (idempotente)
- name: Configurar VLANs
  hosts: switches_acesso
  gather_facts: false
  tasks:
    - name: Garantir VLANs
      cisco.ios.ios_vlans:
        config:
          - { vlan_id: 10, name: USUARIOS }
          - { vlan_id: 20, name: VOZ }
        state: merged
    - name: Salvar configuração
      cisco.ios.ios_config:
        save_when: modified
```
```bash
ansible-playbook -i inventario.yml vlans.yml --check --diff    # simulação
ansible-playbook -i inventario.yml vlans.yml
```
> [!example] Ganho de tempo
> Mudar o NTP em 200 switches: manualmente, ~3 min cada = 600 min (10 h). Com um playbook executado em 20 equipamentos simultâneos, cerca de **20 a 30 minutos** no total, com `--diff` documentando exatamente o que mudou.

## Boas práticas
- Comece por tarefas **somente leitura** (inventário, backup, auditoria) antes de automatizar mudanças.
- Versione scripts e playbooks em **Git** e adote revisão por pares e um pipeline de CI.
- Execute primeiro em **laboratório** (Containerlab, EVE-NG) e use `--check`/*diff*.
- Proteja segredos e use contas de serviço com permissões mínimas.
- Padronize configurações com **templates** e dados estruturados.

## Erros comuns
> [!warning] Cuidado
> - Automatizar mudanças sem *dry-run*, multiplicando um erro por centenas de dispositivos.
> - Credenciais no código ou no repositório.
> - Scripts sem tratamento de falhas e sem *timeouts*.
> - Alterar equipamentos fora do fluxo automatizado e gerar divergência (*drift*).

## Referências para aprofundar
- Documentação do Ansible (coleções `cisco.ios`, `junipernetworks.junos`), Netmiko (ktbyers), NAPALM e Nornir.
- Edelman et al., *Network Programmability and Automation* (O'Reilly).

## Veja também
[[NETCONF YANG e Infrastructure as Code]] · [[SSH e Telnet]] · [[Gestao de mudancas]] · [[Documentacao de rede]] · [[_MOC - Redes Modernas]]

