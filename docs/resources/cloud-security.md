---
title: Cloud security
description: Documentação oficial de segurança da AWS, Microsoft Azure e Google Cloud e a Security Guidance da Cloud Security Alliance, com versão e conceitos.
---

# Cloud security

Documentos de provedores refletem o portfólio de cada provedor; a Security Guidance da CSA oferece o eixo neutro. A comparação entre eles está na [nota sobre fundações cloud](notes/cloud-foundations.md).

<!-- cloud:start -->

## Cloud Security

### Creating a trail for an organization — AWS CloudTrail User Guide

`AWS-CLOUDTRAIL-ORG-TRAIL` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)

Página lida em 2026-10-23: criada pela conta de gerenciamento ou administrador delegado; contas-membro veem mas não alteram nem excluem; logs em bucket central organizado por conta. Reconferido em 2026-10-29: usuários das contas-membro não conseguem excluir a trilha da organização, ligar ou desligar o registro nem mudar os eventos registrados; só a conta de gerenciamento ou o administrador delegado alteram a trilha; por padrão só a conta de gerenciamento acessa o bucket.

Módulos: M09, M10, M11, M15 · Leitura: Consulta (prioridade 2).

### What is AWS Config?

`AWS-CONFIG` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)

Página lida em 2026-10-23.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### What is AWS Control Tower?

`AWS-CONTROL-TOWER` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)

Página lida em 2026-10-23: orquestra Organizations, Service Catalog e IAM Identity Center; landing zone como ambiente multi-conta baseado em boas práticas; controles preventivos, detectivos e proativos; categorias mandatory, strongly recommended e elective; Account Factory. Reconferido em 2026-10-29 na página Control behavior and guidance (controlreference/control-behavior.html): preventivos por SCPs, RCPs e políticas declarativas; detectivos por regras do AWS Config; proativos por hooks do CloudFormation; categorias mandatory, strongly recommended e elective; a partir da landing zone 4.0, controles mandatory deixaram de ser aplicados por padrão. Página mandatory-controls lida em 2026-11-04: controles obrigatórios aplicados por padrão e não desativáveis; na landing zone 4.0, deixam de ser implantados os controles que protegiam as trilhas por conta (2.9 e anteriores), parte dos controles da Log Archive é substituída por um controle unificado e novos controles protegem os recursos de registro centralizado. Em 2026-11-13, relidas Control behavior and guidance ("Starting with AWS Control Tower Landing Zone version 4.0, mandatory controls are no longer applied by default") e Mandatory controls (controlreference/mandatory-controls.html), que ainda descreve os controles mandatory como aplicados por padrão e lista os que a versão 4.0 deixa de implantar (controles das trilhas por conta), remove, substitui por um controle preventivo unificado (Log Archive) ou acrescenta — as duas páginas não dizem o mesmo, e a M09-L02 registra a divergência.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Building a Data Perimeter on AWS

`AWS-DATA-PERIMETER` · AWS · Whitepaper, 13/06/2023 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/whitepapers/latest/building-a-data-perimeter-on-aws/building-a-data-perimeter-on-aws.html)

Introdução lida em 2026-10-23: o acesso só deve ser permitido se a identidade for confiável, o recurso for confiável e a rede for esperada. As seções sobre políticas e chaves de condição não foram lidas.

Módulos: M09, M10, M13 · Leitura: Aprofundada (prioridade 3).

### Disaster Recovery of Workloads on AWS: Recovery in the Cloud

`AWS-DR-WHITEPAPER` · AWS · Whitepaper online (AWS Well-Architected); data de revisão não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)

Seção 'Disaster recovery options in the cloud' lida em 2026-10-23: caracterização qualitativa de RPO e RTO das quatro estratégias; replicação contínua pode não proteger contra corrupção ou exclusão maliciosa, exigindo backups pontuais ou versionamento; a recuperação de corrupção sempre tem RPO maior que zero.

Módulos: M03, M04, M06, M08, M09, M11, M12, M15 · Leitura: Consulta (prioridade 2).

### What is Amazon GuardDuty?

`AWS-GUARDDUTY` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)

Página lida em 2026-10-23: fontes fundamentais (eventos de gerenciamento do CloudTrail, VPC flow logs, DNS); planos de proteção (AI, S3, EKS, Runtime Monitoring, Malware Protection, RDS, Lambda); gestão multi-conta via Organizations.

Módulos: M09, M11, M15 · Leitura: Consulta (prioridade 3).

### What is Amazon Inspector?

`AWS-INSPECTOR` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)

Página lida em 2026-10-23: descoberta e varredura contínua; ajuste da pontuação CVSS do NVD ao ambiente (por exemplo, sem caminho de rede para a internet).

Módulos: M09, M11, M14 · Leitura: Consulta (prioridade 3).

### About the migration strategies (7 Rs) — AWS Prescriptive Guidance, Large migration guide

`AWS-MIGRATION-7RS` · AWS · Documentação online · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html)

Página lida em 2026-10-23: definições e casos de uso das sete estratégias; recomendação de modernizar depois da migração em grandes migrações; retire inclui reduzir riscos de componentes sem suporte. Reconferido em 2026-10-29: sete estratégias (Retire, Retain, Rehost, Relocate, Repurchase, Replatform, Refactor); em grandes migrações, recomenda rehost, relocate ou replatform e modernizar depois, sem refactor durante a migração; retire para reduzir riscos de sistema operacional ou componentes sem suporte.

Módulos: M08, M09, M11 · Leitura: Consulta (prioridade 3).

### Resource control policies (RCPs) — AWS Organizations User Guide

`AWS-ORG-RCP` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)

Página lida em 2026-10-23: RCPs nunca concedem permissões; afetam principais de dentro e de fora da organização, inclusive root; não afetam a conta de gerenciamento, service-linked roles nem chaves KMS gerenciadas pela AWS; lista limitada de serviços (S3, STS, KMS, SQS, Secrets Manager, entre outros); AWS recomenda testar antes de anexar à raiz. Reconferido em 2026-10-29: a lista de serviços cresceu (mais de 60 prefixos, inclusive DynamoDB, ECR, CloudWatch Logs e Cognito); RCPs não afetam recursos da conta de gerenciamento, service-linked roles, chaves gerenciadas pela AWS nem kms:RetireGrant; frase 'AWS strongly recommends that you don't attach RCPs to the root of your organization without thoroughly testing' conferida.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Service control policies (SCPs) — AWS Organizations User Guide

