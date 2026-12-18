---
id: M15-L06
title: "Aula 06 — Validação de controles e exercícios tabletop"
public_title: "Módulo 15 — Aula 06 — Validação de controles e exercícios tabletop"
description: Provar que detecção, resposta e recuperação funcionam — tipos de validação (avaliação de controles, teste de intrusão, red team, purple team e emulação de adversário, simulação automatizada, teste de restauração, tabletop e exercício funcional), programa com calendário e regras de engajamento, desenho de tabletop com injeções e relatório pós-exercício, e achados acompanhados até o novo teste.
domain: security-operations
tier: professional
status: published
prerequisites: [M15-L03, M15-L04]
objectives:
  - Escolher o tipo de validação adequado à pergunta que se quer responder.
  - Montar um programa de validação com calendário, regras de engajamento e indicadores.
  - Desenhar um exercício tabletop com objetivos, cenário, injeções, papéis e relatório pós-exercício.
  - Transformar os achados em melhorias acompanhadas até o novo teste.
minutes: 60
sources: [ASD-SIEM-SOAR-2025, CISA-CTEP, NIST-SP800-84, NIST-SP800-61-R3, NIST-SP800-53, MITRE-ATTACK, CIS-CONTROLS-V8-1]
further_reading: [NIST-IR-8374-R1, CISA-STOPRANSOMWARE-GUIDE]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 06 — Validação de controles e exercícios tabletop { #validacao-de-controles-e-exercicios-tabletop }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M15-L06</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Controles derivam: uma atualização desliga um log, uma regra para de disparar, a pessoa que sabia restaurar o ERP sai da empresa. A única forma de saber se a detecção, a resposta e a recuperação funcionam é **testar**. Esta aula organiza os tipos de validação pela pergunta que cada um responde — avaliação de controles, teste de intrusão, red team, purple team e emulação de adversário, simulação automatizada, teste de restauração, tabletop e exercício funcional —, monta um **programa** com calendário, regras de engajamento e indicadores, desenha um **tabletop** com os componentes dos pacotes da CISA e fecha o ciclo: todo achado vira melhoria com dono, prazo e **novo teste**. O guia de 2025 sobre SIEM e SOAR recomenda exatamente isso: exercícios regulares e repetidos com técnicas conhecidas, para acompanhar a evolução.

**Pré-requisitos:** [Detecção em ambientes híbridos](03-hybrid-detection.md) e [Incident response e gestão de crises](04-incident-response-crisis.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher o tipo de validação adequado à pergunta que se quer responder.
- Montar um programa de validação com calendário, regras de engajamento e indicadores.
- Desenhar um exercício tabletop com objetivos, cenário, injeções, papéis e relatório pós-exercício.
- Transformar os achados em melhorias acompanhadas até o novo teste.

## Conceito

### Cada teste responde uma pergunta

| Tipo | Pergunta | Quem participa | Frequência típica |
|:---|:---|:---|:---|
| **Avaliação de controles** | O controle está implantado como especificado? | Avaliador e dono do controle | Anual e a cada mudança relevante |
| **Varredura de vulnerabilidades** | Que falhas conhecidas existem? (Módulo 14) | Programa de vulnerabilidades | Contínua |
| **Teste de intrusão** | Um atacante consegue chegar a um objetivo pelo escopo definido? | Equipe de teste | Anual e em mudanças grandes |
| **Red team** | A organização detecta e responde a um adversário realista, sem aviso? | Red team; a defesa não sabe | Anual, em organizações maduras |
| **Purple team e emulação de adversário** | Cada técnica priorizada gera o evento, o alerta e a resposta esperados? | Ataque e defesa juntos | Trimestral, por técnica |
| **Simulação automatizada** | Os controles continuam bloqueando e detectando o que bloqueavam ontem? | Ferramenta e engenharia de detecção | Diária a semanal |
| **Teste de restauração** | Conseguimos restaurar, no tempo prometido, e o dado está íntegro? | Operação e donos dos serviços | Trimestral, em escala anual |
| **Tabletop** | As pessoas sabem decidir, comunicar e escalar? | Executivos e times, só em discussão, sem acionar equipamentos (SP 800-84, Sec. 2) | Semestral |
| **Exercício funcional** | O plano funciona quando as equipes executam suas tarefas? | Times operacionais, em ambiente operacional simulado (SP 800-84, Sec. 5) | Anual |

### O programa

A SP 800-84 descreve o projeto, o desenvolvimento, a condução e a avaliação de testes, treinamentos e exercícios para uma organização — as mesmas quatro fases para qualquer tipo de evento, com as lições registradas, em geral, num relatório pós-ação (Sec. 2.4 e 2.5). Em termos de arquitetura, o programa tem:

- **Calendário** que cobre os tipos acima, alinhado ao modelo de ameaças e às mudanças planejadas.
- **Regras de engajamento:** escopo, horários, ações proibidas (nada destrutivo em produção sem aprovação), contato de emergência para interromper o teste e tratamento dos dados obtidos.
- **Indicadores:** porcentagem das técnicas priorizadas detectadas no último teste, tempo até o alerta e até a contenção no teste, tempo de restauração medido contra o prometido, porcentagem dos achados fechados e retestados.
- **Ciclo de melhoria:** achados no mesmo plano de ação dos demais (SP 800-53 CA-5), com dono, prazo e novo teste.

### Purple team com técnicas conhecidas

O guia de 2025 sobre SIEM e SOAR cita como exemplos de técnicas a testar regularmente: alterações no Active Directory, dump do LSASS, Golden Ticket, DCSync, tráfego de comando e controle e reconhecimento interno. Para cada técnica, o teste registra três resultados — **o evento chegou?**, **o alerta disparou?**, **a resposta aconteceu?** — e alimenta a tabela de cobertura da Aula 03.

## Fundamentos técnicos

### O ciclo de validação

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l06-validation-cycle.mmd"
```

<figcaption>Figura 1 — O modelo de ameaças e as mudanças planejadas definem o plano de testes; os testes — purple team, simulação automatizada, restauração, tabletop — são executados com regras de engajamento; a observação registra evento, alerta, resposta, decisão e tempo; os achados entram no plano de ação com dono e prazo; a correção volta ao registro, à detecção, ao plano de resposta ou ao backup, e o novo teste fecha o achado.</figcaption>
</figure>

### Desenhar um tabletop

Os pacotes de exercício da CISA (CTEPs) — mais de cem — trazem objetivos, cenários, perguntas de discussão e material de referência personalizáveis, guias para planejadores, facilitadores e avaliadores e participantes, convite, apresentação, formulário de retorno e modelo de relatório pós-exercício. Os mesmos componentes servem para um exercício próprio:

| Componente | Conteúdo |
|:---|:---|
| **Objetivos** | Três a cinco, verificáveis — "o comitê decide desconectar o site em até 30 minutos do critério atingido" |
| **Cenário** | Plausível para a organização, tirado do modelo de ameaças — ransomware, fornecedor comprometido, vazamento |
| **Injeções** | Fatos que chegam em momentos definidos: o e-mail não funciona, a imprensa liga, o atacante publica uma amostra |
| **Participantes** | Executivo (decisões, comunicação, alçadas) ou técnico (contenção, evidência, recuperação) — raramente os dois na mesma sessão |
| **Facilitador e avaliador** | Quem conduz e quem registra tempos, decisões e lacunas |
| **Relatório pós-exercício** | O que funcionou, o que faltou, melhorias com dono e prazo |

Bons tabletops testam as decisões pré-autorizadas, o canal fora de banda e o relógio da LGPD (Aula 04), e não só o conhecimento técnico.

### Validar a recuperação

O teste de restauração de um arquivo prova pouco. A validação da recuperação mede: vazão e paralelismo em escala, recuperação da identidade primeiro, verificação de integridade antes da devolução e o tempo total da operação mínima (Aula 05). O resultado alimenta a estimativa que o comitê de crise usa para decidir.

### Cuidados

- **Produção:** técnicas destrutivas só em ambiente de teste; em produção, emulações seguras e com janela aprovada.
- **Dados:** credenciais e dados obtidos no teste são tratados como incidente controlado — guardados, depois destruídos.
- **Ferramentas de simulação** precisam das mesmas restrições de qualquer ferramenta privilegiada.

## Exemplo empresarial

!!! example "Aurora Pagamentos — o teste que passava sempre"

    A Aurora fazia teste de intrusão anual e um tabletop por ano com a mesma apresentação. Os relatórios eram bons; o incidente dos três alertas fechados (Aula 03) mostrou que ninguém tinha testado se a detecção funcionava entre ambientes.

    O que a revisão mostrou:

    - **O teste de intrusão** respondia sempre à mesma pergunta — dá para entrar? — e entregava o relatório semanas depois. Ninguém da detecção participava, e ninguém sabia se algum alerta tinha disparado.
    - **O tabletop** usava o mesmo cenário havia três anos. Os participantes já sabiam as respostas.
    - **Uma regra morta:** a detecção de nova chave de acesso não disparava desde uma atualização, sete meses antes.
    - **Achados:** dos 22 do último relatório, 9 estavam "fechados" sem novo teste; três continuavam exploráveis.
    - **Em aberto:** o que testar, com que frequência e quando um achado está fechado é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Escolha do teste | O de sempre | Tipo escolhido pela pergunta |
| Detecção | Suposta | Testada por técnica: evento, alerta, resposta |
| Recuperação | Restaurar um arquivo | Restauração em escala, com integridade e tempo |
| Tabletop | Apresentação anual | Objetivos, injeções, avaliador e relatório |
| Achados | Relatório arquivado | Plano de ação com dono, prazo e novo teste |
| Regressão | Descoberta no incidente | Simulação contínua das técnicas já validadas |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na validação | Referência |
|:---|:---|:---|
| Avaliação de controles | Verificar a implantação e a eficácia | SP 800-53: CA-2 (Control Assessments) |
| Teste de intrusão e red team | Testar caminhos de ataque e a resposta | SP 800-53: CA-8 (Penetration Testing); CA-8(2) (Red Team Exercises) |
| Teste da resposta | Exercícios de resposta coordenados com outros planos | SP 800-53: IR-3 (Incident Response Testing); IR-3(2) (Coordination with Related Plans); IR-2(1) (Simulated Events) |
| Teste de contingência | Restauração e plano de contingência testados | SP 800-53: CP-4 (Contingency Plan Testing); CP-9(1) (Testing for Reliability and Integrity) |
| Plano de ação | Achados acompanhados até o fechamento | SP 800-53: CA-5 (Plan of Action and Milestones) |
| Testes de intrusão e exercícios | Programa de testes | CIS v8.1: Controle 18 (Penetration Testing); Controle 17 (Incident Response Management) |
| Exercícios | Pacotes de tabletop | CISA — *Tabletop Exercise Packages* |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** emulação de técnicas de AD e de movimento lateral; restauração em hardware reservado.
- **Cloud:** os provedores publicam políticas sobre testes de intrusão nos seus serviços; o plano de testes consulta essas políticas antes de cada rodada.
- **Híbrido:** os testes de maior valor atravessam planos — credencial do AD usada na nuvem, como na Aula 03.

## Como especificar e implementar

- "O programa de validação tem calendário anual com purple team, simulação automatizada, testes de restauração, tabletops e testes de intrusão, ligado ao modelo de ameaças."
- "Cada rodada de purple team registra, por técnica, evento, alerta, resposta e tempos, e atualiza a tabela de cobertura."
- "Tabletops têm objetivos verificáveis, injeções, facilitador, avaliador e relatório pós-exercício com melhorias."
- "Todo teste segue regras de engajamento aprovadas, com contato para interrupção."
- "Achados entram no plano de ação e só fecham após novo teste."

## Trade-offs, limitações e antipadrões

- **Trade-off:** testes em produção dão realismo e trazem risco operacional; emulações seguras e janelas aprovadas equilibram.
- **Limitação:** a simulação automatizada só repete o que foi programado; não substitui o purple team nem o red team.
- **Antipadrão — tabletop que é apresentação,** sem decisões nem injeções.
- **Antipadrão — achado fechado sem novo teste.**
- **Antipadrão — red team em organização sem detecção básica,** que só confirma o que já se sabia.

## Como validar

- Conferir o calendário executado contra o planejado no último ano.
- Amostrar achados fechados e conferir o registro do novo teste.
- Comparar a tabela de cobertura com os resultados da última rodada de purple team.
- Ler o último relatório pós-exercício e conferir as melhorias com dono e prazo.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Programa executado | Calendário com execução registrada |
| Detecção testada | Resultado por técnica com evento, alerta e resposta |
| Recuperação medida | Tempo e vazão do teste em escala |
| Tabletop útil | Relatório com objetivos avaliados e melhorias |
| Ciclo fechado | Achados com novo teste antes do fechamento |

## Como apresentar e justificar

- **Para a diretoria:** "Os relatórios diziam que estava tudo bem, e o ataque passou. O teste respondia se dava para entrar, e não se alguém veria. A proposta diz que perguntas passaremos a fazer, e a que custo."
- **Para os times:** "Teste não é auditoria: ninguém será cobrado por uma falha encontrada. Digam que resposta vocês gostariam de ter e não têm."

## Checklist de revisão arquitetural

- [ ] Tipo de teste escolhido pela pergunta.
- [ ] Calendário anual e regras de engajamento.
- [ ] Purple team por técnica com evento, alerta e resposta.
- [ ] Simulação contínua contra regressão.
- [ ] Restauração em escala medida.
- [ ] Tabletop com objetivos, injeções e relatório.
- [ ] Achados com novo teste.

## Questões de compreensão

**1.** Qual a diferença entre red team e purple team?

??? success "Resposta comentada"

    No red team, a defesa não sabe do teste, e a pergunta é se a organização detecta e responde a um adversário realista. No purple team, ataque e defesa trabalham juntos, técnica por técnica, para verificar se cada uma gera evento, alerta e resposta, e corrigir na hora.

**2.** O que torna um tabletop útil?

??? success "Resposta comentada"

    Objetivos verificáveis, cenário tirado do modelo de ameaças, injeções que forçam decisões, participantes certos para o nível do exercício, um avaliador que registra tempos e lacunas e um relatório com melhorias acompanhadas.

**3.** Por que um achado só fecha depois de novo teste?

??? success "Resposta comentada"

    Porque a correção pode não ter funcionado ou ter criado outro problema; o novo teste é a evidência de que a lacuna foi fechada, do mesmo modo que o achado de vulnerabilidade só fecha pela validação (Módulo 14 — Aula 07).

## Exercício de tomada de decisão

!!! question "Cenário: o programa de validação da Aurora"

    A Aurora tem **40 dias de trabalho por ano** para validação, somando detecção, operação e executivos. Cada atividade custa:

    | Atividade | Dias por edição |
    |:---|---:|
    | Teste de intrusão, com acompanhamento | 14 |
    | Purple team, com seis técnicas | 6 |
    | Tabletop | 4 |
    | Restauração em escala | 12 |
    | Ferramenta de simulação diária, para manter | 16 por ano, mais a licença |
    | Novo teste dos achados | 4 por ano |

    Compare **A — intrusão e tabletop anuais, com escopo maior**, **B — purple team e tabletop mais frequentes, sem ferramenta nem restauração em escala neste ano** e **C — ferramenta de simulação diária e tabletop anual** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escolher o tipo de validação adequado à pergunta; montar um programa com calendário, regras de engajamento e acompanhamento até o novo teste.

**Entrega esperada:** Matriz ponderada preenchida, o calendário de um ano que cabe nos 40 dias, com a pergunta que cada teste responde, duas perguntas que ficam **sem** resposta neste ano e o caminho de um achado até o novo teste, em até uma página.

**Critérios de avaliação:**

- A soma do calendário está correta e não passa dos 40 dias.
- Cada atividade responde a uma pergunta diferente sobre detecção, pessoas ou recuperação, e a proposta diz o que fica sem resposta.
- Os testes em produção têm regras de engajamento, e um achado só fecha depois de testado de novo.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Intrusão e tabletop | B — Purple team e tabletop | C — Simulação diária |
    |:---|:---|:---|:---|:---|
    | Evidência de que detecção e resposta funcionam | 3 | 1 | 3 | 2 |
    | Preparação das pessoas para decidir | 2 | 2 | 3 | 2 |
    | Custo, dentro dos 40 dias | 2 | 3 | 1 | 2 |
    | Aviso rápido de regressão | 1 | 1 | 2 | 3 |
    | **Total ponderado** | | **14** | **19** | **17** |

    - **Conta:** A, 14 + 4 + 4 = **22 dias**. B, 4 × 6 + 2 × 4 + 4 = **36 dias**. C, 16 + 4 + 4 = **24 dias**, mais a licença. Fazer tudo — B, a ferramenta e a restauração — pediria 64.
    - **Pesos:** o incidente mostrou que a detecção nunca tinha sido provada (peso 3); pessoas e custo pesam 2; a regressão pesa 1, porque um alerta simples cobre parte dela.
    - **Recomendação: B.** A responde de novo se dá para entrar. C acha regressão todos os dias, mas só repete o que foi programado e não mostra como a equipe reage.
    - **Entrega de referência:** purple team em fevereiro, maio, agosto e novembro (o evento, o alerta e a resposta acontecem?); tabletop executivo em abril (sabem decidir?) e técnico, com fornecedor comprometido, em outubro (sabem conter?); 4 dias para novo teste. Regras de engajamento: emulação segura em produção, técnica destrutiva só em ambiente de teste, e quem pode mandar parar. Achado — dono, prazo, correção e novo teste; só então fecha.
    - **Trade-off aceito e risco residual:** duas perguntas ficam sem resposta: **a regra que parou de disparar ontem** só aparece no próximo trimestre, e **a restauração em escala** não é medida neste ano. O residual é tratado com alerta de regra sem disparo por 30 dias, que não custa dias de teste, e com a restauração pedida no orçamento seguinte. Sobram 4 dias para imprevisto.
    - **O que mudaria a decisão:** uma plataforma que já incluísse a simulação cobriria a regressão dentro de B; um plano de recuperação nunca testado em serviço de pagamento com MTD curto poria a restauração à frente de dois purple teams; uma exigência regulatória de teste de intrusão anual tomaria 14 dias, e B cairia para duas rodadas.

    **Erros comuns:**

    - Repetir o teste de intrusão e concluir algo sobre a detecção.
    - Usar a simulação automatizada no lugar do treino de quem decide.
    - Encerrar o achado com o plano de ação, sem novo teste.

## Pontos-chave

- Cada tipo de teste responde uma pergunta diferente.
- Purple team por técnica: evento, alerta, resposta.
- Simulação contínua para regressão; restauração em escala para a recuperação.
- Tabletop com objetivos, injeções, avaliador e relatório.
- Achado só fecha com novo teste.

## Referências

### Fundamentação principal

- ASD's ACSC, CISA e parceiros. *Implementing SIEM and SOAR Platforms: Practitioner Guidance*. 2025 — testes regulares de técnicas conhecidas. *(Lido em 2026-11-04.)*
- CISA. *Tabletop Exercise Packages (CTEPs)*. *(Lido em 2026-11-04.)*
- NIST. *SP 800-84 — Guide to Test, Training, and Exercise Programs for IT Plans and Capabilities*. 2006. *(Página oficial e PDF lidos em 2026-11-04: Sec. 2, 2.4, 2.5 e introdução da Sec. 5.)*
- NIST. *SP 800-61 Rev. 3*. 2025.
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CA-2, CA-5, CA-8, CA-8(2), IR-2(1), IR-3, IR-3(2), CP-4 e CP-9(1) conferidos no catálogo OSCAL.
- MITRE. *ATT&CK*.
- CIS. *CIS Critical Security Controls v8.1* — Controles 17 e 18.

### Leitura complementar

- NIST. *IR 8374 Rev. 1*.
- CISA. *#StopRansomware Guide*.

### Aplicação prática

- Desenhe um tabletop de 90 minutos para uma organização que você conhece: três objetivos verificáveis, um cenário, quatro injeções, participantes e o modelo do relatório pós-exercício.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
