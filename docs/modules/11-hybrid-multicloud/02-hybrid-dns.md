---
id: M11-L02
title: "Aula 02 — Arquitetura de DNS híbrido"
public_title: "Módulo 11 — Aula 02 — Arquitetura de DNS híbrido"
description: Resolução de nomes entre datacenter e nuvens — namespaces separados por ambiente, encaminhamento condicional com endpoints de entrada e saída (Route 53 Resolver, Azure DNS Private Resolver, Cloud DNS), zonas privadas, armadilhas como domínios compartilhados e o DNS como fonte de detecção e ponto de controle.
domain: hybrid-multicloud
tier: professional
status: published
prerequisites: [M11-L01, M00-L02]
objectives:
  - Desenhar namespaces e autoridade por ambiente, evitando domínios compartilhados.
  - Configurar a resolução nos dois sentidos com endpoints de entrada, de saída e regras por domínio nas três nuvens.
  - Tratar o DNS como controle e como fonte de detecção.
  - Diagnosticar falhas típicas de DNS híbrido.
minutes: 60
sources: [AWS-ROUTE53-RESOLVER, AZURE-DNS-PRIVATE-RESOLVER, GCP-CLOUD-DNS-BEST-PRACTICES, AWS-SECURITY-LAKE, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-GUARDDUTY, MS-DEFENDER-FOR-CLOUD, AZURE-PRIVATE-LINK]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 02 — Arquitetura de DNS híbrido { #arquitetura-de-dns-hibrido }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M11-L02</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Quando o DNS falha, tudo parece estar fora do ar; quando é mal desenhado, aplicações resolvem endereços públicos em vez de privados, dados saem pela internet sem ninguém perceber e investigações perdem uma das melhores fontes de evidência. Em ambientes híbridos, cada nuvem tem seu resolvedor e suas zonas privadas, e o datacenter tem o DNS corporativo — muitas vezes integrado ao Active Directory. Esta aula mostra como fazê-los conversar com **namespaces separados**, **encaminhamento condicional nos dois sentidos** e **registro de consultas**.

**Pré-requisitos:** [Conectividade híbrida](01-hybrid-connectivity.md) e [Redes TCP/IP: DNS](../00-foundations/02-tcp-ip-networking.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Desenhar namespaces e autoridade por ambiente, evitando domínios compartilhados.
- Configurar a resolução nos dois sentidos com endpoints de entrada, de saída e regras por domínio nas três nuvens.
- Tratar o DNS como controle e como fonte de detecção.
- Diagnosticar falhas típicas de DNS híbrido.

## Conceito

### Os mecanismos de cada nuvem

| Função | AWS | Azure | Google Cloud |
|:---|:---|:---|:---|
| Resolvedor da rede virtual | Route 53 VPC Resolver (endereço VPC+2) | Azure DNS | Cloud DNS (metadados da VPC) |
| Zonas internas | Zonas hospedadas privadas | Zonas DNS privadas | Zonas privadas |
| Receber consultas do datacenter | **Inbound endpoint** | **Inbound endpoint** do DNS Private Resolver | **Política de servidor de entrada** |
| Enviar consultas ao datacenter | **Outbound endpoint** + regras de encaminhamento (compartilháveis entre contas) | **Outbound endpoint** + **DNS forwarding ruleset** (até 1.000 regras) vinculado a VNets | **Zona de encaminhamento** |

Pontos da documentação que importam ao desenho:

- **AWS:** o serviço passou a se chamar **Route 53 VPC Resolver** (o nome mudou com o lançamento do Route 53 Global Resolver); a VPC o alcança no endereço VPC+2; regras de encaminhamento por domínio podem ser compartilhadas entre contas.
- **Azure:** a resolução híbrida exige ExpressRoute ou VPN; as consultas são avaliadas na ordem servidores DNS personalizados, zonas privadas vinculadas e regras de encaminhamento, e vence o **sufixo mais longo**; não é preciso alterar a configuração das VMs.
- **Google Cloud:** a documentação recomenda **evitar compartilhar o mesmo domínio** entre nuvem e on-premises (usar, por exemplo, `corp.example.com` e `gcp.example.com`); prefere **zonas de encaminhamento** a servidores alternativos; recomenda **uma única VPC** para o encaminhamento de saída; e as consultas encaminhadas partem de `35.199.192.0/19`, que precisa ser permitido nos firewalls e anunciado ao datacenter.

### Namespaces: quem é autoritativo pelo quê

A decisão mais importante é a de **autoridade**: cada subdomínio tem **um** dono.

| Namespace | Autoritativo | Exemplo |
|:---|:---|:---|
| `corp.example.com` | DNS corporativo (frequentemente o AD) | `erp.corp.example.com` |
| `aws.example.com` | Zonas privadas na AWS | `portal.aws.example.com` |
| `azure.example.com` | Zonas privadas no Azure | `prontuario.azure.example.com` |
| `gcp.example.com` | Zonas privadas no Google Cloud | `bq-proxy.gcp.example.com` |

Domínios "partidos" — o mesmo nome definido em dois lugares, com respostas diferentes — são fonte permanente de falhas difíceis de diagnosticar e, às vezes, de tráfego indo para o lugar errado.

## Fundamentos técnicos

### O desenho

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l02-dns.mmd"
```

<figcaption>Figura 1 — DNS híbrido com namespaces separados: o DNS corporativo encaminha cada subdomínio de nuvem ao endpoint de entrada correspondente; cada nuvem encaminha corp.example.com ao DNS corporativo por endpoints de saída; logs de consultas vão ao SIEM.</figcaption>
</figure>

### Endpoints privados e DNS

Serviços acessados por endpoints privados (PrivateLink, Private Endpoint, Private Service Connect — Aula 09) dependem de que o nome do serviço resolva para o **endereço privado** a partir de onde o cliente está. Se o datacenter resolver o nome pela internet, o tráfego vai pelo caminho público — ou falha. Por isso, as zonas privadas desses serviços precisam ser alcançáveis pelo encaminhamento a partir do datacenter, e o teste de resolução faz parte da implantação de cada endpoint.

### O DNS como controle e como evidência

- **Controle:** só os domínios explicitamente encaminhados atravessam a fronteira; listas de bloqueio no resolvedor (quando disponíveis) e filtragem por domínio no firewall de saída (Módulo 9 — Aula 04) limitam destinos.
- **Evidência:** consultas DNS revelam comunicação com comando e controle, exfiltração por túnel DNS e uso de serviços não aprovados. O GuardDuty usa logs de DNS como fonte fundamental, e o Security Lake coleta logs de consultas do Resolver nativamente (Módulo 9 — Aula 06). O SIEM precisa receber os logs dos resolvedores de **todos** os ambientes.

### Falhas típicas

| Sintoma | Causa provável |
|:---|:---|
| Nome resolve para IP público no datacenter | Zona privada do endpoint não encaminhada a partir do datacenter |
| Consultas da nuvem ao datacenter sem resposta | Firewall bloqueando a origem dos resolvedores (no Google Cloud, `35.199.192.0/19`) ou rota de retorno ausente |
| Respostas diferentes conforme a origem | Mesmo domínio definido em dois lugares |
| Funciona em uma VNet e não em outra | Ruleset não vinculado àquela VNet |
| Respostas que voltam pela VPC errada | Mais de uma VPC fazendo encaminhamento de saída no Google Cloud |

## Exemplo empresarial

!!! example "Meridiana — o portal que saía pela internet"

    Depois da migração do portal B2B para a AWS, o serviço de integração do datacenter passou a chamar a API do portal pelo nome público — o DNS corporativo não sabia que existia um nome privado. O tráfego com dados de pedidos saía pela internet e entrava pelo WAF, sem ninguém perceber, por três meses.

    Correção: zona privada `aws.example.com`, Resolver inbound endpoint na conta Network, encaminhador condicional no DNS corporativo, API publicada por endpoint privado com nome nessa zona, e regra no firewall de saída do datacenter negando o domínio público do portal a partir da rede de integração. O teste de resolução a partir do datacenter entrou no checklist de implantação.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Resolução entre ambientes | Arquivos de hosts, servidores DNS em VMs | Endpoints gerenciados e regras por domínio |
| Namespaces | Mesmo domínio em vários lugares | Um subdomínio por ambiente, com um dono |
| Endpoints privados | Nome resolvido publicamente a partir do datacenter | Zonas privadas alcançáveis pelo encaminhamento |
| Logs | Só do DNS corporativo, quando existem | Logs de consultas de todos os resolvedores no SIEM |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos dos provedores que os implementam:

| Controle ou padrão | Objetivo no DNS híbrido | Referência |
|:---|:---|:---|
| Arquitetura de resolução de nomes | Um dono por subdomínio; resolvedores redundantes e separados por função | SP 800-53: SC-22 (Architecture and Provisioning for Name/Address Resolution Service) |
| Fonte autoritativa | Zonas privadas e DNS corporativo autoritativos pelo seu namespace | SP 800-53: SC-20 (Secure Name/Address Resolution Service (Authoritative Source)) |
| Resolvedor recursivo | Endpoints e regras de encaminhamento gerenciados, com resolução privada correta | SP 800-53: SC-21 (Secure Name/Address Resolution Service (Recursive or Caching Resolver)) |
| Monitoração do tráfego | Logs de consultas de todos os resolvedores analisados no SIEM | SP 800-53: SI-4(4) (Inbound and Outbound Communications Traffic) |
| Logs e defesa de rede | Coleta dos logs de DNS e uso na detecção | CIS v8.1: Controles 8 (Audit Log Management) e 13 (Network Monitoring and Defense) |
| Mecanismos dos provedores | Resolução entre ambientes | Route 53 VPC Resolver; Azure DNS Private Resolver; Cloud DNS |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o DNS integrado ao AD é parte do plano de controle; mudanças nele afetam autenticação (Módulo 6 — Aula 03).
- **Cloud:** em cada nuvem, centralize regras e endpoints na conta, assinatura ou projeto de rede.
- **Multicloud:** o DNS corporativo costuma ser o ponto de encontro; alternativa é resolver entre nuvens diretamente, com cuidado para não criar ciclos de encaminhamento.

## Como especificar e implementar

- "Cada ambiente é autoritativo por um subdomínio próprio; nenhum nome é definido em mais de um lugar."
- "A resolução entre datacenter e nuvens usa endpoints gerenciados de entrada e de saída e regras de encaminhamento por domínio, mantidos na conta, assinatura ou projeto de rede."
- "Todo endpoint privado tem teste de resolução a partir do datacenter antes da produção."
- "Logs de consultas de todos os resolvedores são enviados ao SIEM."

## Trade-offs, limitações e antipadrões

- **Trade-off:** centralizar o encaminhamento no datacenter simplifica a gestão e cria dependência dele para a resolução entre nuvens.
- **Limitação:** cada serviço tem limites (endpoints, regras, consultas por segundo); planejar capacidade.
- **Antipadrão — arquivos de hosts em produção.**
- **Antipadrão — domínio partido** entre nuvem e datacenter.
- **Antipadrão — resolvedores sem logs.**

## Como validar

- Resolver nomes de cada namespace a partir de cada ambiente e comparar com o esperado.
- Conferir que nomes de endpoints privados resolvem para endereços privados a partir do datacenter.
- Simular a indisponibilidade de um endpoint e verificar o comportamento.
- Confirmar no SIEM a chegada de logs de consultas de cada resolvedor.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Cada namespace resolve como esperado a partir de cada ambiente | Matriz de resolução (namespace × origem) com o resultado do teste |
| Endpoints privados resolvem para endereço privado a partir do datacenter | Consulta registrada para cada endpoint antes da produção |
| Nenhum nome definido em mais de um lugar | Inventário de zonas sem sobreposição de nomes |
| Falha de um endpoint de resolvedor não interrompe a resolução | Teste com um endpoint indisponível |
| Logs de consultas de todos os resolvedores chegam ao SIEM | Consulta no SIEM por origem |

## Como apresentar e justificar

- **Para a diretoria:** "Por três meses, dados de pedidos saíram pela internet porque um nome apontava para o endereço público. Isso agora é testado em toda implantação."
- **Para os times:** "Cada ambiente cuida do seu subdomínio; nenhum nome tem dois donos."

## Checklist de revisão arquitetural

- [ ] Um subdomínio por ambiente, com um dono.
- [ ] Endpoints de entrada e saída gerenciados e redundantes.
- [ ] Regras centralizadas na conta de rede.
- [ ] Endpoints privados resolvendo para endereços privados de todos os ambientes.
- [ ] Logs de consultas no SIEM.

## Questões de compreensão

**1.** Para que serve um endpoint de entrada do resolvedor de nuvem?

??? success "Resposta comentada"

    Para receber consultas vindas do datacenter (ou de outras redes) e resolvê-las com as zonas privadas e nomes da nuvem; o DNS corporativo aponta para ele um encaminhador condicional do subdomínio da nuvem.

**2.** Por que o Google recomenda não compartilhar o mesmo domínio entre nuvem e on-premises?

??? success "Resposta comentada"

    Porque torna muito mais difícil gerenciar registros em ambiente híbrido; subdomínios distintos dão um único dono a cada nome.

**3.** Como um erro de DNS pode levar dados para a internet?

??? success "Resposta comentada"

    Se o nome de um serviço publicado por endpoint privado resolver para o endereço público a partir do datacenter, o tráfego segue pela internet em vez da conexão privada.

## Exercício de tomada de decisão

!!! question "Cenário: DNS da Lumen com Azure e Google Cloud"

    A Lumen tem DNS integrado ao AD (`lumen.example.com`), workloads no Azure e um projeto de pesquisa no Google Cloud. Hoje, o Azure usa servidores DNS em VMs que replicam a zona do AD, e o Google Cloud resolve tudo pela internet. Compare **A — manter o desenho atual**, **B — resolvedores gerenciados de cada nuvem com namespaces separados e encaminhamento nos dois sentidos** e **C — todas as redes virtuais usando o DNS do AD no datacenter como servidor** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e detalhe o desenho.

**Objetivos avaliados:** Desenhar namespaces com autoridade por ambiente; configurar a resolução nos dois sentidos com resolvedores gerenciados.

**Entrega esperada:** Matriz ponderada preenchida, tabela de namespaces com dono e o desenho de encaminhamento por nuvem, em até uma página.

**Critérios de avaliação:**

- Cada namespace tem um dono.
- A resolução privada funciona nos dois sentidos e tem teste a partir de cada ambiente.
- As consultas dos resolvedores chegam ao SIEM.

??? success "Resolução de referência"

    | Critério | Peso | A — Desenho atual | B — Resolvedores gerenciados e namespaces | C — Tudo pelo DNS do AD |
    |:---|:---|:---|:---|:---|
    | Resolução privada correta dos endpoints | 3 | 1 | 3 | 2 |
    | Dependência da conectividade com o datacenter | 2 | 3 | 2 | 1 |
    | Esforço de operação | 2 | 1 | 3 | 2 |
    | Evidência para o SIEM | 2 | 1 | 3 | 2 |
    | **Total ponderado** | | **13** | **25** | **16** |

    - **Pesos:** um nome resolvido para o endereço errado leva dados para o caminho público, como no caso da Meridiana (peso 3); dependência, esforço e evidência pesam 2. A tem a melhor nota em dependência — as VMs DNS replicam a zona no Azure e o Google Cloud resolve pela internet, sem depender do datacenter —, mas essa independência vem justamente da resolução privada incorreta.
    - **Recomendação: B.**
    - **Namespaces:** `lumen.example.com` continua no AD; `azure.lumen.example.com` em zonas privadas do Azure; `gcp.lumen.example.com` em zonas privadas do Google Cloud.
    - **Azure:** DNS Private Resolver no hub de Connectivity; inbound endpoint como destino do encaminhador condicional do AD para `azure.lumen.example.com`; outbound endpoint com ruleset para `lumen.example.com` vinculado às VNets. As VMs DNS deixam de existir (ou ficam só para cenários que exijam controladores de domínio no Azure).
    - **Google Cloud:** política de servidor de entrada e zona de encaminhamento para `lumen.example.com` em uma única VPC hub; liberar `35.199.192.0/19` no firewall do datacenter e anunciá-lo.
    - **Logs:** logs de consultas dos dois resolvedores e do DNS do AD no SIEM.
    - **Teste:** matriz de resolução de cada namespace a partir de cada ambiente.
    - **Por que não A e C:** em A, o Google Cloud resolve tudo pela internet e as VMs DNS replicam a zona do AD na nuvem — mais controladores ou servidores a proteger como plano de controle. Em C, toda resolução, inclusive a de nomes da própria nuvem, depende da conexão com o datacenter, e as zonas privadas da nuvem precisariam ser encaminhadas de volta.
    - **Trade-off aceito e risco residual:** a resolução de `lumen.example.com` a partir das nuvens continua dependendo da conexão híbrida; uma queda da conexão afeta aplicações que dependem de nomes do datacenter. O residual é tratado com a redundância da Aula 01 e com a lista de aplicações que dependem desses nomes.
    - **O que mudaria a decisão:** se o Azure precisasse de controladores de domínio para aplicações legadas (Aula 03), parte das VMs DNS voltaria a existir, como servidores do domínio e não como réplicas avulsas; no Google Cloud, a necessidade de resolver nomes de outras VPCs levaria a avaliar peering de DNS, que a documentação descreve como unidirecional.

    **Erros comuns:**

    - Usar o mesmo domínio como autoridade em dois ambientes.
    - Encaminhar tudo ao datacenter e criar dependência da conexão para nomes da própria nuvem.
    - Esquecer a faixa de origem do encaminhamento do Google Cloud no firewall e nas rotas.

## Pontos-chave

- Cada subdomínio tem um dono; evite domínios partidos.
- Endpoints de entrada recebem; endpoints de saída e regras encaminham.
- Endpoints privados dependem de resolução privada a partir de todos os ambientes.
- O DNS é controle e fonte de detecção: registre as consultas.
- Teste a resolução como parte de toda implantação.

## Referências

### Fundamentação principal

- AWS. *What is Route 53 VPC Resolver?* *(Lido em 2026-10-23; renomeação, endereço VPC+2 e regras compartilháveis reconferidos em 2026-11-04.)*
- Microsoft. *What is Azure DNS Private Resolver?* Atualizado em 22/06/2026. *(Lido.)*
- Google Cloud. *Best practices for Cloud DNS*. Atualizado em 20/10/2026. *(Lido.)*
- AWS. *What is Amazon Security Lake?* — logs de consultas do Resolver como fonte nativa. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-20, SC-21, SC-22 e SI-4(4) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 8 e 13.

### Leitura complementar

- AWS. *What is Amazon GuardDuty?*
- Microsoft. *What is Microsoft Defender for Cloud?*
- Microsoft. *What is Azure Private Link?*

### Aplicação prática

- Monte a matriz de resolução (namespace × origem) de um ambiente com datacenter e duas nuvens e indique, para cada célula, o mecanismo e o teste.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
