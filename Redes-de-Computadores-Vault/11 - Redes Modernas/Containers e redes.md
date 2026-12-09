---
titulo: "Containers e redes: Docker e Kubernetes CNI"
aliases:
  - "Docker networking"
  - "Kubernetes"
  - "CNI"
  - "Calico"
  - "Cilium"
  - "NetworkPolicy"
  - "kube-proxy"
tags:
  - "redesdecomputadores"
  - "virtualizacao"
tipo: "conceito"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[Virtualizacao de redes]]"
  - "[[NAT e PAT e enderecos privados]]"
  - "[[Segmentacao e Zero Trust]]"
  - "[[_MOC - Redes Modernas]]"
---

# Containers e redes: Docker e Kubernetes CNI

## Resumo
Containers compartilham o kernel do host e usam **network namespaces** para ter pilhas de rede isoladas (ver [[Virtualizacao de redes]]). O **Docker** oferece modos de rede simples para um único host; o **Kubernetes** impõe um modelo de rede para clusters e delega a implementação a plugins **CNI** (*Container Network Interface*), como Calico, Cilium e Flannel.

## Conceitos-chave
- **Docker bridge (`docker0`, 172.17.0.0/16):** rede padrão; cada container recebe um IP privado e sai para a Internet por **NAT** (iptables/nftables).
- **Redes definidas pelo usuário:** `docker network create`; oferecem **DNS interno** (resolução por nome do container).
- **Publicação de portas (`-p 8080:80`):** o host faz **DNAT** da porta 8080 para a 80 do container.
- **Outros modos:** `host` (usa a pilha do host), `none`, `macvlan` (o container aparece na LAN com MAC próprio) e `overlay` (multi-host).
- **Modelo do Kubernetes:** cada **Pod** tem **um IP próprio**; todos os pods se comunicam **sem NAT** entre si, em qualquer nó.
- **CNI:** plugin que configura a rede do pod: **Flannel** (overlay simples, VXLAN), **Calico** (roteamento BGP e políticas), **Cilium** (eBPF, observabilidade e segurança), **Weave**.
- **Service:** IP virtual estável para um conjunto de pods: **ClusterIP** (interno), **NodePort** (porta em cada nó), **LoadBalancer** (balanceador externo da nuvem). Implementado pelo **kube-proxy** (iptables/IPVS) ou por eBPF.
- **Ingress / Gateway API:** roteamento HTTP/HTTPS (L7) para os serviços.
- **CoreDNS:** DNS do cluster (`servico.namespace.svc.cluster.local`).
- **NetworkPolicy:** firewall entre pods; sem política, **tudo é permitido**.

## Como funciona
```mermaid
graph TD
  C((Cliente)) --> LB[Load balancer / Ingress]
  LB --> SVC["Service web: ClusterIP 10.96.12.5"]
  SVC --> P1["Pod web-1 10.244.1.4 (nó A)"]
  SVC --> P2["Pod web-2 10.244.2.7 (nó B)"]
  P1 --> DB["Service db: ClusterIP"]
  DB --> P3["Pod db-0 10.244.2.9"]
```

| Elemento | Faixa/valor típico | Função |
|---|---|---|
| CIDR dos Pods | 10.244.0.0/16 (Flannel) | Um IP por Pod |
| CIDR dos Services | 10.96.0.0/12 | IPs virtuais de serviços |
| Porta NodePort | 30000 a 32767 | Exposição em cada nó |
| DNS | `nome.ns.svc.cluster.local` | Descoberta de serviços |

Entre nós, o CNI usa **overlay** (VXLAN, encapsulamento que reduz o MTU em 50 bytes) ou **roteamento nativo** (BGP, sem encapsulamento).

## Exemplo prático
```bash
docker network create --driver bridge rede-app
docker run -d --name db --network rede-app postgres:16
docker run -d --name web --network rede-app -p 8080:80 nginx
docker exec web getent hosts db          # resolve "db" pelo DNS interno
docker network inspect rede-app          # sub-rede e IPs dos containers
```
```yaml
# Kubernetes: política "default deny" + permitir web → db na porta 5432
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: default-deny, namespace: prod }
spec:
  podSelector: {}
  policyTypes: [Ingress]
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: web-para-db, namespace: prod }
spec:
  podSelector: { matchLabels: { app: db } }
  ingress:
    - from: [ { podSelector: { matchLabels: { app: web } } } ]
      ports: [ { protocol: TCP, port: 5432 } ]
```
```bash
kubectl get pods -o wide             # IPs e nós dos pods
kubectl get svc                      # serviços e ClusterIPs
kubectl exec -it web-1 -- nslookup db.prod.svc.cluster.local
```
> [!example] Defesa em profundidade
> A primeira política nega **todo** tráfego de entrada no namespace `prod`; a segunda abre apenas "web → db:5432". Um pod comprometido em outro serviço não alcança o banco.

## Boas práticas
- Aplique **NetworkPolicy** com *default deny* e libere por necessidade (segmentação leste-oeste).
- Escolha o CNI pelos requisitos (políticas, desempenho, observabilidade, BGP).
- Planeje os CIDRs de Pods e Services **sem sobreposição** com as redes da empresa e da nuvem.
- Fixe os limites de MTU considerando o overlay.
- Use **Ingress com TLS** e *service mesh* (Istio, Linkerd) quando precisar de mTLS e observabilidade.

## Erros comuns
> [!warning] Cuidado
> - Publicar portas de containers de bancos de dados para `0.0.0.0` sem firewall.
> - Cluster sem NetworkPolicy: qualquer pod alcança qualquer pod.
> - Sobreposição entre o CIDR de pods e o das redes internas, quebrando o roteamento.
> - Esperar que IPs de pods sejam estáveis (podem mudar; use Services e DNS).

## Referências para aprofundar
- Documentação do Docker (*Networking*), Kubernetes (*Cluster Networking*, *Network Policies*), Calico e Cilium.
- Specification CNI (github.com/containernetworking/cni).

## Veja também
[[Virtualizacao de redes]] · [[NAT e PAT e enderecos privados]] · [[Segmentacao e Zero Trust]] · [[Proxies e load balancers]] · [[_MOC - Redes Modernas]]

