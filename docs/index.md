---
title: Início
description: Formação profissional aberta em Arquitetura de Segurança da Informação — dos fundamentos às arquiteturas corporativas, cloud e híbridas, com estudos de caso, ADRs e avaliações.
hide:
  - navigation
  - toc
  - path
---

<div class="saa-hero" markdown>

<div class="saa-hero__text" markdown>

<p class="saa-eyebrow">Formação profissional em Arquitetura de Segurança da Informação</p>

<h1>Security Architecture Academy</h1>

<p class="saa-lead">Uma formação aberta e progressiva em Arquitetura de Segurança da Informação — dos fundamentos às arquiteturas corporativas, cloud e híbridas, com diagramas, padrões e decisões explicadas.</p>

<div class="saa-actions" markdown>

[Começar a formação](getting-started/index.md){ .md-button .md-button--primary }
[Ver a trilha de formação](about/roadmap.md){ .md-button }

</div>

</div>

<div class="saa-hero__art" markdown>

![Ilustração conceitual: zonas on-premises e cloud dentro de uma fronteira de confiança corporativa, conectadas por um gateway controlado](assets/images/hero-architecture-light.svg#only-light){ width="540" height="320" }
![Ilustração conceitual: zonas on-premises e cloud dentro de uma fronteira de confiança corporativa, conectadas por um gateway controlado](assets/images/hero-architecture-dark.svg#only-dark){ width="540" height="320" }

</div>

</div>

<!-- indicators:start -->

<ul class="saa-stats" aria-label="Conteúdo publicado">
<li><span class="saa-stats__value">122</span> <span class="saa-stats__label">aulas publicadas</span><span class="saa-stats__note">Níveis 0 a 4</span></li>
<li><span class="saa-stats__value">16</span> <span class="saa-stats__label">módulos</span><span class="saa-stats__note">Módulo Inicial ao Módulo 15</span></li>
<li><span class="saa-stats__value">4</span> <span class="saa-stats__label">estudos de caso</span><span class="saa-stats__note">com 12 ADRs</span></li>
<li><span class="saa-stats__value">9</span> <span class="saa-stats__label">avaliações</span><span class="saa-stats__note">com gabaritos comentados</span></li>
<li><span class="saa-stats__value">10</span> <span class="saa-stats__label">modelos de artefatos</span><span class="saa-stats__note">com exemplo preenchido</span></li>
</ul>

<!-- indicators:end -->

## Metodologia { #metodologia }

<p class="saa-concept">Arquitetura de segurança é uma disciplina de decisões.</p>

<p class="saa-section-intro">Cada aula, estudo de caso e avaliação percorre a mesma cadeia: do que o negócio precisa proteger até a evidência de que a proteção funciona. Nenhuma etapa é final — o que se observa em operação volta para o começo e muda riscos, requisitos e decisões.</p>

<div class="saa-chain" data-saa-chain markdown>

<div class="saa-chain__step" id="cadeia-negocio" markdown>

<p class="saa-chain__num">Etapa 1</p>

### Negócio

Objetivos, processos críticos, obrigações e restrições de orçamento, prazo e operação. É daqui que vem a prioridade de tudo o que segue.

[Requisitos orientados ao negócio](modules/02-security-architecture/07-business-driven-requirements.md) · [BIA, RTO e RPO](modules/03-governance-risk/05-bia-rto-rpo.md)

</div>

<div class="saa-chain__step" id="cadeia-riscos" markdown>

<p class="saa-chain__num">Etapa 2</p>

### Riscos

Ameaças, vulnerabilidades e impactos descritos na linguagem de quem decide, com dono e tratamento registrados.

[Ameaça, vulnerabilidade e risco](modules/01-security-fundamentals/06-threat-vulnerability-risk.md) · [Avaliação e registro de riscos](modules/03-governance-risk/06-risk-assessment-register.md) · [Threat modeling](modules/04-threat-modeling/index.md)

</div>

<div class="saa-chain__step" id="cadeia-requisitos" markdown>

<p class="saa-chain__num">Etapa 3</p>

### Requisitos e políticas

O que precisa ser verdade para o risco ficar aceitável: princípios, padrões, baselines e exceções, cada requisito com dono e forma de verificação.

[Princípios, padrões, baselines e exceções](modules/02-security-architecture/04-principles-standards-baselines-exceptions.md) · [Especificação de requisitos](artifacts/security-requirements-specification.md)

</div>

<div class="saa-chain__step" id="cadeia-controles" markdown>

<p class="saa-chain__num">Etapa 4</p>

### Controles

Seleção e adaptação de controles aos requisitos, rastreados até frameworks e normas, sem catálogo genérico.

[Seleção e tailoring de controles](modules/03-governance-risk/03-control-selection-tailoring.md) · [Matriz de controles](artifacts/security-control-matrix.md)

</div>

<div class="saa-chain__step" id="cadeia-arquitetura" markdown>

<p class="saa-chain__num">Etapa 5</p>

### Arquitetura e implementação

Alternativas comparadas, decisão registrada em ADR com consequências negativas declaradas, e implantação em etapas com critério de saída.

[Architecture Decision Records](modules/02-security-architecture/08-architecture-decision-records.md) · [Arquiteturas de referência](modules/02-security-architecture/05-reference-architectures-blueprints.md) · [Estudos de caso](case-studies/index.md)

</div>

<div class="saa-chain__step" id="cadeia-evidencias" markdown>

<p class="saa-chain__num">Etapa 6</p>

### Monitoramento, evidências e revisão

Indicadores com fórmula e dono, evidências de que o controle funciona e revisão periódica. Ambiente sem cobertura aparece como não medido, nunca como risco zero.

[Métricas, maturidade e reporte](modules/03-governance-risk/08-metrics-maturity-reporting.md) · [Validação de controles](modules/15-security-operations/06-control-validation-tabletop.md)

</div>

<div class="saa-chain__loop" markdown>

**Retroalimentação.** Evidências, incidentes e mudanças no negócio voltam à Etapa 1 e à Etapa 2: reabrem riscos, revisam requisitos e podem substituir uma decisão registrada.

</div>

</div>

## Trilha de formação { #learning-paths }

<p class="saa-section-intro">Seis níveis, do Nível 0 ao Nível 5. Cada nível pressupõe o anterior e termina com a capacidade de tomar decisões de arquitetura mais amplas.</p>

<!-- release-status:start -->

<div class="saa-path" data-saa-edition="v0.1.1 v0.2.1 v0.3.0 v0.4.0 v0.5.1" markdown>

<div class="saa-path__level saa-path__level--available" markdown>

<p class="saa-path__number">Nível 0</p>

### Fundamentos de Tecnologia e Segurança { #fundamentals }

Infraestrutura, redes, cloud e fundamentos de segurança como linguagem comum.

<span class="saa-avail saa-avail--available">Disponível</span>

- [Módulo Inicial — Fundamentos de Infraestrutura e Computação](modules/00-foundations/index.md)
- [Módulo 1 — Fundamentos de Segurança](modules/01-security-fundamentals/index.md)

</div>

<div class="saa-path__level saa-path__level--available" markdown>

<p class="saa-path__number">Nível 1</p>

### Fundamentos de Arquitetura

O ofício do arquiteto, governança e riscos, e métodos de design e threat modeling.

<span class="saa-avail saa-avail--available">Disponível</span>

- [Módulo 2 — Introdução à Arquitetura de Segurança](modules/02-security-architecture/index.md)
- [Módulo 3 — Governança, Riscos e Controles](modules/03-governance-risk/index.md)
- [Módulo 4 — Métodos de Design e Threat Modeling](modules/04-threat-modeling/index.md)

</div>

<div class="saa-path__level saa-path__level--available" markdown>

<p class="saa-path__number">Nível 2</p>

### Arquiteturas de Infraestrutura { #professional }

Rede, identidade, Zero Trust e ambientes on-premises e legados.

<span class="saa-avail saa-avail--available">Disponível</span>

- [Módulo 5 — Network Security Architecture](modules/05-network-security/index.md)
- [Módulo 6 — Identity & Access Management](modules/06-iam/index.md)
- [Módulo 7 — Zero Trust Architecture](modules/07-zero-trust/index.md)
- [Módulo 8 — On-Premises e Sistemas Legados](modules/08-onprem-legacy/index.md)

</div>

<div class="saa-path__level saa-path__level--available" markdown>

<p class="saa-path__number">Nível 3</p>

### Arquitetura Cloud e Híbrida

AWS, Azure, Google Cloud e a integração segura entre ambientes.

<span class="saa-avail saa-avail--available">Disponível</span>

- [Módulo 9 — AWS Security Architecture](modules/09-aws/index.md)
- [Módulo 10 — Azure e Google Cloud](modules/10-azure-gcp/index.md)
- [Módulo 11 — Hybrid & Multicloud Security Architecture](modules/11-hybrid-multicloud/index.md)

</div>

<div class="saa-path__level saa-path__level--available" markdown>

<p class="saa-path__number">Nível 4</p>

### Arquitetura de Segurança Aplicada

Aplicações, dados, gestão de vulnerabilidades e exposição, operações e resiliência.

<span class="saa-avail saa-avail--available">Disponível</span>

- [Módulo 12 — Application Security Architecture](modules/12-application-security/index.md)
- [Módulo 13 — Data Security Architecture](modules/13-data-security/index.md)
- [Módulo 14 — Vulnerability & Exposure Management Architecture](modules/14-vulnerability-management/index.md)
- [Módulo 15 — Security Operations & Resilience Architecture](modules/15-security-operations/index.md)

</div>

<div class="saa-path__level saa-path__level--upcoming" markdown>

<p class="saa-path__number">Nível 5</p>

### Arquitetura Corporativa Avançada { #architect }

Arquitetura corporativa, governança entre empresas e projeto final.

<span class="saa-avail saa-avail--upcoming">Ainda não publicado</span>

- Módulo 16 — Enterprise Security Architecture
- Módulo 17 — Estudos de Caso e Projeto Final
- Seção complementar — Segurança de IA/LLM e identidades não humanas

</div>

</div>

<!-- release-status:end -->

<div class="saa-actions" markdown>

[Trilha de formação completa](about/roadmap.md){ .md-button .md-button--primary }
[Trilhas de estudo](learning-paths/index.md){ .md-button }
[Currículo detalhado](curriculum/index.md){ .md-button }

</div>

## Conteúdo da formação { #start-exploring }

<div class="grid cards" markdown>

-   :lucide-layers:{ .lg .saa-card-icon } **[Módulos e aulas](curriculum/index.md)**

    ---

    Cada aula com conceito, arquitetura recomendada, trade-offs, checklist e exercício de decisão.

-   :lucide-flask-conical:{ .lg .saa-card-icon } **[Exercícios e laboratórios](labs/index.md)**

    ---

    Laboratórios locais, sem custo e com dados fictícios, e exercícios de decisão com resolução de referência.

-   :lucide-building-2:{ .lg .saa-card-icon } **[Estudos de caso](case-studies/index.md)**

    ---

    Organizações fictícias, cenário As-Is, solução de referência To-Be e rubrica de avaliação.

-   :lucide-file-check-2:{ .lg .saa-card-icon } **[Decisões de arquitetura (ADRs)](artifacts/architecture-decision-record.md)**

    ---

    Alternativas com matriz ponderada e consequências negativas declaradas, em cada estudo de caso.

-   :lucide-clipboard-check:{ .lg .saa-card-icon } **[Avaliações](assessments/index.md)**

    ---

    Diagnóstica, por módulo e integradoras, com rubricas e gabaritos comentados.

-   :lucide-blocks:{ .lg .saa-card-icon } **[Blueprints e modelos](artifacts/index.md)**

    ---

    Modelos de artefatos com orientação de preenchimento e exemplo preenchido.

-   :lucide-library:{ .lg .saa-card-icon } **[Research Library](resources/index.md)**

    ---

    Bibliografia verificada, frameworks oficiais, matriz de referências e notas de leitura.

-   :lucide-scale:{ .lg .saa-card-icon } **[Processo editorial](about/editorial-process.md)**

    ---

    Como cada conteúdo é escrito, verificado, revisado e aprovado antes de chegar ao portal.

-   :lucide-briefcase:{ .lg .saa-card-icon } **[Visão executiva](executive-portfolio/index.md)**

    ---

    O mesmo raciocínio apresentado para CISOs e executivos, com cenários fictícios identificados.

</div>

## Domínios da formação { #explore-security-architecture }

<p class="saa-section-intro">Os domínios de conhecimento que estruturam a formação. Cada módulo do currículo está mapeado para um ou mais domínios.</p>

<div class="grid cards" markdown>

-   :lucide-server:{ .lg .saa-card-icon } **Infrastructure Foundations**

    ---

    Computação, redes, datacenter, containers e cloud — a base para ler qualquer arquitetura.

-   :lucide-layers:{ .lg .saa-card-icon } **Security Foundations**

    ---

    Princípios, terminologia, defesa em profundidade e o papel do arquiteto de segurança.

-   :lucide-scale:{ .lg .saa-card-icon } **Governance, Risk & Compliance**

    ---

    Políticas, gestão de riscos, frameworks normativos e evidências de conformidade.

-   :lucide-fingerprint:{ .lg .saa-card-icon } **Identity & Access Management**

    ---

    Identidades humanas e de máquina, federação, autorização e acesso privilegiado.

-   :lucide-shield-check:{ .lg .saa-card-icon } **Zero Trust Architecture**

    ---

    Decisões de acesso explícitas, contínuas e baseadas em contexto.

-   :lucide-network:{ .lg .saa-card-icon } **Network Security**

    ---

    Segmentação, zonas de confiança, inspeção de tráfego e conectividade segura.

-   :lucide-cloud:{ .lg .saa-card-icon } **Cloud Security**

    ---

    Modelo de responsabilidade compartilhada, landing zones e guardrails.

-   :lucide-git-fork:{ .lg .saa-card-icon } **Hybrid & Multicloud Security**

    ---

    Políticas consistentes entre data centers e múltiplos provedores.

-   :lucide-code-xml:{ .lg .saa-card-icon } **Application Security**

    ---

    Arquitetura segura de aplicações e APIs, threat modeling e supply chain.

-   :lucide-database:{ .lg .saa-card-icon } **Data Security**

    ---

    Classificação, criptografia, gestão de chaves, privacidade e retenção.

-   :lucide-radar:{ .lg .saa-card-icon } **Vulnerability Management**

    ---

    Gestão de vulnerabilidades e exposição orientada a risco.

-   :lucide-activity:{ .lg .saa-card-icon } **Security Operations & Resilience**

    ---

    Arquitetura de detecção e resposta, continuidade e recuperação.

-   :lucide-building-2:{ .lg .saa-card-icon } **Enterprise Security Architecture**

    ---

    Frameworks, reference architectures, ADRs e governança de arquitetura.

</div>

## Como a formação ensina { #learning-experience }

<div class="grid" markdown>

<div class="card" markdown>

**:lucide-book-open: Aulas técnicas**

Conceitos explicados em português, com terminologia em inglês e referências rastreáveis a normas e frameworks.

</div>

<div class="card" markdown>

**:lucide-workflow: Diagramas arquiteturais**

Cada conceito estrutural acompanhado de diagramas editáveis, legíveis em modo claro e escuro.

</div>

<div class="card" markdown>

**:lucide-flask-conical: Exercícios e laboratórios**

Atividades práticas com ambientes fictícios — nunca dados, credenciais ou sistemas reais.

</div>

<div class="card" markdown>

**:lucide-file-check-2: Projetos de arquitetura**

Estudos de caso, ADRs e uma reference architecture como projeto final.

</div>

</div>

## Arquitetura de referência { #featured-architecture }

<p class="saa-section-intro">Exemplo conceitual da relação que a formação explora: o negócio orienta o risco, o risco define requisitos, os requisitos viram controles e os controles protegem workloads em ambientes híbridos.</p>

```mermaid
--8<-- "assets/diagrams/architecture-overview.mmd"
```
