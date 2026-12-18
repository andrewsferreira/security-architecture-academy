---
title: Como usar a Academy
description: Como a Security Architecture Academy está organizada, por onde começar conforme a sua experiência e como cada aula, laboratório, estudo de caso e avaliação funciona.
---

# Como usar a Academy

## O que está disponível

<!-- available:start -->

O portal traz **Níveis 0, 1, 2, 3 e 4 completos** — Módulo Inicial, Módulo 1, Módulo 2, Módulo 3, Módulo 4, Módulo 5, Módulo 6, Módulo 7, Módulo 8, Módulo 9, Módulo 10, Módulo 11, Módulo 12, Módulo 13, Módulo 14 e Módulo 15, 122 aulas (v0.1.1, v0.2.1, v0.3.0, v0.4.0, v0.5.0), com laboratórios, estudos de caso, avaliações e modelos.

<div class="grid cards" markdown>

-   :lucide-server:{ .lg .saa-card-icon } **[Módulo Inicial — Infraestrutura e Computação](../modules/00-foundations/index.md)**

    ---

    Sete aulas: computação e virtualização, TCP/IP, segmentação, datacenter e alta disponibilidade, containers e APIs, cloud e leitura de diagramas.

-   :lucide-shield-check:{ .lg .saa-card-icon } **[Módulo 1 — Fundamentos de Segurança](../modules/01-security-fundamentals/index.md)**

    ---

    Sete aulas: propriedades de segurança, princípios de design, fronteiras de confiança, criptografia, PKI e TLS, risco e modelos formais.

-   :lucide-route:{ .lg .saa-card-icon } **[Módulo 2 — Introdução à Arquitetura de Segurança](../modules/02-security-architecture/index.md)**

    ---

    Oito aulas sobre o papel do arquiteto, níveis de arquitetura, padrões e exceções, referências, frameworks, requisitos e ADRs.

-   :lucide-scale:{ .lg .saa-card-icon } **[Módulo 3 — Governança, Riscos e Controles](../modules/03-governance-risk/index.md)**

    ---

    Oito aulas: NIST CSF 2.0 e RMF, seleção de controles, ISO/IEC 27001, LGPD e PCI DSS, BIA, risk register, catálogo de controles e indicadores.

-   :lucide-crosshair:{ .lg .saa-card-icon } **[Módulo 4 — Métodos de Design e Threat Modeling](../modules/04-threat-modeling/index.md)**

    ---

    Sete aulas: DFDs, STRIDE, árvores de ataque e abuse cases, MITRE ATT&CK, dependências, requisitos derivados de ameaças e revisão As-Is/To-Be.

-   :lucide-network:{ .lg .saa-card-icon } **[Módulo 5 — Network Security Architecture](../modules/05-network-security/index.md)**

    ---

    Sete aulas: zonas e microsegmentação, perímetro e inspeção, tráfego north-south e east-west, acesso remoto, SD-WAN, SASE e SSE, NAC e o desenho de uma rede corporativa segura.

-   :lucide-fingerprint:{ .lg .saa-card-icon } **[Módulo 6 — Identity & Access Management](../modules/06-iam/index.md)**

    ---

    Nove aulas: IAM, IGA, PAM e PIM, modelos de autorização, Active Directory e Kerberos, SAML, OAuth e OIDC, identidade híbrida, contas privilegiadas e de máquina, federação de workloads, ciclo de vida e recuperação de identidade.

-   :lucide-shield-check:{ .lg .saa-card-icon } **[Módulo 7 — Zero Trust Architecture](../modules/07-zero-trust/index.md)**

    ---

    Sete aulas: NIST SP 800-207, componentes lógicos, abordagens e modelos de implantação, verificação contínua, proteção de workloads, CISA ZTMM e implantação progressiva com legados.

-   :lucide-server-cog:{ .lg .saa-card-icon } **[Módulo 8 — On-Premises e Sistemas Legados](../modules/08-onprem-legacy/index.md)**

    ---

    Sete aulas: datacenter, hardening e baselines, Windows, Linux e AD, backup e resiliência contra ransomware, sistemas sem suporte, protocolos inseguros e modernização gradual.

-   :lucide-cloud:{ .lg .saa-card-icon } **[Módulo 9 — AWS Security Architecture](../modules/09-aws/index.md)**

    ---

    Sete aulas: responsabilidade compartilhada, Organizations e landing zones, IAM e Identity Center, VPC, KMS e Secrets Manager, detecção e governança, AWS SRA e integração com on-premises.

