---
titulo: "Segurança Wi-Fi: WEP, WPA, WPA2 e WPA3"
aliases:
  - "WEP"
  - "WPA"
  - "WPA2"
  - "WPA3"
  - "SAE"
  - "802.11i"
  - "PMF"
tags:
  - "redesdecomputadores"
  - "wireless"
tipo: "protocolo"
nivel: "intermediario"
criado: "2026-11-19"
relacionados:
  - "[[SSID BSS e ESS]]"
  - "[[Padroes IEEE 802.11]]"
  - "[[Roaming e planejamento de cobertura]]"
  - "[[_MOC - Redes Sem Fio e Moveis]]"
---

# Segurança Wi-Fi: WEP, WPA, WPA2 e WPA3

## Resumo
Como o rádio é um meio **aberto**, qualquer pessoa dentro do alcance pode capturar os quadros. A segurança do Wi-Fi depende de **autenticação** (quem pode entrar) e **criptografia** (proteger os dados no ar). A evolução vai do **WEP** (quebrado) ao **WPA3**, passando por WPA e WPA2.

## Conceitos-chave
- **WEP (1997):** cifra RC4 com IV de 24 bits e chaves estáticas; **totalmente quebrado**. Nunca usar.
- **WPA (2003):** solução transitória; usa **TKIP** (RC4 com chave por pacote). Obsoleto.
- **WPA2 (2004, 802.11i):** criptografia **AES-CCMP**. Modos: **Personal (PSK)**, com senha compartilhada, e **Enterprise** (802.1X/EAP com servidor RADIUS).
- **WPA3 (2018):** **SAE** (*Simultaneous Authentication of Equals*) substitui o PSK, protegendo contra ataques de dicionário offline e fornecendo *forward secrecy*; **PMF** (*Protected Management Frames*) obrigatório; modo Enterprise de 192 bits; **OWE (Enhanced Open)** cifra redes abertas sem senha.
- **PMK, PTK, GTK:** chaves mestre, de sessão por cliente e de grupo (broadcast/multicast).
- **Handshake de 4 vias:** deriva as chaves de sessão a partir da PMK sem transmiti-la.
- **EAP:** framework de autenticação do Enterprise (EAP-TLS com certificados; PEAP e EAP-TTLS com senha dentro de túnel TLS).

## Como funciona
```mermaid
sequenceDiagram
    participant S as Cliente
    participant A as AP
    participant R as RADIUS
    Note over S,A: Associação concluída
    alt WPA2/WPA3-Personal
        S->>A: SAE ou PSK: deriva a PMK
    else Enterprise
        S->>A: EAPOL / EAP
        A->>R: Access-Request (EAP)
        R-->>A: Access-Accept + chave mestre
    end
    A->>S: 4-way handshake: msgs 1 a 4 (ANonce, SNonce, MIC, GTK)
    Note over S,A: Dados cifrados com AES-CCMP ou GCMP
```

| Protocolo | Cifra | Autenticação | Situação |
|---|---|---|---|
| WEP | RC4 (IV 24 bits) | Chave estática | Quebrado |
| WPA | TKIP (RC4) | PSK ou 802.1X | Obsoleto |
| WPA2 | AES-CCMP | PSK ou 802.1X | Aceitável (com senha forte e PMF) |
| WPA3 | AES-CCMP/GCMP-256 | SAE ou 802.1X | Recomendado |
| OWE | AES | Sem senha, com cifragem | Para redes abertas/visitantes |

**Entropia da senha:** uma senha de 12 caracteres aleatórios de um conjunto de 62 símbolos (letras e dígitos) tem 62¹² ≈ 3,2 × 10²¹ combinações (≈ 71 bits); uma de 8 caracteres só tem 62⁸ ≈ 2,2 × 10¹⁴ (≈ 48 bits), vulnerável a ataques de dicionário offline em WPA2-PSK.

## Exemplo prático
```text
# Trecho do hostapd.conf: WPA3/WPA2 em modo transição
ssid=Corp-Convidados
wpa=2
wpa_key_mgmt=SAE WPA-PSK
ieee80211w=1                 # PMF opcional (2 = obrigatório)
rsn_pairwise=CCMP
```
> [!example] Decisão
> Rede corporativa: **WPA3-Enterprise** (ou WPA2-Enterprise com PMF) com EAP-TLS, VLAN dinâmica por usuário. Visitantes: SSID isolado com portal cativo ou OWE. IoT antigo: SSID próprio em WPA2-PSK, VLAN restrita, ACLs de saída mínimas.

## Boas práticas
- Prefira **WPA3** (ou WPA2-AES) e desative WEP, TKIP e **WPS**.
- Use frases-senha longas (≥ 14 a 20 caracteres) e troque-as ao haver desligamentos.
- Em empresas, use 802.1X com certificados e segmentação por VLAN; habilite **PMF**.
- Monitore *rogue APs* e *evil twin* (APs falsos com o mesmo SSID) com o WIPS do controlador.
- Isole clientes de convidados (*client isolation*).

## Erros comuns
> [!warning] Cuidado
> - Manter WPA2-PSK com senha curta ou comum.
> - Compartilhar a mesma senha com todos por anos (impossível revogar o acesso de uma pessoa).
> - Habilitar modo "WPA/WPA2 mixed" com TKIP por compatibilidade, rebaixando toda a rede.
> - Confiar em ocultar SSID ou filtrar MAC como "segurança".

## Referências para aprofundar
- IEEE 802.11i, Wi-Fi Alliance (WPA3 Specification), RFC 3748 (EAP), RFC 5216 (EAP-TLS).
- NIST SP 800-153 (*Guidelines for Securing WLANs*).

## Veja também
[[SSID BSS e ESS]] · [[Padroes IEEE 802.11]] · [[Roaming e planejamento de cobertura]] · [[_MOC - Redes Sem Fio e Moveis]]

