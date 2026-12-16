---
id: M11-L09
title: "Aula 09 — Comunicação segura entre workloads"
public_title: "Módulo 11 — Aula 09 — Comunicação segura entre workloads"
description: Como serviços em datacenter e nuvens se comunicam com segurança — identidade de workload em vez de rede como base de confiança, TLS mútuo e SPIFFE, endpoints privados (PrivateLink, Private Endpoint, Private Service Connect), gateways de API e autorização por identidade, e credenciais temporárias entre ambientes.
domain: hybrid-multicloud
tier: professional
status: published
prerequisites: [M07-L05, M11-L01, M11-L02]
objectives:
  - Basear a confiança entre serviços em identidade de workload, não em endereço de rede.
  - Projetar a comunicação com TLS mútuo e certificados de curta duração.
  - Usar endpoints privados para consumir serviços gerenciados sem exposição à internet.
  - Autorizar chamadas entre ambientes com gateways e credenciais temporárias.
minutes: 60
sources: [SPIFFE-CONCEPTS, AZURE-STORAGE-SHAREDKEY-PREVENT, NIST-SP800-207A, AZURE-PRIVATE-LINK, GCP-PRIVATE-SERVICE-CONNECT, AWS-VPC-ENDPOINT-POLICIES, AWS-IAM-ROLES-ANYWHERE, AZURE-ARC-MANAGED-IDENTITY, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-204, MS-ENTRA-WORKLOAD-ID-FED, GCP-WORKLOAD-IDENTITY-FED, RFC-9846]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 09 — Comunicação segura entre workloads { #comunicacao-segura-entre-workloads }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M11-L09</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Entre ambientes, endereços IP mudam, passam por NAT e não dizem **quem** está chamando. A comunicação segura entre workloads se apoia em três camadas: **identidade de workload** (quem é o serviço, comprovado por credencial de curta duração), **canal protegido** (TLS mútuo) e **caminho privado** (endpoints privados e conexões híbridas, sem exposição à internet), com **autorização** decidida por identidade em um gateway ou no próprio serviço. Esta aula aplica ao híbrido o que o Módulo 7 — Aula 05 apresentou para Zero Trust de workloads.

**Pré-requisitos:** [Proteção de workloads em Zero Trust](../07-zero-trust/05-workload-protection.md), [Conectividade híbrida](01-hybrid-connectivity.md) e [DNS híbrido](02-hybrid-dns.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Basear a confiança entre serviços em identidade de workload, não em endereço de rede.
- Projetar a comunicação com TLS mútuo e certificados de curta duração.
- Usar endpoints privados para consumir serviços gerenciados sem exposição à internet.
- Autorizar chamadas entre ambientes com gateways e credenciais temporárias.

## Conceito

### Identidade de workload

O **SPIFFE** define identidades de workload (IDs SPIFFE) e documentos que as comprovam (SVIDs, como certificados X.509 de curta duração), emitidos por uma infraestrutura que atesta o workload. O NIST SP 800-207A distingue políticas em nível de identidade (o escopo de acesso de serviços e usuários) e em nível de rede (a comunicação permitida entre elementos), para aplicações nativas de nuvem em ambientes multicloud e híbridos, apoiadas por gateways e por uma infraestrutura de identidade de serviço — em que o SPIFFE ID identifica cada workload de forma única. Nas nuvens, o equivalente nativo são papéis, identidades gerenciadas e contas de serviço; entre ambientes, a ponte é a **federação de workload** (Módulo 6 — Aula 07) ou certificados de uma PKI confiável pelos dois lados — como o **IAM Roles Anywhere**, que troca certificados X.509 de uma CA registrada por credenciais temporárias da AWS.

### Caminho privado

Os três provedores permitem consumir serviços gerenciados por endereços privados:

| Provedor | Mecanismo | Pontos da documentação |
|:---|:---|:---|
| AWS | VPC endpoints / PrivateLink | Políticas de endpoint como camada adicional; política padrão concede acesso total (Módulo 9 — Aula 04) |
| Azure | Private Link / private endpoint | O endpoint é mapeado a **uma instância** do recurso, não ao serviço inteiro — conectar-se a outros recursos do serviço é bloqueado, o que protege contra vazamento; acessível do datacenter por ExpressRoute private peering ou VPN |
| Google Cloud | Private Service Connect | Endpoints com IPs internos na VPC do consumidor para serviços publicados ou APIs do Google; o tráfego permanece inteiramente no Google Cloud; para APIs do Google, o tráfego on-premises pode ser direcionado a endereços e regiões específicos |

### Canal e autorização

- **TLS mútuo:** cliente e servidor apresentam certificados; cada um verifica a identidade do outro. Com certificados de curta duração e rotação automática, a revogação perde importância.
- **Autorização por identidade:** o gateway de API, o proxy (por exemplo, em uma *service mesh*) ou o próprio serviço decide com base na identidade do chamador e no contexto, não apenas na origem de rede (Módulo 12 — Aula 05 aprofunda gateways e mesh).

## Fundamentos técnicos

### O fluxo

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l09-workloads.mmd"
```

<figcaption>Figura 1 — Serviço no datacenter com identidade SPIFFE chamando, pela conexão privada, um endpoint privado na nuvem; gateway com mTLS e autorização por identidade; API acessando o serviço de dados por endpoint privado; logs de cada salto no SIEM.</figcaption>
</figure>

### Padrões por tipo de chamada

| Chamada | Identidade | Canal | Caminho |
|:---|:---|:---|:---|
| Serviço do datacenter → API na nuvem | SVID ou certificado da PKI; ou credenciais temporárias via Roles Anywhere / federação | mTLS até o gateway | Conexão híbrida + endpoint privado |
| Workload na nuvem → API AWS/Azure/GCP | Identidade nativa | TLS do provedor | Endpoint privado do serviço |
| Workload em uma nuvem → API de outra nuvem | Federação de workload (OIDC) | TLS | Internet com controles ou interconexão privada |
| Parceiro externo → API | Credencial do parceiro (OAuth com mTLS, papel entre contas) | mTLS | Gateway exposto com WAF |

### Segmentação continua valendo

Identidade não dispensa rede: a conexão híbrida anuncia só o necessário (Aula 01), o gateway só aceita origens esperadas e os security groups ou regras de firewall limitam quem alcança o endpoint. A diferença é que a **decisão** de autorizar se baseia na identidade; a rede reduz o alcance de quem nem deveria tentar.

## Exemplo empresarial

!!! example "Aurora Pagamentos — conciliação entre datacenter e AWS"

    O job de conciliação no datacenter lia arquivos do S3 com uma chave de acesso fixa, pela internet.

    Novo desenho:

    - **Identidade:** certificado X.509 de curta duração emitido pela PKI corporativa ao servidor do job; **IAM Roles Anywhere** com trust anchor na CA emissora e condições na política de confiança restringindo o certificado ao servidor.
    - **Caminho:** acesso ao S3 por **endpoint de interface** na VPC de pagamentos, alcançado pela conexão híbrida; política de endpoint restringindo ao bucket de conciliação; resolução DNS do endpoint a partir do datacenter (Aula 02).
    - **API de liquidação:** chamada por mTLS a um gateway privado, com autorização pela identidade do certificado.
    - **Resultado:** nenhuma chave fixa; nenhum tráfego de pagamentos pela internet; cada acesso registrado com a identidade do job.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Confiança | Faixa de IP do datacenter | Identidade de workload comprovada |
| Credenciais | Chaves e senhas fixas | Certificados curtos e credenciais temporárias |
| Canal | TLS só no servidor | TLS mútuo |
| Caminho | Endpoints públicos dos serviços | Endpoints privados pela conexão híbrida |
| Autorização | Regra de firewall | Política por identidade no gateway ou no serviço |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na comunicação entre workloads | Referência |
|:---|:---|:---|
| Identificação de serviços | Identidade de workload comprovada em toda chamada entre ambientes | SP 800-53: IA-9 (Service Identification and Authentication) |
| Autenticação bidirecional | TLS mútuo entre cliente e servidor | SP 800-53: IA-3(1) (Cryptographic Bidirectional Authentication) |
| Confidencialidade em trânsito | Canal cifrado em cada salto | SP 800-53: SC-8(1) (Cryptographic Protection) |
| Autenticidade da sessão | Sessões vinculadas à identidade autenticada, com credenciais curtas | SP 800-53: SC-23 (Session Authenticity) |
| Imposição de acesso e de fluxos | Autorização por identidade no gateway; rede limitando o alcance | SP 800-53: AC-3 (Access Enforcement); AC-4 (Information Flow Enforcement) |
| Sem autenticadores embutidos | Chaves fixas substituídas por credenciais temporárias | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Gestão de acessos e da rede | Acessos por identidade e infraestrutura de rede documentada | CIS v8.1: Controles 6 (Access Control Management) e 12 (Network Infrastructure Management) |
| Identidade de workload | IDs e documentos de identidade padronizados | SPIFFE; NIST SP 800-207A |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a PKI corporativa ou uma implementação SPIFFE fornece identidades a servidores e workloads em containers locais.
- **Cloud:** identidades nativas e endpoints privados são o padrão.
- **Híbrido e multicloud:** a ponte é a federação ou a PKI comum, e o DNS precisa resolver endpoints privados em todos os ambientes.

## Como especificar e implementar

- "Comunicação entre serviços de ambientes diferentes usa TLS mútuo com identidades de workload emitidas por fonte confiável e validade curta."
- "Workloads fora da nuvem obtêm credenciais temporárias por federação ou certificados (por exemplo, IAM Roles Anywhere); chaves fixas são exceção registrada."
- "Serviços gerenciados que guardam dados classificados são acessados por endpoints privados, com política de endpoint quando disponível."
- "Autorização entre serviços é decidida pela identidade do chamador; regras de rede limitam o alcance."
- "Cada chamada entre ambientes é registrada com a identidade do chamador."

## Trade-offs, limitações e antipadrões

- **Trade-off:** mTLS e identidades de workload exigem infraestrutura de emissão e rotação; sem automação, viram nova fonte de indisponibilidade (Aula 05).
- **Limitação:** nem todo serviço gerenciado oferece endpoint privado ou política de endpoint.
- **Antipadrão — "está na VPN, então é confiável".**
- **Antipadrão — certificado de cliente com validade de anos** e chave privada copiada entre servidores.
- **Antipadrão — endpoint privado sem DNS privado**, fazendo o tráfego sair pela internet.

## Como validar

- A partir de um servidor sem certificado válido, chamar a API: deve falhar no handshake.
- Tentar usar o endpoint privado para acessar outro recurso do mesmo serviço: deve ser bloqueado (quando o mecanismo o suporta).
- Resolver o nome do serviço a partir do datacenter e conferir o endereço privado.
- Conferir nos logs a identidade registrada em cada chamada.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Chamada sem credencial válida falha | Tentativa sem certificado negada no handshake ou no gateway |
| Nenhuma chave fixa entre ambientes, salvo exceção registrada | Inventário de credenciais por integração comparado ao registro de exceções |
| Endpoint privado não dá acesso a outros recursos do serviço, quando o mecanismo suporta | Tentativa bloqueada, com o registro |
| Nome do serviço resolve para o endereço privado a partir do datacenter | Consulta registrada no teste de implantação |
| Cada chamada registrada com a identidade do chamador | Amostra de logs do gateway e do serviço |

## Como apresentar e justificar

- **Para a diretoria:** "O job de conciliação tinha uma chave que dava acesso direto aos arquivos de pagamento. Agora ele prova quem é a cada execução, e o tráfego não passa pela internet."
- **Para os desenvolvedores:** "A biblioteca obtém e renova o certificado; vocês não lidam com chaves."

## Checklist de revisão arquitetural

- [ ] Identidade de workload em todas as chamadas entre ambientes.
- [ ] mTLS com certificados de curta duração e rotação automática.
- [ ] Endpoints privados para serviços com dados classificados.
- [ ] DNS privado resolvendo endpoints em todos os ambientes.
- [ ] Autorização por identidade e registro das chamadas.

## Questões de compreensão

**1.** Por que o endereço IP é uma base fraca de confiança entre ambientes?

??? success "Resposta comentada"

    Porque muda, passa por NAT, é compartilhado e não identifica qual workload chamou; qualquer processo na mesma origem herdaria a confiança.

**2.** Como o private endpoint do Azure ajuda contra vazamento de dados?

??? success "Resposta comentada"

    Porque é mapeado a uma instância específica do recurso, não ao serviço inteiro; consumidores só se conectam àquele recurso, e o acesso a outros recursos do serviço é bloqueado.

**3.** O que o IAM Roles Anywhere exige do workload on-premises?

??? success "Resposta comentada"

    Um certificado X.509 emitido por uma CA registrada como trust anchor; em troca, o workload obtém credenciais temporárias de um papel que confia no serviço, restringido por condições na política de confiança.

## Exercício de tomada de decisão

!!! question "Cenário: integração de laudos da Lumen"

    O sistema de laudos no datacenter da Lumen precisa gravar arquivos em uma conta de armazenamento do Azure e notificar uma API do prontuário (também no Azure). Hoje usa uma chave de conta de armazenamento fixa e chama a API pelo endereço público. O servidor de laudos já está projetado no Azure pelo Azure Arc (Módulo 10 — Aula 03). Compare **A — manter a chave da conta, passando a usar o private endpoint**, **B — private endpoint e identidade gerenciada do servidor pelo Azure Arc, com RBAC no container de blobs** e **C — private endpoint e aplicação do Entra ID com credencial de certificado** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e detalhe o desenho.

**Objetivos avaliados:** Basear a confiança em identidade de workload; consumir serviços gerenciados por caminho privado e sem segredo fixo.

**Entrega esperada:** Matriz ponderada preenchida e desenho da integração (armazenamento, identidade, API e registro), em até uma página.

**Critérios de avaliação:**

- A chave fixa da conta de armazenamento deixa de existir.
- A permissão da identidade se limita a gravar no container de blobs dos laudos.
- O risco residual trata quem administra o servidor.

??? success "Resolução de referência"

    | Critério | Peso | A — Chave da conta pelo endpoint privado | B — Identidade gerenciada pelo Azure Arc | C — Aplicação com certificado |
    |:---|:---|:---|:---|:---|
    | Eliminação de segredo de longa duração | 3 | 1 | 3 | 2 |
    | Caminho privado | 2 | 3 | 3 | 3 |
    | Esforço de implantação | 1 | 3 | 2 | 2 |
    | Rastreabilidade da identidade | 2 | 1 | 3 | 3 |
    | **Total ponderado** | | **14** | **23** | **20** |

    - **Pesos:** a chave fixa da conta é o problema a resolver (peso 3); caminho privado e rastreabilidade pesam 2; o esforço pesa 1.
    - **Recomendação: B.**
    - **Armazenamento:** private endpoint da conta de armazenamento na VNet de Corp, alcançado pelo ExpressRoute com IPsec; acesso público desabilitado; zona DNS privada resolvida a partir do datacenter pelo DNS Private Resolver (Aula 02).
    - **Identidade:** substituir a chave da conta pela identidade gerenciada atribuída pelo sistema ao servidor no Azure Arc, com permissão de gravação apenas no container de blobs dos laudos via RBAC; desabilitar a autorização por chave compartilhada (propriedade `AllowSharedKeyAccess`) depois de confirmar nos logs que nenhum outro cliente a usa — a Microsoft recomenda migrar esses clientes para o Entra ID antes. A documentação do Arc registra que o token é obtido por um endpoint local e que só membros do grupo local Administrators ou Hybrid Agent Extension Applications (Windows), ou do grupo himds (Linux), conseguem obtê-lo — quem administra o servidor passa a poder agir como ele, o que torna o endurecimento e o controle de administradores parte do desenho.
    - **API do prontuário:** publicada por endpoint privado atrás de gateway que exige mTLS e valida a identidade do sistema de laudos.
    - **Registro:** logs de acesso ao armazenamento e do gateway no SIEM, com a identidade do chamador.
    - **Trade-off aceito e risco residual:** a identidade passa a valer para tudo o que roda no servidor com os grupos citados, e não para um processo específico; um administrador comprometido do servidor obtém a mesma permissão de gravação. O residual é limitado pelo escopo mínimo do RBAC (um container de blobs, só gravação) e pela detecção de uso fora do padrão.
    - **O que mudaria a decisão:** se o servidor não pudesse ser projetado pelo Arc, C seria a escolha, com rotação automatizada do certificado e guarda da chave privada em armazenamento protegido; se vários processos no servidor precisassem de permissões diferentes, a separação por aplicação (C) ou por SPIFFE ganharia peso.

    **Erros comuns:**

    - Considerar o private endpoint suficiente e manter a chave da conta.
    - Desabilitar a chave compartilhada sem verificar quem ainda a usa.
    - Tratar a identidade do servidor como identidade de um processo.

## Pontos-chave

- Confiança entre serviços vem de identidade, não de endereço.
- mTLS com certificados curtos e rotação automática.
- Endpoints privados levam serviços gerenciados para dentro da rede — com DNS privado.
- Credenciais temporárias atravessam ambientes por federação ou certificados.
- A rede reduz o alcance; a identidade decide.

## Referências

### Fundamentação principal

- SPIFFE. *Concepts*. *(Lido.)*
- NIST. *SP 800-207A — A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments*. *(PDF lido em 2026-10-29: Sec. 3.3, p. 10; Sec. 4.6.2, p. 18.)*
- Microsoft. *What is Azure Private Link?* Atualizado em 23/07/2026. *(Lido em 2026-10-23.)*
- Google Cloud. *Private Service Connect*. Atualizado em 26/10/2026. *(Lido; reconferido em 2026-11-04.)*
- AWS. *Control access to VPC endpoints using endpoint policies*. *(Lido.)*
- AWS. *What is IAM Roles Anywhere?* *(Lido.)*
- Microsoft. *Authenticate against Azure resources with Azure Arc-enabled servers*. Atualizado em 05/02/2026. *(Lido em 2026-11-04.)*
- Microsoft. *Prevent Shared Key authorization for an Azure Storage account*. Atualizado em 11/08/2026. *(Lido em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — IA-9, IA-3(1), SC-8(1), SC-23, AC-3, AC-4 e IA-5(7) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 6 e 12.

### Leitura complementar

- NIST. *SP 800-204 — Security Strategies for Microservices-based Application Systems*.
- Microsoft. *Workload identity federation*.
- Google Cloud. *Workload Identity Federation*.
- IETF. *RFC 9846 — TLS 1.3*. 2026.

### Aplicação prática

- Escolha uma integração entre ambientes do seu contexto e redesenhe-a com identidade de workload, mTLS e endpoint privado, listando os testes de cada camada.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
