---
id: M15-L07
title: "Aula 07 — Segurança da cadeia de suprimentos"
public_title: "Módulo 15 — Aula 07 — Segurança da cadeia de suprimentos"
description: Gestão de riscos de cibersegurança na cadeia de suprimentos (C-SCRM) além do software — os três níveis da SP 800-161 Rev. 1, classificação de fornecedores por criticidade e acesso, diligência proporcional, cláusulas contratuais de notificação e de subcontratação, arquitetura de acesso de terceiros, risco de concentração, contingência com fornecedores e resposta a incidente num fornecedor.
domain: security-operations
tier: architect
status: published
prerequisites: [M15-L04, M12-L07, M06-L06]
objectives:
  - Organizar a gestão de riscos da cadeia de suprimentos nos três níveis da SP 800-161 Rev. 1.
  - Classificar fornecedores por criticidade e acesso e aplicar controles proporcionais.
  - Especificar cláusulas contratuais e uma arquitetura de acesso de terceiros.
  - Planejar a contingência e a resposta a incidentes que começam num fornecedor.
minutes: 60
sources: [NIST-SP800-161-R1-UPD1, NIST-IR-8374-R1, NIST-CSF-2, NIST-SP800-53, CIS-CONTROLS-V8-1, ANPD-RES-15-2024, NIST-SP800-61-R3]
further_reading: [SLSA-1-2, CISA-SBOM-2026, NIST-SP800-204D]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 07 — Segurança da cadeia de suprimentos { #seguranca-da-cadeia-de-suprimentos }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">60 min · ID técnico: M15-L07</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A cadeia que transforma código em produção foi tratada no [Módulo 12 — Aula 07](../12-application-security/07-cicd-iac-supply-chain.md). Esta aula trata da cadeia inteira: o provedor de serviços gerenciados com acesso administrativo, o SaaS que guarda dados de pacientes, o fornecedor de equipamentos com firmware, o laboratório parceiro integrado por API, o subcontratado do subcontratado. A SP 800-161 Rev. 1 (atualização de novembro de 2024) organiza essa gestão em **três níveis** — organização, processo de negócio e sistema — e parte de uma pergunta: **qual a criticidade de cada função e quanto ela depende do que é fornecido**. A aula traduz isso em arquitetura: classificação de fornecedores por criticidade e acesso, diligência proporcional, cláusulas de notificação e de repasse aos subcontratados, acesso de terceiros sem VPN permanente, risco de concentração, contingência coordenada com fornecedores — um resultado que o perfil de ransomware do NIST destaca — e o playbook para quando o incidente começa do lado de lá.

**Pré-requisitos:** [Incident response e gestão de crises](04-incident-response-crisis.md), [CI/CD, IaC e software supply chain](../12-application-security/07-cicd-iac-supply-chain.md) e [Contas privilegiadas e identidades de máquina](../06-iam/06-privileged-machine-identities.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Organizar a gestão de riscos da cadeia de suprimentos nos três níveis da SP 800-161 Rev. 1.
- Classificar fornecedores por criticidade e acesso e aplicar controles proporcionais.
- Especificar cláusulas contratuais e uma arquitetura de acesso de terceiros.
- Planejar a contingência e a resposta a incidentes que começam num fornecedor.

## Conceito

### O que a SP 800-161 Rev. 1 cobre

O documento trata de riscos de produtos e serviços que podem ter funcionalidade maliciosa, ser falsificados ou mal construídos, e que nascem da visibilidade limitada sobre como a tecnologia adquirida é desenvolvida e implantada. As práticas valem para TI e OT, incluindo IoT. A gestão se organiza em três níveis:

| Nível | O que define | Exemplo na prática |
|:---|:---|:---|
| **1 — Organização** | Estratégia, política e plano de implementação de C-SCRM, que dão o tom, a governança e os limites | Política de fornecedores aprovada pela diretoria, critérios de criticidade, apetite a risco |
| **2 — Missão e processo de negócio** | Estratégias e planos ajustados a cada processo | Requisitos para fornecedores do atendimento clínico, diferentes dos do marketing |
| **3 — Operacional** | Planos de C-SCRM por sistema, com controles ajustados | Requisitos do contrato e do acesso do fornecedor do sistema de laudos |

O documento recomenda uma abordagem por equipe, com responsabilidade compartilhada — aquisição, jurídico, segurança, donos de processos — e lembra que os controles exigidos precisam estar nos contratos com o fornecedor primário e com os subcontratados.

### Criticidade e acesso

Duas perguntas classificam cada fornecedor:

- **Criticidade:** se ele falhar ou for comprometido, que função para e por quanto tempo? Quantos dados sensíveis ele guarda ou vê?
- **Acesso:** que acesso ele tem — administrativo à rede, integração com dados, nenhum?

| Classe | Critério | Exemplos |
|:---|:---|:---|
| **Crítico** | Acesso privilegiado, dados sensíveis em volume ou função crítica sem alternativa rápida | MSP com administração do AD; fornecedor do software do prontuário; laboratório integrado por API |
| **Relevante** | Acesso limitado ou dados de baixo volume; alternativa em semanas | Ferramenta de RH em SaaS; manutenção de equipamentos |
| **Baixo** | Sem acesso e sem dados sensíveis | Fornecedor de material de escritório |

## Fundamentos técnicos

### Controles proporcionais à classe

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l07-supplier-tiers.mmd"
```

<figcaption>Figura 1 — A política de nível 1 define os critérios; cada fornecedor é classificado por criticidade e acesso; os críticos recebem diligência com evidência, cláusulas de notificação e de subcontratação, acesso por PAM sob demanda, monitoração contínua e plano de contingência; os relevantes, diligência simplificada e cláusulas padrão; os de baixo risco, só os requisitos gerais; a revisão periódica e os incidentes reclassificam.</figcaption>
</figure>

| Controle | Crítico | Relevante | Baixo |
|:---|:---|:---|:---|
| Diligência | Evidência, entrevista técnica, direito de auditoria | Questionário e certificações | Declaração |
| Contrato | Notificação, subcontratação, prazos de correção, saída | Cláusulas padrão de segurança e notificação | Requisitos gerais |
| Acesso | PAM, sob demanda, sessão gravada, MFA resistente a phishing | Acesso restrito, MFA | Nenhum |
| Monitoração | Contínua — postura externa, notícias, sessões | Revisão anual | Na renovação |
| Contingência | Plano testado com o fornecedor | Alternativa identificada | — |

### Certificações são insumo, não prova

ISO/IEC 27001 e relatórios de asseguração mostram que um sistema de gestão existe e foi avaliado num escopo. A diligência confere se o **escopo cobre o serviço contratado**, a data, as exceções apontadas e o que fica sob responsabilidade do cliente — como no modelo de responsabilidade compartilhada da nuvem (Módulo 9 — Aula 01).

### Cláusulas que importam

- **Notificação de incidente:** prazo para o fornecedor avisar, conteúdo mínimo e canal. O prazo precisa ser compatível com as obrigações da organização — a Resolução CD/ANPD nº 15/2024 dá ao controlador três dias úteis a partir do conhecimento de que dados pessoais foram afetados (Aula 04).
- **Subcontratação:** lista de subcontratados com acesso a dados ou sistemas, aviso prévio de mudança e repasse dos mesmos requisitos.
- **Requisitos de segurança** do serviço, incluindo prazos de correção de vulnerabilidades (Módulo 14 — Aula 06).
- **Acesso:** apenas pelos caminhos aprovados, com identidades nominais.
- **Dados:** localização, cifragem, devolução e eliminação ao fim do contrato.
- **Auditoria e evidência:** direito de auditar ou de receber relatórios.
- **Saída:** plano de transição e prazo de suporte para a migração.

### Acesso de terceiros

- **Sem VPN permanente:** acesso por ZTNA ou PAM, sob demanda, por janela aprovada (Módulo 5 — Aula 04).
- **Identidades nominais** por pessoa do fornecedor, federadas quando possível, nunca uma conta compartilhada "fornecedor".
- **Sessões gravadas** para acesso privilegiado; alertas para uso fora da janela.
- **Segredos rotacionados** quando o contrato termina ou quando o fornecedor sofre incidente.

### Concentração e contingência

Concentração é o risco de muitos processos dependerem do mesmo fornecedor — ou do mesmo provedor por trás de vários fornecedores. O perfil de ransomware do NIST IR 8374 Rev. 1 destaca o resultado GV.SC-08 do CSF 2.0: o planejamento de contingência contra ransomware deve ser coordenado com fornecedores e provedores. Na prática: saber quais fornecedores críticos dependem de quais provedores, ter o modo degradado de cada processo crítico sem o fornecedor e exercitar o cenário do fornecedor comprometido (Aula 06).

### Quando o incidente começa no fornecedor

O playbook (Aula 04) para fornecedor comprometido:

1. **Conter o acesso:** suspender as sessões e as integrações do fornecedor; revogar tokens e rotacionar segredos compartilhados.
2. **Avaliar a exposição:** que dados e sistemas o fornecedor alcançava, pelos registros de acesso (Aula 01).
3. **Caçar:** procurar atividade a partir das identidades e integrações do fornecedor (Aula 03).
4. **Comunicar:** com o fornecedor pelo canal do contrato; com a ANPD e os titulares se dados pessoais foram afetados.
5. **Reabilitar:** reativar o acesso só depois de evidência do fornecedor e de novas credenciais.

A SP 800-61 Rev. 3 lembra que as responsabilidades de resposta de terceiros precisam estar definidas em contrato.

## Exemplo empresarial

!!! example "Lumen Saúde — o MSP que administrava tudo"

    A Lumen contratava um MSP que administrava o AD, os firewalls e os backups por uma VPN permanente, com três contas compartilhadas. Quando o MSP anunciou um incidente em outro cliente, a Lumen não sabia se as credenciais tinham sido expostas, quem do MSP tinha acesso nem que subcontratado operava o plantão noturno.

    O que a investigação mostrou:

    - **Contenção, já feita:** as três contas compartilhadas foram trocadas, e a VPN foi desligada até a decisão sobre o novo acesso.
    - **Quem são os fornecedores:** 55 no total. Uma leitura rápida dos contratos mostrou que 9 administram sistemas da Lumen, 5 guardam dados de pacientes em volume, 31 têm acesso limitado ou dado de baixo volume e 10 não têm nenhum acesso nem dado.
    - **O que já existia:** um questionário de 180 perguntas, respondido pelo MSP oito meses antes do incidente, com "sim" em todas.
    - **Contrato do MSP:** nenhuma cláusula de aviso de incidente, de subcontratação ou de saída.
    - **Em aberto:** como cuidar dos 55 com duas pessoas é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Escopo | Só software ou só compras | Produtos e serviços, TI e OT, nos três níveis |
| Diligência | O mesmo questionário para todos | Proporcional à criticidade e ao acesso |
| Certificações | Aceitas como prova | Escopo, data e exceções conferidos |
| Contrato | Cláusula genérica de confidencialidade | Notificação, subcontratação, correção, dados, auditoria, saída |
| Acesso | VPN permanente e conta compartilhada | PAM sob demanda, identidades nominais, sessão gravada |
| Concentração | Desconhecida | Dependências mapeadas, modo degradado e contingência |
| Incidente no fornecedor | Esperar o comunicado | Playbook: conter, avaliar, caçar, comunicar, reabilitar |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0), dos CIS Controls v8.1 e do NIST CSF 2.0, referências voluntárias, e a resolução da ANPD, obrigatória para quem trata dados pessoais no Brasil:

| Controle ou padrão | Objetivo na cadeia de suprimentos | Referência |
|:---|:---|:---|
| Estratégia e plano | Política de nível 1 e planos por sistema | SP 800-53: PM-30 (Supply Chain Risk Management Strategy); SR-2 (Supply Chain Risk Management Plan) |
| Controles e aquisição | Requisitos nos processos e contratos | SP 800-53: SR-3 (Supply Chain Controls and Processes); SR-5 (Acquisition Strategies, Tools, and Methods); SA-4 (Acquisition Process) |
| Avaliação de fornecedores | Diligência proporcional | SP 800-53: SR-6 (Supplier Assessments and Reviews); RA-3(1) (Supply Chain Risk Assessment) |
| Notificação | Acordos de notificação de incidentes | SP 800-53: SR-8 (Notification Agreements) |
| Serviços externos | Requisitos e monitoração de provedores | SP 800-53: SA-9 (External System Services) |
| Gestão de provedores | Inventário, classificação e contratos | CIS v8.1: Controle 15 (Service Provider Management) |
| Governança | Gestão de riscos da cadeia de suprimentos | NIST CSF 2.0: GV.SC; GV.SC-08 destacado no NIST IR 8374 Rev. 1 |
| Prazos de comunicação | Cláusulas compatíveis com a obrigação do controlador | Resolução CD/ANPD nº 15/2024, art. 6º |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** MSPs e fornecedores de OT com acesso remoto são o caso mais crítico.
- **Cloud e SaaS:** o provedor é fornecedor crítico; o modelo de responsabilidade compartilhada e o plano de saída fazem parte do contrato.
- **Híbrido:** um fornecedor pode ter acesso aos dois lados — a mesma identidade nominal e o mesmo PAM cobrem ambos.

## Como especificar e implementar

- "Existe política de C-SCRM aprovada pela diretoria, com critérios de criticidade e acesso e controles por classe."
- "Todo fornecedor tem classe registrada no inventário; fornecedores críticos têm diligência com evidência e revisão anual."
- "Contratos com fornecedores críticos incluem notificação de incidente em prazo compatível com as obrigações legais, lista e repasse aos subcontratados, prazos de correção, tratamento de dados, auditoria e saída."
- "O acesso de terceiros é feito por PAM ou ZTNA, sob demanda, com identidades nominais e sessões gravadas; não há VPN permanente nem contas compartilhadas."
- "Processos críticos têm modo degradado sem o fornecedor crítico, exercitado anualmente, e o playbook de fornecedor comprometido é testado."

## Trade-offs, limitações e antipadrões

- **Trade-off:** diligência profunda reduz o risco e alonga a contratação; a proporcionalidade concentra o esforço nos críticos.
- **Limitação:** a organização não vê o que o fornecedor não mostra; contrato, acesso controlado e monitoração compensam parte.
- **Antipadrão — o mesmo questionário de 300 perguntas para todos.**
- **Antipadrão — VPN permanente e conta compartilhada para o MSP.**
- **Antipadrão — prazo de notificação do fornecedor maior que o prazo legal da organização.**

## Como validar

- Conferir uma amostra de fornecedores: classe, diligência e contrato coerentes.
- Tentar acessar com uma identidade de fornecedor fora da janela aprovada.
- Executar o playbook de fornecedor comprometido num tabletop e medir o tempo até a revogação do acesso.
- Comparar os prazos de notificação dos contratos críticos com as obrigações legais.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Classificação | Inventário de fornecedores com classe e dono |
| Contratos | Cláusulas de notificação, subcontratação e saída nos críticos |
| Acesso controlado | Tentativa fora da janela negada e registrada |
| Contingência | Exercício do modo degradado registrado |
| Resposta | Playbook executado com tempos medidos |

## Como apresentar e justificar

- **Para a diretoria:** "O MSP respondeu 'sim' às 180 perguntas do nosso questionário, oito meses antes do incidente. A proposta diz em quem concentrar duas pessoas, e o que deixamos de olhar."
- **Para os fornecedores:** "Digam que acesso vocês precisam de verdade, quem o usa e quem vocês subcontratam. O que não estiver na resposta será encerrado."

## Checklist de revisão arquitetural

- [ ] Política de nível 1 e planos por processo e sistema.
- [ ] Fornecedores classificados por criticidade e acesso.
- [ ] Diligência proporcional; certificações com escopo conferido.
- [ ] Contratos com notificação, subcontratação, correção, dados e saída.
- [ ] Acesso de terceiros por PAM ou ZTNA, nominal e gravado.
- [ ] Concentração mapeada e contingência exercitada.
- [ ] Playbook de fornecedor comprometido.

## Questões de compreensão

**1.** Quais as duas perguntas que classificam um fornecedor, e por quê?

??? success "Resposta comentada"

    Criticidade — que função para e que dados ficam expostos se ele falhar ou for comprometido — e acesso — que caminho ele tem até os sistemas e dados. Juntas, dizem quanto dano o fornecedor pode causar e, portanto, quanto controle ele merece.

**2.** Por que uma certificação ISO/IEC 27001 não basta como diligência?

??? success "Resposta comentada"

    Porque atesta um sistema de gestão num escopo e numa data; a diligência precisa conferir se o escopo cobre o serviço contratado, quais exceções foram apontadas e o que fica sob responsabilidade do cliente.

**3.** O que fazer primeiro quando um fornecedor crítico anuncia um incidente?

??? success "Resposta comentada"

    Conter o acesso — suspender sessões e integrações, revogar tokens e rotacionar segredos compartilhados — e então avaliar a exposição pelos registros de acesso, caçar atividade a partir das identidades do fornecedor e comunicar conforme as obrigações.

## Exercício de tomada de decisão

!!! question "Cenário: o programa de fornecedores da Lumen"

    Depois do incidente no MSP, a Lumen vai estruturar a gestão de 55 fornecedores com uma equipe de duas pessoas. Trinta e um dos 55 fornecedores já têm certificação ISO/IEC 27001 válida. Compare **A — tratamento diferente para cada classe de fornecedor, com contratos renegociados**, **B — o mesmo questionário anual completo para os 55 fornecedores** e **C — certificações ISO/IEC 27001 ou relatórios de asseguração como prova, com o escopo conferido pela Lumen** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Classificar fornecedores por criticidade e acesso e aplicar controles proporcionais; planejar a resposta a incidentes que começam num fornecedor.

**Entrega esperada:** Matriz ponderada preenchida, o que se exige de cada fornecedor na opção escolhida, com o motivo, e o tratamento do MSP do incidente, em até uma página.

**Critérios de avaliação:**

- A proposta diz que fato sobre o fornecedor define o rigor aplicado a ele.
- O esforço cabe em duas pessoas para 55 fornecedores.
- A proposta diz quem consegue cortar o acesso do MSP, em quanto tempo e como isso foi testado.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Proporcional à classe | B — Questionário para todos | C — Só certificações |
    |:---|:---|:---|:---|:---|
    | Redução do risco nos fornecedores críticos | 3 | 3 | 2 | 2 |
    | Esforço compatível com a equipe | 2 | 2 | 1 | 3 |
    | Capacidade de resposta a incidente no fornecedor | 2 | 3 | 2 | 1 |
    | Custo | 1 | 1 | 2 | 3 |
    | **Total ponderado** | | **20** | **14** | **17** |

    - **Pesos:** o incidente mostrou o risco concentrado em poucos fornecedores críticos (peso 3); duas pessoas para 55 fornecedores e a capacidade de responder pesam 2; o custo pesa 1.
    - **Recomendação: A.** A custa mais e exige renegociar contratos, e nisso C ganha com folga. A vence porque é a única que muda o acesso do MSP e prepara a Lumen para o dia do incidente. C, com o escopo conferido, dá boa evidência sobre a casa do fornecedor, mas não corta um acesso nem ensaia uma resposta. B consome a equipe em 55 questionários.
    - **Entrega de referência:** crítico — acesso privilegiado, dados sensíveis em volume ou função sem alternativa rápida: evidência, cláusulas de notificação e saída, PAM com sessão gravada e contingência testada; relevante — acesso limitado: questionário, cláusulas padrão e MFA; baixo — sem acesso nem dados: declaração. O MSP é crítico: identidades nominais, janelas aprovadas, VPN permanente desligada e corte de acesso feito pela Lumen.
    - **O dado a favor da outra opção:** o dado reduz trabalho, e A o aproveita: para as classes relevante e baixa, o certificado com escopo conferido substitui o questionário. Para os críticos, não basta: o MSP do incidente também respondeu "sim" a tudo. Se os 31 incluírem todos os críticos, a diferença entre A e C diminui, mas o acesso continua a precisar de controle da Lumen.
    - **Trade-off aceito e risco residual:** fornecedores relevantes recebem menos atenção e podem ser reclassificados tarde. O residual é tratado com reclassificação a cada renovação e sempre que o acesso ou os dados mudam, e com a monitoração de notícias de incidentes para todos.
    - **O que mudaria a decisão:** uma exigência regulatória de avaliação uniforme de todos os fornecedores tornaria parte de B obrigatória, dentro de A; um fornecedor crítico sem alternativa e que recusa as cláusulas levaria a aceitar o risco formalmente (Módulo 14 — Aula 06), com compensações de acesso e contingência.

    **Erros comuns:**

    - Enviar o mesmo questionário a todos e não mudar nenhum acesso.
    - Aceitar a certificação sem conferir o escopo dela.
    - Classificar uma vez e não rever quando o acesso ou os dados mudam.

<!-- next-steps:start -->

!!! tip "Próximos passos"

    Você concluiu a última aula do **Módulo 15** — [voltar ao módulo](index.md).

    Atividades integradoras:

    - [Avaliação Integradora — Arquitetura de Segurança Aplicada](../../assessments/level-4-integrative.md)

<!-- next-steps:end -->

## Pontos-chave

- C-SCRM cobre produtos e serviços, TI e OT, nos três níveis da SP 800-161 Rev. 1.
- Criticidade e acesso classificam o fornecedor; o controle é proporcional.
- Certificações são insumo; o escopo é conferido.
- Contratos com notificação, subcontratação, correção, dados e saída.
- Acesso de terceiros nominal, sob demanda e gravado; contingência e playbook testados.

## Referências

### Fundamentação principal

- NIST. *SP 800-161 Rev. 1 (Update 1) — Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations*. Novembro de 2024. *(Página oficial e PDF lidos em 2026-11-04 até a Sec. 2.3.4.)*
- NIST. *IR 8374 Rev. 1* — GV.SC-08. *(Lido em 2026-11-04.)*
- NIST. *Cybersecurity Framework 2.0* — GV.SC.
- NIST. *SP 800-61 Rev. 3* — Sec. 2.2.
- ANPD. *Resolução CD/ANPD nº 15/2024* — art. 6º.
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PM-30, SR-2, SR-3, SR-5, SR-6, SR-8, SA-4, SA-9 e RA-3(1) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 15.

### Leitura complementar

- OpenSSF. *SLSA specification*; CISA. *Minimum Elements for a Software Bill of Materials*.
- NIST. *SP 800-204D*.

### Aplicação prática

- Classifique dez fornecedores de uma organização que você conhece por criticidade e acesso e, para os críticos, liste as cláusulas de contrato e o caminho de acesso que faltam.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