-   :lucide-cloud:{ .lg .saa-card-icon } **[Módulo 10 — Azure e Google Cloud](../modules/10-azure-gcp/index.md)**

    ---

    Sete aulas: Azure Landing Zones, Entra ID, Defender for Cloud, Azure Policy e Arc, hierarquia e IAM do Google Cloud, equivalências entre as três nuvens e, como complemento, o mapeamento para o SC-100.

-   :lucide-git-fork:{ .lg .saa-card-icon } **[Módulo 11 — Hybrid & Multicloud Security Architecture](../modules/11-hybrid-multicloud/index.md)**

    ---

    Onze aulas: conectividade, DNS, identidade, logs e SOC, chaves e certificados, postura, inventário, recuperação, comunicação entre workloads, soberania e três modelos de referência.

-   :lucide-code:{ .lg .saa-card-icon } **[Módulo 12 — Application Security Architecture](../modules/12-application-security/index.md)**

    ---

    Oito aulas: SDLC seguro, requisitos com o OWASP ASVS, APIs, autenticação e autorização distribuídas, gateway e service mesh, containers, cadeia de suprimentos de software e verificação no pipeline.

-   :lucide-database:{ .lg .saa-card-icon } **[Módulo 13 — Data Security Architecture](../modules/13-data-security/index.md)**

    ---

    Sete aulas: classificação e ciclo de vida, criptografia, tokenização e mascaramento, KMS e HSM, DLP e bancos de dados, governança e LGPD e Zero Trust aplicado a dados.

-   :lucide-bug:{ .lg .saa-card-icon } **[Módulo 14 — Vulnerability & Exposure Management Architecture](../modules/14-vulnerability-management/index.md)**

    ---

    Oito aulas: arquitetura do programa, descoberta de ativos, cobertura por superfície, gestão de exposição, priorização, donos e prazos, indicadores e programas para várias organizações.

-   :lucide-radar:{ .lg .saa-card-icon } **[Módulo 15 — Security Operations & Resilience Architecture](../modules/15-security-operations/index.md)**

    ---

    Sete aulas: telemetria, SIEM, SOAR, XDR e EDR, detecção híbrida, resposta a incidentes e crises, resiliência contra ransomware, validação de controles e cadeia de suprimentos.

-   :lucide-flask-conical:{ .lg .saa-card-icon } **[Laboratórios 00, 01 e 02](../labs/index.md)**

    ---

    Plano de rede, mecanismos de segurança e arquitetura como código — locais, sem custo e com dados fictícios.

-   :lucide-building-2:{ .lg .saa-card-icon } **[Caso A — Meridiana](../case-studies/case-a-meridiana/index.md)**

    ---

    Uma distribuidora com rede plana, VPN só com senha e pressão da seguradora. As-Is, To-Be e ADRs.

-   :lucide-building-2:{ .lg .saa-card-icon } **[Caso B — Ipê Educação](../case-studies/case-b-ipe/index.md)**

    ---

    Uma instituição de ensino que sai do colocation em doze meses e leva a plataforma de ensino para a AWS. As-Is, To-Be e ADRs.

-   :lucide-building-2:{ .lg .saa-card-icon } **[Caso C — Vértice Seguros](../case-studies/case-c-vertice/index.md)**

    ---

    Uma seguradora com legado no datacenter, dados no Azure e uma empresa adquirida na AWS. As-Is, To-Be e ADRs.

-   :lucide-building-2:{ .lg .saa-card-icon } **[Caso E — Jatobá Varejo](../case-studies/case-e-jatoba/index.md)**

    ---

    Uma rede varejista invadida por um equipamento fora do inventário desenha o seu programa de gestão de vulnerabilidades. As-Is, To-Be e ADRs.

-   :lucide-clipboard-check:{ .lg .saa-card-icon } **[Avaliações](../assessments/index.md)**

    ---

    Diagnóstica, avaliações próprias do Módulo Inicial, do Módulo 1 e do Módulo 2, a avaliação integradora do Módulo Inicial ao Módulo 2, a avaliação integradora do Nível 1, a avaliação intermediária dos Níveis 1 e 2, a avaliação integradora do Nível 3 e a avaliação integradora do Nível 4, com gabaritos comentados.

</div>

Os níveis seguintes estão no [currículo](../curriculum/index.md) e no [roadmap](../about/roadmap.md) e entram no portal depois de concluídos e revisados.

<!-- available:end -->

## Por onde começar