`AWS-ORG-SCP` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

Página lida em 2026-10-23: SCPs definem o máximo de permissões e não concedem permissões; não afetam a conta de gerenciamento nem service-linked roles; permissões efetivas são a interseção entre SCPs, RCPs e políticas de identidade e de recurso.

Módulos: M09, M10 · Leitura: Consulta (prioridade 2).

### What is AWS Security Hub CSPM?

`AWS-SECURITY-HUB-CSPM` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html)

Página lida em 2026-10-23: padrões e controles; maioria dos controles depende do AWS Config; formato ASFF; recebe achados de GuardDuty, Inspector e Macie.

Módulos: M09, M10, M11 · Leitura: Consulta (prioridade 3).

### AWS Security Hub now generally available with near real-time analytics and risk prioritization

`AWS-SECURITY-HUB-GA-2025` · AWS News Blog · 02/12/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://aws.amazon.com/blogs/aws/aws-security-hub-now-generally-available-with-near-real-time-analytics-and-risk-prioritization/)

Post lido em 2026-10-23: correlaciona GuardDuty, Inspector, Macie e Security Hub CSPM; exposições em tempo quase real; aba de caminho de ataque potencial; achados em OCSF.

Módulos: M09, M10, M11, M14 · Leitura: Consulta (prioridade 3).

### What is Amazon Security Lake?

`AWS-SECURITY-LAKE` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/security-lake/latest/userguide/what-is-security-lake.html)

Página lida em 2026-10-23: dados ficam em buckets S3 da conta do cliente; fontes nativas (CloudTrail, EKS audit, Route 53 Resolver query logs, Security Hub CSPM, VPC Flow Logs, WAF); fontes personalizadas; regiões de consolidação (rollup) para requisitos de residência. Reconferido em 2026-12-16 na página das fontes nativas (internal-sources): a fonte é "AWS Security Hub CSPM findings", não o Security Hub.

Módulos: M09, M11, M15 · Leitura: Consulta (prioridade 3).

### Security Pillar — AWS Well-Architected Framework

`AWS-SECURITY-PILLAR` · AWS · 6 de novembro de 2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/welcome.html)

**Conceitos:** Shared Responsibility Model; Sete áreas: Security foundations, Identity and access management, Detection, Infrastructure protection, Data protection, Incident response, Application security.

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Área | Security foundations | M09 | **Lido** |
| Área | Identity and access management | M09 | **Lido** |
| Área | Detection | M09 | **Lido** |
| Área | Infrastructure protection | M09 | **Lido** |
| Área | Data protection | M09 | **Lido** |
| Área | Incident response | M09 | **Lido** |
| Área | Application security | M09 | **Lido** |

Whitepaper datado de 06/11/2024; as sete áreas de boas práticas conferidas na página 'Definition' (sec-def) do framework.

Módulos: M00, M01, M09, M11 · Leitura: Essencial (prioridade 1).

### Shared Responsibility Model

`AWS-SHARED-RESPONSIBILITY` · AWS · Página online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://aws.amazon.com/compliance/shared-responsibility-model/)

Página lida em 2026-10-23: AWS protege a infraestrutura (hardware, software, rede, instalações); a responsabilidade do cliente depende dos serviços escolhidos; EC2 exige gestão do sistema convidado; em serviços abstraídos (S3, DynamoDB) o cliente gerencia dados, cifragem, classificação e permissões; controles herdados (físicos), compartilhados (patch, configuração, treinamento) e específicos do cliente (proteção de serviços e comunicações, zoneamento).

Módulos: M09, M11 · Leitura: Essencial (prioridade 1).

### AWS Security Reference Architecture (AWS SRA)

`AWS-SRA` · AWS · Setembro de 2023 — documento vivo · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/welcome.html)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Architecture | AWS SRA — contas e OUs (Org Management; Security OU: Security Tooling e Log Archive; Infrastructure OU: Network e Shared Services; Workloads OU: Application) | M09, M11 | **Lido** |
| Security Tooling account | Serviços administrados por delegação a partir da conta Security Tooling | M09 | **Lido** |

Publicado em setembro de 2023; documento vivo com histórico de revisões. Em 2026-10-23 foram lidas a página de boas-vindas (referência a adaptar, documento vivo), a de arquitetura e a da conta Security Tooling (administrador delegado de CloudTrail, Security Hub e Security Hub CSPM, GuardDuty, Config, Macie, Access Analyzer, Inspector, Detective, Firewall Manager, Audit Manager; exceções: Security Lake na Log Archive e IAM Identity Center na Shared Services).

Módulos: M02, M06, M08, M09, M10, M11 · Leitura: Consulta (prioridade 3).

### Free digital training: Security (AWS Skill Builder)

`AWS-TRAINING-SECURITY` · AWS · Página viva — data de atualização não exibida · Gratuito com cadastro · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://training.resources.awscloud.com/get-certified-security-specialty/free-digital-training-security)

Cinco cursos gratuitos listados.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Control access to VPC endpoints using endpoint policies — AWS PrivateLink

`AWS-VPC-ENDPOINT-POLICIES` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html)

Página lida em 2026-10-23: política baseada em recurso que controla quais principais usam o endpoint; não substitui políticas de identidade ou de recurso; política padrão concede acesso total.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### Infrastructure security in Amazon VPC — Amazon VPC User Guide

`AWS-VPC-INFRA-SECURITY` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html)

Página lida em 2026-10-23: security groups no nível da instância, só regras de permissão, avaliação de todas as regras, stateful; NACLs no nível da sub-rede, permissão e negação, avaliação em ordem, stateless; security groups como mecanismo principal; PrivateLink para acessar serviços por IPs privados.

Módulos: M09 · Leitura: Consulta (prioridade 2).

### AWS Well-Architected Framework — Security Pillar (design principles)

`AWS-WA-SECURITY-DESIGN` · AWS · Página viva — data de atualização não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/wellarchitected/latest/framework/sec-design.html)

Página lida em 2026-10-23: sete princípios — identidade forte, rastreabilidade, segurança em todas as camadas, automação de boas práticas, proteção de dados em trânsito e em repouso, manter pessoas longe dos dados, preparação para eventos de segurança. Data de atualização não exibida.

Módulos: M02, M09, M11 · Leitura: Consulta (prioridade 3).

