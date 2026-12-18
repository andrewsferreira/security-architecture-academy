---
id: M15
title: "Módulo 15 — Security Operations & Resilience Architecture"
description: Arquitetura de operações de segurança e resiliência — política de registro e telemetria, plataformas de detecção e resposta (SIEM, SOAR, XDR, EDR e serviço gerenciado), detecção em ambientes híbridos, resposta a incidentes e gestão de crises, resiliência contra ransomware, validação de controles e exercícios, e segurança da cadeia de suprimentos.
stage: n4
status: published
prerequisites: [M05, M06, M08, M11, M12]
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Módulo 15 — Security Operations & Resilience Architecture { #modulo-15-security-operations-resilience-architecture }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Nível 4 — Arquitetura de Segurança Aplicada</span>
<span class="saa-meta">7 aulas · cerca de 8 h de aulas</span>
<span class="saa-status saa-status--published">Published</span>
</div>

## Resumo

!!! abstract "Sobre este módulo"

    Controles preventivos falham; a pergunta é quanto tempo o atacante fica sem ser visto, quanto ele consegue fazer e quanto tempo a organização leva para voltar. Este módulo trata as operações de segurança como arquitetura: decidir o que registrar e com que garantias, escolher e combinar as plataformas de detecção e resposta, detectar o ataque que atravessa datacenter e nuvens, organizar a resposta e a crise com decisões tomadas antes, garantir que a recuperação sobreviva a um ransomware com controle do domínio, provar com testes que tudo isso funciona e estender o mesmo rigor aos fornecedores.

Ao concluir o módulo, você será capaz de:

- Escrever uma política de registro guiada por ameaças, com tempo, retenção e integridade como requisitos.
- Escolher a arquitetura de detecção e resposta e definir níveis de autonomia para a automação.
- Correlacionar identidades entre planos e organizar a engenharia de detecção como código.
- Estruturar a resposta a incidentes com o modelo da SP 800-61 Rev. 3, decisões pré-autorizadas e os prazos da LGPD.
- Projetar a resiliência contra ransomware de ponta a ponta, com plano de controle de backup separado e recuperação em escala.
- Montar um programa de validação com purple team, testes de restauração e tabletops.
- Gerir a cadeia de suprimentos por criticidade e acesso, com contratos, acesso de terceiros e contingência.

## Aulas

<!-- lessons:start -->

| Aula | Tema | Profundidade | Duração |
|:---|:---|:---|:---|
| [Aula 01](01-logging-telemetry-architecture.md) | Arquitetura de logging e telemetria | Professional | 75 min |
| [Aula 02](02-siem-soar-xdr-edr.md) | SIEM, SOAR, XDR e EDR | Professional | 75 min |
| [Aula 03](03-hybrid-detection.md) | Detecção em ambientes híbridos | Architect | 60 min |
| [Aula 04](04-incident-response-crisis.md) | Incident response e gestão de crises | Professional | 75 min |
| [Aula 05](05-ransomware-resilience.md) | Resiliência contra ransomware, backup imutável e disaster recovery | Architect | 75 min |
| [Aula 06](06-control-validation-tabletop.md) | Validação de controles e exercícios tabletop | Professional | 60 min |
| [Aula 07](07-supply-chain-security.md) | Segurança da cadeia de suprimentos | Architect | 60 min |

<!-- lessons:end -->

## Mapa do módulo

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-module-map.mmd"
```

<figcaption>Figura 1 — Mapa do Módulo 15.</figcaption>
</figure>

## Pré-requisitos

| Pré-requisito | Por quê | Como validar |
|:---|:---|:---|
| [Módulo 5](../05-network-security/index.md) | Segmentação, tráfego e acesso remoto sustentam as Aulas 01, 05 e 07 | Exercícios das Aulas 03 e 04 do Módulo 5 |
| [Módulo 6](../06-iam/index.md) | Identidade híbrida, contas privilegiadas e recuperação de identidade sustentam as Aulas 03, 05 e 07 | Exercícios das Aulas 05, 06 e 09 do Módulo 6 |
| [Módulo 8](../08-onprem-legacy/index.md) e [Módulo 11](../11-hybrid-multicloud/index.md) | Backup contra ransomware, logs multiambiente e recuperação híbrida sustentam as Aulas 01 e 05 | Exercícios da Aula 04 do Módulo 8 e das Aulas 04 e 08 do Módulo 11 |
| [Módulo 12](../12-application-security/index.md) | A cadeia de software sustenta a Aula 07 | Exercício da Aula 07 do Módulo 12 |

## Atividades

- Exercício de decisão ao final de cada aula, com matriz de decisão ponderada, pesos justificados, risco residual e as condições que mudariam a escolha. A matriz organiza a comparação; a decisão continua dependendo do julgamento profissional.
- Cada aula traz a seção "Controles e padrões relevantes", com controles da SP 800-53 Rev. 5 e dos CIS Controls v8.1, referências voluntárias, e, quando aplicável, a Resolução CD/ANPD nº 15/2024, que é obrigatória; critérios de aceite em "Como validar".
- Nenhuma atividade exige criar recursos faturáveis.

## Organizações fictícias usadas no módulo

| Organização | Perfil |
|:---|:---|
| **Lumen Saúde** | Rede de saúde com prontuário, laudos e MSP — Aulas 01, 04 e 07. |
| **Meridiana Distribuidora** | Distribuidora com dois analistas e EDR — Aula 02. |
| **Aurora Pagamentos** | Processadora de pagamentos em ambiente híbrido — Aulas 03 e 06. |
| **Vértice Seguros** | Seguradora com AD, Azure e AWS — Aula 05. |

## Referências principais do módulo

- ASD's ACSC, CISA e parceiros. *Best Practices for Event Logging and Threat Detection* (2024) e *Implementing SIEM and SOAR Platforms* (2025).
- CISA, NSA, FBI e parceiros. *Identifying and Mitigating Living Off the Land Techniques* (2024).
- NIST. *SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management*. <https://csrc.nist.gov/pubs/sp/800/61/r3/final>.
- NIST. *IR 8374 Rev. 1 — Ransomware Risk Management: A CSF 2.0 Community Profile* (junho de 2026). <https://csrc.nist.gov/pubs/ir/8374/r1/final>.
- NIST. *SP 800-161 Rev. 1 (Update 1) — Cybersecurity Supply Chain Risk Management Practices*. <https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final>.
- ANPD. *Resolução CD/ANPD nº 15/2024 — Regulamento de Comunicação de Incidente de Segurança*.
- CISA. *Tabletop Exercise Packages*; NIST. *SP 800-84*.
- MITRE. *ATT&CK* v20.

!!! note "Sobre as fontes"

    O módulo se apoia em guias conjuntos de agências de cibersegurança, normas do NIST, documentação oficial dos provedores e na resolução da ANPD, lidos em 2026-11-04. A página do ACSC com o guia de registro bloqueia a ferramenta de leitura; o texto integral foi lido na cópia publicada pelo IC3. O memorando M-26-14, que revogou o M-21-31 em maio de 2026, é obrigatório apenas para agências federais dos EUA e aparece como referência pública. A SP 800-161 Rev. 1 foi lida até a Sec. 2.3.4; os apêndices não foram lidos e nenhuma afirmação do módulo depende deles. O rascunho da SP 800-92 Rev. 1 foi conferido só pela página oficial e aparece como leitura complementar; a SP 800-84 foi lida no PDF oficial nas seções citadas. Nada aqui é aconselhamento jurídico. Nenhuma organização citada revisou nem endossa este material.
