---
titulo: "Documentação de rede"
aliases:
  - "Documentação"
  - "Diagramas de rede"
  - "IPAM"
  - "Inventário"
  - "Runbook"
tags:
  - "redesdecomputadores"
  - "gerenciamento"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Subnetting e VLSM]]"
  - "[[Topologias de rede]]"
  - "[[Gestao de mudancas]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Documentação de rede

## Resumo
Uma rede sem documentação depende da memória de quem a construiu. A **documentação de rede** registra a topologia, os endereços, as configurações e os procedimentos, para que qualquer integrante da equipe consiga operar, diagnosticar e evoluir o ambiente. Documentação desatualizada é pior que nenhuma: gera decisões erradas.

## Conceitos-chave
- **Diagramas:** físico (cabos, racks, portas), lógico L2 (VLANs, trunks, STP), lógico L3 (sub-redes, roteamento) e de serviços/aplicações. Cada um responde a perguntas diferentes.
- **IPAM (IP Address Management):** controle de sub-redes, endereços, VLANs, DNS/DHCP (phpIPAM, NetBox, Infoblox).
- **Inventário/CMDB:** equipamentos, modelo, número de série, versão de firmware, localização, garantia, contatos.
- **Convenção de nomes:** padrão previsível, como `<local>-<função>-<tipo><nº>` (`sp-core-sw01`, `rj-borda-rt02`).
- **Backup de configurações:** cópias versionadas (Oxidized, RANCID, Git) para recuperação e auditoria de mudanças.
- **Runbooks e procedimentos:** passo a passo para tarefas e incidentes recorrentes.
- **As-built:** documentação do que foi **realmente** instalado.
- **Etiquetagem:** identificação de cabos, patch panels e portas.
- **Documentação como código:** diagramas em Mermaid/draw.io e arquivos em Git.

## Como funciona
Conteúdo mínimo por nível:

| Item | Informações essenciais |
|---|---|
| Plano de endereçamento | Sub-redes, máscara, gateway, VLAN, finalidade, responsável |
| Tabela de VLANs | ID, nome, sub-rede, portas/trunks |
| Equipamentos | Nome, função, modelo, serial, IP de gerência, firmware, local |
| Interconexões | Porta A ↔ porta B, tipo de cabo, comprimento, circuito da operadora |
| Serviços | DNS, DHCP, NTP, AAA, VPN: onde estão e quem cuida |
| Contatos | Equipe, fornecedores e operadoras (contratos e SLAs) |

```mermaid
graph TD
  INT((Internet)) --- FW[sp-borda-fw01]
  FW --- CORE[sp-core-sw01]
  CORE --- A1[sp-acc-sw01 VLAN 10, 20]
  CORE --- A2[sp-acc-sw02 VLAN 10, 30]
  CORE --- SRV[Servidores VLAN 100]
```

Plano de endereçamento (exemplo):

| VLAN | Nome | Sub-rede | Gateway | Finalidade |
|---|---|---|---|---|
| 10 | USUARIOS | 192.168.10.0/24 | .1 | Estações |
| 20 | VOZ | 192.168.20.0/24 | .1 | Telefones IP |
| 30 | CONVIDADOS | 192.168.30.0/24 | .1 | Wi-Fi visitantes |
| 100 | SERVIDORES | 10.0.100.0/24 | .1 | Servidores |
| 99 | GERENCIA | 10.0.99.0/26 | .1 | Gerência dos equipamentos |

## Exemplo prático
> [!example] Backup automático com Git
> Ferramentas como o **Oxidized** conectam por SSH, copiam `show running-config` periodicamente e fazem *commit* em um repositório Git. A cada mudança, `git diff` mostra **o que, quando e (com AAA) quem** alterou, e permite voltar a uma versão anterior.

```bash
# Verificação de consistência do IPAM com o plano (conferência do /24 -> hosts)
python3 -c "import ipaddress; n=ipaddress.ip_network('10.0.99.0/26'); print(n.num_addresses-2, 'hosts em', n)"
git log --oneline -- configs/sp-core-sw01.cfg        # histórico de mudanças do equipamento
```

## Boas práticas
- **Atualize a documentação no mesmo momento da mudança** (faça parte do processo de [[Gestao de mudancas]]).
- Centralize em local único, versionado e com controle de acesso (a documentação é sensível).
- Automatize o que puder (descoberta, inventário, backups, diagramas gerados a partir de dados).
- Padronize nomes, rótulos e modelos de documentos.
- Revise periodicamente (trimestral) e valide contra o ambiente real.

## Erros comuns
> [!warning] Cuidado
> - Diagrama "bonito" e desatualizado.
> - Documentação só na cabeça de uma pessoa ("fator ônibus" = 1).
> - Senhas em planilhas ou diagramas: use cofre de senhas.
> - Guardar documentos em local acessível a qualquer um: revelam a topologia e os pontos fracos.

## Referências para aprofundar
- NetBox (netbox.dev), phpIPAM, Oxidized; ANSI/TIA-606 (administração de cabeamento).
- ITIL (gestão de configuração).

## Veja também
[[Subnetting e VLSM]] · [[Topologias de rede]] · [[Gestao de mudancas]] · [[FCAPS e gerenciamento de redes]] · [[_MOC - Gerenciamento e Troubleshooting]]