### Azure Architecture Center — Security

`AZURE-ARCH-SECURITY` · Microsoft · Leitura online gratuita · redistribuição: não verificada · **Indisponível** · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/architecture/security/)

URL indicada no prompt de pesquisa; fora da lista de acesso do ambiente de verificação em 2026-10-23. Não citar até conferir.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### What is an Azure landing zone? — Cloud Adoption Framework

`AZURE-LANDING-ZONE` · Microsoft · Atualizado em 01/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/)

Página lida em 2026-10-23: arquitetura para governar, proteger e escalar ambiente multi-assinatura; uma platform landing zone por tenant Entra na maioria dos casos; workload landing zones com assinaturas por ambiente; políticas herdadas pela hierarquia; aceleradores de IaC; centralizar só o que traz benefício claro.

Módulos: M10, M11 · Leitura: Essencial (prioridade 1).

### Azure landing zone design areas — Cloud Adoption Framework

`AZURE-LZ-DESIGN-AREAS` · Microsoft · Atualizado em 19/12/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-areas)

Página lida em 2026-10-23.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Management groups — Azure landing zone design area (resource organization)

`AZURE-LZ-MANAGEMENT-GROUPS` · Microsoft · Atualizado em 19/12/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-area/resource-org-management-groups)

Página lida em 2026-10-23: intermediate root; Platform (Identity, Management, Connectivity, Security); Landing zones (Corp, Online, Local); Sandboxes; Decommissioned; hierarquia rasa (três a quatro níveis); não criar management groups por ambiente nem por região; não dar RBAC a times de workload em escopo de management group; management group padrão para novas assinaturas; limitar políticas na raiz. Reconferido em 2026-10-29 (atualizado em 19/12/2025): limite de seis níveis sem contar a raiz e as assinaturas; management group de sandbox como bom candidato a padrão para novas assinaturas; estrutura por localização quando houver exigência regulatória de residência ou soberania; Local descrito como management group de landing zones locais (híbridas).

Módulos: M10 · Leitura: Consulta (prioridade 2).

### Azure Policy definitions effect basics

`AZURE-POLICY-EFFECTS` · Microsoft · Atualizado em 04/03/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/effect-basics)

Página lida em 2026-10-23: efeitos addToNetworkGroup, append, audit, auditIfNotExists, deny, denyAction, deployIfNotExists, disabled, manual, modify, mutate; ordem: disabled, append e modify, deny, audit, manual, auditIfNotExists, denyAction; auditIfNotExists e deployIfNotExists avaliados após a requisição. Reconferido em 2026-10-29: lista de 11 efeitos, ordem de avaliação e avaliação posterior de auditIfNotExists e deployIfNotExists; um único efeito por definição.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### What is Azure Resource Graph?

`AZURE-RESOURCE-GRAPH` · Microsoft · Atualizado em 19/08/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/governance/resource-graph/overview)

Página lida em 2026-10-23. Reconferido em 2026-11-04 (atualizada em 19/08/2026): linguagem baseada em KQL; últimos 14 dias de mudanças de configuração; dados não fortemente consistentes, indexados com pequena latência.

Módulos: M11, M14 · Leitura: Consulta (prioridade 3).

### Arquitetura de segurança no Azure — introdução (pt-BR)

`AZURE-SECURITY-ARCH-PTBR` · Microsoft · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/pt-br/azure/architecture/security/security-get-started)

URL fornecida no currículo; não aberta no ambiente de verificação. Aberta em 2026-11-04: Introdução ao design da arquitetura de segurança (Azure Architecture Center), atualizada em 30/04/2026; serviços centrais (Defender para Nuvem, Entra ID, Front Door, Firewall, Key Vault, Link Privado, Gateway de Aplicativo, Azure Policy), arquitetura de referência hub-and-spoke e links para CAF, WAF e MCSB. Página-índice: serve como leitura de orientação, não como fonte de afirmações específicas.

Módulos: M06, M10 · Leitura: Consulta (prioridade 3).

### Azure Well-Architected Framework pillars

`AZURE-WAF-PILLARS` · Microsoft · Atualizado em 22/01/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/azure/well-architected/pillars)

Atualizado em 22/01/2025.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Azure Well-Architected Framework — Security pillar

`AZURE-WAF-SECURITY` · Microsoft · ms.date 14/07/2025 (metadado de atualização 19/03/2026) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/well-architected/security/)

**Conceitos:** Princípios: Plan your security readiness; Design to protect confidentiality; integrity; availability; Sustain and evolve your security posture.

Página lida em 2026-10-23 (ms.date 14/07/2025, atualizada em 19/03/2026): cinco princípios — plan your security readiness; design to protect confidentiality; design to protect integrity; design to protect availability; sustain and evolve your security posture.

Módulos: M00, M10, M11 · Leitura: Essencial (prioridade 1).

### Azure Well-Architected — Security design review checklist

`AZURE-WAF-SECURITY-CHECKLIST` · Microsoft · ms.date 14/11/2023 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/well-architected/security/checklist)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| SE:01 | Establish a security baseline | — | **Lido** |
| SE:02 | Align secure development lifecycle (SDL) | — | **Lido** |
| SE:03 | Classify and label data | — | **Lido** |
| SE:04 | Create intentional segmentation and perimeters | — | **Lido** |
| SE:05 | Implement strict identity and access management (IAM) | — | **Lido** |
| SE:06 | Isolate, filter, and control network traffic | — | **Lido** |
| SE:07 | Encrypt data with modern standards | — | **Lido** |
| SE:08 | Harden all workload components | — | **Lido** |
| SE:09 | Protect application secrets | — | **Lido** |
| SE:10 | Implement a holistic monitoring strategy | — | **Lido** |
| SE:11 | Establish a comprehensive testing regimen | — | **Lido** |
| SE:12 | Define and test incident response procedures | — | **Lido** |

Doze recomendações SE:01–SE:12 conferidas.

Módulos: M02, M10, M11 · Leitura: Exercícios (prioridade 2).

### Security Guidance for Critical Areas of Focus in Cloud Computing v5

