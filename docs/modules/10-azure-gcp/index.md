---
id: M10
title: "Módulo 10 — Azure e Google Cloud"
description: Arquitetura de segurança no Microsoft Azure e no Google Cloud — Well-Architected, Cloud Adoption Framework e Azure Landing Zones; Microsoft Entra ID e identidade híbrida; Defender for Cloud, Azure Policy e Azure Arc; Well-Architected Framework e hierarquia do Google Cloud; IAM, Organization Policy, VPC Service Controls e Security Command Center; equivalências entre as três nuvens e, como complemento, mapeamento para o SC-100.
stage: n3
status: published
prerequisites: [M05, M06, M09]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Módulo 10 — Azure e Google Cloud { #modulo-10-azure-e-google-cloud }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Nível 3 — Arquitetura Cloud e Híbrida</span>
<span class="saa-meta">7 aulas · cerca de 7 h 45 min de aulas</span>
<span class="saa-status saa-status--published">Published</span>
</div>

## Resumo

!!! abstract "Sobre este módulo"

    Depois da AWS no Módulo 9, este módulo trata das outras duas nuvens públicas mais usadas em empresas. O objetivo não é repetir catálogos de serviços, e sim entender **como cada provedor organiza hierarquia, guardrails, identidade, postura e detecção** — e onde os mecanismos que parecem equivalentes se comportam de forma diferente. O módulo fecha com um mapa de equivalências entre AWS, Azure e Google Cloud. A Aula 07 é um **complemento opcional**: orientação profissional para quem pretende fazer o exame SC-100.

Ao concluir o módulo, você será capaz de:

- Situar Well-Architected, Cloud Adoption Framework e Azure Landing Zones e desenhar a hierarquia de management groups.
- Projetar identidade híbrida com Entra ID, acesso condicional por persona e PIM.
- Escolher efeitos de Azure Policy e estender a governança com Azure Arc e Defender for Cloud.
- Desenhar organização, pastas e projetos no Google Cloud com herança de políticas.
- Combinar IAM, Organization Policy, VPC Service Controls e Security Command Center.
- Escrever requisitos agnósticos de provedor com realização e teste por nuvem.

Como complemento opcional, a Aula 07 ajuda a montar um plano de estudo para o SC-100 a partir do guia vigente.

## Aulas

<!-- lessons:start -->

| Aula | Tema | Profundidade | Duração |
|:---|:---|:---|:---|
| [Aula 01](01-azure-waf-caf-landing-zones.md) | Azure Well-Architected, Cloud Adoption Framework e Azure Landing Zones | Professional | 75 min |
| [Aula 02](02-entra-id-hybrid-identity.md) | Microsoft Entra ID e identidade híbrida | Professional | 75 min |
| [Aula 03](03-defender-policy-arc.md) | Defender for Cloud, Azure Policy e Azure Arc | Professional | 75 min |
| [Aula 04](04-gcp-framework-hierarchy.md) | Google Cloud: Well-Architected Framework e hierarquia de recursos | Professional | 60 min |
| [Aula 05](05-gcp-iam-orgpolicy-scc.md) | Google Cloud IAM, Organization Policy e Security Command Center | Professional | 75 min |
| [Aula 06](06-cloud-equivalences.md) | Equivalências e particularidades entre AWS, Azure e Google Cloud | Architect | 60 min |
| [Aula 07](07-sc100-mapping.md) | Mapeamento para o Microsoft SC-100 | Architect | 45 min |

<!-- lessons:end -->

## Mapa do módulo

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-module-map.mmd"
```

<figcaption>Figura 1 — Mapa do Módulo 10.</figcaption>
</figure>

## Pré-requisitos

| Pré-requisito | Por quê | Como validar |
|:---|:---|:---|
| [Módulo 6](../06-iam/index.md) | Identidade híbrida, privilégios e workload identity federation | Exercícios das Aulas 05 a 07 do Módulo 6 |
| [Módulo 9](../09-aws/index.md) | Base de comparação para organização multi-conta, guardrails e detecção | Exercícios das Aulas 02 e 06 do Módulo 9 |
| [Módulo 5](../05-network-security/index.md) | Segmentação e inspeção | Exercícios da Aula 01 do Módulo 5 |

## Atividades

- Exercício de decisão ao final de cada aula, com matriz de decisão ponderada, pesos justificados, risco residual e as condições que mudariam a escolha. A matriz organiza a comparação; a decisão continua dependendo do julgamento profissional e da análise de riscos — um requisito obrigatório ou um limite de tolerância elimina uma opção antes de qualquer soma.
- Cada aula traz a seção "Controles e padrões relevantes", com controles da SP 800-53 Rev. 5 e dos CIS Controls v8.1 ao lado dos mecanismos de cada provedor, e critérios de aceite em "Como validar".
- A Aula 07, opcional, propõe autoavaliação e plano de estudo para o SC-100. Nenhuma avaliação do curso depende dela.
- Nenhuma atividade exige criar recursos faturáveis.

## Organizações fictícias usadas no módulo

| Organização | Perfil |
|:---|:---|
| **Lumen Saúde** | Portal do paciente e prontuário no Azure; projeto de pesquisa no Google Cloud; 140 servidores Linux on-premises sob Azure Arc. |
| **Aurora Pagamentos** | Entra ID sincronizado com o AD; Microsoft 365 e aplicações internas no Azure; pagamentos na AWS. |
| **Meridiana Distribuidora** | Analytics no Google Cloud criado fora da organização e trazido para a governança. |

## Referências principais do módulo

- Microsoft. *Azure Well-Architected Framework — Security pillar*. <https://learn.microsoft.com/en-us/azure/well-architected/security/>.
- Microsoft. *What is an Azure landing zone?* <https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/>.
- Microsoft. *What is Conditional Access in Microsoft Entra ID?* <https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview>.
- Microsoft. *What is Microsoft Defender for Cloud?* <https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-cloud-introduction>.
- Google Cloud. *Well-Architected Framework: Security, privacy, and compliance pillar*. <https://docs.cloud.google.com/architecture/framework/security>.
- Google Cloud. *IAM overview*. <https://docs.cloud.google.com/iam/docs/overview>.
- Google Cloud. *Enterprise foundations blueprint*. <https://docs.cloud.google.com/architecture/blueprints/security-foundations>.
- Microsoft. *Study guide for Exam SC-100*. <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100>.

!!! note "Sobre as fontes"

    O módulo se apoia em documentação oficial da Microsoft e do Google Cloud lida em 2026-10-23, com as datas de atualização indicadas em cada aula, e reconferida nos pontos de maior risco em 2026-10-29 — por exemplo, a orientação atual para contas de emergência, a MFA obrigatória para administrar o Azure, quem cria deny assignments, o alcance do `denyAction` e o modelo de contas de serviço do Google Cloud. Serviços de nuvem mudam com frequência — reconfira antes de decisões de projeto. Microsoft e Google não revisaram nem endossam este material.
