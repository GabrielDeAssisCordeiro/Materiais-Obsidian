---
titulo: "TLS, certificados e PKI"
aliases:
  - "TLS"
  - "Certificados digitais"
  - "PKI"
  - "X.509"
  - "CA"
  - "mTLS"
tags:
  - "redesdecomputadores"
  - "seguranca"
tipo: "protocolo"
nivel: "avancado"
criado: "2026-11-19"
relacionados:
  - "[[HTTPS]]"
  - "[[VPN IPsec SSL e WireGuard]]"
  - "[[802.1X e RADIUS]]"
  - "[[_MOC - Seguranca de Redes]]"
---

# TLS, certificados e PKI

## Resumo
O **TLS** (*Transport Layer Security*, sucessor do SSL) protege a comunicação entre aplicações com **criptografia**, **integridade** e **autenticação**, e é a base do HTTPS, do e-mail seguro, de VPNs TLS e do QUIC. A **PKI** (*Public Key Infrastructure*) é o conjunto de entidades, políticas e certificados X.509 que permite **confiar** nas chaves públicas.

## Conceitos-chave
- **Criptografia assimétrica:** par de chaves (pública e privada). Usada na autenticação e na troca de chaves.
- **Criptografia simétrica:** uma chave compartilhada (AES-GCM, ChaCha20-Poly1305), rápida, para os dados.
- **Hash e assinatura digital:** garantem integridade e autenticidade (SHA-256, ECDSA, RSA).
- **Certificado X.509:** vincula uma **chave pública** a uma identidade (nome DNS) e é assinado por uma **CA**. Campos: *Subject*, *Issuer*, **SAN** (nomes alternativos), validade, chave pública, usos permitidos, assinatura.
- **CA raiz e intermediárias:** as raízes ficam nos repositórios de confiança do SO/navegador; as intermediárias emitem os certificados finais (protegem a raiz).
- **Revogação:** **CRL** e **OCSP** informam certificados invalidados; *OCSP stapling* reduz a latência.
- **Transparência de certificados (CT):** logs públicos para detectar emissões indevidas.
- **TLS 1.3 (RFC 8446):** handshake de 1 RTT, só cifras modernas, sigilo futuro obrigatório (ECDHE). Conjuntos: `TLS_AES_128_GCM_SHA256`, `TLS_AES_256_GCM_SHA384`, `TLS_CHACHA20_POLY1305_SHA256`.
- **mTLS (autenticação mútua):** cliente e servidor apresentam certificados (microsserviços, APIs, EAP-TLS).
- **ICP-Brasil:** infraestrutura de chaves públicas oficial brasileira (certificados com validade jurídica).

## Como funciona
```mermaid
graph TD
  R["CA raiz (offline, no repositório de confiança)"] --> I["CA intermediária"]
  I --> L["Certificado do servidor: exemplo.com"]
  C[Cliente] -- valida a cadeia --> L
```

O cliente valida: (1) assinaturas até uma raiz confiável; (2) validade (datas); (3) correspondência do nome (SAN); (4) uso permitido; (5) revogação. Em seguida, comprova a posse da chave privada e deriva as chaves simétricas com ECDHE.

| Item | Função | Exemplo |
|---|---|---|
| Chave privada | Assina; nunca sai do servidor | `srv.key` |
| CSR | Pedido de certificado, com a chave pública e o nome | `srv.csr` |
| Certificado | Chave pública assinada pela CA | `srv.crt` |
| Cadeia (fullchain) | Certificado do servidor + intermediárias | `fullchain.pem` |

## Exemplo prático
```bash
# 1) Gerar chave e CSR
openssl req -new -newkey rsa:2048 -nodes -keyout srv.key -out srv.csr -subj "/CN=intranet.exemplo.local"

# 2) CA privada de laboratório: criar e assinar
openssl req -x509 -newkey rsa:4096 -nodes -keyout ca.key -out ca.crt -days 365 -subj "/CN=CA Laboratorio"
openssl x509 -req -in srv.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out srv.crt -days 90

# 3) Inspecionar e verificar
openssl x509 -in srv.crt -noout -subject -issuer -dates -ext subjectAltName
openssl verify -CAfile ca.crt srv.crt
openssl s_client -connect intranet.exemplo.local:443 -servername intranet.exemplo.local
```
> [!example] Cadeia incompleta
> O site abre no computador, mas falha em um aplicativo móvel com "unable to verify the first certificate". Causa: o servidor enviou só o certificado final, sem a **intermediária**. Solução: configurar o *fullchain*.

## Boas práticas
- Automatize emissão e renovação (**ACME**), com certificados de vida curta (90 dias ou menos) e alertas de expiração.
- Proteja as chaves privadas (permissões restritas, HSM para CAs) e mantenha CA raiz offline.
- Habilite apenas TLS 1.2+ (preferência pelo 1.3), com cifras modernas e HSTS.
- Use registros **CAA** no DNS para limitar quem pode emitir certificados do seu domínio.
- Valide certificados em clientes e APIs; **nunca** desative a verificação.

## Erros comuns
> [!warning] Cuidado
> - **Expiração** de certificado: causa frequente de indisponibilidade.
> - Nome do site não consta no SAN (o CN é ignorado pelos clientes modernos).
> - Reutilizar a mesma chave privada em vários servidores.
> - Confiar em CA privada instalando-a em dispositivos sem controle (amplia a superfície de risco).
> - Usar certificados autoassinados em produção sem gestão de confiança.

## Referências para aprofundar
- RFC 8446 (TLS 1.3), RFC 5280 (X.509/PKIX), RFC 6960 (OCSP), RFC 8555 (ACME), RFC 6962 (CT).
- Ristić, *Bulletproof TLS and PKI*; Mozilla SSL Configuration Generator.

## Veja também
[[HTTPS]] · [[VPN IPsec SSL e WireGuard]] · [[802.1X e RADIUS]] · [[DNS hierarquia e registros]] · [[_MOC - Seguranca de Redes]]

