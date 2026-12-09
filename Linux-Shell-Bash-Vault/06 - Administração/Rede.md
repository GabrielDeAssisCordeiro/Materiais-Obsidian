---
titulo: "Rede"
aliases: []
tags:
  - "linuxshellbash"
  - "administracao"
  - "rede"
tipo: "conceito"
nivel: "intermediario"
relacionados:
  - "[[SSH scp e rsync]]"
  - "[[Logs do sistema]]"
  - "[[MOC 06 - Administração]]"
  - "[[Gerenciadores de pacotes]]"
  - "[[Segurança em scripts]]"
  - "[[ip]]"
  - "[[ss]]"
---

# Rede

## Objetivo
Diagnosticar e inspecionar a rede com `ip`, `ss`, `ping`, `curl`, `dig` e ferramentas relacionadas.

## Conceito
Para investigar problemas, siga as camadas, de baixo para cima:

1. **Interface e endereço:** a placa está ativa e tem IP? (`ip addr`)
2. **Rota:** existe caminho até o destino/gateway? (`ip route`)
3. **Conectividade:** o destino responde? (`ping`, `traceroute`)
4. **Nomes (DNS):** o nome resolve? (`dig`, `getent hosts`)
5. **Porta/serviço:** a porta está aberta e o serviço responde? (`ss`, `curl`, `nc`)

`ip` e `ss` (pacote **iproute2**) substituem as ferramentas antigas `ifconfig`, `route` e `netstat` (pacote **net-tools**, obsoleto e muitas vezes não instalado).

| Antigo | Atual |
|---|---|
| `ifconfig` | `ip addr`, `ip link` |
| `route -n` | `ip route` |
| `netstat -tulpn` | `ss -tulpn` |
| `arp -a` | `ip neigh` |

## Sintaxe / Exemplos comentados

### Interfaces, endereços e rotas
```bash
ip -br addr                    # resumo: interface, estado e IPs (-br = brief)
ip addr show                   # detalhado
ip -4 addr                     # só IPv4
ip link                        # estado das interfaces (UP/DOWN, MAC)
ip route                       # tabela de rotas
ip route get 8.8.8.8           # por onde sairia o tráfego para esse destino
ip neigh                       # vizinhos (cache ARP/NDP)
hostname -I                    # IPs da máquina (GNU/Linux)
hostnamectl                    # nome e dados do sistema (systemd)
```
Alterações (`ip addr add`, `ip link set eth0 down`, `ip route add`) são **temporárias** e exigem privilégios. A configuração persistente é feita por NetworkManager (`nmcli`), systemd-networkd, Netplan (Ubuntu) ou arquivos da distribuição; uma configuração errada pode derrubar o acesso remoto, então teste com console local disponível.

### Conexões e portas (ss)
```bash
ss -tuln                       # portas em escuta: TCP (t), UDP (u), listening (l), numérico (n)
sudo ss -tulpn                 # com o processo dono (p exige root para ver todos)
ss -tn state established       # conexões TCP estabelecidas
ss -tn dst :443                # conexões para a porta 443
ss -s                          # estatísticas gerais
ss -tulpn | grep ':22'         # alguém escutando na porta 22?
```

### Testes de conectividade
```bash
ping -c 4 1.1.1.1              # 4 pacotes ICMP (testa o caminho por IP)
ping -c 4 exemplo.com          # testa também a resolução de nomes
traceroute exemplo.com         # saltos até o destino (pacote traceroute)
tracepath exemplo.com          # alternativa sem privilégios (iputils)
mtr -rwc 10 exemplo.com        # ping + traceroute combinados (pacote mtr)
```
Muitos firewalls bloqueiam ICMP: falha no `ping` **não** prova que o host está fora.

### DNS
```bash
dig exemplo.com                # consulta completa
dig +short exemplo.com         # só a resposta
dig +short MX exemplo.com      # registros MX
dig +short AAAA exemplo.com    # IPv6
dig @1.1.1.1 exemplo.com       # usando um servidor DNS específico
dig -x 8.8.8.8 +short          # DNS reverso
nslookup exemplo.com           # alternativa
getent hosts exemplo.com       # resolução como o sistema faz (considera /etc/hosts e nsswitch)
resolvectl status              # configuração DNS em sistemas com systemd-resolved
cat /etc/resolv.conf           # resolvedores (pode ser gerenciado automaticamente)
cat /etc/hosts                 # mapeamentos locais
```
`dig` pertence ao pacote `dnsutils` (Debian/Ubuntu) ou `bind-utils` (Fedora/RHEL); veja [[Gerenciadores de pacotes]].