`CSA-GUIDANCE-V5` · Cloud Security Alliance · v5 (15/07/2024; atualizado em 26/08/2025) · Gratuito com cadastro · redistribuição: restrita · Parcialmente verificada em 2026-10-23 · [abrir fonte oficial](https://cloudsecurityalliance.org/artifacts/security-guidance-v5)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Domínio 1 | Cloud Computing Concepts and Architectures | — | Localizado |
| Domínio 2 | Cloud Governance | — | Localizado |
| Domínio 3 | Risk, Audit, and Compliance | — | Localizado |
| Domínio 4 | Organization Management | — | Localizado |
| Domínio 5 | Identity and Access Management | — | Localizado |
| Domínio 6 | Security Monitoring | — | Localizado |
| Domínio 7 | Infrastructure and Networking | — | Localizado |
| Domínio 8 | Cloud Workload Security | — | Localizado |
| Domínio 9 | Data Security | — | Localizado |
| Domínio 10 | Application Security | — | Localizado |
| Domínio 11 | Incident Response and Resilience | — | Localizado |
| Domínio 12 | Related Technologies and Strategies | — | Localizado |

Página conferida: 12 domínios (numeração pela ordem da lista), opções de Login e Create Account para download; rodapé 'All rights reserved'. Condições exatas de download não exibidas.

Módulos: M00, M09, M10, M11 · Leitura: Aprofundada (prioridade 2).

### Google Cloud Architecture Center

`GCP-ARCH-CENTER` · Google Cloud · Página viva — data de atualização não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/architecture/)

Página conferida: categorias 'Security and compliance' e 'Hybrid and multicloud'; cards 'Landing zone design', 'Enterprise foundations blueprint' e 'Google Cloud Well-Architected Framework'. Data não exibida.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### Architecture fundamentals

`GCP-ARCH-FUNDAMENTALS` · Google Cloud · Leitura online gratuita · redistribuição: não verificada · **Pendente** · [abrir fonte oficial](https://docs.cloud.google.com/architecture/fundamentals)

Localizada por busca; conteúdo não aberto.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Cloud Audit Logs overview

`GCP-AUDIT-LOGS` · Google Cloud · Atualizado em 22/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/logging/docs/audit)

Relida em 2026-12-17: Data Access desligado por padrão, menos no BigQuery; o e-mail de quem chama não é ocultado em acesso bem-sucedido nem em escrita. Antes: Página lida em 2026-10-23: Admin Activity e System Event sempre gravados, não desabilitáveis; Data Access desabilitado por padrão exceto BigQuery; Policy Denied gerado por padrão; entradas imutáveis.

Módulos: M10, M11, M15 · Leitura: Consulta (prioridade 3).

### Cloud Asset Inventory overview

`GCP-CLOUD-ASSET-INVENTORY` · Google Cloud · Atualizado em 20/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/asset-inventory/docs/asset-inventory-overview)

Página lida em 2026-10-23: não projetado para consulta em tempo real; eventualmente consistente. Reconferido em 2026-11-04 (atualizada em 26/10/2026): histórico de criação, alteração e exclusão mantido por até 35 dias; não projetado para consulta em tempo real; sincronização periódica.

Módulos: M11, M14 · Leitura: Consulta (prioridade 3).

### Enterprise foundations blueprint (formerly security foundations blueprint)

`GCP-ENTERPRISE-FOUNDATIONS` · Google Cloud · Página viva — data de atualização não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/architecture/blueprints/security-foundations)

**Conceitos:** Organização e hierarquia de recursos por ambiente; Grupos sincronizados do IdP via Cloud Identity; Shared VPC e caminhos privados; Organization Policy e policy-as-code; Log sinks agregados; Implantação via Terraform e GitOps.

Conteúdo conferido na versão Markdown da página (security-foundations.md.txt). Repositório de referência: github.com/terraform-google-modules/terraform-example-foundation. Data de atualização não exibida. Visão geral relida em 2026-10-23: organização com pastas por ambiente; IaC em Terraform com GitOps e Cloud Build; restrições organizacionais contra configurações de alto risco; sinks agregados de logs; Security Command Center; Shared VPC sem tráfego de/para internet por padrão; Cloud Identity sincronizado com o IdP; projetos centrais para Secret Manager e Cloud KMS.

Módulos: M00, M02, M06, M10, M11 · Leitura: Essencial (prioridade 1).

### Introduction to the Organization Policy Service

`GCP-ORG-POLICY` · Google Cloud · Atualizado em 22/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/resource-manager/docs/organization-policy/overview)

Página lida em 2026-10-23: restrições gerenciadas, personalizadas e legadas; política por organização, pasta ou projeto, herdada pelos descendentes; modo dry-run com registro sem bloqueio; aplicação normalmente não retroativa; exemplos de localização de recursos, contas de serviço e compartilhamento restrito por domínio.

Módulos: M10 · Leitura: Consulta (prioridade 2).

### Resource hierarchy — Resource Manager

`GCP-RESOURCE-HIERARCHY` · Google Cloud · Atualizado em 22/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy)

Página lida em 2026-10-23: organização como raiz associada a uma conta Google Workspace ou Cloud Identity; pastas como sub-organizações; projeto como entidade fundamental; políticas de permissão, negação e organizacionais herdadas.

Módulos: M10 · Leitura: Essencial (prioridade 2).

### Security Command Center overview

`GCP-SCC-OVERVIEW` · Google Cloud · Atualizado em 22/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs.cloud.google.com/security-command-center/docs/security-command-center-overview)

Página lida em 2026-10-23: níveis Standard, Premium e Enterprise; Enterprise descontinuado, com encerramento previsto para 21/05/2027 e migração para Premium; ativação por projeto ou organização; conectores para AWS e Azure listados no nível Enterprise; exportação para BigQuery e Pub/Sub. Em 2026-12-16, página de descontinuações do produto reconferida (<https://docs.cloud.google.com/security-command-center/docs/deprecations>): Enterprise inalterado; DSPM descontinuado em 14/09/2026, com encerramento a partir de 01/02/2027.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### Well-Architected Framework: Security, privacy, and compliance pillar

`GCP-WAF-SECURITY` · Google Cloud · Atualizado em 13/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/architecture/framework/security)

Página lida em 2026-10-23 (revisada em 13/10/2026): sete princípios — security by design; zero trust; shift-left security; preemptive cyber defense; use AI securely and responsibly; use AI for security; meet regulatory, compliance, and privacy needs. Oito áreas de foco: infraestrutura, IAM, dados, IA e ML, SecOps, aplicações, governança/risco/conformidade, logs e monitoramento.

Módulos: M02, M10 · Leitura: Consulta (prioridade 3).

