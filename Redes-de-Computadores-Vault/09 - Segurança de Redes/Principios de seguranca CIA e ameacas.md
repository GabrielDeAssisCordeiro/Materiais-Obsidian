---
titulo: "Princípios de segurança: CIA e ameaças comuns"
aliases:
  - "CIA"
  - "Tríade CIA"
  - "Ameaças"
  - "Defesa em profundidade"
  - "Segurança da informação"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Firewalls]]"
  - "[[Segmentacao e Zero Trust]]"
  - "[[Hardening de dispositivos de rede]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# Princípios de segurança: CIA e ameaças comuns

## Resumo
A segurança de redes protege dados e serviços contra acesso indevido, alteração e indisponibilidade. O alicerce é a **tríade CIA**: **Confidencialidade**, **Integridade** e **Disponibilidade**. Esta nota apresenta os princípios, as principais ameaças em nível **conceitual** e a estratégia de **defesa em profundidade**. O foco do vault é defensivo: entender o risco para projetar controles.

## Conceitos-chave
- **Confidencialidade:** só quem tem autorização acessa a informação (criptografia, controle de acesso).
- **Integridade:** os dados não são alterados indevidamente (hash, assinatura digital, controle de mudanças).
- **Disponibilidade:** o serviço está acessível quando necessário (redundância, backup, mitigação de DoS).
- **Extensões:** **autenticação** (quem é), **autorização** (o que pode), **não repúdio** e **auditoria** (AAA: *Authentication, Authorization, Accounting*).
- **Risco = ameaça × vulnerabilidade × impacto.** Controles reduzem a probabilidade ou o impacto.
- **Tipos de controle:** **preventivo** (firewall, ACL), **detectivo** (IDS, logs), **corretivo** (restauração, patch) e **dissuasivo**.
- **Princípio do menor privilégio, segregação de funções e *default deny*.**
- **Frameworks:** NIST CSF, ISO/IEC 27001, CIS Controls; no Brasil, a **LGPD** (Lei 13.709/2018) para dados pessoais.

## Como funciona
Ameaças comuns, descritas de forma conceitual, e a defesa correspondente:

| Ameaça | Princípio violado | Ideia de defesa |
|---|---|---|
| Interceptação de tráfego (*sniffing*) | Confidencialidade | Criptografia (TLS, VPN, WPA3) |
| Falsificação de identidade (*spoofing*) | Autenticidade | Autenticação forte, DAI, filtros anti-spoofing |
| Homem no meio (MITM) | Confidencialidade e integridade | TLS com validação de certificados, 802.1X |
| Negação de serviço (DoS/DDoS) | Disponibilidade | Rate limiting, CDN/anti-DDoS, redundância |
| Malware e ransomware | Todas | Antimalware/EDR, segmentação, backups offline |
| Phishing e engenharia social | Confidencialidade | Treinamento, MFA, filtros de e-mail |
| Acesso indevido interno | Confidencialidade | Menor privilégio, logs, NAC |
| Configuração incorreta | Todas | Hardening, gestão de mudanças, auditoria |
| Reconhecimento/varredura | Confidencialidade | Firewall, IDS, minimizar exposição |

**Defesa em profundidade:** várias camadas de controle, de modo que a falha de uma não comprometa tudo.

```mermaid
graph TD
  A[Políticas, treinamento e governança] --> B[Perímetro: firewall, IPS, anti-DDoS]
  B --> C[Rede: segmentação, VLANs, ACLs, NAC]
  C --> D[Host: EDR, patch, hardening]
  D --> E[Aplicação: WAF, validação, autenticação]
  E --> F[Dados: criptografia, backup, DLP]
```

## Exemplo prático
> [!example] Matriz de risco simples
> Probabilidade (1 a 5) × Impacto (1 a 5):
> - Servidor de arquivos sem patch exposto: P = 4, I = 5 → risco **20** (crítico).
> - Switch de acesso com porta livre sem proteção: P = 3, I = 2 → risco **6** (moderado).
> - Falha do único link da Internet: P = 2, I = 4 → risco **8** (tratar com link redundante).
> A priorização pelo risco indica começar pelo servidor sem patch.

```bash
# Observação defensiva: o que está escutando no meu host?
ss -tulpn
# Auditoria de portas expostas (apenas em ativos próprios, com autorização)
nmap -sT -p- 192.168.1.10
```

## Boas práticas
- Faça **inventário** de ativos e classifique os dados.
- Aplique **menor privilégio**, MFA e segmentação.
- Registre e monitore (logs centralizados, NTP sincronizado) e teste os backups.
- Realize análises de risco periódicas e testes de intrusão **autorizados**.

## Erros comuns
> [!warning] Cuidado
> - Tratar segurança como produto, e não como processo.
> - Confiar só no perímetro: o atacante, ou um erro interno, ao passar pelo firewall encontra rede "plana".
> - Ignorar a disponibilidade: um controle que derruba o serviço é falha de segurança.
> - Varreduras ou testes sem autorização formal (podem configurar crime).

## Referências para aprofundar
- NIST SP 800-53 e CSF; ISO/IEC 27001; CIS Controls v8.
- Stallings, *Cryptography and Network Security*.

## Veja também
[[Firewalls]] · [[Segmentacao e Zero Trust]] · [[Hardening de dispositivos de rede]] · [[IDS e IPS]] · [[_MOC - Seguranca de Redes]]

