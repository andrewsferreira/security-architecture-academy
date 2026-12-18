---
id: M12-L01
title: "Aula 01 — Secure SDLC e DevSecOps"
public_title: "Módulo 12 — Aula 01 — Secure SDLC e DevSecOps"
description: Como a segurança entra no ciclo de desenvolvimento como prática contínua — o NIST SSDF (SP 800-218) e seus quatro grupos de práticas, o OWASP SAMM para medir maturidade, DevSecOps como responsabilidade distribuída com guardrails automatizados, e o papel do arquiteto na definição de requisitos, critérios de verificação e exceções.
domain: application-security
tier: fundamental
status: published
prerequisites: [M02-L07, M04-L06]
objectives:
  - Explicar o objetivo e os quatro grupos de práticas do NIST SSDF.
  - Posicionar atividades de segurança nas fases de um ciclo de desenvolvimento qualquer, inclusive ágil.
  - Distinguir DevSecOps de "ferramentas de segurança no pipeline".
  - Definir critérios de verificação e de exceção que o pipeline consiga aplicar.
minutes: 60
sources: [NIST-SP800-218, NIST-SP800-218R1-IPD, OWASP-SAMM-2, NIST-SP800-204D, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [OWASP-ASVS-5, OWASP-TM-PROJECT]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 01 — Secure SDLC e DevSecOps { #secure-sdlc-e-devsecops }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--fundamental">Fundamental</span>
<span class="saa-meta">60 min · ID técnico: M12-L01</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Segurança de aplicações não é uma fase nem uma ferramenta: é um conjunto de práticas distribuídas pelo ciclo de desenvolvimento, com responsáveis, critérios e evidências. O **NIST SSDF** (SP 800-218) organiza essas práticas em quatro grupos — preparar a organização, proteger o software, produzir software bem protegido e responder a vulnerabilidades — e foca no **resultado** de cada prática, não na ferramenta. O **OWASP SAMM** mede a maturidade dessas práticas. **DevSecOps** é o modo de executá-las com times que publicam com frequência: a segurança vira guardrail automatizado e critério de aceite, não portão manual. O arquiteto define os requisitos, os critérios que o pipeline verifica e o caminho das exceções.

**Pré-requisitos:** [Business-driven Security Architecture](../02-security-architecture/07-business-driven-requirements.md) e [De ameaças a requisitos de segurança](../04-threat-modeling/06-threats-to-requirements.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Explicar o objetivo e os quatro grupos de práticas do NIST SSDF.
- Posicionar atividades de segurança nas fases de um ciclo de desenvolvimento qualquer, inclusive ágil.
- Distinguir DevSecOps de "ferramentas de segurança no pipeline".
- Definir critérios de verificação e de exceção que o pipeline consiga aplicar.

## Conceito

### O SSDF: práticas, não um processo

O **Secure Software Development Framework** (NIST SP 800-218, versão 1.1, fevereiro de 2022) é um conjunto de práticas de alto nível que "podem ser integradas a cada implementação de SDLC". O próprio documento afirma que a intenção "não é criar um checklist", que o foco está "nos resultados das práticas, e não nas ferramentas, técnicas e mecanismos", e que ele não prescreve como implementar cada prática. Em dezembro de 2025, o NIST publicou para consulta a versão 1.2 (SP 800-218 Rev. 1, rascunho); até a data desta aula, a versão final continua sendo a 1.1.

| Grupo | Práticas (SSDF 1.1) |
|:---|:---|
| **PO — Prepare the Organization** | PO.1 requisitos de segurança para o desenvolvimento; PO.2 papéis e responsabilidades; PO.3 cadeia de ferramentas de apoio; PO.4 critérios para as verificações de segurança; PO.5 ambientes de desenvolvimento seguros |
| **PS — Protect the Software** | PS.1 proteger todas as formas de código contra acesso não autorizado e adulteração; PS.2 mecanismo para verificar a integridade das versões; PS.3 arquivar e proteger cada versão |
| **PW — Produce Well-Secured Software** | PW.1 projetar para atender requisitos e mitigar riscos; PW.2 revisar o projeto; PW.4 reutilizar software bem protegido; PW.5 codificação segura; PW.6 compilação e build que melhoram a segurança do executável; PW.7 revisar ou analisar o código; PW.8 testar o executável; PW.9 configurações seguras por padrão |
| **RV — Respond to Vulnerabilities** | RV.1 identificar e confirmar vulnerabilidades continuamente; RV.2 avaliar, priorizar e corrigir; RV.3 analisar a causa raiz |

A numeração do PW pula o PW.3, que foi incorporado ao PW.4 na versão 1.1.

### Medir maturidade: OWASP SAMM

O **OWASP SAMM** (versão 2) organiza a segurança de software em cinco funções de negócio — **Governance, Design, Implementation, Verification e Operations** —, com 15 práticas de segurança, cada uma dividida em dois *streams* e avaliada em três níveis de maturidade. O SSDF diz **o que** praticar; o SAMM ajuda a medir **onde** a organização está e a planejar a evolução. Os dois se complementam: um plano de evolução usa o SAMM para priorizar e o SSDF como referência de resultados.

### DevSecOps

DevSecOps é executar essas práticas no ritmo de times que publicam várias vezes por semana. Três ideias o definem:

- **Responsabilidade distribuída:** o time de produto é dono da segurança do que constrói; o time de segurança define padrões, fornece ferramentas e revisa o que é de alto risco.
- **Guardrails automatizados:** verificações que o pipeline aplica sem esperar uma pessoa — e que bloqueiam só o que o critério definiu como bloqueante.
- **Evidência como subproduto:** cada execução do pipeline deixa registro do que foi verificado, o que serve à auditoria sem trabalho extra.

DevSecOps **não** é comprar scanners e ligá-los no pipeline: sem requisitos, critérios e donos, o resultado é uma fila de achados que ninguém trata.

## Fundamentos técnicos

### Práticas por fase

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l01-ssdf-lifecycle.mmd"
```

<figcaption>Figura 1 — Práticas do SSDF distribuídas por um ciclo de desenvolvimento iterativo: requisitos e modelagem de ameaças no planejamento, revisão de projeto, codificação segura e análise no commit, testes no build, configuração segura e proteção da versão na liberação, monitoração e resposta em produção, com o aprendizado voltando aos requisitos.</figcaption>
</figure>

| Fase | Atividade | Prática SSDF | Quem |
|:---|:---|:---|:---|
| Planejamento | Requisitos de segurança a partir de riscos e de um padrão (Aula 02); modelagem de ameaças das mudanças significativas (Módulo 4) | PO.1, PW.1 | Produto, arquiteto |
| Projeto | Revisão de projeto contra os requisitos; decisões em ADR | PW.2 | Arquiteto, *security champion* |
| Codificação | Padrões de codificação segura; reutilização de componentes aprovados; análise estática e de segredos no commit | PW.4, PW.5, PW.7 | Desenvolvedores |
| Build | Build em plataforma controlada; análise de dependências; proveniência e assinatura (Aula 07) | PS.1, PS.2, PW.4 (PW.4.4), PW.6 | Plataforma |
| Teste | Testes dinâmicos e de segurança das funcionalidades; testes de autorização | PW.8 | Time de produto, segurança |
| Liberação | Configuração segura por padrão; versão arquivada e verificável | PW.9, PS.3 | Plataforma |
| Operação | Recebimento de relatos de vulnerabilidade, triagem, correção e análise de causa raiz | RV.1 a RV.3 | Produto, segurança, SOC |

O mesmo quadro vale para ciclos ágeis: as atividades acontecem a cada incremento, na medida do risco da mudança. Uma mudança de texto não pede modelagem de ameaças; um novo fluxo de pagamento pede.

### Critérios de verificação (PO.4)

O SSDF pede que a organização **defina e use critérios** para as verificações de segurança. Na prática, o arquiteto escreve:

- **O que bloqueia** a liberação — por exemplo, segredo detectado, vulnerabilidade crítica explorável em componente alcançável, teste de autorização falhando.
- **O que gera tarefa** sem bloquear — achados de severidade média, com prazo.
- **Como se pede exceção** — com dono do risco, prazo e compensação, registrada (Módulo 2 — Aula 04).

Um critério que o pipeline não consegue avaliar automaticamente não é critério de pipeline: vira revisão manual, com dono e gatilho definidos.

### O pipeline também é sistema a proteger

O SSDF trata a proteção do código e das versões (PS) com o mesmo peso da produção do software. O NIST SP 800-204D, que mapeia estratégias de cadeia de suprimentos para pipelines CI/CD às práticas do SSDF, recomenda, por exemplo, não confiar nas estações dos desenvolvedores como parte do build e assinar as atestações do build. A Aula 07 aprofunda o tema.

## Exemplo empresarial

!!! example "Aurora Pagamentos — a fila de três semanas"

    A Aurora tem uma revisão de segurança manual antes de cada liberação da API de lojistas. Com doze times publicando toda semana, a fila de revisão chegou a três semanas, e os times passaram a agrupar mudanças em liberações grandes — mais difíceis de revisar e de reverter.

    O que a investigação mostrou:

    - **Achados repetidos:** metade dos apontamentos da revisão manual era de itens que uma ferramenta acha sozinha, como segredo no código ou dependência vulnerável.
    - **O que só a revisão achou:** as três falhas mais graves do ano eram de projeto — um fluxo de estorno sem limite, uma integração sem autenticação mútua e uma troca de senha que não encerrava as sessões.
    - **Já decidido:** um perfil do ASVS para APIs de pagamento (Aula 02) é a base de requisitos de todo serviço novo, e uma avaliação SAMM por semestre mede a evolução.
    - **Em aberto:** onde fica a revisão humana, e o que o pipeline decide sozinho, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Momento da segurança | Teste de invasão antes da produção | Práticas distribuídas por todas as fases |
| Responsabilidade | Time de segurança | Time de produto, com padrões e apoio da segurança |
| Verificação | Portão manual em toda liberação | Guardrails automatizados e revisão humana por risco |
| Critério | "Sem vulnerabilidades altas" | Critérios escritos: o que bloqueia, o que vira tarefa, como se pede exceção |
| Evidência | Relatório anual | Registro de cada execução do pipeline |
| Pipeline | Ferramenta de entrega | Sistema crítico, protegido como produção |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo no desenvolvimento seguro | Referência |
|:---|:---|:---|
| Ciclo de vida com segurança | Atividades de segurança definidas em cada fase do ciclo de desenvolvimento | SP 800-53: SA-3 (System Development Life Cycle) |
| Princípios de engenharia | Requisitos e projeto guiados por princípios de engenharia de segurança | SP 800-53: SA-8 (Security and Privacy Engineering Principles) |
| Processo, padrões e ferramentas | Padrões de codificação, ferramentas e critérios definidos e mantidos | SP 800-53: SA-15 (Development Process, Standards, and Tools) |
| Testes do desenvolvedor | Testes e análises de segurança executados pelo time de produto | SP 800-53: SA-11 (Developer Testing and Evaluation) |
| Gestão de configuração do desenvolvimento | Mudanças rastreadas e protegidas no código e na versão | SP 800-53: SA-10 (Developer Configuration Management) |
| Segurança de software de aplicação | Processo de desenvolvimento seguro, inventário de componentes e tratamento de vulnerabilidades | CIS v8.1: Controle 16 (Application Software Security) |
| Práticas de desenvolvimento seguro | Resultados esperados por grupo de práticas | NIST SP 800-218 (SSDF 1.1); OWASP SAMM 2 para maturidade |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o ciclo é o mesmo; a diferença costuma estar no pipeline, muitas vezes sem a proteção que o SSDF pede para o código e as versões.
- **Cloud:** infraestrutura como código entra no mesmo ciclo — requisitos, análise e critérios valem para os templates (Aula 07).
- **Híbrido e software de terceiros:** para software adquirido, os resultados do SSDF viram perguntas ao fornecedor e cláusulas contratuais; o ASVS dá o nível de verificação esperado (Aula 02).

## Como especificar e implementar

- "Todo serviço novo tem requisitos de segurança derivados de um perfil de referência e dos riscos identificados na modelagem de ameaças."
- "Mudanças classificadas como de alto risco passam por revisão de projeto registrada em ADR antes da implementação."
- "O pipeline aplica critérios escritos: o que bloqueia a liberação, o que gera tarefa com prazo e como se registra uma exceção."
- "O código e as versões são protegidos contra adulteração, e cada versão é verificável e arquivada."
- "Vulnerabilidades relatadas têm canal, triagem, prazo por severidade e análise de causa raiz quando recorrentes."

## Trade-offs, limitações e antipadrões

- **Trade-off:** guardrails bloqueantes demais param a entrega e incentivam o contorno; frouxos demais não protegem. O critério precisa ser revisto com dados de falsos positivos e de exceções.
- **Limitação:** o SSDF não diz como implementar; quem o adota precisa decidir mecanismos e níveis de rigor por risco.
- **Antipadrão — "DevSecOps é o scanner no pipeline"**, sem requisitos, critérios nem dono dos achados.
- **Antipadrão — teste de invasão como única atividade de segurança**, no fim, quando corrigir custa mais.
- **Antipadrão — exceção permanente**: liberação aprovada "só desta vez", sem prazo nem registro.

## Como validar

- Escolher três serviços e conferir se há requisitos de segurança registrados e ligados aos riscos.
- Conferir no pipeline se os critérios bloqueantes estão configurados como escritos e se uma violação de teste é de fato bloqueada.
- Amostrar exceções: todas têm dono, prazo e compensação?
- Medir o tempo entre o relato de uma vulnerabilidade e a correção, por severidade.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Requisitos de segurança registrados para serviços novos | Amostra de serviços com requisitos ligados a riscos e a um perfil de referência |
| Critérios do pipeline aplicados como escritos | Execução de teste com violação proposital bloqueada |
| Mudanças de alto risco revisadas antes da implementação | ADRs das mudanças classificadas como de alto risco |
| Exceções controladas | Registro com dono, prazo e compensação para 100% das exceções ativas |
| Vulnerabilidades tratadas no prazo | Indicador de correção por severidade, com causa raiz das recorrentes |

## Como apresentar e justificar

- **Para a diretoria:** "A fila atual atrasa todas as entregas em três semanas. Há mais de uma forma de reduzi-la, e cada uma aceita um risco diferente. Trazemos a conta de horas e o que cada uma deixa passar, para vocês escolherem o risco."
- **Para os times de produto:** "Qualquer que seja a forma escolhida, vocês vão saber antes o que segura uma liberação, por quê e como pedir exceção."

## Checklist de revisão arquitetural

- [ ] Requisitos de segurança derivados de risco e de perfil de referência.
- [ ] Critérios do pipeline escritos: bloqueio, tarefa e exceção.
- [ ] Revisão humana por risco, não em toda liberação.
- [ ] Código, build e versões protegidos contra adulteração.
- [ ] Processo de resposta a vulnerabilidades com prazo e causa raiz.
- [ ] Maturidade medida e com plano de evolução.

## Questões de compreensão

**1.** Por que o SSDF não é um checklist?

??? success "Resposta comentada"

    Porque descreve resultados esperados de práticas, não ferramentas nem passos. O próprio documento diz que não pretende criar um checklist e que serve de base para uma abordagem baseada em risco: cada organização decide como e com que rigor implementar cada prática.

**2.** Qual a diferença entre o papel do SSDF e o do SAMM?

??? success "Resposta comentada"

    O SSDF define as práticas e os resultados esperados; o SAMM mede a maturidade dessas práticas em cinco funções de negócio e três níveis, e ajuda a priorizar a evolução.

**3.** O que torna um critério de segurança aplicável pelo pipeline?

??? success "Resposta comentada"

    Ser verificável automaticamente e escrito de forma inequívoca — por exemplo, "segredo detectado bloqueia" —, com o tratamento definido para cada resultado: bloquear, gerar tarefa com prazo ou abrir exceção registrada.

## Exercício de tomada de decisão

!!! question "Cenário: onde colocar a revisão de segurança da Aurora"

    A Aurora tem doze times publicando a API de lojistas toda semana e dois arquitetos de segurança. A revisão manual antes de cada liberação acumula três semanas de fila. Cada time faz uma liberação por semana; uma revisão toma cerca de 6 horas; cada arquiteto tem 30 horas por semana para revisar. A verificação automatizada roda em 12 minutos e já acha metade do que a revisão manual acha. Compare **A — revisão humana só em parte das mudanças, com o restante decidido pelo pipeline**, **B — revisão humana em todas as liberações, com mais dois revisores contratados** e **C — verificação só automatizada, em todas as liberações, com os dois arquitetos liberados para outras frentes** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Posicionar a revisão de segurança no ciclo de entrega; distinguir DevSecOps de ferramentas no pipeline; definir critérios de verificação e de exceção que o pipeline aplique.

**Entrega esperada:** Matriz ponderada preenchida, a lista de gatilhos que tornam uma mudança de alto risco e o destino das mudanças que não passam por revisão humana, em até uma página.

**Critérios de avaliação:**

- A proposta diz, por fatos verificáveis da mudança, e não pela opinião do time, o que cada verificação recebe.
- A recomendação explica quem encontra falhas de projeto e de lógica, que os scanners não veem.
- A conta de capacidade usa os dados do cenário, declara a hipótese de quantas mudanças são de alto risco e compara horas necessárias e disponíveis em cada opção.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Guardrails e revisão por risco | B — Revisão manual em tudo | C — Só scanners |
    |:---|:---|:---|:---|:---|
    | Detecção de falhas de projeto e de lógica | 3 | 2 | 3 | 1 |
    | Velocidade de entrega | 2 | 3 | 1 | 3 |
    | Custo e escalabilidade | 2 | 2 | 1 | 3 |
    | Evidência para auditoria | 1 | 3 | 2 | 2 |
    | **Total ponderado** | | **19** | **15** | **17** |

    - **Pesos:** falhas de projeto e de lógica — autorização quebrada, fluxo de pagamento abusável — são as que scanners não encontram e as que mais custam em uma API de pagamentos (peso 3); velocidade e custo pesam 2; evidência pesa 1, porque as três geram algum registro.
    - **Recomendação: A.** A revisão humana continua onde ela encontra o que a automação não vê — mudanças de alto risco —, e os critérios automatizados cobrem o comum. B dá cobertura de projeto um pouco maior — nada escapa da revisão —, mas não escala: dobrar a equipe só reduz a fila enquanto o número de times não cresce. C entrega rápido e barato, mas deixa passar exatamente a classe de falha mais cara.
    - **Entrega de referência:** gatilhos — mudança em autenticação, autorização, fluxo de pagamento ou integração com parceiro; destino das demais — critérios do pipeline (segredo detectado, falha nos testes de autorização e vulnerabilidade crítica alcançável bloqueiam; o resto vira tarefa com prazo) e amostragem trimestral.
    - **Conta de capacidade:** hoje são 12 liberações × 6 h = **72 h** por semana, para 2 × 30 h = **60 h** disponíveis. Faltam 12 h por semana, e por isso a fila cresce. Em **B**, com quatro revisores, há 120 h: cabe, com folga até 20 liberações por semana — menos do que duas por time. Em **A**, se 2 das 12 liberações forem de alto risco (hipótese, a medir no primeiro mês), são **12 h**; mesmo com metade de alto risco, 36 h ainda cabem. Em **C**, zero horas, e ninguém procura falhas de projeto.
    - **O dado a favor da outra opção:** C aproveita esse dado por inteiro e custa zero horas. A outra metade, porém, inclui as três falhas mais graves do ano, todas de projeto: é ela que as 12 horas semanais de A compram. Se a amostra trimestral não achar nenhuma falha de projeto em um ano, C volta à mesa.
    - **Trade-off aceito e risco residual:** a classificação "alto risco" depende do time de produto; uma mudança arriscada classificada como comum escapa da revisão. O residual é tratado com gatilhos objetivos (mudança em autenticação, autorização, fluxo de pagamento ou integração externa marca a mudança automaticamente) e com amostragem trimestral de mudanças não revisadas.
    - **O que mudaria a decisão:** uma exigência contratual de revisão independente de toda liberação tornaria B obrigatória como filtro; times maduros, com *security champions* treinados, poderiam reduzir ainda mais a revisão centralizada dentro de A.

    **Erros comuns:**

    - Tratar a compra de scanners como adoção de DevSecOps.
    - Deixar o time de produto classificar o próprio risco sem gatilho objetivo nem amostragem.
    - Resolver a fila só com contratação, sem mudar o que precisa de revisão.

## Pontos-chave

- O SSDF descreve resultados de práticas em quatro grupos: PO, PS, PW e RV.
- O SAMM mede a maturidade e orienta a evolução.
- DevSecOps é responsabilidade distribuída com guardrails, não um scanner no pipeline.
- Critérios escritos dizem o que bloqueia, o que vira tarefa e como se pede exceção.
- O pipeline e o código são sistemas a proteger.

## Referências

### Fundamentação principal

- NIST. *SP 800-218 — Secure Software Development Framework (SSDF) Version 1.1*. Fevereiro de 2022. *(PDF lido em 2026-11-04: Abstract, p. iii; Executive Summary, p. vi; Sec. 3, p. 3; Table 1, pp. 5–19.)*
- NIST. *SP 800-218 Rev. 1 (Initial Public Draft) — SSDF Version 1.2*. Dezembro de 2025. *(Situação de rascunho conferida na página de publicações do projeto SSDF em 2026-11-04; conteúdo não lido.)*
- OWASP. *SAMM v2 — model* e *release notes*. *(Lidos em 2026-11-04 e 2026-12-17: cinco funções, 15 práticas com os nomes, dois streams, três níveis.)*
- NIST. *SP 800-204D — Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines*. Fevereiro de 2024. *(PDF lido em 2026-11-04: Sec. 3.1.1 e 5.1.1.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SA-3, SA-8, SA-10, SA-11 e SA-15 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 16.

### Leitura complementar

- OWASP. *Application Security Verification Standard 5.0*.
- OWASP. *Threat Modeling Project*.

### Aplicação prática

- Escreva os critérios do pipeline de um serviço que você conhece: três condições que bloqueiam, três que geram tarefa e o caminho de exceção, com dono e prazo.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