| Seu ponto de partida | Percurso sugerido |
|:---|:---|
| **Iniciando na área** | [Módulo Inicial](../modules/00-foundations/index.md) → [Laboratório 00](../labs/lab-00-network-plan.md) → [avaliação do Módulo Inicial](../assessments/m00-foundations.md) → [Módulo 1](../modules/01-security-fundamentals/index.md) → [Laboratório 01](../labs/lab-01-security-mechanisms.md) → [avaliação do Módulo 1](../assessments/m01-security-fundamentals.md) → [Módulo 2](../modules/02-security-architecture/index.md) → [Laboratório 02](../labs/lab-02-architecture-modeling.md) → [Caso A](../case-studies/case-a-meridiana/index.md) → [avaliação do Módulo 2](../assessments/m02-security-architecture.md) → [avaliação integradora do Módulo Inicial ao Módulo 2](../assessments/fundamentals-final.md) → [Módulo 3](../modules/03-governance-risk/index.md) → [Módulo 4](../modules/04-threat-modeling/index.md) → [avaliação integradora do Nível 1](../assessments/level-1-integrative.md) |
| **Vindo de infraestrutura, desenvolvimento ou suporte** | Faça a [avaliação diagnóstica](../assessments/diagnostic-fundamentals.md). Revise no Módulo Inicial ou 01 os temas das seções abaixo de 5 de 6, depois siga para o Módulo 2, o Caso A e a avaliação final. |
| **Analista de segurança querendo migrar para arquitetura** | Diagnóstico → revisar no Módulo 1 os temas indicados → Módulo 2 completo → Caso A → Laboratório 02 → avaliação do Módulo 2 → Módulos 3 e 4 → avaliação integradora do Nível 1. |
| **Já atua como arquiteto** | Leia o [mapa de competências](../curriculum/competencies.md), faça direto as [avaliações dos módulos](../assessments/index.md) e use as aulas para preencher lacunas. |
| **Preparando-se para certificações** | Use o [mapeamento de certificações](../certification-mapping/index.md) como guia complementar — a Academy não substitui o material oficial. |

Para um cronograma semana a semana, veja o [plano de estudos](../learning-paths/study-plan.md).

## Como cada aula funciona

Todas as aulas seguem a mesma estrutura, para que você saiba onde procurar:

1. **Resumo e conceito** — o que é e por que importa.
2. **Fundamentos técnicos e exemplo empresarial** — o mecanismo e um cenário fictício realista.
3. **Arquitetura tradicional *versus* recomendada** — com diagrama e as diferenças explicadas.
4. **Aplicabilidade** em on-premises, cloud e híbrido.
5. **Como especificar, validar e justificar** — o que entra em um requisito, como verificar e como apresentar a decisão.
6. **Trade-offs e antipadrões.**
7. **Checklist, questões e exercício de decisão** — as respostas ficam recolhidas; o exercício usa uma matriz ponderada com resolução de referência.

!!! tip "Tente antes de abrir a resposta"

    As respostas das questões, a solução do estudo de caso e os gabaritos das avaliações ficam em blocos recolhidos ou em páginas separadas. O aprendizado vem da tentativa — compare depois.

## Princípios que você vai encontrar

- **Dados sempre fictícios.** Empresas, endereços e números são inventados; domínios usam `example.com`.
- **Fontes rastreáveis.** Afirmações normativas trazem a fonte, a versão e a data de verificação. Fontes que não puderam ser confirmadas são marcadas como tal no [registro de fontes](../resources/index.md).
- **Neutralidade de produto.** Conceitos e padrões vêm antes; provedores aparecem como exemplos.
- **Sem custo obrigatório.** Laboratórios rodam localmente ou em camadas gratuitas, com aviso explícito quando houver qualquer risco de cobrança.

## Acompanhar a evolução

- A [página inicial](../index.md) mostra as versões publicadas, e o [CHANGELOG](https://github.com/andrewsferreira/security-architecture-academy/blob/main/CHANGELOG.md) registra o que mudou em cada uma.
- Cada publicação entra na `main` do [repositório](https://github.com/andrewsferreira/security-architecture-academy) como um commit `release: vX.Y.Z`. Para ser avisado, assine o feed de commits da `main` (<https://github.com/andrewsferreira/security-architecture-academy/commits/main.atom>) em um leitor de RSS.

## Executar o portal localmente

Para ler o conteúdo offline, clone o [repositório](https://github.com/andrewsferreira/security-architecture-academy) e, com Python 3.11 ou superior, execute `make install` e `make serve`; o portal abre em <http://localhost:8000/security-architecture-academy/>.
