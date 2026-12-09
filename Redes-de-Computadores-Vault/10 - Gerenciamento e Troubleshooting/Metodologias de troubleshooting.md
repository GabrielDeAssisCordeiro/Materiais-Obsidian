---
titulo: "Metodologias de troubleshooting"
aliases:
  - "Troubleshooting"
  - "Top-down"
  - "Bottom-up"
  - "Divide e conquista"
  - "Diagnóstico de redes"
tags:
  - "redesdecomputadores"
  - "troubleshooting"
tipo: "conceito"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[ping e traceroute]]"
  - "[[Comandos de interface e resolucao]]"
  - "[[Modelo OSI]]"
  - "[[_MOC - Gerenciamento e Troubleshooting]]"
---

# Metodologias de troubleshooting

## Resumo
**Troubleshooting** é o processo estruturado de encontrar e corrigir falhas. Quem trabalha de forma metódica resolve mais rápido e causa menos danos do que quem "testa de tudo um pouco". A maioria dos métodos usa o [[Modelo OSI]] como mapa: o problema está em alguma camada, e o trabalho é descobrir qual.

## Conceitos-chave
- **Top-down:** começa na **aplicação** (camada 7) e desce. Bom quando se suspeita de problema de software ou de um único serviço.
- **Bottom-up:** começa na **física** (camada 1) e sobe. Bom para falhas totais, instalações novas e suspeita de hardware ou cabo.
- **Divide e conquista:** começa em uma camada intermediária (por exemplo, a 3, com `ping`) e, conforme o resultado, vai para cima ou para baixo. Costuma ser o mais eficiente.
- **Seguir o caminho:** acompanha o fluxo do pacote salto a salto (`traceroute`, tabelas de rotas).
- **Comparação:** compara um item que funciona com um que não funciona (configuração, versão, cabo).
- **Substituição:** troca componentes suspeitos (cabo, transceptor, porta) para isolar o defeito.
- **Linha de base (*baseline*):** conhecer o comportamento normal da rede para reconhecer o anormal.

## Como funciona
Ciclo de resolução de problemas:

```mermaid
flowchart TD
  A[1. Definir o problema: quem, o quê, desde quando] --> B[2. Coletar informações]
  B --> C[3. Formular hipóteses]
  C --> D[4. Testar uma hipótese por vez]
  D --> E{Confirmou?}
  E -- Não --> C
  E -- Sim --> F[5. Corrigir com plano de retorno]
  F --> G[6. Verificar com o usuário]
  G --> H[7. Documentar e prevenir]
```

Perguntas iniciais: o que mudou? Afeta um usuário, um grupo ou todos? É contínuo ou intermitente? Funcionava antes? Há mensagem de erro?

| Sintoma | Camada provável | Primeira verificação |
|---|---|---|
| Link apagado, sem sinal | 1 (física) | Cabo, porta, transceptor, energia |
| Link sobe, mas sem comunicação local | 2 (enlace) | VLAN, tabela MAC, STP, duplex |
| Tem IP, mas não alcança outras redes | 3 (rede) | Gateway, rotas, máscara, ACL |
| Ping funciona, o serviço não | 4 (transporte) | Porta aberta, firewall, serviço rodando |
| Alcança o IP, mas não o nome | 7 (DNS) | `dig`/`nslookup`, servidores DNS |
| Aplicação lenta ou com erro | 7 | Logs, certificado, banco de dados |

## Exemplo prático
> [!example] "Não consigo abrir o site" (divide e conquista)
> 1. `ping 127.0.0.1`: pilha TCP/IP local OK.
> 2. `ping <gateway>`: falhou → problema local (camadas 1 e 2 ou configuração de IP). Se funcionou, continue.
> 3. `ping 8.8.8.8`: funcionou → a rede e o roteamento estão OK.
> 4. `ping www.exemplo.com`: falhou → **DNS**.
> 5. `dig @8.8.8.8 www.exemplo.com`: resolve → o servidor DNS configurado no cliente é o problema.
> 6. Corrige-se o DNS no DHCP, valida-se com o usuário e registra-se a causa.

```bash
ping -c 2 127.0.0.1 && ping -c 2 192.168.1.1 && ping -c 2 8.8.8.8 && dig www.exemplo.com +short
```

## Boas práticas
- **Altere uma coisa por vez** e anote cada teste e seu resultado.
- Reproduza o problema antes de mexer; faça backup da configuração.
- Comece pelo mais simples e mais provável (cabo, porta, configuração recente).
- Use **gestão de mudanças** para correlacionar falhas com alterações ([[Gestao de mudancas]]).
- Escale quando necessário, com dados coletados (horário, capturas, logs).

## Erros comuns
> [!warning] Cuidado
> - Mudar várias configurações ao mesmo tempo: não se sabe o que resolveu (nem o que quebrou).
> - Partir direto para "reiniciar tudo" e perder evidências.
> - Ignorar o óbvio (cabo solto, VLAN errada, DNS).
> - Não documentar a solução e repetir o diagnóstico na próxima ocorrência.

## Referências para aprofundar
- Cisco Press, *CCNA Official Cert Guide* (capítulos de troubleshooting); Odom.
- ITIL (gestão de incidentes e problemas).

## Veja também
[[ping e traceroute]] · [[Comandos de interface e resolucao]] · [[Wireshark e tcpdump]] · [[Modelo OSI]] · [[_MOC - Gerenciamento e Troubleshooting]]

