---
id: M10-L03
title: "Aula 03 — Defender for Cloud, Azure Policy e Azure Arc"
public_title: "Módulo 10 — Aula 03 — Defender for Cloud, Azure Policy e Azure Arc"
description: Governança e postura no Azure e além dele — Azure Policy com seus efeitos e ordem de avaliação, atribuída pela hierarquia de management groups; Azure Arc para projetar servidores e clusters externos no Azure Resource Manager; e Microsoft Defender for Cloud como CNAPP, com CSPM, proteção de workloads e cobertura multicloud.
domain: cloud-security
tier: professional
status: published
prerequisites: [M10-L01, M09-L06]
objectives:
  - Escolher o efeito de Azure Policy adequado a cada requisito e prever a ordem de avaliação.
  - Organizar políticas e iniciativas pela hierarquia, com exceções governadas.
  - Estender governança e postura a servidores e clusters fora do Azure com Azure Arc.
  - Situar Foundational CSPM, Defender CSPM e os planos de proteção de workloads do Defender for Cloud.
minutes: 75
sources: [AZURE-POLICY-EFFECTS, AZURE-LZ-MANAGEMENT-GROUPS, AZURE-ARC-OVERVIEW, MS-DEFENDER-FOR-CLOUD, AZURE-WAF-SECURITY-CHECKLIST, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [MS-SC100-GUIDE, AWS-SECURITY-HUB-CSPM, GCP-SCC-OVERVIEW]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 03 — Defender for Cloud, Azure Policy e Azure Arc { #defender-for-cloud-azure-policy-e-azure-arc }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M10-L03</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Três serviços sustentam a governança e a postura no ecossistema Azure. O **Azure Policy** transforma regras em código avaliado a cada criação ou alteração de recurso — pode impedir, registrar, modificar ou completar configurações. O **Azure Arc** projeta servidores, clusters Kubernetes e instâncias SQL Server de fora do Azure no Azure Resource Manager, para que recebam as mesmas políticas, o mesmo RBAC e as mesmas ferramentas. O **Microsoft Defender for Cloud** avalia a postura de Azure, AWS e Google Cloud e protege workloads com planos específicos. A aula mostra como escolher efeitos de política, onde atribuí-los e como os três se combinam em ambientes híbridos e multicloud.

**Pré-requisitos:** [Azure Landing Zones](01-azure-waf-caf-landing-zones.md) e [Detecção e governança na AWS](../09-aws/06-detection-governance.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher o efeito de Azure Policy adequado a cada requisito e prever a ordem de avaliação.
- Organizar políticas e iniciativas pela hierarquia, com exceções governadas.
- Estender governança e postura a servidores e clusters fora do Azure com Azure Arc.
- Situar Foundational CSPM, Defender CSPM e os planos de proteção de workloads do Defender for Cloud.

## Conceito

### Azure Policy: efeitos

Cada definição de política tem **um único efeito**, que determina o que acontece quando a regra corresponde. Os efeitos documentados:

| Efeito | O que faz |
|:---|:---|
| `deny` | Impede criar ou alterar um recurso não conforme |
| `denyAction` | Impede uma operação específica, como excluir |
| `audit` | Registra o recurso como não conforme, sem bloquear |
| `auditIfNotExists` | Registra quando um recurso relacionado (extensão, configuração) não existe ou não corresponde |
| `append` | Acrescenta campos à requisição antes de salvar |
| `modify` | Adiciona, altera ou remove propriedades (incluindo tags) na criação ou alteração |
| `deployIfNotExists` | Implanta um recurso ou configuração relacionada quando falta |
| `manual` | Permite atestar conformidade manualmente |
| `disabled` | Desliga a avaliação da regra |
| `addToNetworkGroup`, `mutate` | Efeitos para cenários específicos (grupos de rede, alteração de propriedades) |

A **ordem de avaliação** em criações e alterações importa: `disabled` primeiro; depois `append` e `modify` (que podem alterar a requisição e evitar um `deny` ou `audit`); depois `deny` — antes de `audit`, para evitar registro duplicado —; depois `audit`, `manual`, `auditIfNotExists` e, por último, `denyAction`. Após uma requisição bem-sucedida, `auditIfNotExists` e `deployIfNotExists` avaliam se é preciso registrar ou agir.

Políticas são agrupadas em **iniciativas** e **atribuídas** em management groups, assinaturas ou grupos de recursos; as assinaturas herdam o que é atribuído acima (Aula 01).

### Azure Arc

O **Azure Arc** oferece uma plataforma de gestão consistente para recursos fora do Azure, **projetando-os no Azure Resource Manager**:

- **Servidores** Windows e Linux físicos ou virtuais fora do Azure; VMs em VMware vCenter, SCVMM e Azure Local.
- **Clusters Kubernetes** de várias distribuições, onde estiverem.
- **SQL Server** e serviços de dados.

Projetados, esses recursos recebem **Azure Policy**, **RBAC**, **tags** e **management groups**; serviços como Defender for Cloud e Azure Monitor podem ser usados neles, cobrados conforme cada serviço.

### Microsoft Defender for Cloud

A Microsoft descreve o Defender for Cloud como uma **CNAPP** com três componentes:

- **CSPM** — **Foundational CSPM** (gratuito: gestão centralizada de políticas, **secure score**, conexão multicloud, painel) e **Defender CSPM** (pago: governança, conformidade regulatória, *cloud security explorer*, **análise de caminhos de ataque**, postura de dados e de IA).
- **DevSecOps** — conexão com repositórios Azure DevOps, GitHub e GitLab, correlacionando achados de código (IaC mal configurada, segredos expostos) com a nuvem.
- **CWPP** — planos de proteção para servidores (Azure, AWS, GCP e on-premises), storage, bancos de dados, containers, App Service, Key Vault, Resource Manager, DNS, APIs e serviços de IA. Para novas assinaturas, os alertas de atividade suspeita de DNS fazem parte do **Defender for Servers Plano 2**; o Defender for DNS só continua como plano separado para quem já o tinha.

O **Microsoft cloud security benchmark (MCSB)** é aplicado a Azure, AWS e Google Cloud; contas AWS e projetos Google Cloud são conectados por métodos **sem agente**.

## Fundamentos técnicos

### A combinação

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l03-governance-posture.mmd"
```

<figcaption>Figura 1 — Azure Policy aplicada a assinaturas e, via Azure Arc, a recursos externos; Defender for Cloud avaliando a postura em Azure, recursos com Arc, AWS e Google Cloud, e enviando recomendações e alertas ao SIEM e aos donos.</figcaption>
</figure>

### Escolher o efeito

A pergunta é: **qual o custo de deixar acontecer e qual o custo de impedir?**

| Requisito | Efeito adequado | Por quê |
|:---|:---|:---|
| Nenhum recurso fora das regiões aprovadas | `deny` | Violação difícil de reverter depois (dados já gravados) |
| Contas de storage sem acesso público | `deny`, que bloqueia novos recursos e marca os existentes como não conformes, sem alterá-los; plano de correção para os existentes | Evita novos problemas e mostra o legado a corrigir |
| Logs de diagnóstico enviados ao workspace central | `deployIfNotExists` | Completa a configuração sem depender de cada time |
| Tag de dono e classificação | `modify` (herdar da assinatura) ou `deny` (exigir) | Depende de quem deve informar o valor |
| Bloqueio de exclusão do workspace de logs | `denyAction` | Protege a operação, não a configuração |
| Requisito de processo, não técnico | `manual` | Conformidade atestada com evidência |

Boas práticas que derivam da ordem de avaliação e da herança: começar novas políticas em `audit` para medir impacto; atribuir na menor quantidade de escopos possível; **limitar o que vai na raiz**; registrar **isenções** (exemptions) com prazo e dono, como qualquer exceção (Módulo 2 — Aula 04).

### Postura em várias nuvens

| Decisão | Opções | Critério |
|:---|:---|:---|
| Ferramenta de postura multicloud | Defender for Cloud com conectores; ferramenta nativa de cada nuvem; CNAPP de terceiro | Onde o SOC já trabalha; profundidade por nuvem; custo |
| Padrão de referência | MCSB; CIS por nuvem; padrão regulatório (PCI DSS) | Requisito do negócio e do auditor |
| Servidores fora do Azure | Azure Arc + Defender for Servers; agentes de outro fornecedor | Uniformidade de políticas e de resposta |

A escolha costuma ser guiada pelo **SOC**: uma ferramenta de postura que o SOC não usa produz relatórios, não ação (Módulo 11 — Aula 06).

## Exemplo empresarial

!!! example "Lumen Saúde — servidores on-premises sob as mesmas regras"

    A Lumen tem 140 servidores Linux nas clínicas e no datacenter (Módulo 8) e workloads no Azure. A auditoria encontrou baselines diferentes em cada ambiente.

    Decisões:

    - **Azure Arc** nos servidores on-premises, organizados no management group **Local** (landing zones híbridas) da hierarquia das Azure Landing Zones (Aula 01).
    - **Iniciativa de baseline Linux** atribuída ao management group, com `auditIfNotExists` para configurações do sistema e `deployIfNotExists` para o agente de monitoração.
    - **Defender for Servers** nos servidores com Arc e nas VMs do Azure, com alertas no SIEM.
    - **Defender CSPM** nas assinaturas de produção, pela análise de caminhos de ataque do portal do paciente.
    - **Painel único** de conformidade para Azure e on-premises, apresentado mensalmente ao comitê de riscos (Módulo 3 — Aula 08).

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Regras | Documentos e revisões manuais | Azure Policy atribuída pela hierarquia |
| Efeito | Tudo em `deny` de uma vez, ou tudo em `audit` para sempre | `audit` para medir, `deny` para invariantes, `deployIfNotExists` para completar |
| Servidores externos | Ferramentas separadas | Azure Arc com as mesmas políticas e o mesmo RBAC |
| Postura | Relatório anual | Secure score e recomendações contínuas, com dono |
| Multicloud | Uma ferramenta por nuvem, sem visão comum | Visão consolidada escolhida pelo SOC |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os serviços do Azure que os implementam:

| Controle ou padrão | Objetivo na governança e postura | Referência |
|:---|:---|:---|
| Configuração de referência | Iniciativas de política como baseline versionada, herdada pela hierarquia | SP 800-53: CM-2 (Baseline Configuration) |
| Parâmetros de configuração com automação | Efeitos `deny`, `modify` e `deployIfNotExists` aplicando e verificando a configuração | SP 800-53: CM-6 (Configuration Settings); CM-6(1) (Automated Management, Application, and Verification) |
| Inventário | Recursos fora do Azure projetados pelo Arc no mesmo inventário | SP 800-53: CM-8 (System Component Inventory) |
| Monitoração contínua | Conformidade por iniciativa, secure score e recomendações com dono | SP 800-53: CA-7 (Continuous Monitoring); PM-31 (Continuous Monitoring Strategy) |
| Monitoração e vulnerabilidades de workloads | Planos do Defender com alertas no SIEM | SP 800-53: SI-4 (System Monitoring); RA-5 (Vulnerability Monitoring and Scanning) |
| Configuração segura e vulnerabilidades | Baselines e avaliação contínua | CIS v8.1: Controles 4 (Secure Configuration of Enterprise Assets and Software) e 7 (Continuous Vulnerability Management) |
| Benchmark do provedor | Recomendações de postura para Azure, AWS e Google Cloud | Microsoft cloud security benchmark (MCSB) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** Arc e Defender for Servers estendem governança e proteção a servidores locais.
- **Cloud:** Azure Policy é nativo do Azure; na AWS e no Google Cloud, os equivalentes são SCPs/Config e Organization Policy (Aula 06).
- **Híbrido e multicloud:** o Defender for Cloud conecta AWS e Google Cloud sem agentes; a decisão de usá-lo como ferramenta única depende do SOC e da profundidade exigida em cada nuvem.

## Como especificar e implementar

- "Políticas são agrupadas em iniciativas, versionadas em repositório e atribuídas por management group; novas políticas começam em `audit`."
- "Invariantes de segurança (regiões, acesso público, proteção de logs) usam `deny` ou `denyAction`."
- "Configurações obrigatórias de monitoração usam `deployIfNotExists`."
- "Isenções têm dono, prazo e justificativa."
- "Servidores e clusters fora do Azure que hospedam workloads de produção são projetados com Azure Arc e recebem as mesmas iniciativas."
- "Recomendações do Defender for Cloud têm dono e prazo por severidade."

## Trade-offs, limitações e antipadrões

- **Trade-off:** `deny` protege e pode bloquear implantações legítimas; `audit` não bloqueia e pode virar ruído permanente.
- **Limitação:** políticas normalmente não corrigem recursos existentes sem tarefas de remediação.
- **Limitação:** a cobertura multicloud do Defender varia por plano e por nuvem — conferir a matriz de suporte.
- **Antipadrão — centenas de políticas na raiz.**
- **Antipadrão — secure score como meta em si**, sem relação com risco.
- **Antipadrão — Arc implantado sem governar quem administra os recursos projetados.**

## Como validar

- Tentar criar recurso em região não permitida: deve ser negado com mensagem clara.
- Conferir o relatório de conformidade por iniciativa e escopo.
- Listar isenções vencidas.
- Confirmar que servidores com Arc aparecem com a mesma iniciativa e que alertas chegam ao SIEM.
- Revisar caminhos de ataque do Defender CSPM para o workload mais crítico.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Invariantes bloqueiam o que proíbem | Tentativas negadas, com a mensagem e o registro da política |
| Nenhuma isenção vencida | Lista de isenções com data de expiração e dono |
| Servidores com Arc recebem as mesmas iniciativas que as VMs do Azure | Relatório de conformidade por escopo, com os dois tipos de recurso |
| Alertas do Defender chegam ao SIEM e abrem caso | Alerta de teste com horário de chegada |
| Nova política passou por período em `audit` antes do `deny` | Histórico da atribuição com as datas de cada efeito |

## Como apresentar e justificar

- **Para a diretoria:** "As regras agora valem igual para servidores das clínicas e da nuvem, e vemos o desvio no mesmo painel."
- **Para os times:** "Políticas novas começam só registrando; viram bloqueio depois que todos tiveram tempo de se ajustar."
- **Para o auditor:** "Política como código, herdada pela hierarquia, com isenções com prazo e evidência de conformidade contínua."

## Checklist de revisão arquitetural

- [ ] Iniciativas versionadas e atribuídas pela hierarquia.
- [ ] Efeito escolhido por requisito.
- [ ] Isenções com dono e prazo.
- [ ] Recursos externos críticos projetados com Arc.
- [ ] Defender for Cloud com planos adequados e alertas no SIEM.
- [ ] Decisão de ferramenta de postura multicloud registrada.

## Questões de compreensão

**1.** Por que uma política `modify` pode impedir que uma `deny` seja acionada?

??? success "Resposta comentada"

    Porque `append` e `modify` são avaliados antes de `deny` e podem alterar a requisição — por exemplo, acrescentando a tag exigida —, tornando-a conforme.

**2.** Qual efeito usar para impedir a exclusão do workspace central de logs, mas permitir alterações de configuração?

??? success "Resposta comentada"

    `denyAction`, que bloqueia uma operação específica, como a exclusão, em vez de avaliar a configuração do recurso.

**3.** O que o Azure Arc permite fazer com um servidor Linux do datacenter?

??? success "Resposta comentada"

    Projetá-lo no Azure Resource Manager para receber Azure Policy, RBAC, tags e management groups e usar serviços como Defender for Cloud e Azure Monitor, cobrados conforme cada serviço.

**4.** Qual a diferença entre Foundational CSPM e Defender CSPM?

??? success "Resposta comentada"

    O Foundational é gratuito e oferece políticas, secure score, conexão multicloud e painel; o Defender CSPM é pago e acrescenta governança, conformidade regulatória, cloud security explorer, análise de caminhos de ataque e postura de dados e de IA.

## Exercício de tomada de decisão

!!! question "Cenário: quatro requisitos, quatro efeitos"

    A Aurora precisa implementar no Azure: (1) chaves do Key Vault com proteção contra exclusão; (2) todas as VMs com o agente de monitoração; (3) nenhum IP público em assinaturas Corp; (4) evidência anual de que o plano de continuidade foi testado. Há três estratégias de publicação em discussão: **A — tudo em `deny` (ou no efeito final) desde o primeiro dia**, **B — efeito escolhido por requisito, com período em `audit` e remediação antes do efeito final** e **C — tudo em `audit`, com relatório mensal**. Compare as estratégias com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e, para cada requisito, escolha efeito e escopo.

**Objetivos avaliados:** Escolher o efeito de Azure Policy adequado a cada requisito; organizar o escopo e as exceções pela hierarquia.

**Entrega esperada:** Matriz ponderada preenchida e uma tabela com efeito, escopo e tratamento dos recursos existentes para cada requisito, em até uma página.

**Critérios de avaliação:**

- Cada requisito recebe o efeito que o realiza, inclusive o que não é verificável por configuração.
- O plano trata os recursos existentes, e não só os novos.
- As isenções têm dono e prazo.

??? success "Resolução de referência"

    | Critério | Peso | A — Efeito final desde o início | B — Por requisito, com `audit` e remediação | C — Só `audit` |
    |:---|:---|:---|:---|:---|
    | Proteção das invariantes | 3 | 3 | 3 | 1 |
    | Risco de quebrar ambientes existentes | 3 | 1 | 3 | 3 |
    | Esforço de publicação | 1 | 2 | 2 | 3 |
    | Evidência para auditoria | 2 | 2 | 3 | 2 |
    | **Total ponderado** | | **18** | **26** | **19** |

    - **Pesos:** proteger as invariantes é o objetivo, e quebrar a produção é o risco que faz times pedirem isenções permanentes (peso 3); a evidência pesa 2; o esforço pesa 1.
    - **Recomendação: B**, com os efeitos abaixo:

    1. **Proteção contra exclusão do Key Vault:** `deny` atribuída ao intermediate root — bloqueia novos cofres sem a proteção e marca os existentes como não conformes, sem alterá-los —, com plano de correção com dono para os existentes.
    2. **Agente de monitoração:** `deployIfNotExists` no management group Landing zones, com identidade gerenciada para a remediação; tarefa de remediação para VMs existentes.
    3. **Sem IP público em Corp:** `deny` no management group Corp, após quatro semanas em `audit`; isenções registradas com prazo para casos legítimos.
    4. **Teste do plano de continuidade:** `manual`, com evidência anexada pelo dono do plano; prazo anual.

    Em todos: iniciativa versionada, publicação em `audit` primeiro quando houver risco de quebra, comunicação aos times e painel de conformidade.

    - **Sensibilidade:** acrescentar a visibilidade do impacto antes da mudança (peso 2; nota 1 para A e 3 para B e C) e a governança de exceções (peso 2; nota 1 para A e C e 3 para B) aumenta a vantagem de B sobre C de 7 para 11 pontos e não muda a escolha.
    - **Trade-off aceito e risco residual:** durante as semanas em `audit`, um IP público novo em Corp ainda pode ser criado; o residual é tratado com alerta para cada recurso não conforme criado no período e correção em prazo curto. O `manual` depende da honestidade da evidência anexada — por isso o dono do plano anexa o relatório do teste, não uma declaração.
    - **O que mudaria a decisão:** um incidente em curso com IP público exposto justificaria `deny` imediato em Corp (estratégia A só para esse requisito), aceitando a quebra; um ambiente novo, sem legado, dispensaria o período em `audit`.

    **Erros comuns:**

    - Supor que `deny` corrige recursos que já existem.
    - Deixar tudo em `audit` e chamar o relatório de controle preventivo.
    - Aplicar no intermediate root uma regra que só vale para Corp.

## Pontos-chave

- Azure Policy tem um efeito por definição; a ordem de avaliação influencia o resultado.
- `audit` mede, `deny` protege invariantes, `deployIfNotExists` completa configurações.
- Azure Arc leva políticas, RBAC e ferramentas a recursos fora do Azure.
- Defender for Cloud combina CSPM, DevSecOps e CWPP, com cobertura de AWS e Google Cloud.
- A ferramenta de postura certa é a que o SOC usa para agir.

## Referências

### Fundamentação principal

- Microsoft. *Azure Policy definitions effect basics*. Atualizado em 04/03/2025. <https://learn.microsoft.com/en-us/azure/governance/policy/concepts/effect-basics>. *(Lido em 2026-10-23; efeitos e ordem de avaliação reconferidos em 2026-10-29.)*
- Microsoft. *Management groups — resource organization design area*. *(Lido.)*
- Microsoft. *Azure Arc overview*. *(Lido.)*
- Microsoft. *What is Microsoft Defender for Cloud?* Atualizado em 10/08/2026. *(Lido; planos e situação do Defender for DNS reconferidos em 2026-10-29.)*
- Microsoft. *Security design review checklist* — SE:01 e SE:10. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CM-2, CM-6, CM-6(1), CM-8, CA-7, PM-31, SI-4 e RA-5 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 4 e 7.

### Leitura complementar

- Microsoft. *Study guide for Exam SC-100*.
- AWS. *What is AWS Security Hub CSPM?*
- Google Cloud. *Security Command Center overview*.

### Aplicação prática

- Escreva uma iniciativa com cinco políticas para uma landing zone fictícia, indicando efeito, escopo, plano de publicação (de `audit` a `deny`) e processo de isenção.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