### Cloud Native Security and Kubernetes

`K8S-SECURITY-OVERVIEW` · The Kubernetes Authors · Documentação consultada em 17/12/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://kubernetes.io/docs/concepts/security/cloud-native-security/)

**Conceitos:** Fases Develop, Distribute, Deploy e Runtime.

Endereço corrigido em 2026-12-17: `/security/overview/` redireciona para o índice de segurança. Esta página e o índice foram lidos por inteiro na fonte da documentação, no repositório oficial. A página atual organiza a segurança pelas fases do ciclo de vida (Develop, Distribute, Deploy, Runtime) e **não traz mais** o modelo de camadas Cloud, Cluster, Container e Code, que as aulas M00-L01 e M00-L05 citavam; as duas foram corrigidas na v0.5.0. A M07-L05 traz a página só como leitura complementar, com o título atual. Antes: Página em inglês aberta em 2026-12-17: hoje é o índice de segurança, com Cloud Native Security, Pod Security e RBAC; o modelo em camadas não foi visto no trecho lido. Antes: Conferida a versão em espanhol da página: segurança pensada em camadas (Cloud, Clusters, Containers, Code) e o aviso de que o modelo é uma sugestão, não um teste de política. Recomendações por camada não lidas. A documentação Kubernetes é licenciada pelos autores sob CC BY 4.0 segundo o rodapé do site — não conferido nesta revisão.

Módulos: M00, M07, M12 · Leitura: Consulta (prioridade 3).

### What is Microsoft Defender for Cloud?

`MS-DEFENDER-FOR-CLOUD` · Microsoft · Atualizado em 10/08/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-cloud-introduction)

Página lida em 2026-10-23: Foundational CSPM gratuito com secure score e conexão multicloud; Defender CSPM pago com attack path analysis, cloud security explorer e data security posture; planos para servidores, storage, bancos, containers, App Service, Key Vault, Resource Manager, APIs; conectores agentless para AWS e GCP; Microsoft cloud security benchmark aplicado a Azure, AWS e GCP. Reconferido em 2026-10-29: planos de CWPP incluem Defender for DNS, mas, para novas assinaturas, os alertas de DNS fazem parte do Defender for Servers P2 (o plano separado continua para quem já o tinha); planos de APIs e AI Services; code pipeline insights com Azure DevOps, GitHub e GitLab em Foundational e Defender CSPM; DSPM em Defender CSPM ou Defender for Storage. Página quickstart-onboard-aws lida em 2026-11-04: o conector de organização usa só a conta de gerenciamento da AWS (administrador delegado não suportado) e cria conectores para as contas-membro; habilitar o CIEM como parte do Defender CSPM exige papel Security Admin e permissão Application.ReadWrite.All no tenant.

Módulos: M10, M11 · Leitura: Consulta (prioridade 2).

### Microsoft Cybersecurity Reference Architectures (MCRA)

`MS-MCRA` · Microsoft · Abril de 2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/security/adoption/mcra)

Versão de abril de 2025, em PowerPoint.

Módulos: M02, M07, M10, M11 · Leitura: Consulta (prioridade 3).

### Study guide for Exam SC-100: Microsoft Cybersecurity Architect

`MS-SC100-GUIDE` · Microsoft · Guia atualizado em 21/09/2026; habilidades vigentes a partir de 21/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100)

Página lida em 2026-10-23 (atualizada em 21/09/2026; habilidades vigentes a partir de 21/10/2026): quatro grupos — práticas e prioridades (20–25%); operações de segurança, identidade e conformidade (25–30%); infraestrutura (25–30%); aplicações e dados (20–25%). A versão em português costuma ser atualizada cerca de oito semanas depois. Reconferido em 2026-11-04: 'Skills measured as of October 21, 2026'; página atualizada em 21/09/2026; quatro grupos e pesos inalterados; versões localizadas atualizadas cerca de oito semanas depois da versão em inglês. Conferido item a item em 2026-11-14, com a URL canônica. Reconferido em 2026-12-16: data, grupos e pesos inalterados.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### SC-100: Design solutions that align with security best practices and priorities (learning path)

`MS-SC100-PATH` · Microsoft · Leitura online gratuita · redistribuição: não verificada · **Pendente** · [abrir fonte oficial](https://learn.microsoft.com/en-us/training/paths/sc-100-design-solutions-best-practices-priorities/)

Localizada por busca; conteúdo não aberto.

Módulos: M02, M10 · Leitura: Consulta (prioridade 3).

### What is a cloud-native application protection platform (CNAPP)?

`MS-WHAT-IS-CNAPP` · Microsoft · Página Security 101; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.microsoft.com/en-us/security/business/security-101/what-is-cnapp)

Página lida em 2026-10-23. Texto de fornecedor; definições de mercado podem variar.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### SP 800-145 — The NIST Definition of Cloud Computing

`NIST-SP800-145` · NIST · Final (28/09/2011) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/145/final)

**Conceitos:** Cinco características essenciais; SaaS, PaaS e IaaS; Nuvem privada, comunitária, pública e híbrida.

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| §2 (p. 2–3) | The NIST Definition of Cloud Computing (características, modelos de serviço e de implantação) | M00 | **Lido** |

Página oficial e PDF conferidos: as cinco características (on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service), os três modelos de serviço e os quatro de implantação estão na seção 2, pp. 2–3. Documento curto e ainda sem revisão.

Módulos: M00, M01, M09, M10, M11 · Leitura: Essencial (prioridade 1).

### Access to AWS accounts owned by third parties — IAM User Guide

`AWS-IAM-THIRD-PARTY` · Amazon Web Services · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html)

Página lida em 2026-10-29: o external ID trata o problema do confused deputy; em ambiente com vários clientes, um external ID por conta, gerado pelo terceiro; a AWS não o trata como segredo; aparece na política de confiança como condição sts:ExternalId.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Permissions boundaries for IAM entities — IAM User Guide

`AWS-IAM-PERMISSIONS-BOUNDARIES` · Amazon Web Services · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)

Página lida em 2026-10-29: boundary é uma política gerenciada (da AWS ou do cliente) que define o máximo para usuário ou papel; interseção com a política de identidade; política de recurso que nomeia o ARN do papel é limitada pela boundary, mas a que nomeia o ARN da sessão do papel não é; exemplo de delegação com a condição iam:PermissionsBoundary e negações explícitas para alterar ou excluir as políticas de boundary e para remover a boundary.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Security group rules — Amazon VPC User Guide

