---
titulo: "NETCONF, YANG e Infrastructure as Code"
aliases:
  - "NETCONF"
  - "RESTCONF"
  - "YANG"
  - "Terraform"
  - "IaC"
  - "gNMI"
  - "OpenConfig"
tags:
  - "redesdecomputadores"
  - "automacao"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Automacao de redes]]"
  - "[[SSH e Telnet]]"
  - "[[Redes em nuvem]]"
  - "[[_MOC - Redes Modernas]]"
---

# NETCONF, YANG e Infrastructure as Code

## Resumo
A CLI foi desenhada para humanos, e analisar texto é frágil. Os **modelos de dados YANG** e protocolos como **NETCONF** e **RESTCONF** permitem configurar e ler equipamentos de forma **estruturada, transacional e programável**. A **Infrastructure as Code (IaC)** estende essa ideia: toda a infraestrutura (rede, nuvem) é descrita em arquivos versionados e aplicada por ferramentas como o **Terraform**.

## Conceitos-chave
- **YANG (RFC 7950):** linguagem de modelagem de dados de configuração e estado (`container`, `list`, `leaf`). Modelos **IETF** (`ietf-interfaces`), **OpenConfig** (neutros de fabricante) e **nativos** do fabricante.
- **NETCONF (RFC 6241):** protocolo sobre **SSH (porta 830)**, com mensagens em XML. Operações: `get`, `get-config`, `edit-config`, `commit`, `lock`. Suporta **transações** (*candidate datastore*, commit, rollback).
- **RESTCONF (RFC 8040):** acesso aos modelos YANG por **HTTPS** (JSON ou XML), com métodos GET, PUT, PATCH, POST e DELETE.
- **gNMI/gRPC:** configuração e **telemetria em streaming** (o equipamento "empurra" as métricas, ao contrário do polling SNMP).
- **IaC:** infraestrutura descrita em código **declarativo** (Terraform/HCL, CloudFormation, Pulumi), versionada e revisada.
- **Terraform:** *providers* para nuvem e equipamentos; **estado** (*state*), `plan` (prévia) e `apply`.
- **GitOps/CI-CD:** a mudança é um *commit*; o *pipeline* testa, valida e aplica.
- **Detecção de *drift*:** divergência entre o estado desejado (código) e o real.

## Como funciona
```mermaid
flowchart LR
  A[Código: YAML, HCL, YANG data] --> B[Git: pull request e revisão]
  B --> C[Pipeline CI: lint, testes, plan]
  C --> D[Aprovação]
  D --> E[Apply: NETCONF, RESTCONF, API da nuvem]
  E --> F[Equipamentos e nuvem]
  F --> G[Telemetria e verificação de drift]
```

| Aspecto | CLI/SNMP | NETCONF/YANG | RESTCONF/gNMI |
|---|---|---|---|
| Formato | Texto livre | XML estruturado | JSON/XML ou protobuf |
| Transação | Não | Sim (commit/rollback) | Parcial |
| Validação | Humana | Pelo modelo YANG | Pelo modelo YANG |
| Telemetria | Polling | Notificações | Streaming |
| Portas | 22 / 161 | 830 (SSH) | 443 / 9339 |

Trecho de um modelo YANG simplificado:

```text
module exemplo-interface {
  container interfaces {
    list interface {
      key "name";
      leaf name        { type string; }
      leaf description { type string; }
      leaf enabled     { type boolean; default true; }
    }
  }
}
```

## Exemplo prático
```python
# NETCONF com ncclient: ler a configuração das interfaces
from ncclient import manager
filtro = '<interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces"/>'
with manager.connect(host="10.0.99.11", port=830, username="admin", password="***",
                     hostkey_verify=True) as m:
    print(m.get_config(source="running", filter=("subtree", filtro)).xml)
```
```bash
# RESTCONF (JSON)
curl -s -u admin:*** -H "Accept: application/yang-data+json" \
  https://10.0.99.11/restconf/data/ietf-interfaces:interfaces
```
```hcl
# Terraform: VPC e sub-rede na nuvem (declarativo)
resource "aws_vpc" "principal" {
  cidr_block = "10.0.0.0/16"
  tags = { Name = "vpc-principal" }
}
resource "aws_subnet" "publica_a" {
  vpc_id            = aws_vpc.principal.id
  cidr_block        = "10.0.1.0/24"
  availability_zone = "sa-east-1a"
}
```
```bash
terraform init && terraform plan -out=plano && terraform apply plano
```
> [!example] Declarativo vs. imperativo
> No Terraform, você declara "existe uma sub-rede 10.0.1.0/24"; se ela já existe, nada acontece (idempotente). Se alguém a alterar manualmente no console, o próximo `plan` mostra o *drift* e a ação para corrigi-lo.

## Boas práticas
- Use modelos **OpenConfig/IETF** quando possível, para reduzir a dependência de fabricante.
- Valide sempre com `plan`/`dry-run` e revisão por pares; proteja o arquivo de **estado** (contém dados sensíveis).
- Habilite **candidate datastore** e *commit confirmed* para mudanças seguras.
- Combine configuração declarativa com **telemetria** para fechar o ciclo de verificação.
- Armazene segredos em cofres e proíba alterações manuais fora do fluxo (evita *drift*).

## Erros comuns
> [!warning] Cuidado
> - Versionar segredos ou o arquivo de estado em repositório público.
> - Achar que "tem NETCONF" significa o mesmo modelo em todos os fabricantes (os modelos variam).
> - `terraform apply` sem ler o `plan`.
> - Mudanças manuais no equipamento que o código não conhece.

## Referências para aprofundar
- RFC 6241 (NETCONF), RFC 7950 (YANG), RFC 8040 (RESTCONF); openconfig.net; documentação do Terraform.
- Morris, *Infrastructure as Code* (O'Reilly).

## Veja também
[[Automacao de redes]] · [[SSH e Telnet]] · [[Redes em nuvem]] · [[Gestao de mudancas]] · [[_MOC - Redes Modernas]]

