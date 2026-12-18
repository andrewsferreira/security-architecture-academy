# Currículo

<!-- Arquivo gerado por scripts/render_curriculum.py a partir de curriculum/manifest.yml. Não edite à mão. -->

Visão completa da formação. Versão navegável: [Curriculum Roadmap](https://andrewsferreira.github.io/security-architecture-academy/curriculum/). Manifesto atualizado em 2026-12-17.

**Legenda de status:** Planned (planejado) · Draft (em escrita) · In Review (em revisão) · Published (publicado) · Deprecated (descontinuado).

## Fases do projeto

| Fase | Status |
|:---|:---|
| Fase 0 — Planejamento acadêmico e técnico | In Review |
| Fase 1 — MVP educacional (Módulo 2) | In Review |
| Fase 2 — Formação profissional prioritária | Planned |
| Fase 3 — Expansão curricular | Planned |

## Nível 0 — Fundamentos de Tecnologia e Segurança

Infraestrutura, redes, cloud e fundamentos de segurança como linguagem comum.

### Módulo Inicial — Fundamentos de Infraestrutura e Computação

ID técnico: `M00` · Status: **Published** · Fase 3 · Pré-requisitos: nenhum

- **Aula 01** — [Computação, sistemas operacionais e virtualização](docs/modules/00-foundations/01-computing-os-virtualization.md) — `M00-L01` · Fundamental, 60 min — Published
- **Aula 02** — [Redes TCP/IP: modelo OSI, endereçamento, DNS, DHCP e NAT](docs/modules/00-foundations/02-tcp-ip-networking.md) — `M00-L02` · Fundamental, 75 min — Published
- **Aula 03** — [Segmentação e conectividade: VLAN, roteamento, VPN, TLS e firewalls](docs/modules/00-foundations/03-segmentation-connectivity.md) — `M00-L03` · Fundamental, 75 min — Published
- **Aula 04** — [Datacenters, armazenamento, clusters e alta disponibilidade](docs/modules/00-foundations/04-datacenter-high-availability.md) — `M00-L04` · Fundamental, 60 min — Published
- **Aula 05** — [Containers, Kubernetes, APIs, microsserviços e serverless](docs/modules/00-foundations/05-containers-apis-serverless.md) — `M00-L05` · Fundamental, 75 min — Published
- **Aula 06** — [Cloud computing: modelos de serviço e de implantação](docs/modules/00-foundations/06-cloud-computing-models.md) — `M00-L06` · Fundamental, 60 min — Published
- **Aula 07** — [Lendo diagramas arquiteturais: componentes, fluxos e fronteiras](docs/modules/00-foundations/07-reading-architecture-diagrams.md) — `M00-L07` · Fundamental, 60 min — Published

### Módulo 1 — Fundamentos de Segurança

ID técnico: `M01` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo Inicial

- **Aula 01** — [Propriedades de segurança: CIA, autenticidade, autorização e não repúdio](docs/modules/01-security-fundamentals/01-security-properties.md) — `M01-L01` · Fundamental, 60 min — Published
- **Aula 02** — [Princípios de design seguro](docs/modules/01-security-fundamentals/02-secure-design-principles.md) — `M01-L02` · Fundamental, 75 min — Published
- **Aula 03** — [Trust boundaries, attack surface e responsabilidade compartilhada](docs/modules/01-security-fundamentals/03-trust-boundaries-attack-surface.md) — `M01-L03` · Fundamental, 60 min — Published
- **Aula 04** — [Criptografia aplicada: simétrica, assimétrica, hashing e assinaturas](docs/modules/01-security-fundamentals/04-applied-cryptography.md) — `M01-L04` · Fundamental, 75 min — Published
- **Aula 05** — [PKI, certificados, TLS e gerenciamento de chaves](docs/modules/01-security-fundamentals/05-pki-tls-key-management.md) — `M01-L05` · Fundamental, 75 min — Published
- **Aula 06** — [Ameaça, vulnerabilidade, risco, exposição e controle](docs/modules/01-security-fundamentals/06-threat-vulnerability-risk.md) — `M01-L06` · Fundamental, 60 min — Published
- **Aula 07** — [Modelos formais: Bell-LaPadula, Biba, Clark-Wilson e Brewer-Nash](docs/modules/01-security-fundamentals/07-formal-security-models.md) — `M01-L07` · Professional, 60 min — Published

## Nível 1 — Fundamentos de Arquitetura

O ofício do arquiteto, governança e riscos, e métodos de design e threat modeling.

### Módulo 2 — Introdução à Arquitetura de Segurança

ID técnico: `M02` · Status: **Published** · Fase 1 · Pré-requisitos: Módulo Inicial, Módulo 1

- **Aula 01** — [O papel do Security Architect](docs/modules/02-security-architecture/01-security-architect-role.md) — `M02-L01` · Fundamental, 60 min — Published
- **Aula 02** — [Enterprise, Solution e Security Architecture](docs/modules/02-security-architecture/02-enterprise-solution-security-architecture.md) — `M02-L02` · Fundamental, 60 min — Published
- **Aula 03** — [Arquitetura conceitual, lógica e física](docs/modules/02-security-architecture/03-conceptual-logical-physical.md) — `M02-L03` · Professional, 75 min — Published
- **Aula 04** — [Princípios, padrões, baselines e exceções](docs/modules/02-security-architecture/04-principles-standards-baselines-exceptions.md) — `M02-L04` · Professional, 75 min — Published
- **Aula 05** — [Arquiteturas de referência e blueprints](docs/modules/02-security-architecture/05-reference-architectures-blueprints.md) — `M02-L05` · Professional, 60 min — Published
- **Aula 06** — [Frameworks, padrões e certificações: NIST, SABSA, TOGAF, CISSP e ISSAP](docs/modules/02-security-architecture/06-frameworks.md) — `M02-L06` · Professional, 90 min — Published
- **Aula 07** — [Business-driven Security Architecture: de requisitos de negócio a requisitos de segurança](docs/modules/02-security-architecture/07-business-driven-requirements.md) — `M02-L07` · Architect, 90 min — Published
- **Aula 08** — [Architecture Decision Records](docs/modules/02-security-architecture/08-architecture-decision-records.md) — `M02-L08` · Architect, 75 min — Published

### Módulo 3 — Governança, Riscos e Controles

ID técnico: `M03` · Status: **Published** · Fase 2 · Pré-requisitos: Módulo 2

- **Aula 01** — [Governança de segurança e o NIST CSF 2.0](docs/modules/03-governance-risk/01-governance-csf.md) — `M03-L01` · Fundamental, 75 min — Published
- **Aula 02** — [NIST Risk Management Framework (SP 800-37)](docs/modules/03-governance-risk/02-nist-rmf.md) — `M03-L02` · Professional, 75 min — Published
- **Aula 03** — [Seleção e tailoring de controles: SP 800-53 e CIS Controls](docs/modules/03-governance-risk/03-control-selection-tailoring.md) — `M03-L03` · Professional, 90 min — Published
- **Aula 04** — [ISO/IEC 27001/27002, LGPD e PCI DSS: propósito e escopo](docs/modules/03-governance-risk/04-iso-lgpd-pci.md) — `M03-L04` · Fundamental, 75 min — Published
- **Aula 05** — [Business Impact Analysis, RTO e RPO](docs/modules/03-governance-risk/05-bia-rto-rpo.md) — `M03-L05` · Professional, 60 min — Published
- **Aula 06** — [Risk assessment, risk register e tratamento de riscos](docs/modules/03-governance-risk/06-risk-assessment-register.md) — `M03-L06` · Professional, 90 min — Published
- **Aula 07** — [Catálogo de controles e arquitetura baseada em risco](docs/modules/03-governance-risk/07-control-catalog-risk-architecture.md) — `M03-L07` · Architect, 75 min — Published
- **Aula 08** — [Indicadores, maturidade e reporte à governança](docs/modules/03-governance-risk/08-metrics-maturity-reporting.md) — `M03-L08` · Architect, 60 min — Published

### Módulo 4 — Métodos de Design e Threat Modeling

ID técnico: `M04` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 2, Módulo 3

- **Aula 01** — [Data Flow Diagrams e fluxos de confiança](docs/modules/04-threat-modeling/01-data-flow-diagrams.md) — `M04-L01` · Fundamental, 60 min — Published
- **Aula 02** — [STRIDE aplicado à arquitetura](docs/modules/04-threat-modeling/02-stride.md) — `M04-L02` · Professional, 75 min — Published
- **Aula 03** — [Attack trees e abuse cases](docs/modules/04-threat-modeling/03-attack-trees-abuse-cases.md) — `M04-L03` · Professional, 60 min — Published
- **Aula 04** — [MITRE ATT&CK para cenários de ataque](docs/modules/04-threat-modeling/04-mitre-attack-scenarios.md) — `M04-L04` · Professional, 75 min — Published
- **Aula 05** — [Pontos únicos de falha e análise de dependências](docs/modules/04-threat-modeling/05-single-points-of-failure.md) — `M04-L05` · Professional, 60 min — Published
- **Aula 06** — [De ameaças a requisitos de segurança](docs/modules/04-threat-modeling/06-threats-to-requirements.md) — `M04-L06` · Architect, 75 min — Published
- **Aula 07** — [Revisão arquitetural, As-Is/To-Be e validação de controles](docs/modules/04-threat-modeling/07-architecture-review-validation.md) — `M04-L07` · Architect, 75 min — Published

## Nível 2 — Arquiteturas de Infraestrutura

Rede, identidade, Zero Trust e ambientes on-premises e legados.

### Módulo 5 — Network Security Architecture

ID técnico: `M05` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo Inicial, Módulo 2, Módulo 4

- **Aula 01** — [Zonas de confiança, segmentação e microsegmentação](docs/modules/05-network-security/01-zones-segmentation.md) — `M05-L01` · Fundamental, 75 min — Published
- **Aula 02** — [Perímetro e inspeção: DMZ, WAF, NGFW, IDS/IPS e proxies](docs/modules/05-network-security/02-perimeter-inspection.md) — `M05-L02` · Professional, 75 min — Published
- **Aula 03** — [Tráfego North-South e East-West](docs/modules/05-network-security/03-north-south-east-west.md) — `M05-L03` · Professional, 60 min — Published
- **Aula 04** — [Acesso remoto: VPN, ZTNA e bastion hosts](docs/modules/05-network-security/04-remote-access.md) — `M05-L04` · Professional, 75 min — Published
- **Aula 05** — [SD-WAN, SASE e SSE](docs/modules/05-network-security/05-sdwan-sase-sse.md) — `M05-L05` · Professional, 60 min — Published
- **Aula 06** — [Network Access Control](docs/modules/05-network-security/06-network-access-control.md) — `M05-L06` · Professional, 45 min — Published
- **Aula 07** — [Desenho de uma rede corporativa segura](docs/modules/05-network-security/07-secure-enterprise-network.md) — `M05-L07` · Architect, 90 min — Published

### Módulo 6 — Identity & Access Management

ID técnico: `M06` · Status: **Published** · Fase 2 · Pré-requisitos: Módulo 1, Módulo 2

- **Aula 01** — [Disciplinas de identidade: IAM, IGA, PAM e PIM](docs/modules/06-iam/01-identity-disciplines.md) — `M06-L01` · Fundamental, 60 min — Published
- **Aula 02** — [Modelos de autorização: RBAC, ABAC e acesso contextual](docs/modules/06-iam/02-authorization-models.md) — `M06-L02` · Professional, 75 min — Published
- **Aula 03** — [Diretórios e autenticação corporativa: Active Directory, LDAP e Kerberos](docs/modules/06-iam/03-directories-kerberos.md) — `M06-L03` · Professional, 90 min — Published
- **Aula 04** — [Federação: SAML 2.0, OAuth 2.0 e OpenID Connect](docs/modules/06-iam/04-federation-saml-oauth-oidc.md) — `M06-L04` · Professional, 90 min — Published
- **Aula 05** — [Identidade híbrida: Active Directory, Microsoft Entra ID e provedores cloud](docs/modules/06-iam/05-hybrid-identity.md) — `M06-L05` · Architect, 90 min — Published
- **Aula 06** — [Contas privilegiadas e identidades de máquina](docs/modules/06-iam/06-privileged-machine-identities.md) — `M06-L06` · Professional, 75 min — Published
- **Aula 07** — [Workload Identity Federation](docs/modules/06-iam/07-workload-identity-federation.md) — `M06-L07` · Architect, 60 min — Published
- **Aula 08** — [Ciclo de vida de identidades e segregação de funções](docs/modules/06-iam/08-lifecycle-sod.md) — `M06-L08` · Professional, 60 min — Published
- **Aula 09** — [Recuperação de identidade em incidentes](docs/modules/06-iam/09-identity-recovery.md) — `M06-L09` · Architect, 75 min — Published

### Módulo 7 — Zero Trust Architecture

ID técnico: `M07` · Status: **Published** · Fase 2 · Pré-requisitos: Módulo 5, Módulo 6

- **Aula 01** — [Fundamentos de Zero Trust e o NIST SP 800-207](docs/modules/07-zero-trust/01-zero-trust-fundamentals.md) — `M07-L01` · Fundamental, 75 min — Published
- **Aula 02** — [Componentes lógicos: Policy Engine, Policy Administrator e PEP](docs/modules/07-zero-trust/02-logical-components.md) — `M07-L02` · Professional, 60 min — Published
- **Aula 03** — [Abordagens identity-centric, resource-centric e de rede](docs/modules/07-zero-trust/03-approaches-deployment.md) — `M07-L03` · Professional, 60 min — Published
- **Aula 04** — [Verificação contínua, postura de dispositivo e acesso adaptativo](docs/modules/07-zero-trust/04-continuous-verification.md) — `M07-L04` · Professional, 75 min — Published
- **Aula 05** — [Segmentação e proteção de workloads](docs/modules/07-zero-trust/05-workload-protection.md) — `M07-L05` · Professional, 60 min — Published
- **Aula 06** — [CISA Zero Trust Maturity Model](docs/modules/07-zero-trust/06-cisa-ztmm.md) — `M07-L06` · Architect, 60 min — Published
- **Aula 07** — [Implantação progressiva com sistemas legados e restrições](docs/modules/07-zero-trust/07-progressive-deployment.md) — `M07-L07` · Architect, 90 min — Published

### Módulo 8 — On-Premises e Sistemas Legados

ID técnico: `M08` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 5, Módulo 6, Módulo 7

- **Aula 01** — [Segurança de datacenters](docs/modules/08-onprem-legacy/01-datacenter-security.md) — `M08-L01` · Fundamental, 60 min — Published
- **Aula 02** — [Hardening e baselines de configuração](docs/modules/08-onprem-legacy/02-hardening-baselines.md) — `M08-L02` · Professional, 75 min — Published
- **Aula 03** — [Arquitetura para Windows Server, Linux e Active Directory](docs/modules/08-onprem-legacy/03-windows-linux-ad.md) — `M08-L03` · Professional, 90 min — Published
- **Aula 04** — [Backup, recuperação e resiliência contra ransomware](docs/modules/08-onprem-legacy/04-backup-ransomware-resilience.md) — `M08-L04` · Professional, 75 min — Published
- **Aula 05** — [Sistemas sem suporte e controles compensatórios](docs/modules/08-onprem-legacy/05-unsupported-systems.md) — `M08-L05` · Architect, 60 min — Published
- **Aula 06** — [Protocolos inseguros e dependências legadas](docs/modules/08-onprem-legacy/06-insecure-protocols.md) — `M08-L06` · Professional, 60 min — Published
- **Aula 07** — [Integração com ambientes modernos e modernização gradual](docs/modules/08-onprem-legacy/07-modernization.md) — `M08-L07` · Architect, 75 min — Published

## Nível 3 — Arquitetura Cloud e Híbrida

AWS, Azure, Google Cloud e a integração segura entre ambientes.

### Módulo 9 — AWS Security Architecture

ID técnico: `M09` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 5, Módulo 6

- **Aula 01** — [Security Pillar do Well-Architected e responsabilidade compartilhada](docs/modules/09-aws/01-security-pillar-shared-responsibility.md) — `M09-L01` · Fundamental, 60 min — Published
- **Aula 02** — [AWS Organizations, multi-account, landing zones e Control Tower](docs/modules/09-aws/02-organizations-landing-zones.md) — `M09-L02` · Professional, 90 min — Published
- **Aula 03** — [IAM e IAM Identity Center](docs/modules/09-aws/03-iam-identity-center.md) — `M09-L03` · Professional, 90 min — Published
- **Aula 04** — [Rede: VPC, Security Groups, NACLs, roteamento e endpoints](docs/modules/09-aws/04-vpc-network-security.md) — `M09-L04` · Professional, 75 min — Published
- **Aula 05** — [Dados e segredos: AWS KMS e Secrets Manager](docs/modules/09-aws/05-kms-secrets-manager.md) — `M09-L05` · Professional, 60 min — Published
- **Aula 06** — [Detecção e governança: CloudTrail, Config, GuardDuty, Security Hub, Inspector e Macie](docs/modules/09-aws/06-detection-governance.md) — `M09-L06` · Professional, 90 min — Published
- **Aula 07** — [AWS Security Reference Architecture e integração com on-premises](docs/modules/09-aws/07-sra-onprem-integration.md) — `M09-L07` · Architect, 90 min — Published

### Módulo 10 — Azure e Google Cloud

ID técnico: `M10` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 5, Módulo 6, Módulo 9

- **Aula 01** — [Azure Well-Architected, Cloud Adoption Framework e Azure Landing Zones](docs/modules/10-azure-gcp/01-azure-waf-caf-landing-zones.md) — `M10-L01` · Professional, 75 min — Published
- **Aula 02** — [Microsoft Entra ID e identidade híbrida](docs/modules/10-azure-gcp/02-entra-id-hybrid-identity.md) — `M10-L02` · Professional, 75 min — Published
- **Aula 03** — [Defender for Cloud, Azure Policy e Azure Arc](docs/modules/10-azure-gcp/03-defender-policy-arc.md) — `M10-L03` · Professional, 75 min — Published
- **Aula 04** — [Google Cloud: Well-Architected Framework e hierarquia de recursos](docs/modules/10-azure-gcp/04-gcp-framework-hierarchy.md) — `M10-L04` · Professional, 60 min — Published
- **Aula 05** — [Google Cloud IAM, Organization Policy e Security Command Center](docs/modules/10-azure-gcp/05-gcp-iam-orgpolicy-scc.md) — `M10-L05` · Professional, 75 min — Published
- **Aula 06** — [Equivalências e particularidades entre AWS, Azure e Google Cloud](docs/modules/10-azure-gcp/06-cloud-equivalences.md) — `M10-L06` · Architect, 60 min — Published
- **Aula 07** — [Mapeamento para o Microsoft SC-100](docs/modules/10-azure-gcp/07-sc100-mapping.md) — `M10-L07` · Architect, 45 min — Published

### Módulo 11 — Hybrid & Multicloud Security Architecture

ID técnico: `M11` · Status: **Published** · Fase 2 · Pré-requisitos: Módulo 6, Módulo 7, Módulo 8, Módulo 10

- **Aula 01** — [Conectividade híbrida: VPN site-to-site, AWS Direct Connect e Azure ExpressRoute](docs/modules/11-hybrid-multicloud/01-hybrid-connectivity.md) — `M11-L01` · Professional, 90 min — Published
- **Aula 02** — [Arquitetura de DNS híbrido](docs/modules/11-hybrid-multicloud/02-hybrid-dns.md) — `M11-L02` · Professional, 60 min — Published
- **Aula 03** — [Identidade e federação entre Active Directory e provedores cloud](docs/modules/11-hybrid-multicloud/03-identity-federation.md) — `M11-L03` · Architect, 90 min — Published
- **Aula 04** — [Logs, observabilidade, SIEM e SOC multiambiente](docs/modules/11-hybrid-multicloud/04-logs-siem-soc.md) — `M11-L04` · Professional, 75 min — Published
- **Aula 05** — [Segredos, certificados, criptografia e chaves distribuídos](docs/modules/11-hybrid-multicloud/05-secrets-certs-keys.md) — `M11-L05` · Professional, 75 min — Published
- **Aula 06** — [Políticas consistentes e postura: CSPM, CNAPP, CWPP, CIEM e DSPM](docs/modules/11-hybrid-multicloud/06-posture-cnapp.md) — `M11-L06` · Architect, 90 min — Published
- **Aula 07** — [Asset discovery e inventário corporativo](docs/modules/11-hybrid-multicloud/07-asset-inventory.md) — `M11-L07` · Professional, 60 min — Published
- **Aula 08** — [Backup, disaster recovery e continuidade em ambientes híbridos](docs/modules/11-hybrid-multicloud/08-backup-dr.md) — `M11-L08` · Architect, 75 min — Published
- **Aula 09** — [Comunicação segura entre workloads](docs/modules/11-hybrid-multicloud/09-workload-communication.md) — `M11-L09` · Professional, 60 min — Published
- **Aula 10** — [Responsabilidade compartilhada, soberania, latência e vendor lock-in](docs/modules/11-hybrid-multicloud/10-responsibility-sovereignty-lockin.md) — `M11-L10` · Architect, 75 min — Published
- **Aula 11** — [Três modelos de referência híbridos: As-Is e To-Be](docs/modules/11-hybrid-multicloud/11-hybrid-reference-models.md) — `M11-L11` · Architect, 120 min — Published

## Nível 4 — Arquitetura de Segurança Aplicada

Aplicações, dados, gestão de vulnerabilidades e exposição, operações e resiliência.

### Módulo 12 — Application Security Architecture

ID técnico: `M12` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 4, Módulo 5, Módulo 6, Módulo 7, Módulo 8

- **Aula 01** — [Secure SDLC e DevSecOps](docs/modules/12-application-security/01-secure-sdlc-devsecops.md) — `M12-L01` · Fundamental, 60 min — Published
- **Aula 02** — [OWASP ASVS como especificação de requisitos](docs/modules/12-application-security/02-owasp-asvs-requirements.md) — `M12-L02` · Professional, 60 min — Published
- **Aula 03** — [Arquitetura de API Security](docs/modules/12-application-security/03-api-security-architecture.md) — `M12-L03` · Professional, 75 min — Published
- **Aula 04** — [Autenticação e autorização distribuídas](docs/modules/12-application-security/04-distributed-authn-authz.md) — `M12-L04` · Professional, 75 min — Published
- **Aula 05** — [API Gateway, service mesh e mTLS](docs/modules/12-application-security/05-gateway-mesh-mtls.md) — `M12-L05` · Professional, 60 min — Published
- **Aula 06** — [Segurança de microsserviços e containers](docs/modules/12-application-security/06-microservices-containers.md) — `M12-L06` · Professional, 75 min — Published
- **Aula 07** — [CI/CD, IaC e software supply chain](docs/modules/12-application-security/07-cicd-iac-supply-chain.md) — `M12-L07` · Architect, 75 min — Published
- **Aula 08** — [SAST, DAST, SCA, secrets scanning e SBOM na arquitetura](docs/modules/12-application-security/08-sast-dast-sca-sbom.md) — `M12-L08` · Professional, 60 min — Published

### Módulo 13 — Data Security Architecture

ID técnico: `M13` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 1, Módulo 3, Módulo 6, Módulo 7, Módulo 9

- **Aula 01** — [Classificação e ciclo de vida de dados](docs/modules/13-data-security/01-data-classification-lifecycle.md) — `M13-L01` · Fundamental, 60 min — Published
- **Aula 02** — [Criptografia at rest, in transit e in use](docs/modules/13-data-security/02-encryption-rest-transit-use.md) — `M13-L02` · Professional, 75 min — Published
- **Aula 03** — [Tokenização, hashing e mascaramento](docs/modules/13-data-security/03-tokenization-hashing-masking.md) — `M13-L03` · Professional, 60 min — Published
- **Aula 04** — [KMS, HSM e rotação de chaves](docs/modules/13-data-security/04-kms-hsm-key-rotation.md) — `M13-L04` · Professional, 75 min — Published
- **Aula 05** — [Data Loss Prevention e segurança de bancos de dados](docs/modules/13-data-security/05-dlp-database-security.md) — `M13-L05` · Professional, 75 min — Published
- **Aula 06** — [Governança de dados distribuídos, privacidade, retenção e LGPD](docs/modules/13-data-security/06-distributed-data-governance-lgpd.md) — `M13-L06` · Architect, 75 min — Published
- **Aula 07** — [Zero Trust aplicado a dados](docs/modules/13-data-security/07-zero-trust-data.md) — `M13-L07` · Architect, 60 min — Published

### Módulo 14 — Vulnerability & Exposure Management Architecture

ID técnico: `M14` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 3, Módulo 11, Módulo 12

- **Aula 01** — [Arquitetura de um programa corporativo de gestão de vulnerabilidades](docs/modules/14-vulnerability-management/01-vm-program-architecture.md) — `M14-L01` · Professional, 75 min — Published
- **Aula 02** — [Descoberta e cobertura de ativos](docs/modules/14-vulnerability-management/02-asset-discovery-coverage.md) — `M14-L02` · Professional, 60 min — Published
- **Aula 03** — [Cobertura por superfície: infraestrutura, web, APIs, cloud, AD e containers](docs/modules/14-vulnerability-management/03-coverage-by-surface.md) — `M14-L03` · Professional, 75 min — Published
- **Aula 04** — [Vulnerability Management versus Exposure Management](docs/modules/14-vulnerability-management/04-vm-vs-exposure-management.md) — `M14-L04` · Professional, 60 min — Published
- **Aula 05** — [Priorização: CVSS, EPSS, CISA KEV e contexto de negócio](docs/modules/14-vulnerability-management/05-prioritization-cvss-epss-kev.md) — `M14-L05` · Architect, 75 min — Published
- **Aula 06** — [Ownership, SLA, remediação e exceções](docs/modules/14-vulnerability-management/06-ownership-sla-exceptions.md) — `M14-L06` · Professional, 60 min — Published
- **Aula 07** — [Automação, integrações, KPIs, KRIs e dashboards](docs/modules/14-vulnerability-management/07-automation-kpis-dashboards.md) — `M14-L07` · Professional, 60 min — Published
- **Aula 08** — [Programa centralizado para múltiplas organizações](docs/modules/14-vulnerability-management/08-multi-organization-program.md) — `M14-L08` · Architect, 75 min — Published

### Módulo 15 — Security Operations & Resilience Architecture

ID técnico: `M15` · Status: **Published** · Fase 3 · Pré-requisitos: Módulo 5, Módulo 6, Módulo 8, Módulo 11, Módulo 12

- **Aula 01** — [Arquitetura de logging e telemetria](docs/modules/15-security-operations/01-logging-telemetry-architecture.md) — `M15-L01` · Professional, 75 min — Published
- **Aula 02** — [SIEM, SOAR, XDR e EDR](docs/modules/15-security-operations/02-siem-soar-xdr-edr.md) — `M15-L02` · Professional, 75 min — Published
- **Aula 03** — [Detecção em ambientes híbridos](docs/modules/15-security-operations/03-hybrid-detection.md) — `M15-L03` · Architect, 60 min — Published
- **Aula 04** — [Incident response e gestão de crises](docs/modules/15-security-operations/04-incident-response-crisis.md) — `M15-L04` · Professional, 75 min — Published
- **Aula 05** — [Resiliência contra ransomware, backup imutável e disaster recovery](docs/modules/15-security-operations/05-ransomware-resilience.md) — `M15-L05` · Architect, 75 min — Published
- **Aula 06** — [Validação de controles e exercícios tabletop](docs/modules/15-security-operations/06-control-validation-tabletop.md) — `M15-L06` · Professional, 60 min — Published
- **Aula 07** — [Segurança da cadeia de suprimentos](docs/modules/15-security-operations/07-supply-chain-security.md) — `M15-L07` · Architect, 60 min — Published

## Nível 5 — Arquitetura Corporativa Avançada

Arquitetura corporativa, governança entre empresas e projeto final.

### Módulo 16 — Enterprise Security Architecture

ID técnico: `M16` · Status: **Planned** · Fase 2 · Pré-requisitos: Módulo 3, Módulo 11

- **Aula 01** — Arquitetura orientada ao negócio com SABSA — `M16-L01` · Architect, 90 min — Planned
- **Aula 02** — SABSA e TOGAF integrados — `M16-L02` · Architect, 75 min — Planned
- **Aula 03** — Modelos centralizado, federado e descentralizado — `M16-L03` · Architect, 60 min — Planned
- **Aula 04** — Arquitetura corporativa de referência e shared security services — `M16-L04` · Architect, 75 min — Planned
- **Aula 05** — Governança de segurança entre empresas de um grupo — `M16-L05` · Architect, 75 min — Planned
- **Aula 06** — Architecture Review Boards, padrões, exceções e technical debt — `M16-L06` · Architect, 75 min — Planned
- **Aula 07** — Gestão de stakeholders e negociação de riscos — `M16-L07` · Architect, 60 min — Planned
- **Aula 08** — Estratégia, roadmaps, orçamento, TCO e priorização de investimentos — `M16-L08` · Architect, 90 min — Planned

### Módulo 17 — Estudos de Caso e Projeto Final

ID técnico: `M17` · Status: **Planned** · Fase 3 · Pré-requisitos: Módulo 16

- **Aula 01** — Avaliação de maturidade e levantamento de requisitos — `M17-L01` · Architect, 90 min — Planned
- **Aula 02** — Arquitetura base, identificação de lacunas e seleção de controles — `M17-L02` · Architect, 120 min — Planned
- **Aula 03** — Desenho da arquitetura híbrida e da governança de segurança — `M17-L03` · Architect, 120 min — Planned
- **Aula 04** — Roadmap de 90 dias, 6 meses e 12 meses — `M17-L04` · Architect, 90 min — Planned
- **Aula 05** — Apresentação executiva e documentação para engenharia — `M17-L05` · Architect, 90 min — Planned

## Complemento: Segurança de IA/LLM e identidades não humanas

Status: **Planned** · Fase 3

- `C01-L01` Arquitetura de aplicações com IA e LLM — Planned
- `C01-L02` Ameaças a sistemas de IA: OWASP Top 10 for LLM e MITRE ATLAS — Planned
- `C01-L03` Identidades não humanas e agentes de IA — Planned
- `C01-L04` Riscos emergentes e governança de IA — Planned

## Atividades e artefatos

### Estudos de caso

- `CS-A` [Caso A — Datacenter tradicional (Meridiana Distribuidora)](docs/case-studies/case-a-meridiana/index.md) — Published
- `CS-B` [Caso B — Migração para AWS (Ipê Educação)](docs/case-studies/case-b-ipe/index.md) — Published
- `CS-C` [Caso C — Arquitetura híbrida com Azure e AWS (Vértice Seguros)](docs/case-studies/case-c-vertice/index.md) — Published
- `CS-D` Caso D — Grupo empresarial com subsidiárias — Planned
- `CS-E` [Caso E — Programa corporativo de Vulnerability Management (Jatobá Varejo)](docs/case-studies/case-e-jatoba/index.md) — Published

### Laboratórios

- `LAB-00` [Laboratório 00 — Plano de endereçamento e segmentação](docs/labs/lab-00-network-plan.md) — Published
- `LAB-01` [Laboratório 01 — Mecanismos de segurança na prática](docs/labs/lab-01-security-mechanisms.md) — Published
- `LAB-02` [Laboratório 02 — Modelagem arquitetural como código](docs/labs/lab-02-architecture-modeling.md) — Published

### Avaliações

- `AS-DIAG` [Avaliação diagnóstica de fundamentos](docs/assessments/diagnostic-fundamentals.md) — Published
- `AS-M00` [Avaliação do Módulo Inicial](docs/assessments/m00-foundations.md) — Published
- `AS-M01` [Avaliação do Módulo 1](docs/assessments/m01-security-fundamentals.md) — Published
- `AS-FUND` [Avaliação integradora do Módulo Inicial ao Módulo 2](docs/assessments/fundamentals-final.md) — Published
- `AS-M02` [Avaliação do Módulo 2](docs/assessments/m02-security-architecture.md) — Published
- `AS-N1` [Avaliação integradora do Nível 1](docs/assessments/level-1-integrative.md) — Published
- `AS-MID` [Avaliação intermediária (Níveis 1 e 2)](docs/assessments/level-2-intermediate.md) — Published
- `AS-N3` [Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud](docs/assessments/level-3-integrative.md) — Published
- `AS-N4` [Avaliação Integradora — Arquitetura de Segurança Aplicada](docs/assessments/level-4-integrative.md) — Published
- `AS-FINAL` Avaliação final — Planned
- `AS-ADV-EN` Advanced assessment (English, CISSP/ISSAP reasoning style) — Planned

### Modelos de artefatos

- `ART-ADR` [Architecture Decision Record](docs/artifacts/architecture-decision-record.md) — Published
- `ART-SRS` [Security Requirements Specification](docs/artifacts/security-requirements-specification.md) — Published
- `ART-ARC` [Architecture Review Checklist](docs/artifacts/architecture-review-checklist.md) — Published
- `ART-SAA` [Security Architecture Assessment](docs/artifacts/security-architecture-assessment.md) — Published
- `ART-TM` [Threat Model](docs/artifacts/threat-model.md) — Published
- `ART-SCM` [Security Control Matrix](docs/artifacts/security-control-matrix.md) — Published
- `ART-RR` [Risk Register](docs/artifacts/risk-register.md) — Published
- `ART-HSAB` [Hybrid Security Architecture Blueprint](docs/artifacts/hybrid-security-architecture-blueprint.md) — Published
- `ART-SMA` [Security Maturity Assessment](docs/artifacts/security-maturity-assessment.md) — Published
- `ART-VMP` [Vulnerability Management Program](docs/artifacts/vulnerability-management-program.md) — Published
- `ART-ROAD` Security Architecture Roadmap — Planned
- `ART-EXEC` Executive Architecture Summary — Planned
- `ART-RACI` Matriz RACI — Planned
