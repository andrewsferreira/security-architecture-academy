---
id: M10-L01
title: "Aula 01 — Azure Well-Architected, Cloud Adoption Framework e Azure Landing Zones"
public_title: "Módulo 10 — Aula 01 — Azure Well-Architected, Cloud Adoption Framework e Azure Landing Zones"
description: Os três referenciais da Microsoft para arquitetura no Azure e como se relacionam — o pilar de segurança do Well-Architected com cinco princípios e doze recomendações, o Cloud Adoption Framework com sete fases e as Azure Landing Zones com platform e workload landing zones, áreas de design e a hierarquia recomendada de management groups.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L01, M09-L02]
objectives:
  - Situar Well-Architected, Cloud Adoption Framework e Azure Landing Zones e saber quando usar cada um.
  - Aplicar os princípios e a checklist do pilar de segurança do Well-Architected a um workload.
  - Desenhar a hierarquia de management groups e a distribuição de assinaturas seguindo as recomendações da Microsoft.
  - Comparar a landing zone do Azure com a organização multi-conta da AWS.
minutes: 75
sources: [AZURE-WAF-SECURITY, AZURE-WAF-SECURITY-CHECKLIST, AZURE-CAF-OVERVIEW, AZURE-LANDING-ZONE, AZURE-LZ-DESIGN-AREAS, AZURE-LZ-MANAGEMENT-GROUPS, AZURE-DENY-ASSIGNMENTS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AZURE-WAF-PILLARS, MS-MCRA, AWS-SRA]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 01 — Azure Well-Architected, Cloud Adoption Framework e Azure Landing Zones { #azure-well-architected-cloud-adoption-framework-e-azure-landing-zones }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M10-L01</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A Microsoft oferece três referenciais que se complementam e costumam ser confundidos. O **Well-Architected Framework** orienta o desenho de **cada workload**. O **Cloud Adoption Framework (CAF)** orienta a **jornada de adoção** da organização, da estratégia à operação. As **Azure Landing Zones**, parte da fase *Ready* do CAF, definem o **ambiente** em que os workloads vivem: identidade, rede, governança, gestão e segurança compartilhadas. Esta aula mostra o que cada um pede em segurança e como a hierarquia de management groups e assinaturas do Azure cumpre o papel que OUs e contas cumprem na AWS.

**Pré-requisitos:** [Security Pillar e responsabilidade compartilhada](../09-aws/01-security-pillar-shared-responsibility.md) e [Organizations e landing zones na AWS](../09-aws/02-organizations-landing-zones.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Situar Well-Architected, Cloud Adoption Framework e Azure Landing Zones e saber quando usar cada um.
- Aplicar os princípios e a checklist do pilar de segurança do Well-Architected a um workload.
- Desenhar a hierarquia de management groups e a distribuição de assinaturas seguindo as recomendações da Microsoft.
- Comparar a landing zone do Azure com a organização multi-conta da AWS.

## Conceito

### Três referenciais, três escopos

| Referencial | Escopo | Pergunta que responde |
|:---|:---|:---|
| **Azure Well-Architected Framework** | Workload | Este workload é seguro, confiável, eficiente…? |
| **Cloud Adoption Framework** | Organização e jornada | Como adotar o Azure de forma ordenada? |
| **Azure Landing Zones** | Ambiente compartilhado | Onde e com quais guardrails os workloads serão implantados? |

### O pilar de segurança do Well-Architected

A página do pilar de segurança apresenta **cinco princípios de design**:

1. **Planejar a prontidão de segurança** (*plan your security readiness*).
2. **Projetar para proteger a confidencialidade.**
3. **Projetar para proteger a integridade.**
4. **Projetar para proteger a disponibilidade.**
5. **Sustentar e evoluir a postura de segurança.**

A estrutura em confidencialidade, integridade e disponibilidade é proposital: o pilar se apresenta como orientação para garantir esses três atributos de dados e sistemas. A **checklist de revisão de design** desdobra os princípios em doze recomendações, de SE:01 a SE:12:

| Código | Recomendação |
|:---|:---|
| SE:01 | Estabelecer uma baseline de segurança |
| SE:02 | Alinhar o ciclo de desenvolvimento seguro |
| SE:03 | Classificar e rotular dados |
| SE:04 | Criar segmentação e perímetros intencionais |
| SE:05 | Implementar gestão de identidade e acesso rigorosa |
| SE:06 | Isolar, filtrar e controlar o tráfego de rede |
| SE:07 | Cifrar dados com padrões modernos |
| SE:08 | Endurecer todos os componentes do workload |
| SE:09 | Proteger segredos de aplicação |
| SE:10 | Implementar estratégia holística de monitoração |
| SE:11 | Estabelecer regime abrangente de testes |
| SE:12 | Definir e testar procedimentos de resposta a incidentes |

### O Cloud Adoption Framework

O CAF organiza a adoção em **sete fases** numeradas, cada uma com uma decisão central:

| Fase | Pergunta |
|:---|:---|
| **Strategy** | Como deve ser nossa adoção do Azure? |
| **Plan** | Como vamos nos preparar? |
| **Ready** | Como vamos construir nossa landing zone? |
| **Adopt** | Como vamos migrar, modernizar e construir workloads? |
| **Govern** | Como vamos controlar o ambiente? |
| **Secure** | Como vamos protegê-lo? |
| **Manage** | Como vamos operá-lo e otimizá-lo ao longo do tempo? |

A página do CAF numera as fases, mas não diz que uma termina antes da outra. A leitura desta trilha é que **Govern**, **Secure** e **Manage** descrevem atividades contínuas da operação — **Secure** não é uma etapa que se conclui e se deixa para trás.

### Azure Landing Zones

A Microsoft define uma Azure landing zone como uma arquitetura comprovada e flexível para **governar, proteger e escalar um ambiente com várias assinaturas**. Ela tem dois componentes:

- **Platform landing zone** — a base centralizada de governança, segurança e recursos compartilhados; a maioria das organizações deve ter **uma por tenant do Entra ID**.
- **Workload landing zones** — os ambientes em que os times implantam seus workloads, dentro dos guardrails da plataforma; cada workload tem uma, que pode conter assinaturas de desenvolvimento, teste e produção.

Antes de construir, a organização define requisitos nas **áreas de design**: billing e tenant; identidade e acesso; organização de recursos; topologia de rede e conectividade; segurança; gestão; governança; automação da plataforma e DevOps. Uma orientação da página resume a filosofia: **centralizar apenas as capacidades que trazem benefício claro** de governança, operação ou custo para vários workloads.

## Fundamentos técnicos

### Hierarquia de management groups

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l01-alz-hierarchy.mmd"
```

<figcaption>Figura 1 — Hierarquia recomendada de management groups: intermediate root, Platform, Landing zones (Corp, Online, Local), Sandboxes e Decommissioned; Azure Policy atribuída nos grupos e herdada pelas assinaturas.</figcaption>
</figure>

As recomendações da área de design de organização de recursos são diretas e, várias delas, contraintuitivas para quem vem de ambientes tradicionais:

- **Manter a hierarquia rasa**, idealmente com três a quatro níveis (o limite técnico é seis, sem contar a raiz e as assinaturas).
- **Não criar management groups por ambiente** (produção, teste, desenvolvimento) — ambientes são **assinaturas** dentro do mesmo grupo.
- **Não criar management groups só para modelar regiões**; quando houver exigência regulatória de localização (residência, soberania de dados), a página orienta criar uma estrutura baseada em localização.
- **Configurar um management group padrão** para novas assinaturas, para que nenhuma fique na raiz; a página aponta o de *sandbox* como bom candidato.
- **Não dar RBAC a times de workload em escopo de management group**; o acesso é concedido na assinatura ou no grupo de recursos, normalmente pelo processo de *subscription vending*. Times de plataforma podem ter RBAC nesse escopo, controlado por PIM.
- **Limitar as atribuições de Azure Policy na raiz**, para não dificultar a depuração de políticas herdadas.
- Usar **tags**, exigidas por Azure Policy, para agrupar recursos sem aprofundar a hierarquia.

### Paralelo com a AWS

| Conceito | AWS | Azure |
|:---|:---|:---|
| Fronteira de identidade | Organização (com IdP federado) | Tenant do Microsoft Entra ID |
| Agrupamento para guardrails | OUs | Management groups |
| Unidade de isolamento e faturamento | Conta | Assinatura (e grupos de recursos dentro dela) |
| Guardrails | SCPs e RCPs | Azure Policy (deny assignments existem, mas são criados pelo Azure — por exemplo, por deployment stacks —, não diretamente pelo cliente; Aula 02) |
| Contas/assinaturas de plataforma | Security Tooling, Log Archive, Network, Shared Services | Identity, Management, Connectivity, Security |
| Provisionamento padronizado | Account Factory / vending | Subscription vending |
| Referência | AWS SRA | Azure Landing Zones |

Uma diferença importante: no Azure, a mesma hierarquia serve para **governança** (Azure Policy) e **acesso** (RBAC herdado). Isso torna a recomendação de não conceder RBAC amplo em management groups especialmente relevante.

## Exemplo empresarial

!!! example "Lumen Saúde — da assinatura única à landing zone"

    A Lumen começou no Azure com uma assinatura usada por três projetos: o portal do paciente, um ambiente de testes de integração com laboratórios e máquinas de um fornecedor de prontuário. O RBAC tinha 23 Owners.

    A arquitetura-alvo, seguindo as Azure Landing Zones:

    | Management group | Assinaturas |
    |:---|:---|
    | Platform/Identity | identidade (DCs para aplicações legadas) |
    | Platform/Management | logs e monitoração |
    | Platform/Connectivity | hub com firewall, ExpressRoute e DNS privado |
    | Platform/Security | SIEM |
    | Landing zones/Corp | prontuario-prod, prontuario-hml |
    | Landing zones/Online | portal-paciente-prod, portal-paciente-dev |
    | Sandboxes | sandbox-dados |
    | Decommissioned | assinatura original, após a migração |

    Políticas no intermediate root: regiões permitidas e logs de diagnóstico obrigatórios; no management group Corp: proibição de IP público. Owners passaram a ser só do time de plataforma, com PIM; times de workload recebem Contributor na própria assinatura.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Estrutura | Uma assinatura por departamento ou "tudo em uma" | Platform e workload landing zones |
| Ambientes | Management groups prod, dev, teste | Assinaturas por ambiente no mesmo grupo |
| Acesso | Owners amplos, RBAC no topo | RBAC na assinatura via vending; PIM para a plataforma |
| Governança | Revisões manuais | Azure Policy herdada da hierarquia |
| Revisão de workload | Ad hoc | Checklist SE:01–SE:12 do Well-Architected |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, ao lado dos referenciais da Microsoft:

| Controle ou padrão | Objetivo na landing zone do Azure | Referência |
|:---|:---|:---|
| Arquitetura de segurança e arquitetura corporativa | Landing zone e workloads desenhados contra referenciais, com desvios registrados | SP 800-53: PL-8 (Security and Privacy Architectures); PM-7 (Enterprise Architecture) |
| Particionamento | Assinaturas por workload e ambiente como domínios separados | SP 800-53: SC-32 (System Partitioning) |
| Configuração de referência | Azure Policy herdada da hierarquia como baseline | SP 800-53: CM-2 (Baseline Configuration) |
| Privilégio da plataforma sob demanda | RBAC em management group só para a plataforma, ativado por PIM | SP 800-53: AC-2(6) (Dynamic Privilege Management); AC-6(5) (Privileged Accounts) |
| Gestão de acessos | RBAC dos times de workload na assinatura, concedido pelo vending | CIS v8.1: Controle 6 (Access Control Management) |
| Configuração segura | Políticas de região, diagnóstico e exposição aplicadas por padrão | CIS v8.1: Controle 4 (Secure Configuration of Enterprise Assets and Software) |
| Referenciais do provedor | Workload, jornada e ambiente | Azure Well-Architected (SE:01–SE:12); Cloud Adoption Framework; Azure Landing Zones |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a área de design de identidade e a de rede tratam diretamente da integração com AD e datacenter (Aula 02 e Módulo 11).
- **Cloud:** os três referenciais são específicos do Azure, mas a separação workload × ambiente × jornada é útil em qualquer nuvem.
- **Híbrido:** o management group **Local** e o Azure Arc (Aula 03) estendem a governança a recursos fora do Azure.

## Como especificar e implementar

- "O ambiente Azure segue as Azure Landing Zones: uma platform landing zone por tenant e workload landing zones por workload."
- "Ambientes são separados por assinatura, não por management group."
- "Novas assinaturas caem em management group padrão com políticas restritivas até serem movidas pelo vending."
- "Times de workload recebem RBAC na própria assinatura; RBAC em management groups é restrito à plataforma, com PIM."
- "Todo workload passa pela checklist SE:01–SE:12 na revisão de arquitetura."

## Trade-offs, limitações e antipadrões

- **Trade-off:** centralizar rede e segurança na plataforma simplifica o controle e cria dependência do time de plataforma.
- **Limitação:** os referenciais são orientações do fornecedor, não obrigações; a organização decide o que adota e registra os desvios.
- **Antipadrão — management groups por ambiente.**
- **Antipadrão — Owner em escopo de management group para times de workload.**
- **Antipadrão — dezenas de políticas na raiz** que ninguém consegue depurar.

## Como validar

- Listar assinaturas fora da hierarquia ou na raiz: deve ser zero.
- Listar atribuições de RBAC em management groups e confirmar que são só da plataforma, elegíveis no PIM.
- Tentar criar recurso proibido (região não permitida, IP público em Corp) e conferir o bloqueio.
- Revisar um workload com a checklist SE:01–SE:12 e registrar evidências.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhuma assinatura na raiz ou fora da hierarquia | Consulta da hierarquia de management groups |
| RBAC em management group só para a plataforma, elegível no PIM | Lista de atribuições por escopo, sem atribuições ativas permanentes de times de workload |
| Políticas obrigatórias bloqueiam o que proíbem | Tentativas de criar recurso em região não permitida e IP público em Corp negadas |
| Workloads revisados pela checklist antes da produção | Registro da revisão com evidência por recomendação |

## Como apresentar e justificar

- **Para a diretoria:** "Organizamos o Azure como um condomínio: a infraestrutura comum é da plataforma, cada time tem seu apartamento e as regras valem para todos."
- **Para os times de produto:** "Vocês recebem assinaturas prontas por ambiente, com Contributor; as regras que não podem ser quebradas já estão aplicadas."
- **Para o auditor:** "Políticas herdadas pela hierarquia e privilégio na plataforma só por ativação com aprovação."

## Checklist de revisão arquitetural

- [ ] Platform e workload landing zones definidas.
- [ ] Hierarquia rasa; ambientes como assinaturas.
- [ ] Management group padrão para novas assinaturas.
- [ ] RBAC de workload na assinatura; plataforma com PIM.
- [ ] Políticas na raiz limitadas e documentadas.
- [ ] Revisão de workloads pela checklist SE:01–SE:12.

## Questões de compreensão

**1.** Qual a diferença de escopo entre o Well-Architected Framework e as Azure Landing Zones?

??? success "Resposta comentada"

    O Well-Architected orienta o desenho de cada workload; as landing zones definem o ambiente compartilhado — identidade, rede, governança, gestão e segurança — no qual os workloads são implantados.

**2.** Por que a Microsoft recomenda não criar management groups para produção, teste e desenvolvimento?

??? success "Resposta comentada"

    Porque ambientes devem ser separados por assinaturas dentro do mesmo grupo, mantendo a hierarquia rasa e as mesmas políticas de segurança e conformidade para o workload; diferenças de ambiente são tratadas na assinatura.

**3.** Qual é o equivalente, no Azure, da conta AWS como unidade de isolamento?

??? success "Resposta comentada"

    A assinatura, que agrupa recursos, define fronteira de faturamento e recebe RBAC e políticas; grupos de recursos subdividem a assinatura.

## Exercício de tomada de decisão

!!! question "Cenário: onde colocar o novo workload da Lumen"

    A Lumen vai criar um serviço de agendamento que precisa: receber acessos de pacientes pela internet, chamar o sistema de prontuário (em Corp) e ser operado por um time externo contratado. O time propõe criar um management group "Agendamento" com Owner para o fornecedor. Compare **A — management group próprio com Owner para o fornecedor**, **B — workload landing zone sob Online, com acesso do fornecedor por assinatura** e **C — assinaturas em Corp, porque o serviço chama o prontuário** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e defina o modelo de acesso.

**Objetivos avaliados:** Desenhar a hierarquia de management groups e a distribuição de assinaturas; definir o acesso de um fornecedor com escopo mínimo.

**Entrega esperada:** Matriz ponderada preenchida, localização do workload na hierarquia e modelo de acesso do fornecedor, em até uma página.

**Critérios de avaliação:**

- A localização segue a exposição do workload, e não o sistema com que ele se comunica.
- O acesso do fornecedor fica na assinatura ou abaixo dela, sem Owner.
- A chamada ao prontuário tem caminho explícito e inspecionado.

??? success "Resolução de referência"

    | Critério | Peso | A — Management group próprio | B — Landing zone sob Online | C — Assinaturas em Corp |
    |:---|:---|:---|:---|:---|
    | Raio de impacto do acesso do fornecedor | 3 | 1 | 3 | 2 |
    | Exposição à internet coerente com as políticas do grupo | 2 | 2 | 3 | 1 |
    | Esforço de criação e operação | 1 | 3 | 2 | 2 |
    | Governança herdada da plataforma | 2 | 1 | 3 | 2 |
    | **Total ponderado** | | **12** | **23** | **14** |

    - **Pesos:** um fornecedor externo com privilégio amplo é o maior risco do cenário (peso 3); a coerência com as políticas de exposição e a governança herdada pesam 2; o esforço pesa 1, porque a diferença entre as opções é pequena com o vending.
    - **Recomendação: B.**
    - **Localização:** workload landing zone sob **Online** (recebe tráfego da internet), com assinaturas agendamento-prod e agendamento-dev. A chamada ao prontuário passa pelo hub de Connectivity, com regra explícita no firewall para o endpoint do prontuário — não pela inclusão do agendamento em Corp.
    - **Acesso:** sem management group próprio. O fornecedor recebe Contributor apenas na assinatura de desenvolvimento e um papel restrito na produção, como identidades externas no Entra ID com acesso condicional e ativação via PIM; Owner continua só com a plataforma.
    - **Governança:** herda as políticas de Online; políticas adicionais, se necessárias, na assinatura.
    - **Revisão:** checklist SE:01–SE:12 antes da produção, com atenção a SE:05 (identidade), SE:06 (rede) e SE:09 (segredos).
    - **Por que não A e C:** A cria um management group fora do padrão e dá ao fornecedor Owner em escopo que herda para todas as assinaturas futuras — exatamente o que a recomendação de RBAC em management groups evita. C entra em conflito com a política de Corp que proíbe IP público e aproxima um serviço exposto da rede corporativa.
    - **Sensibilidade:** acrescentar o controle do acesso ao prontuário em Corp como critério (peso 2; nota 1 para A, 3 para B e 2 para C) aumenta a vantagem de B sobre C de 9 para 11 pontos e não muda a escolha.
    - **Trade-off aceito e risco residual:** a chamada ao prontuário atravessa o hub, o que adiciona uma regra de firewall a manter e uma dependência do time de plataforma. O fornecedor mantém um papel restrito na produção; o residual é tratado com PIM, aprovação, acesso condicional e revisão periódica do acesso.
    - **O que mudaria a decisão:** se o serviço deixasse de receber acesso da internet (agendamento só por canais internos), Corp passaria a ser a localização natural; se o contrato transferisse ao fornecedor a operação completa, com responsabilidade contratual, a discussão passaria a ser um tenant ou assinatura dedicados com fronteira contratual explícita — nunca um management group com Owner.

    **Erros comuns:**

    - Criar um management group por projeto ou por fornecedor.
    - Colocar o serviço em Corp só porque ele chama um sistema interno.
    - Conceder papel em management group e esquecer que ele vale para as assinaturas futuras.

## Pontos-chave

- Well-Architected é para workloads; CAF, para a jornada; landing zones, para o ambiente.
- O pilar de segurança do Azure tem cinco princípios e doze recomendações SE:01–SE:12.
- Hierarquia rasa; ambientes são assinaturas, não management groups.
- RBAC de workload fica na assinatura; a plataforma usa PIM.
- A assinatura cumpre, no Azure, o papel da conta na AWS.

## Referências

### Fundamentação principal

- Microsoft. *Azure Well-Architected Framework — Security pillar*. <https://learn.microsoft.com/en-us/azure/well-architected/security/>. *(Lido em 2026-10-23.)*
- Microsoft. *Security design review checklist*. *(Lido.)*
- Microsoft. *Cloud Adoption Framework for Azure — overview*. Atualizado em 04/09/2026. *(Lido; tabela de fases reconferida em 2026-10-29 — a página não afirma a sequência nem o paralelismo das fases.)*
- Microsoft. *What is an Azure landing zone?* Atualizado em 01/10/2026. *(Lido.)*
- Microsoft. *Azure landing zone design areas*. *(Lido.)*
- Microsoft. *Understand Azure deny assignments*. Atualizado em 06/10/2026. *(Lido em 2026-10-29.)*
- Microsoft. *Management groups — resource organization design area*. Atualizado em 19/12/2025. *(Lido; recomendações reconferidas em 2026-10-29.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PL-8, PM-7, SC-32, CM-2, AC-2(6) e AC-6(5) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 4 e 6.

### Leitura complementar

- Microsoft. *Azure Well-Architected Framework pillars*.
- Microsoft. *Microsoft Cybersecurity Reference Architectures (MCRA)*.
- AWS. *AWS Security Reference Architecture* — para comparação.

### Aplicação prática

- Desenhe a hierarquia de management groups e assinaturas de uma organização fictícia com quatro workloads (dois internos, dois expostos à internet) e liste as políticas atribuídas em cada nível.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
