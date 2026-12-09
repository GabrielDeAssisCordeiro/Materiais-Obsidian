---
titulo: "Redes em nuvem: VPC, sub-redes, security groups e peering"
aliases:
  - "VPC"
  - "Cloud networking"
  - "Security groups"
  - "VPC peering"
  - "Transit Gateway"
  - "VNet"
tags:
  - "redesdecomputadores"
  - "nuvem"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[IPv4 classes CIDR e mascaras]]"
  - "[[NAT e PAT e enderecos privados]]"
  - "[[Firewalls]]"
  - "[[_MOC - Redes Modernas]]"
---

# Redes em nuvem: VPC, sub-redes, security groups e peering

## Resumo
Os provedores de nuvem (AWS, Azure, Google Cloud, Oracle) entregam a rede como **serviço definido por software**. A unidade básica é a **VPC** (*Virtual Private Cloud*; na Azure, **VNet**): uma rede privada e isolada onde você define blocos de endereços, sub-redes, rotas e regras de segurança. Os conceitos são os mesmos de uma rede tradicional (CIDR, roteamento, NAT, firewall), mas configurados por API ou console.

## Conceitos-chave
- **VPC:** bloco CIDR privado (ex.: `10.0.0.0/16`), dentro de uma região.
- **Sub-rede:** divisão da VPC, vinculada a uma **zona de disponibilidade (AZ)**. **Pública:** tem rota para um **Internet Gateway**; **privada:** sem rota direta para a Internet.
- **Tabela de rotas:** define para onde vai o tráfego de cada sub-rede (`0.0.0.0/0 → igw-...` ou `→ nat-...`).
- **Internet Gateway (IGW):** porta de entrada/saída para a Internet. **NAT Gateway:** permite que instâncias em sub-redes privadas **iniciem** conexões para a Internet sem serem acessíveis de fora.
- **Security Group (SG):** firewall **stateful** no nível da interface/instância; só tem regras de **permissão**; negação implícita. Pode referenciar outros SGs.
- **Network ACL (NACL):** filtro **stateless** no nível da sub-rede; regras de **permitir e negar**, avaliadas em ordem numérica.
- **VPC Peering:** conecta duas VPCs; **não é transitivo** e exige blocos CIDR **sem sobreposição**.
- **Transit Gateway / Virtual WAN:** hub que interliga muitas VPCs e redes locais (modelo *hub-and-spoke*).
- **Conexão híbrida:** VPN site-to-site (IPsec) ou links dedicados (**Direct Connect**, **ExpressRoute**, **Interconnect**).
- **Endpoints privados:** acesso a serviços do provedor (ex.: S3) sem passar pela Internet.

## Como funciona
```mermaid
graph TD
  INT((Internet)) --- IGW[Internet Gateway]
  subgraph VPC 10.0.0.0/16
    subgraph AZ-a
      PUB1["Sub-rede pública 10.0.1.0/24: Load balancer, NAT GW"]
      PRI1["Sub-rede privada 10.0.11.0/24: Aplicação"]
    end
    subgraph AZ-b
      PUB2["Sub-rede pública 10.0.2.0/24"]
      PRI2["Sub-rede privada 10.0.12.0/24: Banco de dados"]
    end
  end
  IGW --- PUB1
  IGW --- PUB2
  PRI1 -->|saída via NAT| PUB1
  PRI1 --- PRI2
```

| Recurso | Nível | Estado | Regras |
|---|---|---|---|
| Security Group | Instância/interface | Stateful | Somente permitir |
| Network ACL | Sub-rede | Stateless | Permitir e negar, ordenadas |
| Route table | Sub-rede | — | Rotas por prefixo |

Na AWS, cada sub-rede **reserva 5 endereços** (rede, roteador da VPC, DNS, uso futuro e broadcast): uma sub-rede `/24` oferece 256 − 5 = **251** endereços utilizáveis.

## Exemplo prático
```bash
# AWS CLI (resumo): VPC com sub-rede pública e regra de SG
aws ec2 create-vpc --cidr-block 10.0.0.0/16
aws ec2 create-subnet --vpc-id vpc-0abc --cidr-block 10.0.1.0/24 --availability-zone sa-east-1a
aws ec2 create-internet-gateway
aws ec2 create-route --route-table-id rtb-0abc --destination-cidr-block 0.0.0.0/0 --gateway-id igw-0abc
aws ec2 authorize-security-group-ingress --group-id sg-0web --protocol tcp --port 443 --cidr 0.0.0.0/0
aws ec2 authorize-security-group-ingress --group-id sg-0db --protocol tcp --port 5432 --source-group sg-0app
```
> [!example] Três camadas com SGs
> **sg-web:** entrada 443 de qualquer origem. **sg-app:** entrada 8080 **somente de sg-web**. **sg-db:** entrada 5432 **somente de sg-app**. Se um servidor web for comprometido, ele **não** alcança o banco diretamente, porque o `sg-db` só aceita o `sg-app`. É a mesma ideia de [[DMZ]] e segmentação, aplicada por referência a grupos, não a IPs.

## Boas práticas
- Planeje os blocos CIDR **sem sobreposição** com as redes locais e outras VPCs (para peering e VPN).
- Distribua os recursos em **pelo menos duas AZs**; coloque bancos e aplicações em sub-redes **privadas**.
- Aplique **menor privilégio** nos SGs (evite `0.0.0.0/0` em portas administrativas).
- Use **IaC** (Terraform, CloudFormation) e registre os fluxos (VPC Flow Logs).
- Prefira endpoints privados e criptografia em trânsito.

## Erros comuns
> [!warning] Cuidado
> - Abrir SSH/RDP (22/3389) para `0.0.0.0/0`.
> - Sobrepor CIDRs e descobrir o problema só ao tentar o peering.
> - Esperar que o peering seja transitivo (A↔B e B↔C não implica A↔C).
> - Esquecer que NAT Gateway tem custo por hora e por GB.
> - Confundir NACL (stateless: exige regras de ida **e** volta) com SG (stateful).

## Referências para aprofundar
- Documentação AWS VPC, Azure Virtual Network e Google VPC.
- *AWS Well-Architected Framework*, pilar de segurança.

## Veja também
[[IPv4 classes CIDR e mascaras]] · [[NAT e PAT e enderecos privados]] · [[Firewalls]] · [[VPN IPsec SSL e WireGuard]] · [[_MOC - Redes Modernas]]

