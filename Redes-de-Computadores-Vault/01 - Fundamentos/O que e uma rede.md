---
titulo: "O que é uma rede"
aliases:
  - "Rede de computadores"
  - "O que é uma rede de computadores"
tags:
  - "redesdecomputadores"
  - "fundamentos"
tipo: "conceito"
nivel: "iniciante"
criado: "2026-11-19"
relacionados:
  - "[[Tipos de rede - PAN LAN MAN WAN]]"
  - "[[Topologias de rede]]"
  - "[[Comutacao de circuitos e de pacotes]]"
  - "[[_MOC - Fundamentos]]"
---

# O que é uma rede

## Resumo
Uma **rede de computadores** é um conjunto de dispositivos (hosts, switches, routers, impressoras, smartphones, sensores) interligados por meios de transmissão e que seguem regras comuns, os **protocolos**, para trocar dados e compartilhar recursos. Quando você abre uma página web, envia uma mensagem ou assiste a um vídeo, dezenas de equipamentos cooperam de forma coordenada para que bits saiam de um ponto e cheguem a outro.

## Conceitos-chave
- **Host (sistema final):** dispositivo que origina ou consome dados, como PC, servidor, celular ou câmera IP.
- **Dispositivo intermediário:** equipamento que encaminha dados sem ser origem nem destino: **switch** (comuta quadros dentro de uma rede local) e **router** (encaminha pacotes entre redes).
- **Meio de transmissão:** cabo de cobre, fibra óptica ou ondas de rádio. Veja [[Meios de transmissao]].
- **Protocolo:** conjunto de regras que define formato das mensagens, ordem de envio e ações esperadas (por exemplo, HTTP, TCP, IP, Ethernet).
- **Serviço:** o que a rede entrega ao usuário: web, e-mail, voz, arquivos.
- **Borda, acesso e núcleo:** a *borda* contém os hosts; a *rede de acesso* os conecta (Wi-Fi, fibra residencial, 4G/5G); o *núcleo* é a malha de routers de alta capacidade que interliga tudo.
- **Modelos de comunicação:** *cliente-servidor* (um servidor centraliza o serviço) e *peer-to-peer* (P2P; cada nó é cliente e servidor ao mesmo tempo).

## Como funciona
Toda comunicação em rede resolve quatro problemas: **endereçar** (quem é o destino?), **encaminhar** (por qual caminho?), **transmitir** (como representar bits no meio físico?) e **controlar** (como lidar com erros, congestionamento e ordem?). Para dividir essa complexidade, as redes usam **camadas**: cada camada presta um serviço à superior e usa o da inferior. Isso é detalhado em [[Encapsulamento - visao geral]].

```mermaid
graph LR
    PC[Notebook] -- Wi-Fi --> AP[Ponto de acesso]
    AP --- SW[Switch]
    SW --- R1[Router de borda]
    R1 -- ISP --> NUC((Núcleo da Internet))
    NUC --> R2[Router do provedor do servidor]
    R2 --> SRV[Servidor web]
```

No exemplo, o notebook (host) se conecta por Wi-Fi ao ponto de acesso, o switch encaminha quadros localmente, o router de borda envia pacotes ao provedor, e o núcleo da Internet leva os dados até o servidor. Cada salto usa a tecnologia adequada ao seu trecho, mas todos falam **IP** na camada de rede, o que permite a interoperação.

Uma forma útil de classificar redes é pelo **alcance** ([[Tipos de rede - PAN LAN MAN WAN]]), pelo **arranjo físico** ([[Topologias de rede]]) e pela **técnica de comutação** ([[Comutacao de circuitos e de pacotes]]).

## Exemplo prático
> [!example] Rede doméstica
> Em casa, o roteador do provedor faz vários papéis em um só aparelho: *router* (liga a rede local à Internet), *switch* (as portas LAN), *ponto de acesso Wi-Fi* e *servidor DHCP* (entrega endereços IP aos dispositivos). Se três dispositivos estão ligados, cada um recebe algo como `192.168.0.x` e todos compartilham o único endereço público do provedor.

## Boas práticas
- Pense sempre em **camadas** ao diagnosticar: do cabo (física) até a aplicação.
- Documente a topologia e os endereços desde o início.
- Prefira padrões abertos (IEEE, IETF) para evitar dependência de fornecedor.

## Erros comuns
> [!warning] Confusões frequentes
> - **Internet ≠ Web:** a Web é um serviço (HTTP) que roda sobre a Internet.
> - **Switch ≠ router:** o switch trabalha com endereços MAC dentro da rede; o router liga redes diferentes usando endereços IP.
> - Chamar de "rede" qualquer conexão: dois dispositivos ligados por cabo cruzado já são uma rede, mas pequena demais para exigir roteamento.

> [!question] Para refletir
> O que muda quando o servidor passa a ficar na nuvem em vez de na sala ao lado? Pense em latência, disponibilidade e segurança.

## Referências para aprofundar
- Kurose & Ross, cap. 1 (Redes de computadores e a Internet).
- Tanenbaum & Wetherall, cap. 1 (Introdução).

## Veja também
[[Tipos de rede - PAN LAN MAN WAN]] · [[Topologias de rede]] · [[Historia e evolucao da Internet]] · [[Desempenho de redes]] · [[_MOC - Fundamentos]]

