---
id: M11-L01
title: "Aula 01 — Conectividade híbrida: VPN site-to-site, AWS Direct Connect e Azure ExpressRoute"
public_title: "Módulo 11 — Aula 01 — Conectividade híbrida: VPN site-to-site, AWS Direct Connect e Azure ExpressRoute"
description: Como conectar o datacenter a uma ou mais nuvens com segurança — VPN IPsec site-to-site, links dedicados (AWS Direct Connect, Azure ExpressRoute, Google Cloud Interconnect), por que links privados não são cifrados por padrão, redundância, roteamento com BGP, endereçamento sem sobreposição e a conexão híbrida tratada como fronteira de confiança.
domain: hybrid-multicloud
tier: professional
status: published
prerequisites: [M00-L03, M05-L03, M09-L04]
objectives:
  - Comparar VPN site-to-site e links dedicados em segurança, disponibilidade, desempenho e prazo.
  - Garantir confidencialidade em links privados que não cifram por padrão.
  - Projetar redundância e roteamento que não ampliem o alcance entre ambientes.
  - Tratar a conexão híbrida como fronteira de confiança, com inspeção e segmentação.
minutes: 90
sources: [AWS-SITE-TO-SITE-VPN, AWS-DX-ENCRYPTION, AWS-DX-MACSEC, AZURE-EXPRESSROUTE, AZURE-ER-ENCRYPTION, GCP-CONNECTIVITY-CHOOSE, GCP-INTERCONNECT-MACSEC, AWS-INTERCONNECT, AWS-TRANSIT-GATEWAY, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-41-R1, AWS-NETWORK-FIREWALL, RFC-1918]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 01 — Conectividade híbrida: VPN site-to-site, AWS Direct Connect e Azure ExpressRoute { #conectividade-hibrida-vpn-site-to-site-aws-direct-connect-e-azure-expressroute }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">90 min · ID técnico: M11-L01</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A conexão entre o datacenter e as nuvens é o caminho por onde passam dados, administração, replicação e, em um incidente, o atacante. Três ideias guiam o desenho: **links privados não são automaticamente cifrados** — a AWS e a Microsoft documentam que Direct Connect e ExpressRoute não cifram por padrão; **redundância é parte do requisito**, não um opcional; e **a conexão é uma fronteira de confiança**, que deve permitir só o necessário nos dois sentidos. Esta aula compara as opções nos três provedores e mostra como especificá-las.

**Pré-requisitos:** [Segmentação e conectividade](../00-foundations/03-segmentation-connectivity.md), [Tráfego norte-sul e leste-oeste](../05-network-security/03-north-south-east-west.md) e [Rede na AWS](../09-aws/04-vpc-network-security.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Comparar VPN site-to-site e links dedicados em segurança, disponibilidade, desempenho e prazo.
- Garantir confidencialidade em links privados que não cifram por padrão.
- Projetar redundância e roteamento que não ampliem o alcance entre ambientes.
- Tratar a conexão híbrida como fronteira de confiança, com inspeção e segmentação.

## Conceito

### Duas famílias de conexão

| Família | AWS | Azure | Google Cloud |
|:---|:---|:---|:---|
| **VPN IPsec pela internet** | Site-to-Site VPN — dois túneis por conexão | VPN Gateway | HA VPN — SLA de 99,99% ou 99,9% conforme a topologia |
| **Link dedicado ou por provedor** | Direct Connect | ExpressRoute (por provedor ou Direct) | Dedicated e Partner Interconnect |
| **Entre nuvens** | AWS Interconnect – multicloud (disponibilidade por provedor e por par de regiões: conferir na página do serviço) | Pelo serviço do outro provedor | Cross-Cloud Interconnect (AWS, Azure, OCI, Alibaba) |

### Privado não é cifrado

A documentação dos três provedores é clara sobre a cifragem nos links dedicados:

- **AWS Direct Connect** não cifra o tráfego em trânsito por padrão; as opções são **MACsec**, só em conexões dedicadas que o suportam (não em conexões hospedadas), cifrando o enlace entre o roteador do cliente e o equipamento do Direct Connect — a AWS declara cifrar na camada física o trecho seguinte, até a região, sem controle do cliente —, ou **Site-to-Site VPN sobre Direct Connect** (IPsec).
- **Azure ExpressRoute:** "por padrão, o tráfego sobre uma conexão ExpressRoute não é cifrado". **MACsec** existe apenas no **ExpressRoute Direct**, vem desabilitado e usa chave do cliente guardada no Key Vault — sem *fallback* para tráfego em claro se as chaves divergirem; **IPsec** fim a fim usa o VPN gateway sobre o private peering; os dois podem ser combinados.
- **Google Cloud Interconnect:** **MACsec para Cloud Interconnect** cifra o enlace até os roteadores de borda do Google — no Dedicated Interconnect, a partir do roteador do cliente; no Partner Interconnect, a partir do roteador do provedor, e o trecho pela rede do provedor precisa ser tratado com ele — e não cifra o tráfego dentro da rede do Google. Para cifrar até a VPC, usa-se **HA VPN sobre Cloud Interconnect** (IPsec); com Partner Interconnect, o Google indica acrescentar IPsec.
- **AWS Interconnect – multicloud** é a exceção entre as conexões privadas: a AWS documenta que os enlaces entre os seus equipamentos e os do provedor vizinho usam **MACsec por padrão** e só transmitem com a sessão cifrada ativa. O alcance é o mesmo de qualquer MACsec — o enlace entre os dois equipamentos, não o caminho de rede virtual a rede virtual.

!!! warning "MACsec e IPsec protegem trechos diferentes"

    MACsec protege o enlace físico entre o equipamento do cliente e o do provedor (camada 2). IPsec protege o caminho entre a rede do cliente e a rede virtual na nuvem (camada 3). Para dados regulados, a pergunta é: **em qual trecho o requisito exige cifragem?**

### Redundância documentada

- Cada conexão **Site-to-Site VPN** da AWS tem **dois túneis**, que podem ser usados ao mesmo tempo.
- Cada **circuito ExpressRoute** tem **duas conexões** a dois roteadores de borda da Microsoft, com BGP duplo; para máxima resiliência, a Microsoft recomenda **dois circuitos em dois locais de peering** — um circuito em um local oferece resiliência padrão, adequada a cargas não críticas.
- **Cross-Cloud Interconnect** exige duas conexões para o SLA, com um par por provedor adicional; o SLA do **HA VPN** (99,99% ou 99,9%) depende da topologia e da configuração — com uma única interface ativa, não há SLA de disponibilidade.

## Fundamentos técnicos

### A topologia

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l01-connectivity.mmd"
```

<figcaption>Figura 1 — Borda de conectividade do datacenter ligada à AWS (duas VPNs no Transit Gateway e Direct Connect com IPsec na fase 2), ao Azure (ExpressRoute com IPsec e VPN de contingência) e ao Google Cloud (HA VPN na Shared VPC).</figcaption>
</figure>

### Roteamento: o que é anunciado é o que é alcançável

Com **BGP**, cada lado anuncia prefixos ao outro. Na AWS, rotas de VPN e de Direct Connect gateway são propagadas ao Transit Gateway; no Azure, o ExpressRoute troca rotas por BGP com o cliente. Três regras evitam que a conexão vire um atalho:

1. **Anunciar só os prefixos necessários** em cada direção — nada de "rota padrão para tudo" ou "toda a rede corporativa".
2. **Tabelas de rota separadas** no hub de nuvem (por exemplo, tabelas do Transit Gateway, Módulo 9 — Aula 04): a conexão do datacenter alcança apenas as VPCs/VNets autorizadas.
3. **Inspeção** do tráfego que atravessa a fronteira, no hub da nuvem, no datacenter ou nos dois.

### Endereçamento

A AWS recomenda **CIDRs não sobrepostos** entre redes conectadas. Sobreposição força NAT entre ambientes, dificulta a investigação (o mesmo IP significa coisas diferentes) e costuma gerar regras amplas para "fazer funcionar". Um plano de endereçamento corporativo com blocos reservados por ambiente e por nuvem é pré-requisito, não detalhe (RFC 1918, Módulo Inicial — Aula 02).

### A conexão como fronteira de confiança

| Sentido | Risco | Controles |
|:---|:---|:---|
| Datacenter → nuvem | Estação comprometida no datacenter alcança workloads na nuvem | Rotas mínimas, firewall no hub, fluxos documentados |
| Nuvem → datacenter | Workload comprometido na nuvem alcança o AD, o ERP, o backup | Firewall no datacenter, regras por origem e destino, nada de "nuvem é confiável" |
| Administração | Plano de gestão atravessando a conexão | Acesso administrativo pelo bastion/PAM, não por rota direta |

## Exemplo empresarial

!!! example "Lumen Saúde — do datacenter para o Azure"

    A Lumen tem uma VPN de túnel único entre o datacenter e o Azure, com rotas para toda a rede, e quer concluir a migração do prontuário (dados de saúde, LGPD) para o Azure, com replicação diária de laudos grandes.

    Decisões:

    - **ExpressRoute por provedor**, com um circuito no primeiro ano e o segundo circuito em outro local de peering quando o prontuário entrar em produção.
    - **IPsec sobre o private peering** pelo VPN gateway, porque o ExpressRoute não cifra e a Lumen não tem presença em um local de peering para contratar ExpressRoute Direct — pré-requisito do MACsec, que não existe em circuitos provisionados por provedor.
    - **VPN pela internet** mantida como contingência.
    - **Rotas mínimas:** o datacenter anuncia apenas as sub-redes de laudos e de integração; o Azure anuncia apenas as sub-redes Corp.
    - **Azure Firewall no hub** inspeciona os dois sentidos; logs no SIEM.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Cifragem | "O link é dedicado, não precisa" | Cifragem no trecho exigido pelo requisito (MACsec, IPsec) |
| Redundância | Um túnel, um circuito | Dois túneis ou conexões, idealmente em locais distintos |
| Rotas | Toda a rede anunciada | Prefixos mínimos e tabelas separadas |
| Confiança | Nuvem e datacenter como uma rede só | Fronteira inspecionada nos dois sentidos |
| Endereçamento | Sobreposições resolvidas com NAT | Plano corporativo sem sobreposição |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos dos provedores que os implementam:

| Controle ou padrão | Objetivo na conectividade híbrida | Referência |
|:---|:---|:---|
| Confidencialidade e integridade em trânsito | Cifragem no trecho exigido (IPsec fim a fim, MACsec no enlace) | SP 800-53: SC-8 (Transmission Confidentiality and Integrity); SC-8(1) (Cryptographic Protection) |
| Proteção de fronteira | A conexão híbrida como fronteira, com inspeção nos dois sentidos | SP 800-53: SC-7 (Boundary Protection); SC-7(4) (External Telecommunications Services) |
| Imposição de fluxos | Prefixos mínimos e tabelas de rota por zona | SP 800-53: AC-4 (Information Flow Enforcement) |
| Serviços de telecomunicações sem ponto único | Dois túneis, duas conexões, locais de peering distintos | SP 800-53: CP-8 (Telecommunications Services); CP-8(2) (Single Points of Failure) |
| Infraestrutura e monitoração de rede | Rede híbrida documentada, gerida e com tráfego registrado | CIS v8.1: Controles 12 (Network Infrastructure Management) e 13 (Network Monitoring and Defense) |
| Mecanismos dos provedores | VPN, links dedicados e cifragem documentada | AWS Site-to-Site VPN e Direct Connect; Azure VPN Gateway e ExpressRoute; Google Cloud HA VPN e Cloud Interconnect |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a borda de conectividade é infraestrutura crítica — firewall, roteadores redundantes, gestão fora de banda (Módulo 8 — Aula 01).
- **Cloud:** cada nuvem tem seu hub (Transit Gateway, hub do Azure, Shared VPC) — a conexão termina nele, não em cada workload.
- **Multicloud:** tráfego entre nuvens pode passar pelo datacenter, por interconexões diretas entre provedores ou pela internet com mTLS (Aula 09); cada opção muda latência, custo e fronteiras.

## Como especificar e implementar

- "Toda conexão entre o datacenter e uma nuvem é redundante: dois túneis ou conexões, em equipamentos distintos; links dedicados críticos em dois locais."
- "Dados classificados como confidenciais ou regulados trafegam cifrados: IPsec fim a fim ou MACsec no enlace, conforme o requisito; links dedicados sem cifragem não são aceitos para esses dados."
- "Cada lado anuncia apenas os prefixos autorizados; a conexão termina no hub da nuvem, com tabelas de rota por zona."
- "O tráfego entre ambientes é inspecionado nos dois sentidos e registrado no SIEM."
- "Blocos de endereço por ambiente e por nuvem seguem o plano corporativo, sem sobreposição."

## Trade-offs, limitações e antipadrões

- **Trade-off:** links dedicados dão desempenho e previsibilidade, com prazo e custo maiores; VPN é rápida de implantar e depende da internet.
- **Limitação:** MACsec depende de suporte nos equipamentos e protege só o enlace: no Azure, exige ExpressRoute Direct; no Google Cloud, vale no Dedicated e no Partner Interconnect, com trechos protegidos diferentes; em nenhum dos três cifra até a rede virtual.
- **Limitação:** IPsec sobre links dedicados limita a vazão à capacidade dos gateways de VPN.
- **Antipadrão — "privado, logo seguro".**
- **Antipadrão — rota padrão do datacenter para a nuvem**, ou vice-versa.
- **Antipadrão — redundância só no papel**, nunca testada com a queda de um túnel.

## Como validar

- Derrubar um túnel ou conexão em janela controlada e medir convergência e impacto.
- Capturar tráfego no trecho exigido e confirmar que está cifrado.
- Listar prefixos anunciados e recebidos em cada sessão BGP e compará-los com o autorizado.
- Testar alcance a partir de uma estação do datacenter e de uma VM de não produção na nuvem.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Queda de um caminho não interrompe o serviço além do tempo aceito | Teste de falha com o tempo de convergência medido |
| Tráfego de dados regulados cifrado no trecho exigido | Captura no trecho, ou estado do túnel IPsec ou da sessão MACsec |
| Prefixos anunciados e recebidos iguais aos autorizados | Tabela BGP de cada sessão comparada à lista aprovada |
| Do datacenter e de não produção, só os destinos autorizados são alcançáveis | Relatório do teste de alcance |
| Fluxos entre ambientes registrados no SIEM | Consulta dos logs do firewall do hub no SIEM |

## Como apresentar e justificar

- **Para a diretoria:** "O link dedicado é mais rápido, mas não é cifrado por padrão. Para dados de pacientes, acrescentamos cifragem e um segundo caminho."
- **Para a equipe de rede:** "Cada lado anuncia só o que o outro precisa alcançar; o resto não existe para a outra ponta."
- **Para o auditor:** "Cifragem em trânsito comprovada, redundância testada semestralmente e rotas revisadas a cada mudança."

## Checklist de revisão arquitetural

- [ ] Redundância com dois caminhos testados.
- [ ] Cifragem no trecho exigido pelo requisito.
- [ ] Prefixos mínimos em cada sentido.
- [ ] Terminação no hub, com tabelas por zona.
- [ ] Inspeção e registro nos dois sentidos.
- [ ] Plano de endereçamento sem sobreposição.

## Questões de compreensão

**1.** Um ExpressRoute por provedor cifra o tráfego? Como cifrar?

??? success "Resposta comentada"

    Não; por padrão o tráfego sobre ExpressRoute não é cifrado. Como MACsec só existe no ExpressRoute Direct, a opção é IPsec sobre o private peering, com VPN gateway.

**2.** Qual a diferença entre o que MACsec e IPsec protegem?

??? success "Resposta comentada"

    MACsec protege o enlace físico entre o equipamento do cliente e o do provedor (camada 2); IPsec protege o caminho de rede entre o ambiente do cliente e a rede virtual na nuvem (camada 3). Podem ser usados juntos.

**3.** Por que anunciar "toda a rede corporativa" à nuvem é um risco?

??? success "Resposta comentada"

    Porque tudo o que é anunciado passa a ser alcançável: um workload comprometido na nuvem poderia alcançar AD, ERP ou backup. Prefixos mínimos e tabelas separadas limitam o alcance.

**4.** Quando o HA VPN do Google Cloud não tem SLA?

??? success "Resposta comentada"

    Quando o gateway tem apenas uma interface ativa; o SLA de 99,99% ou 99,9% depende da topologia e da configuração.

## Exercício de tomada de decisão

!!! question "Cenário: conectividade da Lumen com o Azure"

    Para o prontuário da Lumen no Azure, compare **A — ExpressRoute por provedor com IPsec e VPN de contingência**, **B — ExpressRoute Direct com MACsec e IPsec** e **C — duas VPNs IPsec pela internet**. A integração do prontuário com os laboratórios exige latência estável; os laudos são transferidos em janelas noturnas; dados de saúde; equipe de rede de três pessoas. Use uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Comparar VPN e links dedicados; projetar redundância por caminhos independentes sem abrir mão da cifragem.

**Entrega esperada:** Matriz ponderada preenchida, recomendação, análise da margem entre as opções e gatilho de revisão, em até uma página.

**Critérios de avaliação:**

- A cifragem é tratada em todas as opções, inclusive nos links privados.
- A contingência usa caminho físico diferente do principal.
- A margem pequena entre as opções é declarada.

??? success "Resolução de referência"

    | Critério | Peso | A — ER provedor + IPsec | B — ER Direct + MACsec + IPsec | C — Duas VPNs |
    |:---|:---|:---|:---|:---|
    | Confidencialidade no trecho exigido | 3 | 3 | 3 | 3 |
    | Previsibilidade de latência e vazão | 3 | 2 | 3 | 1 |
    | Resiliência por caminhos independentes | 2 | 3 | 2 | 2 |
    | Esforço de operação para três pessoas | 2 | 2 | 1 | 3 |
    | Custo e prazo | 1 | 2 | 1 | 3 |
    | **Total ponderado** | | **27** | **25** | **25** |

    - **Pesos:** dados de saúde tornam a confidencialidade obrigatória, e a integração com os laboratórios exige latência estável (peso 3); resiliência e esforço de uma equipe de três pessoas pesam 2; custo e prazo pesam 1, porque não há data fixada pela diretoria.
    - **Recomendação: A**, por margem pequena — registre que o resultado é sensível aos pesos: com o esforço de operação em peso 3, A ficaria com 29 e C com 28. A cifragem fim a fim com IPsec atende ao requisito; o ExpressRoute dá latência mais previsível; a VPN pela internet, em caminho físico diferente, é contingência real. Note que o IPsec sobre o ExpressRoute passa pelos mesmos gateways de VPN, que limitam a vazão — B só se justifica se o volume superar essa capacidade. Registrar a decisão e o gatilho de revisão (volume e latência) em ADR.
    - **Trade-off aceito e risco residual:** no primeiro ano, um único circuito em um local de peering — a resiliência padrão que a Microsoft considera adequada a cargas não críticas — e a VPN de contingência; uma falha no local de peering leva o tráfego à VPN, com latência menos estável. O residual é aceito até o prontuário entrar em produção, quando o segundo circuito em outro local passa a ser condição.
    - **O que mudaria a decisão:** um volume de replicação acima da capacidade dos gateways de VPN levaria a B; um requisito regulatório que não aceite cifragem só no enlace, ou só fim a fim, mudaria a combinação de mecanismos; se a latência deixasse de ser requisito, C seria suficiente.

    **Erros comuns:**

    - Tratar o ExpressRoute como cifrado por não passar pela internet.
    - Contar dois túneis no mesmo caminho físico como redundância.
    - Apresentar o resultado como folgado quando ele depende dos pesos.

## Pontos-chave

- Direct Connect, ExpressRoute e Interconnect não cifram por padrão: decida o trecho e o mecanismo.
- MACsec protege o enlace; IPsec, o caminho até a rede virtual.
- Dois túneis, duas conexões, dois locais — e teste a queda.
- Anuncie só o necessário e termine no hub com tabelas por zona.
- A conexão híbrida é uma fronteira de confiança nos dois sentidos.

## Referências

### Fundamentação principal

- AWS. *What is AWS Site-to-Site VPN?* *(Lido em 2026-10-23.)*
- AWS. *Encryption in AWS Direct Connect*. *(Lido; reconferido em 2026-10-29.)*
- AWS. *MAC Security in Direct Connect*. <https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html>. *(Lido em 2026-11-04.)*
- Microsoft. *What is Azure ExpressRoute?* Atualizado em 27/08/2026. *(Lido.)*
- Microsoft. *About encryption for Azure ExpressRoute*. Atualizado em 03/02/2025. *(Lido.)*
- Google Cloud. *Choosing a Network Connectivity product*. Atualizado em 26/10/2026. *(Lido; SLA do HA VPN e cifragem sobre Interconnect reconferidos em 2026-11-04.)*
- Google Cloud. *MACsec for Cloud Interconnect overview*. Atualizado em 26/10/2026. *(Lido em 2026-11-04.)*
- AWS. *What is AWS Interconnect?* <https://docs.aws.amazon.com/interconnect/latest/userguide/what-is-interconnect.html>. *(Conferido em 2026-12-16: MACsec por padrão entre os equipamentos e serviços da AWS a que se conecta.)*
- AWS. *What is AWS Transit Gateway?* *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-8, SC-8(1), SC-7, SC-7(4), AC-4, CP-8 e CP-8(2) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 12 e 13.

### Leitura complementar

- NIST. *SP 800-41 Rev. 1 — Guidelines on Firewalls and Firewall Policy*.
- AWS. *What is AWS Network Firewall?*
- IETF. *RFC 1918 — Address Allocation for Private Internets*.

### Aplicação prática

- Desenhe a conectividade de uma organização fictícia com datacenter e duas nuvens: caminhos, cifragem por trecho, prefixos anunciados em cada sentido e plano de teste de redundância.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