### curl
```bash
curl https://exemplo.com                       # corpo da resposta
curl -I https://exemplo.com                    # só cabeçalhos (requisição HEAD)
curl -sS https://exemplo.com                   # silencioso, mas mostra erros
curl -fsSL https://exemplo.com -o pagina.html  # -f falha em HTTP >= 400, -L segue redirecionamentos, -o salva
curl -o /dev/null -sS -w '%{http_code} %{time_total}s\n' https://exemplo.com   # código HTTP e tempo
curl -H 'Accept: application/json' https://exemplo.com/api
curl -X POST -d 'nome=ana' https://exemplo.com/form
curl -X POST -H 'Content-Type: application/json' -d '{"nome":"ana"}' https://exemplo.com/api
curl --max-time 10 --retry 3 https://exemplo.com    # limites de tempo e tentativas
curl -v https://exemplo.com 2>&1 | head -n 20       # depuração (handshake TLS, cabeçalhos)
wget -c https://exemplo.com/arquivo.iso             # download com retomada (alternativa)
```
Use sempre `-f` em scripts para que erros HTTP resultem em código de saída ≠ 0, e `https://` com verificação de certificado ativa (não use `-k`/`--insecure` em produção).

### Portas e serviços (nc)
```bash
nc -zv exemplo.com 443         # testa se a porta está aberta (netcat; -z: só testa, -v: verboso)
timeout 3 bash -c '</dev/tcp/exemplo.com/443' && echo "porta aberta" || echo "fechada"   # sem nc (Bash)
```
`/dev/tcp` é um recurso do Bash (não é um arquivo real) e não existe no POSIX `sh`.

### Rede em scripts
```bash
# Esperar um serviço ficar disponível
espera_porta() {
  local host=$1 porta=$2 tentativas=${3:-30}
  local i
  for ((i = 1; i <= tentativas; i++)); do
    if timeout 2 bash -c "</dev/tcp/$host/$porta" 2>/dev/null; then
      return 0
    fi
    sleep 1
  done
  return 1
}

# IP principal (saída da rota padrão)
ip -4 route get 1.1.1.1 | awk '{for (i=1;i<=NF;i++) if ($i=="src") print $(i+1)}'
```

### Firewall (visão geral)
```bash
sudo nft list ruleset          # nftables (padrão moderno)
sudo ufw status                # Ubuntu/Debian (frontend simples)
sudo firewall-cmd --list-all   # Fedora/RHEL (firewalld)
```
Alterar regras remotamente pode bloquear seu próprio acesso (inclusive SSH); aplique com cautela.

> [!example] Roteiro de diagnóstico "não abre o site"
> ```bash
> ip -br addr                               # 1. tenho IP?
> ip route | head -n 1                      # 2. tenho rota padrão?
> ping -c 2 "$(ip route | awk '/default/ {print $3; exit}')"   # 3. alcanço o gateway?
> ping -c 2 1.1.1.1                         # 4. alcanço a internet por IP?
> dig +short exemplo.com                    # 5. o DNS resolve?
> curl -sS -o /dev/null -w '%{http_code}\n' https://exemplo.com   # 6. o serviço responde?
> ```

## Armadilhas comuns
- **Usar `ifconfig`/`netstat`:** podem não existir; prefira `ip` e `ss`.
- **Concluir "sem internet" porque o `ping` falhou:** ICMP pode estar bloqueado.
- **Testar por nome quando o problema é DNS** (ou por IP quando o problema é só DNS): separe os dois testes.
- **`dig` ≠ resolução do sistema:** `dig` consulta o DNS diretamente; aplicações usam `nsswitch` (`/etc/hosts`, mDNS…); compare com `getent hosts`.
- **`curl` sem `-f` em scripts:** respostas 404/500 retornam código 0.
- **`curl | bash`** executa código remoto sem verificação (veja [[Segurança em scripts]]).
- **Editar `/etc/resolv.conf` à mão** em sistemas que o gerenciam (será sobrescrito).
- **IPv4 × IPv6:** um serviço pode escutar apenas em um deles (`ss -tuln` mostra `0.0.0.0` × `[::]`).
- **Escutar em `127.0.0.1`** significa acessível apenas localmente.

## Exercícios

1. Qual comando mostra todas as portas TCP em escuta e o processo responsável?
2. Como obter apenas o código HTTP de uma URL?
3. Qual é a diferença entre `dig` e `getent hosts`?
4. Como descobrir por qual interface e gateway o tráfego para `8.8.8.8` sairia?

> [!tip]- Gabarito
> 1. `sudo ss -tlpn`.
> 2. `curl -o /dev/null -sS -w '%{http_code}\n' URL`.
> 3. `dig` consulta servidores DNS diretamente; `getent hosts` usa a resolução do sistema (inclui `/etc/hosts`, nsswitch).
> 4. `ip route get 8.8.8.8`.

## Veja também
- [[SSH scp e rsync]]
- [[Logs do sistema]]
- [[Gerenciadores de pacotes]]
- [[Segurança em scripts]]
- [[MOC 06 - Administração]]
- [[ip]]
- [[ss]]
