---
id: M12
title: "Módulo 12 — Application Security Architecture"
description: Arquitetura de segurança de aplicações — desenvolvimento seguro com o NIST SSDF e DevSecOps, requisitos com o OWASP ASVS, segurança de APIs, autenticação e autorização distribuídas, gateways e service mesh, microsserviços e containers, cadeia de suprimentos de software e verificações automatizadas com SBOM.
stage: n4
status: published
prerequisites: [M04, M05, M06, M07, M08]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Módulo 12 — Application Security Architecture { #modulo-12-application-security-architecture }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Nível 4 — Arquitetura de Segurança Aplicada</span>
<span class="saa-meta">8 aulas · cerca de 9 h de aulas</span>
<span class="saa-status saa-status--published">Published</span>
</div>

## Resumo

!!! abstract "Sobre este módulo"

    A maior parte do valor — e do risco — de uma organização passa por aplicações e APIs. Este módulo trata a segurança de aplicações como arquitetura: práticas distribuídas pelo ciclo de desenvolvimento, requisitos verificáveis, autorização no lugar certo, identidade entre serviços, plataforma de execução endurecida e uma cadeia de suprimentos que prova de onde vem cada versão. O foco não é a ferramenta, mas a decisão: o que bloqueia, onde cada controle mora e como provar que funciona.

Ao concluir o módulo, você será capaz de:

- Distribuir práticas de segurança pelo ciclo de desenvolvimento com o NIST SSDF e medir a maturidade com o OWASP SAMM.
- Especificar requisitos de aplicação com perfis do OWASP ASVS, ligados a ameaças e a critérios de aceite.
- Projetar a segurança de APIs por camada, com autorização de objeto, propriedade e função.
- Propagar identidade entre serviços com tokens de audiência específica, restritos ao remetente e trocados a cada salto.
- Decidir entre gateway de API e service mesh e projetar mTLS com identidades de curta duração.
- Endurecer a pilha de containers por camada e separar workloads por sensibilidade.
- Proteger a cadeia de suprimentos de software com proveniência, identidade do pipeline e IaC com política.
- Posicionar SAST, SCA, secrets scanning, DAST e SBOM no ciclo, com critérios que reduzem ruído sem esconder risco.

## Aulas

<!-- lessons:start -->

| Aula | Tema | Profundidade | Duração |
|:---|:---|:---|:---|
| [Aula 01](01-secure-sdlc-devsecops.md) | Secure SDLC e DevSecOps | Fundamental | 60 min |
| [Aula 02](02-owasp-asvs-requirements.md) | OWASP ASVS como especificação de requisitos | Professional | 60 min |
| [Aula 03](03-api-security-architecture.md) | Arquitetura de API Security | Professional | 75 min |
| [Aula 04](04-distributed-authn-authz.md) | Autenticação e autorização distribuídas | Professional | 75 min |
| [Aula 05](05-gateway-mesh-mtls.md) | API Gateway, service mesh e mTLS | Professional | 60 min |
| [Aula 06](06-microservices-containers.md) | Segurança de microsserviços e containers | Professional | 75 min |
| [Aula 07](07-cicd-iac-supply-chain.md) | CI/CD, IaC e software supply chain | Architect | 75 min |
| [Aula 08](08-sast-dast-sca-sbom.md) | SAST, DAST, SCA, secrets scanning e SBOM na arquitetura | Professional | 60 min |

<!-- lessons:end -->

## Mapa do módulo

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-module-map.mmd"
```

<figcaption>Figura 1 — Mapa do Módulo 12.</figcaption>
</figure>

## Pré-requisitos

| Pré-requisito | Por quê | Como validar |
|:---|:---|:---|
| [Módulo 4](../04-threat-modeling/index.md) | Modelagem de ameaças e requisitos derivados de ameaças sustentam as Aulas 01 e 02 | Exercício da Aula 06 do Módulo 4 |
| [Módulo 6](../06-iam/index.md) | Federação, modelos de autorização e identidades de workload sustentam as Aulas 03 a 05 e 07 | Exercícios das Aulas 02, 04 e 07 do Módulo 6 |
| [Módulo 7](../07-zero-trust/index.md) | O modelo PDP/PEP e a proteção de workloads aparecem nas Aulas 04 e 05 | Exercício da Aula 05 do Módulo 7 |
| [Módulo 5](../05-network-security/index.md) | Arquitetura de borda e de perímetro sustenta a Aula 03 | Exercício da Aula 02 do Módulo 5 |
| [Módulo 8](../08-onprem-legacy/index.md) | Hardening e baselines de configuração sustentam a Aula 06 | Exercício da Aula 02 do Módulo 8 |

## Atividades

- Exercício de decisão ao final de cada aula, com matriz de decisão ponderada, pesos justificados, risco residual e as condições que mudariam a escolha. A matriz organiza a comparação; a decisão continua dependendo do julgamento profissional — uma exigência contratual ou regulatória funciona como filtro antes de qualquer soma.
- Cada aula traz a seção "Controles e padrões relevantes", com controles da SP 800-53 Rev. 5 e dos CIS Controls v8.1, e critérios de aceite em "Como validar".
- Nenhuma atividade exige criar recursos faturáveis.

## Organizações fictícias usadas no módulo

| Organização | Perfil |
|:---|:---|
| **Aurora Pagamentos** | API de lojistas com doze times, serviços de pagamento em containers e ambiente de dados de cartão — o fio condutor do módulo. |
| **Lumen Saúde** | Portal do paciente desenvolvido por terceiros e processamento de laudos em containers. |

## Referências principais do módulo

- NIST. *SP 800-218 — Secure Software Development Framework (SSDF) Version 1.1*. <https://csrc.nist.gov/pubs/sp/800/218/final>.
- OWASP. *Application Security Verification Standard 5.0*. <https://asvs.owasp.org/>.
- OWASP. *API Security Top 10 — 2023*. <https://owasp.org/API-Security/editions/2023/en/0x00-toc/>.
- IETF. *RFC 9700*, *RFC 9068*, *RFC 8705*, *RFC 9449* e *RFC 8693*.
- NIST. *SP 800-204A — Building Secure Microservices-based Applications Using Service-Mesh Architecture*.
- NIST. *SP 800-190 — Application Container Security Guide*.
- NIST. *SP 800-204D — Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines*.
- OpenSSF. *SLSA specification v1.2*. <https://slsa.dev/spec/v1.2/>.
- CISA, NSA, FBI e agências parceiras. *2026 Minimum Elements for a Software Bill of Materials*.

!!! note "Sobre as fontes"

    O módulo se apoia em normas do NIST, RFCs do IETF, padrões da OWASP e do OpenSSF e documentação oficial, lidos entre outubro e dezembro de 2026; a data de cada leitura está nas referências das aulas e na Research Library. A especificação do SLSA v1.2 e a documentação de segurança do Kubernetes foram relidas em 2026-12-17. A lista de capítulos do ASVS 5.0 e a definição dos níveis foram conferidas no texto do padrão, no repositório oficial da OWASP (tag `v5.0.0_release`); as regras de cada perfil dos Pod Security Standards foram lidas na fonte da documentação no repositório oficial do Kubernetes. Normas e ferramentas mudam — reconfira antes de decisões de projeto. Nenhuma organização citada revisou nem endossa este material.