`AWS-SG-RULES` · Amazon Web Services · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html)

Página lida em 2026-10-29 (versão espelhada no EC2 User Guide): security group novo não tem regras de entrada e tem uma regra de saída que permite todo o tráfego; só regras de permissão; regras de vários security groups associados são agregadas; security group pode ser origem ou destino de uma regra. A página Default security groups recomenda não usar o security group padrão.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### AWS Security Services Best Practices — AWS Network Firewall (Deployment architecture; Cost considerations)

`AWS-NFW-BEST-PRACTICES` · Amazon Web Services · Guia online mantido pela AWS; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://aws.github.io/aws-security-services-best-practices/guides/network-firewall/deployment-architecture/docs/)

Páginas lidas em 2026-10-29: modelo centralizado descrito como o mais comum e recomendado para ambientes multi-conta, com menor custo de endpoints e gestão simplificada; VPC de inspeção própria exige appliance mode no anexo do Transit Gateway, cuja ausência causa roteamento assimétrico; modelo distribuído mantém o tráfego local e dá domínios de falha independentes, com mais endpoints e mais gestão (exemplo: 10 VPCs em 3 AZs exigem 30 endpoints); modelo combinado não recomendado como ponto de partida. Custos: roteamento entre AZs dobra os custos de transferência e acrescenta latência; cada AZ deve ter seu endpoint, com rotas para o endpoint local.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Disabling permissions for temporary security credentials — IAM User Guide

`AWS-IAM-DISABLE-TEMP-PERMS` · Amazon Web Services · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_disable-perms.html)

Página lida em 2026-10-29: permissões de credenciais temporárias são avaliadas a cada requisição; mudar a política do papel afeta inclusive credenciais emitidas antes; atualizações podem levar alguns minutos; credenciais temporárias valem até expirar (900 s a 129.600 s; padrão de 43.200 s) e a revogação exige também mudar permissões; exemplo de negação por aws:PrincipalArn ou aws:SourceIdentity.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Understand Azure deny assignments — Azure RBAC

`AZURE-DENY-ASSIGNMENTS` · Microsoft Learn · Atualizado em 06/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/role-based-access-control/deny-assignments)

Página lida em 2026-10-29: deny assignments bloqueiam ações mesmo quando uma atribuição de função concede acesso; nos cenários disponíveis de forma geral, são criados e gerenciados pelo Azure — o cliente não os cria diretamente; configurações de negação de uma deployment stack criam um deny assignment; deny assignments gerenciados pelo cliente em private preview.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Azure Policy definitions denyAction effect

`AZURE-POLICY-DENYACTION` · Microsoft Learn · Atualizado em 04/03/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/governance/policy/concepts/effect-deny-action)

Página lida em 2026-10-29 (versão localizada, com o texto em inglês das citações): a única ação suportada é DELETE; tipos isentos para evitar autobloqueio (atribuições de política, deny assignments, blueprints, deployment stacks, assinaturas, locks); não bloqueia remoções em exclusão de assinatura; exclusão de grupo de recursos só é bloqueada com cascadeBehaviors deny em modo indexed; não bloqueia a remoção de recursos filhos e de extensão quando o pai é excluído.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Prevent Shared Key authorization for an Azure Storage account

`AZURE-STORAGE-SHAREDKEY-PREVENT` · Microsoft Learn · Atualizado em 11/08/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/storage/common/shared-key-authorization-prevent)

Página lida em 2026-11-04: com a autorização por Shared Key desabilitada (propriedade AllowSharedKeyAccess), o Azure Storage rejeita requisições autorizadas com as chaves da conta e só aceita as autorizadas pelo Microsoft Entra ID; a propriedade não vem definida, e nulo ou verdadeiro permite Shared Key; a Microsoft recomenda analisar logs e métricas e migrar os clientes que usam Shared Key antes de desabilitar.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Shared responsibility in the cloud — Azure security fundamentals

`AZURE-SHARED-RESPONSIBILITY` · Microsoft Learn · Atualizado em 24/08/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility)

Página lida em 2026-11-04: em todos os tipos de implantação, dados e identidades são do cliente, que responde por dados, endpoints, contas e gestão de acesso; na matriz, dados do cliente, configurações e identidades ficam com o cliente em on-premises, IaaS, PaaS e SaaS; dispositivos cliente passam a compartilhados em SaaS; aplicações compartilhadas em PaaS e SaaS; controles de rede compartilhados em PaaS e da Microsoft em SaaS; sistema operacional da Microsoft em PaaS e SaaS; hosts, rede e datacenter físicos da Microsoft a partir de IaaS.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Shared responsibilities and shared fate on Google Cloud — Well-Architected Framework

`GCP-SHARED-FATE` · Google Cloud · Atualizado em 28/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate)

Página lida em 2026-11-04: o modelo de responsabilidade compartilhada descreve as tarefas do cliente; shared fate trata de como as partes interagem para melhorar continuamente a segurança; o cliente continua responsável por suas políticas de acesso e por seus dados e precisa identificar e configurar os controles exigidos por obrigações regulatórias, padrões internos e requisitos de clientes e fornecedores; elementos citados: enterprise foundations e blueprints com recomendações habilitadas por padrão, Risk Protection Program com seguradoras, Assured Workloads, Security Command Center Premium, políticas da organização, Confidential Computing e Sovereign Controls by Partners.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Understanding the relationship between GuardDuty administrator account and member accounts — Amazon GuardDuty User Guide

`AWS-GUARDDUTY-ORG-MEMBERS` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.aws.amazon.com/guardduty/latest/ug/administrator_member_relationships.html)

Página lida em 2026-11-04: na tabela de ações, a conta-membro associada pelo AWS Organizations não pode suspender nem desabilitar o GuardDuty nem se desassociar do administrador; o administrador delegado também não desabilita o GuardDuty de uma conta-membro diretamente (precisa desassociar e excluir o membro antes).

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Upgrading a DB instance engine version — Amazon RDS User Guide

`AWS-RDS-ENGINE-UPGRADES` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html)

Página lida em 2026-11-04: atualizações de versão principal são feitas manualmente pelo cliente (console, CLI ou API); as secundárias podem ser manuais ou automáticas pela opção Auto minor version upgrade; em problemas críticos de segurança ou fim de suporte, o RDS aplica atualização secundária mesmo sem a opção.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Logging Amazon S3 API calls using AWS CloudTrail — Amazon S3 User Guide

