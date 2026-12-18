---
id: M10-L07
title: "Aula 07 — Mapeamento para o Microsoft SC-100"
public_title: "Módulo 10 — Aula 07 — Mapeamento para o Microsoft SC-100"
description: Como o conteúdo do curso se relaciona com os grupos de habilidades do exame SC-100 (Microsoft Cybersecurity Architect), conforme o guia de estudo vigente, quais lacunas exigem estudo adicional de produtos Microsoft e como montar um plano de estudo — sem qualquer afiliação ou endosso da Microsoft.
domain: cloud-security
tier: architect
status: published
prerequisites: [M10-L01, M10-L02, M10-L03]
objectives:
  - Descrever os quatro grupos de habilidades do SC-100 e seus pesos no guia vigente.
  - Relacionar cada grupo aos módulos do curso e identificar lacunas específicas de produtos Microsoft.
  - Montar um plano de estudo a partir de uma autoavaliação.
minutes: 45
sources: [MS-SC100-GUIDE, MS-MCRA, AZURE-LANDING-ZONE, MS-ENTERPRISE-ACCESS-MODEL, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [MS-SC100-PATH, AZURE-WAF-SECURITY, MS-DEFENDER-FOR-CLOUD]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 07 — Mapeamento para o Microsoft SC-100 { #mapeamento-para-o-microsoft-sc-100 }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">45 min · ID técnico: M10-L07</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O exame **SC-100 — Microsoft Cybersecurity Architect** avalia a capacidade de desenhar estratégias e soluções de segurança com o ecossistema Microsoft. Muito do que ele cobra é arquitetura de segurança geral — Zero Trust, resiliência a ransomware, acesso privilegiado, postura multicloud — e já foi tratado no curso; outra parte é conhecimento específico de produtos. Esta aula mapeia os quatro grupos de habilidades do guia vigente para os módulos do curso, aponta as lacunas e propõe um método de plano de estudo.

!!! info "Conteúdo complementar — orientação profissional e certificação"

    Esta aula é **opcional** e serve a quem pretende fazer o exame SC-100. Ela não traz conteúdo técnico de que outra aula dependa, e nenhuma avaliação do curso a cobra: a [avaliação integradora do Nível 3](../../assessments/level-3-integrative.md) não inclui os seus objetivos. O exame é de um fornecedor; a formação não o recomenda sobre outros. Se não for o seu caso, siga para o [Módulo 11](../11-hybrid-multicloud/index.md).

!!! warning "Sem afiliação"

    A Security Architecture Academy não tem afiliação com a Microsoft, não é material oficial de preparação e não garante aprovação. O mapeamento é uma leitura do curso sobre o guia público de estudo; o guia oficial é a referência e muda com frequência.

**Pré-requisitos:** [Azure Landing Zones](01-azure-waf-caf-landing-zones.md), [Entra ID e identidade híbrida](02-entra-id-hybrid-identity.md) e [Defender for Cloud, Azure Policy e Arc](03-defender-policy-arc.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Descrever os quatro grupos de habilidades do SC-100 e seus pesos no guia vigente.
- Relacionar cada grupo aos módulos do curso e identificar lacunas específicas de produtos Microsoft.
- Montar um plano de estudo a partir de uma autoavaliação.

## Conceito

### O guia de estudo vigente

O guia de estudo do SC-100 consultado (atualizado em 21/09/2026, com habilidades vigentes a partir de 21/10/2026) organiza o exame em quatro grupos:

| Grupo | Peso | Temas centrais |
|:---|:---|:---|
| **1. Soluções alinhadas a boas práticas e prioridades** | 20–25% | Resiliência a ransomware e BCDR; MCRA e Microsoft Cloud Security Benchmark (MCSB); Zero Trust; CAF e Well-Architected; Azure landing zones; DevSecOps; adoção segura de IA |
| **2. Operações de segurança, identidade e conformidade** | 25–30% | XDR e SIEM; logging e auditoria; SOAR; cobertura com MITRE ATT&CK; Entra ID híbrido e multicloud; identidades externas; acesso condicional; endurecimento do AD DS; segredos e chaves; acesso privilegiado com o modelo de acesso corporativo e PIM; conformidade com Purview, Azure Policy e Defender for Cloud |
| **3. Infraestrutura** | 25–30% | Postura híbrida e multicloud com Defender for Cloud, MCSB, Secure Score e Azure Arc; gestão de exposição; requisitos para servidores, clientes, IoT e OT; baselines de SaaS, PaaS e IaaS; containers; rede e Security Service Edge |
| **4. Aplicações e dados** | 20–25% | Microsoft 365 (Defender for Office 365, Defender for Cloud Apps, Intune, Purview); ciclo de vida de segurança de aplicações; modelagem de ameaças; identidades de workload; APIs e WAF; descoberta e classificação de dados; cifragem com Key Vault; dados em workloads de IA e do Azure |

A Microsoft observa que versões localizadas do guia costumam ser atualizadas cerca de oito semanas depois da versão em inglês — use a versão em inglês como referência.

## Fundamentos técnicos

### Do guia ao curso

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l07-sc100.mmd"
```

<figcaption>Figura 1 — Grupos de habilidades do SC-100 e módulos do curso relacionados. O mapeamento é do curso, não da Microsoft.</figcaption>
</figure>

| Tema do guia | Onde o curso trata | Lacuna a cobrir com material Microsoft |
|:---|:---|:---|
| Resiliência a ransomware, BCDR | Módulo 3 — Aula 05, Módulo 8 — Aula 04, Módulo 15 — Aula 05 | Recursos de backup e recuperação do Azure |
| Avaliação de soluções de atualizações de segurança | Módulo 8 — Aulas 02 e 05, Módulo 14 | Soluções de gestão de atualizações do Azure |
| MCRA e MCSB | Módulo 2 — Aula 05 (arquiteturas de referência) | Leitura da MCRA e dos controles do MCSB |
| Zero Trust | Módulo 7 | Zero Trust adoption framework da Microsoft |
| CAF, Well-Architected, landing zones | Aula 01 | Detalhes de implementação dos aceleradores |
| DevSecOps | Módulo 12 — Aulas 01 e 07 | Práticas de DevSecOps do Cloud Adoption Framework |
| SIEM, XDR, SOAR, ATT&CK, resposta a incidentes, monitoração híbrida e multicloud | Módulo 4 — Aula 04, Módulo 11 — Aula 04, Módulo 15 | Microsoft Sentinel e Defender XDR |
| Identidade híbrida, acesso condicional, PIM | Módulo 6 — Aula 05, Aula 02 | Identidades externas, continuous access evaluation, protected actions, Entra Agent ID |
| Revisões de acesso e gestão de direitos em nuvem (CIEM) | Módulo 6 — Aula 08, Módulo 11 — Aula 06 | Access reviews do Entra ID e recursos de CIEM da Microsoft |
| AD DS | Módulo 6 — Aula 03, Módulo 8 — Aula 03 | — |
| Acesso privilegiado, administração de tenants e modelo de acesso corporativo | Módulo 6 — Aula 06 | Estações de acesso privilegiado e administração segura de tenants da Microsoft |
| Conformidade | Módulo 3 — Aula 04, Aula 03 | Microsoft Purview |
| Postura multicloud, Arc, Secure Score e proteção de workloads | Aulas 03 e 06, Módulo 11 — Aula 06, Módulo 14 | Planos do Defender for Cloud, Secure Score, Defender EASM, Security Exposure Management |
| Servidores, clientes, dispositivos móveis, IoT e OT | Módulo 8, Módulo 7 — Aula 04, Módulo 14 | Defender for Endpoint, Intune, Defender for IoT, Windows LAPS |
| Baselines de SaaS, PaaS e IaaS; workloads web; containers e orquestração | Módulo 9 — Aula 01, Aula 03, Módulo 12 — Aula 06 | Baselines do MCSB por serviço, Defender for Containers |
| Rede e SSE | Módulo 5 — Aula 05 | Entra Internet Access e Private Access |
| Aplicações, modelagem de ameaças, identidades de workload, APIs e WAF | Módulo 4, Módulo 6 — Aula 07, Módulo 12 | Azure API Management, Azure WAF, identidades gerenciadas |
| Dados e cifragem | Módulo 9 — Aula 05, Módulo 13 | Key Vault, Purview, Defender for Storage e para bancos de dados, segurança de dados em serviços do Azure |
| Microsoft 365 e Copilot | — | Defender for Office 365, Intune, controles do Microsoft 365 Copilot |
| IA: adoção segura, alinhamento ao MCSB e dados em workloads de IA | Complemento de segurança de IA e identidades não humanas | Segurança de serviços de IA do Azure |

A tabela agrupa por tema os itens de habilidade do guia vigente. Os Módulos 12 a 15 entram no portal com a Release 5, e os Módulos 16 e 17 e o complemento de IA, com a Release 6. Até lá, aparecem conforme o planejamento do currículo.

A leitura da tabela mostra o padrão do exame: o **raciocínio de arquitetura** (priorizar, separar planos, decidir com base em risco, alinhar a referências) é transferível; o **mapeamento para produtos** é específico e exige estudo dirigido.

### Como montar um plano de estudo

1. **Autoavaliação** por item do guia, em três níveis: domino o conceito e o produto; domino o conceito, não o produto; não domino.
2. **Conceito primeiro:** itens "não domino" voltam ao módulo do curso correspondente.
3. **Produto depois:** itens "conceito sem produto" vão para os módulos oficiais de treinamento e para a documentação do produto.
4. **Prática de decisão:** o SC-100 privilegia escolher a solução adequada a um cenário. Os exercícios de decisão das aulas e os estudos de caso — no Nível 3, os Casos B e C — são o treino mais próximo.
5. **Revisão do guia** antes da prova, porque as habilidades mudam.

## Exemplo empresarial

!!! example "Plano de estudo de uma arquiteta da Aurora"

    Uma arquiteta da Aurora com experiência em AWS fez a autoavaliação:

    | Grupo | Conceito | Produto Microsoft |
    |:---|:---|:---|
    | 1 | Forte (Módulos 2 e 7) | Fraco em MCRA e MCSB |
    | 2 | Forte em identidade; médio em SecOps | Fraco em Sentinel, Purview |
    | 3 | Forte | Médio (Defender for Cloud, Arc) |
    | 4 | Médio em dados | Fraco em Microsoft 365 |

    Plano de oito semanas: duas semanas de MCRA e MCSB; duas de Sentinel e Defender XDR, revisitando a Aula 04 do Módulo 11; duas de Purview e Microsoft 365; uma de Entra (identidades externas e acesso condicional avançado); uma de revisão com exercícios de decisão.

## Arquitetura tradicional versus recomendada

| Aspecto | Preparação tradicional | Preparação recomendada |
|:---|:---|:---|
| Ponto de partida | Lista de produtos | Guia oficial vigente e autoavaliação |
| Estudo | Decorar recursos | Conceito, depois produto, depois decisão |
| Prática | Questões soltas | Cenários com escolha justificada |
| Atualização | Material antigo | Guia em inglês, data conferida |

## Controles e padrões relevantes

Esta aula não desenha um sistema; o que ela trata é a competência de quem desenha. Os catálogos tratam essa competência como controle organizacional, e é assim que ela entra aqui — referências voluntárias:

| Controle ou padrão | Objetivo no desenvolvimento do arquiteto | Referência |
|:---|:---|:---|
| Treinamento por função | Formação dirigida às responsabilidades do papel de arquiteto de segurança | SP 800-53: AT-3 (Role-based Training) |
| Força de trabalho de segurança | Plano de desenvolvimento de competências da equipe | SP 800-53: PM-13 (Security and Privacy Workforce) |
| Conscientização e habilidades | Programa de habilidades com avaliação e atualização | CIS v8.1: Controle 14 (Security Awareness and Skills Training) |
| Referência do exame | Grupos de habilidades e pesos vigentes | Microsoft, *Study guide for Exam SC-100* (versão em inglês, com data) |

## Aplicabilidade: on-premises, cloud e híbrido

O SC-100 cobre explicitamente ambientes **híbridos e multicloud** — Arc, Defender for Cloud com AWS e Google Cloud, AD DS, acesso a recursos on-premises. O conteúdo dos Módulos 6, 8 e 11 é diretamente aplicável.

## Como especificar e implementar

Esta aula não gera requisitos de arquitetura; o "entregável" é o plano de estudo:

- Autoavaliação por item do guia vigente, com data.
- Plano por semanas, separando conceito, produto e prática.
- Registro dos exercícios de decisão feitos e das justificativas.

## Trade-offs, limitações e antipadrões

- **Limitação:** o mapeamento é do curso e pode ficar desatualizado quando o guia mudar.
- **Antipadrão — estudar só produtos** e falhar em questões de priorização.
- **Antipadrão — usar guia traduzido desatualizado.**
- **Antipadrão — tratar a certificação como prova de arquitetura** — ela é um indicador, não substitui experiência e portfólio.

## Como validar

- Refazer a autoavaliação ao fim do plano e comparar.
- Resolver exercícios de decisão das aulas Módulos 7, 10 e 11 sem consultar as resoluções.
- Conferir a data do guia antes de agendar o exame.

Critérios de aceite do plano de estudo:

| Critério | Evidência |
|:---|:---|
| Plano parte do guia vigente | Data do guia em inglês registrada no plano |
| Todo item do guia tem classificação de autoavaliação | Planilha de autoavaliação completa |
| Itens "sem conceito" têm módulo do curso associado | Coluna de módulo preenchida para esses itens |
| Prática de decisão incluída | Lista de exercícios de decisão resolvidos, com justificativa |
| Evolução medida | Segunda autoavaliação ao fim do plano, comparada à primeira |

## Como apresentar e justificar

- **Para o gestor:** "O plano usa o que já estudei de arquitetura e concentra o tempo nos produtos Microsoft que ainda não domino."
- **Para a equipe:** "A tabela de lacunas serve para qualquer um que vá fazer o exame."

## Checklist de revisão arquitetural

- [ ] Guia oficial vigente consultado, com data.
- [ ] Autoavaliação por item.
- [ ] Plano separando conceito, produto e prática.
- [ ] Exercícios de decisão realizados.

## Questões de compreensão

**1.** Quais são os quatro grupos de habilidades do SC-100 e seus pesos?

??? success "Resposta comentada"

    Soluções alinhadas a boas práticas e prioridades (20–25%); operações de segurança, identidade e conformidade (25–30%); infraestrutura (25–30%); aplicações e dados (20–25%), conforme o guia atualizado em 21/09/2026.

**2.** Por que estudar o conceito antes do produto?

??? success "Resposta comentada"

    Porque o exame privilegia escolher a solução adequada a um cenário; sem o raciocínio de arquitetura, conhecer recursos de produtos não basta para decidir.

**3.** Qual versão do guia usar?

??? success "Resposta comentada"

    A versão em inglês, com a data conferida, porque as versões localizadas costumam ser atualizadas cerca de oito semanas depois.

## Exercício de tomada de decisão

!!! question "Cenário: seu plano"

    Você tem oito semanas e cerca de seis horas por semana para se preparar para o SC-100. Três abordagens estão em discussão: **A — curso de produtos e simulados**, **B — autoavaliação por item, conceito primeiro, produto depois e prática de decisão** e **C — estudar o guia inteiro na ordem dos grupos**. Compare-as com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e, com base na sua autoavaliação nos quatro grupos, monte o plano indicando os módulos do curso a revisitar e os temas a estudar em material Microsoft.

**Objetivos avaliados:** Relacionar os grupos do SC-100 aos módulos do curso; montar um plano de estudo a partir de uma autoavaliação.

**Entrega esperada:** Matriz ponderada preenchida, autoavaliação nos quatro grupos e plano de oito semanas, em até duas páginas.

**Critérios de avaliação:**

- O plano parte do guia vigente, com a data registrada.
- O tempo se concentra nas lacunas encontradas na autoavaliação.
- Há prática de decisão, e não só leitura.

??? success "Resolução de referência"

    | Critério | Peso | A — Produtos e simulados | B — Autoavaliação, conceito, produto e decisão | C — Guia inteiro em ordem |
    |:---|:---|:---|:---|:---|
    | Cobertura dos grupos de maior peso | 2 | 2 | 2 | 3 |
    | Uso do tempo disponível | 3 | 2 | 3 | 1 |
    | Capacidade de decidir em cenários | 3 | 1 | 3 | 2 |
    | Aderência ao guia vigente | 1 | 2 | 3 | 3 |
    | **Total ponderado** | | **15** | **25** | **18** |

    - **Pesos:** com 48 horas no total, o uso do tempo é a restrição dura, e o exame privilegia escolher a solução adequada a um cenário (peso 3); a cobertura dos grupos de maior peso pesa 2; a aderência ao guia pesa 1, porque qualquer abordagem pode partir dele.
    - **Recomendação: B.** C cobre tudo, mas gasta tempo igual com o que já se domina; A ensina produtos sem treinar a decisão.
    - **Sensibilidade:** acrescentar a transferência para o trabalho real (peso 2; nota 1 para A e 3 para B) aumenta a vantagem de B sobre A de 10 para 14 pontos e não muda a escolha. Estudar só por simulados, outra abordagem comum, treina reconhecimento de questões, não o raciocínio; simulados servem como revisão na última semana.
    - **Trade-off aceito e risco residual:** B concentra o tempo nas lacunas e pode deixar pouco tempo para revisar o que a autoavaliação julgou dominado — uma autoavaliação otimista é o risco. O residual é tratado com uma segunda autoavaliação no meio do plano e exercícios de decisão sobre todos os grupos na última semana.
    - **O que mudaria a decisão:** com muito mais tempo (por exemplo, seis meses), C passaria a ser viável; para quem já domina os conceitos e só precisa de produtos, A ganharia peso.

    O plano não tem resposta única. Um bom plano:

    - Parte do guia vigente, com data registrada.
    - Classifica cada tema em "conceito e produto", "conceito sem produto" e "sem conceito".
    - Dedica as primeiras semanas aos temas "sem conceito", revisitando os módulos indicados na tabela desta aula.
    - Reserva tempo para produtos com maior peso nos grupos 2 e 3.
    - Termina com uma semana de exercícios de decisão e revisão do guia.

    **Erros comuns:**

    - Estudar produtos sem revisar os conceitos que a autoavaliação apontou como fracos.
    - Usar uma versão localizada ou antiga do guia.
    - Tratar a tabela desta aula como cobertura completa do exame.

## Pontos-chave

- O SC-100 combina raciocínio de arquitetura e conhecimento de produtos Microsoft.
- Quatro grupos de habilidades, com pesos de 20–25% e 25–30%.
- O curso cobre grande parte do raciocínio; produtos exigem estudo dirigido.
- Use o guia em inglês e confira a data.
- Certificação é indicador, não substituto de experiência.

<!-- next-steps:start -->

!!! tip "Próximos passos"

    Você concluiu a última aula do **Módulo 10** — [voltar ao módulo](index.md).

    Atividades integradoras:

    - [Caso C — Arquitetura híbrida com Azure e AWS (Vértice Seguros)](../../case-studies/case-c-vertice/index.md)

    Em seguida: [Módulo 11 — Hybrid & Multicloud Security Architecture](../../modules/11-hybrid-multicloud/index.md).

<!-- next-steps:end -->

## Referências

### Fundamentação principal

- Microsoft. *Study guide for Exam SC-100: Microsoft Cybersecurity Architect*. Atualizado em 21/09/2026; habilidades vigentes a partir de 21/10/2026. <https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100>. *(Lido em 2026-10-23; conferido item a item em 2026-11-14; grupos, pesos e data das habilidades reconferidos em 2026-12-16. Confira a data do guia antes de usar a tabela.)*
- Microsoft. *Microsoft Cybersecurity Reference Architectures (MCRA)*. Versão de abril de 2025.
- Microsoft. *What is an Azure landing zone?* *(Lido.)*
- Microsoft. *The enterprise access model*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AT-3 e PM-13 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 14.

### Leitura complementar

- Microsoft. *SC-100: Design solutions that align with security best practices and priorities* (trilha de aprendizagem).
- Microsoft. *Azure Well-Architected Framework — Security pillar*.
- Microsoft. *What is Microsoft Defender for Cloud?*

### Aplicação prática

- Guarde sua autoavaliação e o plano de estudo no seu portfólio e revise-os após o exame ou após seis meses.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — a frase sobre os Módulos 12 a 17 passa a dizer em que release cada grupo entra |
| Última atualização | 2026-12-17 |
