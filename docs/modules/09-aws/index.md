---
id: M09
title: "Módulo 9 — AWS Security Architecture"
description: Arquitetura de segurança na AWS — responsabilidade compartilhada e pilar de segurança do Well-Architected, organização multi-conta com SCPs, RCPs e Control Tower, IAM e IAM Identity Center, rede com VPC e endpoints, KMS e Secrets Manager, detecção e governança com serviços nativos e a AWS Security Reference Architecture integrada ao ambiente on-premises.
stage: n3
status: published
prerequisites: [M05, M06]
last_updated: 2026-10-29
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Módulo 9 — AWS Security Architecture { #modulo-09-aws-security-architecture }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Nível 3 — Arquitetura Cloud e Híbrida</span>
<span class="saa-meta">7 aulas · cerca de 9 h de aulas</span>
<span class="saa-status saa-status--published">Published</span>
</div>

## Resumo

!!! abstract "Sobre este módulo"

    A AWS oferece centenas de serviços, mas a arquitetura de segurança de uma organização na AWS se apoia em poucas decisões estruturais: como separar contas e aplicar guardrails, como pessoas e workloads obtêm credenciais, como a rede limita o alcance, quem controla as chaves, como tudo é registrado e detectado e como esse conjunto se liga ao datacenter. Este módulo percorre essas decisões com a documentação oficial da AWS — e não com listas de serviços —, sempre separando o que é responsabilidade da AWS do que continua com o cliente.

Ao concluir o módulo, você será capaz de:

- Montar a matriz de responsabilidades de um workload e revisá-lo pelas áreas do pilar de segurança.
- Desenhar uma organização multi-conta com OUs, contas de segurança e guardrails testados.
- Eliminar credenciais de longa duração para pessoas, workloads e pipelines.
- Projetar VPCs em camadas, inspeção e acesso privado a serviços AWS.
- Definir a estratégia de chaves e segredos com separação de funções.
- Organizar registro, detecção e postura para toda a organização, integrados ao SOC.
- Conectar a organização AWS ao datacenter com conectividade, DNS, identidade e logs seguros.

## Aulas

<!-- lessons:start -->

| Aula | Tema | Profundidade | Duração |
|:---|:---|:---|:---|
| [Aula 01](01-security-pillar-shared-responsibility.md) | Security Pillar do Well-Architected e responsabilidade compartilhada | Fundamental | 60 min |
| [Aula 02](02-organizations-landing-zones.md) | AWS Organizations, multi-account, landing zones e Control Tower | Professional | 90 min |
| [Aula 03](03-iam-identity-center.md) | IAM e IAM Identity Center | Professional | 90 min |
| [Aula 04](04-vpc-network-security.md) | Rede: VPC, Security Groups, NACLs, roteamento e endpoints | Professional | 75 min |
| [Aula 05](05-kms-secrets-manager.md) | Dados e segredos: AWS KMS e Secrets Manager | Professional | 60 min |
| [Aula 06](06-detection-governance.md) | Detecção e governança: CloudTrail, Config, GuardDuty, Security Hub, Inspector e Macie | Professional | 90 min |
| [Aula 07](07-sra-onprem-integration.md) | AWS Security Reference Architecture e integração com on-premises | Architect | 90 min |

<!-- lessons:end -->

## Mapa do módulo

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-module-map.mmd"
```

<figcaption>Figura 1 — Mapa do Módulo 9.</figcaption>
</figure>

## Pré-requisitos

| Pré-requisito | Por quê | Como validar |
|:---|:---|:---|
| [Módulo 5](../05-network-security/index.md) | Zonas, segmentação, inspeção e acesso remoto são reaplicados em VPCs | Exercícios das Aulas 01 e 03 do Módulo 5 |
| [Módulo 6](../06-iam/index.md) | Federação, identidades de máquina e workload identity federation | Exercícios das Aulas 04 e 07 do Módulo 6 |
| [Módulo Inicial — Aula 06](../00-foundations/06-cloud-computing-models.md) | Modelos de serviço e de implantação | Questões da aula |

## Atividades

- Exercício de decisão ao final de cada aula, com matriz de decisão ponderada, pesos justificados, risco residual e as condições que mudariam a escolha. A matriz organiza a comparação; a decisão continua dependendo do julgamento profissional e da análise de riscos — um requisito obrigatório, como a inspeção exigida na Aula 04, elimina uma opção antes de qualquer soma.
- Cada aula traz a seção "Controles e padrões relevantes", com controles da SP 800-53 Rev. 5 e dos CIS Controls v8.1 ao lado dos mecanismos da AWS, e critérios de aceite em "Como validar".
- A Aula 07 traz um caso As-Is/To-Be completo da Aurora Pagamentos, com roteiro em ondas.
- Nenhuma atividade exige criar recursos faturáveis; quando houver prática em conta AWS, use conta de laboratório com orçamento e limpeza ao final.

## Organizações fictícias usadas no módulo

| Organização | Perfil |
|:---|:---|
| **Aurora Pagamentos** | Migração do ambiente de cartão para a AWS: de duas contas sem governança para uma organização baseada na SRA. |
| **Meridiana Distribuidora** | Portal B2B em poucas contas AWS; decisões de serviço gerenciado e prioridades de detecção. |
| **Lumen Saúde** | Landing zone com equipe pequena para um workload específico na AWS: o portal de laudos para hospitais parceiros (a nuvem principal da Lumen é o Azure). |

## Referências principais do módulo

- AWS. *Shared Responsibility Model*. <https://aws.amazon.com/compliance/shared-responsibility-model/>.
- AWS. *Security Pillar — AWS Well-Architected Framework*. 2024. <https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html>.
- AWS. *AWS Security Reference Architecture*. <https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/welcome.html>.
- AWS. *Security best practices in IAM*. <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>.
- AWS. *Service control policies* e *Resource control policies* — AWS Organizations User Guide.
- AWS. *AWS Key Management Service Developer Guide*.
- AWS. *Building a Data Perimeter on AWS*. 2023.

!!! note "Sobre as fontes"

    O módulo se apoia em documentação oficial da AWS, lida em 2026-10-23 e reconferida, nos pontos de maior risco, em 2026-10-29 — por exemplo, a lista de serviços das RCPs, o modelo de instâncias do IAM Identity Center, as regras de security groups, os modelos de implantação do Network Firewall, a política de chave padrão do KMS e o trecho cifrado pelo MACsec do Direct Connect. Serviços de nuvem mudam com frequência — nomes, recursos e padrões citados devem ser reconferidos na documentação antes de decisões de projeto. A AWS não revisou nem endossa este material.