`AWS-S3-CLOUDTRAIL-LOGGING` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html)

Página lida em 2026-11-04: por padrão o CloudTrail registra chamadas de API no nível do bucket, não requisições a objetos; eventos de dados (como PutObject) precisam ser habilitados e têm cobrança adicional. A página de diagnóstico de erros 403 do S3 (troubleshoot-403-errors.html), lida no mesmo dia, mostra as mensagens de negação por política de VPC endpoint e diz que esse contexto também aparece nos logs do CloudTrail.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### Pod Security Standards — Kubernetes Documentation

`K8S-POD-SECURITY-STANDARDS` · Kubernetes · Documentação v1.37, modificada em 16/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://kubernetes.io/docs/concepts/security/pod-security-standards/)

Página lida em 2026-11-04 (versões v1.35 e atual): descrição dos três perfis — Privileged sem restrições, Baseline bloqueia escalações de privilégio conhecidas, Restricted fortemente restritivo, alinhado às práticas atuais de endurecimento; navegação aponta Pod Security Admission e imposição por rótulos de namespace. As tabelas de regras de cada perfil não foram extraídas pela ferramenta de leitura. Reconferido em 2026-11-04 (revisão da R5): o menu de versões lista a v1.37 como atual e a página foi modificada em 16/10/2026. Tabelas de regras lidas em 2026-11-04 na fonte Markdown da página no repositório oficial kubernetes/website (raw.githubusercontent.com/kubernetes/website/main/content/en/docs/concepts/security/pod-security-standards.md): Baseline — HostProcess, Host Namespaces, Privileged Containers ("Privileged Pods disable most security mechanisms and must be disallowed"), Capabilities, HostPath Volumes, Host Ports, Host Probes / Lifecycle Hooks, AppArmor, SELinux, /proc Mount Type, Seccomp e Sysctls; Restricted — tudo do Baseline mais Volume Types, Privilege Escalation, Running as Non-root ("Containers must be required to run as non-root users"), Running as Non-root user, Seccomp e Capabilities.

Módulos: M12 · Leitura: Consulta (prioridade 2).

### What is Azure Key Vault Managed HSM?

`AZURE-MANAGED-HSM` · Microsoft Learn · Consultado em 04/11/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/key-vault/managed-hsm/overview)

Página lida em 2026-11-04 (versão localizada lt-lt, conteúdo em inglês): serviço de um único cliente com HSMs validados pelo FIPS 140-3 nível 3; domínio de segurança específico por cliente; RBAC local que administradores do grupo de gerenciamento, da assinatura ou do grupo de recursos não sobrepõem; mesma API do Key Vault; dados não armazenados fora da região; gerenciamento externo de chaves descrito como opção de último recurso para exigências legais ou contratuais, sem cobertura de disponibilidade de ponta a ponta no SLA.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### AWS Backup Vault Lock

`AWS-BACKUP-VAULT-LOCK` · Amazon Web Services · Documentação consultada em 17/12/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html)

Relido em 2026-12-17, para as exceções do modo conformidade: carência de no mínimo 3 dias (72 horas) e no máximo 36.500; cofre bloqueado e vazio pode ser excluído; ponto de recuperação em estado EXPIRED pode ser excluído por quem tem backup:DeleteRecoveryPoint, depois de o serviço conferir que a retenção acabou; encerrar a conta leva à exclusão do conteúdo depois de 90 dias de suspensão; retenção "Always" não expira depois da carência. Antes: Lido em 2026-11-04: modo governança gerenciável por quem tem permissão IAM; modo conformidade "cannot be altered or deleted by any user or by AWS" depois do período de carência (mínimo de 3 dias, ou 72 horas, no console e no parâmetro ChangeableForDays da API, até 36.500 dias); com o cofre bloqueado, a exclusão de backups ou a mudança do ciclo de vida é negada inclusive para o usuário root; retenção mínima e máxima por cofre; recuperação com retenção "Always" fica para sempre; ao encerrar a conta, a AWS apaga o conteúdo depois de 90 dias mesmo com o bloqueio.

Módulos: M15 · Leitura: Consulta (prioridade 2).

### Immutable vault for Azure Backup

`AZURE-BACKUP-IMMUTABLE-VAULT` · Microsoft · Documentação consultada em 04/11/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/backup/backup-azure-immutable-vault-concept)

Lido em 2026-11-04: estados desabilitado, habilitado (reversível) e habilitado e bloqueado ("Immutability locking is irreversible"), com armazenamento WORM onde a região e a carga têm suporte — nas demais, a imutabilidade bloqueada é imposta pelo serviço de backup até a migração automática para WORM; bloqueia excluir pontos de recuperação antes da expiração e reduzir a retenção da política; imutabilidade pela política ou por duração específica. A página não trata de autorização multiusuário nem de exclusão reversível.

Módulos: M15 · Leitura: Consulta (prioridade 2).

## Hybrid & Multicloud Architecture

### What is AWS Interconnect?

`AWS-INTERCONNECT` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs.aws.amazon.com/interconnect/latest/userguide/what-is-interconnect.html)

Página conferida em 2026-12-16: conexão entre VPCs da AWS e VPCs de outras nuvens por virtual private gateway, Transit Gateway ou Cloud WAN; conexões entre os equipamentos da AWS e os do parceiro cifradas por padrão com MACsec (IEEE 802.1AE), com tráfego transmitido só com a sessão cifrada ativa; provisionamento em ao menos duas instalações físicas distintas. A página não informa a disponibilidade por provedor; fontes secundárias registram Google Cloud e OCI em disponibilidade geral e Azure em prévia pública, e por isso a aula manda conferir na página do serviço.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Encryption in AWS Direct Connect

`AWS-DX-ENCRYPTION` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)

Página lida em 2026-10-23. Reconferido em 2026-10-29: 'AWS Direct Connect does not encrypt your traffic that is in transit by default'; opções: Site-to-Site VPN sobre Direct Connect (conexão privada cifrada com IPsec) e MACsec, que cifra 'from your corporate data center to the Direct Connect location'; a página não detalha quais conexões suportam MACsec (remete à página MAC Security in Direct Connect, não lida).

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### What is Route 53 VPC Resolver?

`AWS-ROUTE53-RESOLVER` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resolver.html)

Página lida em 2026-10-23: o serviço passou a se chamar Route 53 VPC Resolver; endpoints de entrada recebem consultas da rede on-premises; endpoints de saída encaminham consultas para resolvedores on-premises; regras por domínio, compartilháveis entre contas. Reconferido em 2026-11-04: renomeado de Route 53 Resolver para Route 53 VPC Resolver quando o Route 53 Global Resolver foi lançado; a VPC se conecta ao resolvedor pelo endereço VPC+2; endpoints de entrada e saída; regras aplicadas à VPC e compartilháveis entre contas.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### What is AWS Site-to-Site VPN?

`AWS-SITE-TO-SITE-VPN` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/vpn/latest/s2svpn/VPC_VPN.html)

Página lida em 2026-10-23: IPsec com IKEv2; dois túneis por conexão para alta disponibilidade; terminação em virtual private gateway (uma VPC) ou transit gateway; recomendação de CIDRs não sobrepostos.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### Azure Arc overview

`AZURE-ARC-OVERVIEW` · Microsoft · Atualizado em 26/08/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/azure-arc/overview)

Página lida em 2026-10-23: governança e gestão consistentes para recursos fora do Azure; Azure Policy, RBAC, tags e management groups; serviços como Defender for Cloud e Azure Monitor cobrados conforme o serviço.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### What is Azure DNS Private Resolver?

`AZURE-DNS-PRIVATE-RESOLVER` · Microsoft · Atualizado em 22/06/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/dns/dns-private-resolver-overview)

Página lida em 2026-10-23: inbound endpoint como destino do encaminhamento condicional on-premises; outbound endpoint com rulesets de até 1.000 regras; ordem de avaliação (servidores DNS personalizados, zonas privadas vinculadas, regras de encaminhamento; sufixo mais longo vence); exige ExpressRoute ou VPN para resolução híbrida.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### About encryption for Azure ExpressRoute

`AZURE-ER-ENCRYPTION` · Microsoft · Atualizado em 03/02/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/expressroute/expressroute-about-encryption)

Página lida em 2026-10-23: por padrão o tráfego não é cifrado; MACsec só no ExpressRoute Direct, desabilitado por padrão, com chave do cliente no Key Vault e sem fallback para tráfego em claro; IPsec fim a fim com VPN gateway sobre private peering; podem ser usados juntos.

Módulos: M11 · Leitura: Consulta (prioridade 2).

### What is Azure ExpressRoute?

`AZURE-EXPRESSROUTE` · Microsoft · Atualizado em 27/08/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/expressroute/expressroute-introduction)

Página lida em 2026-10-23: não trafega pela internet pública; cada circuito tem duas conexões a dois roteadores de borda da Microsoft com BGP duplo; para máxima resiliência, dois circuitos em dois locais de peering; ExpressRoute Direct; Global Reach.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Best practices for Cloud DNS

`GCP-CLOUD-DNS-BEST-PRACTICES` · Google Cloud · Atualizado em 20/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/dns/docs/best-practices)

Página lida em 2026-10-23: evitar compartilhar o mesmo domínio entre nuvem e on-premises (usar subdomínios distintos); zona de encaminhamento preferida a servidor alternativo; uma única VPC para encaminhamento de saída; consultas encaminhadas a partir de 35.199.192.0/19, que deve ser liberado e anunciado; peering de DNS unidirecional.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Choosing a Network Connectivity product — Google Cloud

`GCP-CONNECTIVITY-CHOOSE` · Google Cloud · Atualizado em 13/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/network-connectivity/docs/how-to/choose-product)

Página lida em 2026-10-23: HA VPN com SLA de 99,99% ou 99,9% conforme topologia; Dedicated Interconnect de 10, 100 ou 400 Gbps; Partner Interconnect; Cross-Cloud Interconnect para AWS, Azure, OCI e Alibaba com duas conexões para o SLA; HA VPN sobre Cloud Interconnect para cifrar; com Partner Interconnect é preciso acrescentar IPsec. Reconferido em 2026-11-04 (atualizada em 26/10/2026): SLA do HA VPN de 99,99% ou 99,9% conforme topologia e configuração; uma única interface ativa com um IP externo não tem SLA de disponibilidade; HA VPN sobre Cloud Interconnect para cifrar com IPsec; com Partner Interconnect é preciso acrescentar IPsec; Cross-Cloud Interconnect exige duas conexões para o SLA, com um par por provedor adicional. A página não menciona MACsec.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Authenticate against Azure resources with Azure Arc-enabled servers

`AZURE-ARC-MANAGED-IDENTITY` · Microsoft Learn · Atualizado em 05/02/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/azure-arc/servers/managed-identity-authentication)

Página lida em 2026-11-04: servidores habilitados para o Azure Arc têm identidade gerenciada atribuída pelo sistema; o código no servidor pede token a um endpoint local (localhost:40342), acessível só de dentro do servidor, com desafio baseado em arquivo; no Windows, exige ser membro do grupo local Administrators ou Hybrid Agent Extension Applications; no Linux, do grupo himds; processos de qualquer nível fazem pedidos de metadados, mas a obtenção de token exige o segredo que só usuários mais privilegiados leem.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### MACsec for Cloud Interconnect overview

`GCP-INTERCONNECT-MACSEC` · Google Cloud · Atualizado em 26/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/macsec-overview)

Página lida em 2026-11-04: MACsec (IEEE 802.1AE) cifra o tráfego entre o roteador do cliente e os roteadores de borda do Google no Dedicated Interconnect (e no Cross-Site Interconnect); no Partner Interconnect, entre a borda do Google e o roteador do provedor, cabendo ao cliente tratar com o provedor o trecho pela rede dele; não cifra dentro da rede do Google; recomenda combinar com IPsec ou TLS.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### MAC Security in Direct Connect — AWS Direct Connect User Guide

`AWS-DX-MACSEC` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html)

Página lida em 2026-11-04: cifragem ponto a ponto na camada 2 entre o equipamento de borda do cliente e o do Direct Connect, sem cifragem fim a fim por vários segmentos; disponível em conexões dedicadas de 10, 100 e 400 Gbps em pontos de presença selecionados e em LAGs, não em conexões hospedadas; a página afirma que a AWS cifra na camada física todo o tráfego entre os locais do Direct Connect e as regiões.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

<!-- cloud:end -->
