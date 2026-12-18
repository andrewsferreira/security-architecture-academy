---
id: M15-L04
title: "Aula 04 — Incident response e gestão de crises"
public_title: "Módulo 15 — Aula 04 — Incident response e gestão de crises"
description: Resposta a incidentes integrada à gestão de riscos segundo a SP 800-61 Rev. 3 — papéis, classificação e ativação do comitê de crise, decisões pré-autorizadas, comunicação fora de banda, preservação de evidências, obrigações de comunicação da LGPD, terceiros e melhoria contínua.
domain: security-operations
tier: professional
status: published
prerequisites: [M15-L02, M03-L05]
objectives:
  - Organizar a resposta a incidentes com o modelo da SP 800-61 Rev. 3 e os papéis que ela descreve.
  - Definir critérios de severidade e de ativação do comitê de crise, com decisões pré-autorizadas.
  - Projetar a comunicação fora de banda e a preservação de evidências.
  - Cumprir os prazos de comunicação da Resolução CD/ANPD nº 15/2024 a partir do desenho do processo.
minutes: 75
sources: [NIST-SP800-61-R3, ANPD-RES-15-2024, NIST-IR-8374-R1, NIST-CSF-2, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-34-R1, CISA-STOPRANSOMWARE-GUIDE]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 04 — Incident response e gestão de crises { #incident-response-e-gestao-de-crises }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M15-L04</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A SP 800-61 Rev. 3, de abril de 2025, abandonou o ciclo de quatro fases da Rev. 2 e passou a tratar a resposta a incidentes como parte da gestão de riscos, organizada pelas Funções do CSF 2.0: Govern, Identify e Protect preparam; Detect, Respond e Recover respondem; e a melhoria contínua alimenta todas. O documento justifica a mudança: tratar a resposta como atividade separada de um time separado fazia sentido quando incidentes eram raros e restritos — hoje não. Esta aula traduz esse modelo em arquitetura de processo: **papéis**, **severidade e ativação do comitê de crise**, **decisões pré-autorizadas**, **comunicação fora de banda**, **preservação de evidências**, o **relógio da LGPD** — três dias úteis para comunicar a ANPD e os titulares — e o contrato com os terceiros que participam da resposta.

**Pré-requisitos:** [SIEM, SOAR, XDR e EDR](02-siem-soar-xdr-edr.md) e [Business Impact Analysis, RTO e RPO](../03-governance-risk/05-bia-rto-rpo.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Organizar a resposta a incidentes com o modelo da SP 800-61 Rev. 3 e os papéis que ela descreve.
- Definir critérios de severidade e de ativação do comitê de crise, com decisões pré-autorizadas.
- Projetar a comunicação fora de banda e a preservação de evidências.
- Cumprir os prazos de comunicação da Resolução CD/ANPD nº 15/2024 a partir do desenho do processo.

## Conceito

### O modelo da Rev. 3

| Fases da Rev. 2 | Funções do CSF 2.0 na Rev. 3 |
|:---|:---|
| Preparação | Govern, Identify (todas as categorias), Protect |
| Detecção e análise | Detect, e Identify — melhoria (ID.IM) |
| Contenção, erradicação e recuperação | Respond, Recover, e Identify — melhoria (ID.IM) |
| Atividade pós-incidente | Identify — melhoria (ID.IM) |

O documento afirma que as atividades de preparação não fazem parte da resposta em si, mas a sustentam; Detect, Respond e Recover compõem a resposta. A consequência para o arquiteto: a resposta depende de decisões tomadas antes — inventário, registro (Aula 01), detecção (Aulas 02 e 03), backups (Aula 05) — e cada incidente devolve melhorias a todas elas.

### Quando uma vulnerabilidade chega como incidente

Parte dos incidentes começa na gestão de vulnerabilidades: uma verificação de comprometimento com indício, uma credencial exposta, dados pessoais acessíveis a quem não devia. O critério de passagem está no Módulo 14 — Aula 06. Deste lado, três cuidados: a triagem define a severidade pelo que foi **alcançado**, e não pela nota da vulnerabilidade; a contenção não espera a coleta de evidência — revogar e exportar registros correm em paralelo —, mas a evidência é preservada antes de corrigir ou recriar o ativo; e a correção validada encerra o achado, não o incidente.

### Papéis

A Sec. 2.2 da Rev. 3 lista: **liderança**, que supervisiona e financia; **responsáveis pelo tratamento** de incidentes, internos, contratados ou sob demanda; **profissionais de tecnologia** — arquitetos, engenheiros, administradores, desenvolvedores; **jurídico**; **relações públicas e imprensa**; **recursos humanos**; **segurança física**; **donos de ativos**, que orientam as prioridades de resposta e recuperação; e **terceiros**, como MSSPs e provedores de nuvem, com responsabilidades definidas em contrato. No Brasil, o **encarregado** pelo tratamento de dados pessoais entra nesse quadro: a comunicação à ANPD é feita pelo controlador por meio dele.

### Incidente e crise

No curso, **crise** é o incidente cujo impacto exige decisões de nível executivo — parar um processo de negócio, comunicar publicamente, acionar seguros e reguladores. A resposta técnica continua; o comitê de crise decide o que a equipe técnica não pode decidir sozinha.

| Severidade | Critério típico | Quem conduz |
|:---|:---|:---|
| 1 — Baixa | Um ativo, sem dado sensível, contido | Equipe de resposta |
| 2 — Média | Vários ativos ou conta privilegiada, sem impacto ao negócio | Equipe de resposta, com ciência do CISO |
| 3 — Alta | Serviço crítico afetado ou dados pessoais possivelmente envolvidos | CISO, com jurídico e encarregado |
| 4 — Crise | Parada de processo crítico, extorsão, exposição pública ou risco relevante aos titulares | Comitê de crise |

## Fundamentos técnicos

### Fluxo de resposta e ativação da crise

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l04-ir-crisis.mmd"
```

<figcaption>Figura 1 — A detecção, ou um achado de vulnerabilidade com indício de comprometimento ou credencial exposta, leva à triagem e à classificação de severidade; a equipe de resposta contém, erradica e recupera; nas severidades altas, o CISO aciona jurídico e encarregado, e o relógio da comunicação começa quando se sabe que dados pessoais foram afetados; na severidade de crise, o comitê decide com alçadas pré-autorizadas, pela comunicação fora de banda; as lições voltam à preparação.</figcaption>
</figure>

### Decisões pré-autorizadas

O pior momento para decidir quem pode desligar o ERP é durante o ataque. O plano de resposta define, antes:

| Decisão | Quem autoriza | Condição |
|:---|:---|:---|
| Isolar estações e servidores não críticos | Líder da resposta | Evidência de comprometimento |
| Isolar servidor de serviço crítico | CISO, com dono do serviço avisado | Propagação ativa |
| Desconectar um site ou a saída para a internet | Comitê de crise; na ausência, CISO e diretor de operações | Propagação ativa sem contenção |
| Acionar a empresa de resposta contratada | CISO | Severidade 3 ou mais |
| Comunicar ANPD e titulares | Controlador, por meio do encarregado, com jurídico | Avaliação de risco ou dano relevante |
| Comunicar publicamente | Comitê de crise | Impacto público ou exigência legal |

### Comunicação fora de banda

Se o atacante controla o domínio, ele lê o e-mail e o chat corporativos. O plano prevê:

- **Canal alternativo** pré-provisionado, fora da identidade corporativa, testado nos exercícios.
- **Lista de contatos** fora dos sistemas afetados — o NIST IR 8374 Rev. 1 inclui manter listas de contatos entre as dicas para facilitar a recuperação de um ransomware.
- **Sala de crise** física ou virtual definida, com quem participa e quem registra as decisões.

### Evidências

- **Preservar antes de limpar:** memória e disco dos ativos-chave, logs do repositório central (Aula 01), que o atacante não alcança.
- **Registro das decisões e da linha do tempo,** com horário em UTC e responsável.
- **Cadeia de custódia** quando houver possibilidade de ação judicial ou de seguro.
- **Conter ou observar:** observar o atacante por mais tempo dá informação e aumenta o risco; quem decide e por quanto tempo é decisão pré-autorizada.

### O relógio da LGPD

A Resolução CD/ANPD nº 15/2024 define:

- **Risco ou dano relevante** (art. 5º): quando o incidente puder afetar significativamente interesses e direitos fundamentais dos titulares e envolver ao menos um critério — dados sensíveis; de crianças, adolescentes ou idosos; financeiros; de autenticação; protegidos por sigilo; ou em larga escala.
- **Comunicação à ANPD** em três dias úteis (art. 6º), contados do conhecimento pelo controlador de que o incidente afetou dados pessoais, ressalvado prazo de legislação específica, com complementação em vinte dias úteis; prazos em dobro para agentes de pequeno porte.
- **Comunicação aos titulares** em três dias úteis (art. 9º).
- **Registro do incidente,** inclusive do não comunicado, por no mínimo cinco anos (art. 10).

Para o processo, isso significa que a pergunta "dados pessoais foram afetados?" precisa ser feita e registrada cedo, que o encarregado está na lista de acionamento da severidade 3 e que os registros (Aula 01) sustentam a avaliação. Reguladores setoriais podem ter prazos próprios; a lista de obrigações faz parte do plano. Nada aqui é aconselhamento jurídico.

### Terceiros

A Rev. 3 pede que as responsabilidades de resposta de terceiros — MSSPs, provedores de nuvem — estejam definidas em contrato. Na prática: empresa de resposta sob contrato prévio, com prazo de mobilização; MDR com autoridade definida (Aula 02); provedores de nuvem e SaaS com canal de incidente e prazos de aviso; seguradora com regras de acionamento.

## Exemplo empresarial

!!! example "Lumen Saúde — sexta-feira, 22h"

    Num exercício, a Lumen simulou um ransomware no ambiente de laudos às 22h de uma sexta-feira. O resultado: a lista de contatos estava no SharePoint cifrado; ninguém sabia se o líder da resposta podia isolar o servidor de laudos; o encarregado só foi avisado na terça-feira à tarde — o conhecimento de que dados pessoais tinham sido afetados era de sexta à noite, e o primeiro dos três dias úteis, a segunda-feira, já tinha passado sem que ninguém preparasse a comunicação; e a empresa de resposta pediu um contrato assinado antes de começar.

    O que o exercício mostrou também:

    - **Quatro ligações até uma decisão:** o analista ligou para o gerente, que ligou para o CISO, que procurou o dono do serviço, que não atendeu. Foram 1h50, com a cifragem em curso.
    - **O critério era uma palavra:** o plano mandava acionar a diretoria em caso de incidente "grave", e cada pessoa entendeu uma coisa.
    - **Contatos, já decidido:** lista impressa, com cópia num cofre fora do domínio.
    - **Exercícios, já decidido:** a cada semestre (Aula 06), com as lições registradas como melhorias.
    - **Em aberto:** como organizar a resposta, e quem decide o quê, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Modelo | Fases de um time separado | Resposta integrada à gestão de riscos, pelas Funções do CSF 2.0 |
| Escalonamento | Ao critério de quem está de plantão | Severidade com critérios e ativação do comitê de crise |
| Decisões críticas | Tomadas no momento | Pré-autorizadas, com titular e substituto |
| Comunicação | E-mail e chat corporativos | Canal fora de banda e lista fora do domínio |
| LGPD | Lembrada depois | Pergunta registrada cedo; encarregado no acionamento |
| Terceiros | Contratados durante o incidente | Contratos prévios com prazos e autoridade |
| Lições | Relatório arquivado | Melhorias acompanhadas (ID.IM) |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, e a resolução da ANPD, obrigatória para quem trata dados pessoais no Brasil:

| Controle ou padrão | Objetivo na resposta e na crise | Referência |
|:---|:---|:---|
| Plano de resposta | Papéis, severidade, decisões e comunicação | SP 800-53: IR-8 (Incident Response Plan) |
| Tratamento de incidentes | Detecção, contenção, erradicação e recuperação | SP 800-53: IR-4 (Incident Handling); IR-4(11) (Integrated Incident Response Team) |
| Acompanhamento e comunicação | Registro e reporte de incidentes | SP 800-53: IR-5 (Incident Monitoring); IR-6 (Incident Reporting) |
| Apoio externo | Empresa de resposta e provedores | SP 800-53: IR-7 (Incident Response Assistance) |
| Gestão de resposta | Funções Respond e Recover | NIST CSF 2.0: RS.MA, RS.CO, RC.RP, RC.CO; melhoria ID.IM |
| Processo de resposta | Processo, contatos e papéis | CIS v8.1: Controle 17 (Incident Response Management) |
| Comunicação de incidente | Prazos e conteúdo da comunicação à ANPD e aos titulares | Resolução CD/ANPD nº 15/2024, arts. 5º, 6º, 9º e 10 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o isolamento de rede e a recuperação da identidade (Módulo 6 — Aula 09) são as decisões mais difíceis.
- **Cloud:** a resposta usa as ferramentas do provedor — revogar sessões e chaves, isolar recursos, preservar instantâneos — e o contrato define o que o provedor faz.
- **Híbrido:** a mesma identidade comprometida exige contenção em todos os planos ao mesmo tempo (Aula 03).

## Como especificar e implementar

- "O plano de resposta define papéis com titular e substituto, critérios de severidade e de ativação do comitê de crise e as decisões pré-autorizadas com alçada."
- "Existe canal de comunicação fora de banda, independente da identidade corporativa, testado nos exercícios, e lista de contatos fora dos sistemas de produção."
- "Na severidade 3, jurídico e encarregado são acionados, e a hora em que se soube do envolvimento de dados pessoais é registrada."
- "Empresa de resposta, MDR e provedores de nuvem têm responsabilidades, prazos e autoridade definidos em contrato."
- "Lições de cada incidente e exercício viram melhorias com dono e prazo."

## Trade-offs, limitações e antipadrões

- **Trade-off:** decisões pré-autorizadas aceleram a contenção e podem parar o negócio sem necessidade; os critérios e o registro de cada uso equilibram.
- **Limitação:** o plano não prevê todo incidente; a estrutura — papéis, alçadas, comunicação — é o que funciona no imprevisto.
- **Antipadrão — plano guardado no sistema que o ataque derruba.**
- **Antipadrão — descobrir no incidente quem pode desligar o quê.**
- **Antipadrão — encarregado avisado depois que o prazo começou a correr.**

## Como validar

- Exercício tabletop com o cenário de maior impacto (Aula 06), medindo o tempo até cada decisão.
- Testar o canal fora de banda com o domínio considerado comprometido.
- Conferir a mobilização da empresa de resposta contra o prazo do contrato.
- Revisar o registro do último incidente com dados pessoais: hora do conhecimento, avaliação de risco, comunicações e prazos.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Papéis e alçadas | Plano com titular e substituto para cada decisão |
| Ativação da crise | Exercício com o comitê acionado pelo critério |
| Fora de banda | Teste do canal com o domínio indisponível |
| Prazos da LGPD | Registro com hora do conhecimento e comunicações no prazo |
| Terceiros | Contratos com prazos de mobilização e autoridade |
| Melhoria | Lições com dono e prazo acompanhados |

## Como apresentar e justificar

- **Para a diretoria:** "No exercício, perdemos um dia do prazo da ANPD e não sabíamos quem podia desligar o servidor. A decisão levou 1h50 e quatro ligações. A proposta diz quem decide da próxima vez, em quanto tempo, e o que vocês delegam."
- **Para os times:** "Às 22h de uma sexta, o que vocês precisariam poder fazer sem ligar para ninguém? Tragam a lista e o limite de cada item."

## Checklist de revisão arquitetural

- [ ] Modelo da Rev. 3 e papéis definidos, com terceiros em contrato.
- [ ] Severidade com critérios e ativação do comitê de crise.
- [ ] Decisões pré-autorizadas com titular e substituto.
- [ ] Canal fora de banda e contatos fora do domínio.
- [ ] Preservação de evidências e registro da linha do tempo.
- [ ] Relógio da LGPD e encarregado no acionamento.
- [ ] Lições como melhorias acompanhadas.

## Questões de compreensão

**1.** O que muda, para o arquiteto, com o modelo da SP 800-61 Rev. 3?

??? success "Resposta comentada"

    A resposta deixa de ser atividade isolada de um time e passa a depender de decisões tomadas na preparação — registro, detecção, backups, contratos — distribuídas pelas Funções do CSF 2.0. Cada incidente devolve melhorias a essas decisões.

**2.** Por que pré-autorizar decisões de contenção?

??? success "Resposta comentada"

    Porque, durante o ataque, cada hora sem decisão é propagação. Com alçadas definidas antes, quem está na resposta age dentro do que foi autorizado e escala só o que está fora da lista.

**3.** Quando começa o prazo de três dias úteis da ANPD?

??? success "Resposta comentada"

    Pelo art. 6º, § 1º, da Resolução CD/ANPD nº 15/2024, a partir do conhecimento pelo controlador de que o incidente afetou dados pessoais — por isso o processo registra essa hora e aciona o encarregado cedo.

## Exercício de tomada de decisão

!!! question "Cenário: a estrutura de resposta da Lumen"

    Depois do exercício de sexta-feira às 22h, a Lumen vai redesenhar a estrutura de resposta. Há orçamento para uma mudança:

    - **A — condução contratada:** uma empresa de resposta conduz todos os incidentes, com equipe em 1 hora, 24 horas por dia, e autoridade para isolar o que o contrato listar. Reporta à diretoria no dia seguinte.
    - **B — condução interna:** quatro gestores da Lumen se revezam num sobreaviso. Quem está de plantão pode isolar estações, contas e servidores e acionar a empresa de resposta; parar um serviço inteiro continua com a diretoria. A empresa só apoia, e chega em até quatro horas.
    - **C — condução pelo SOC:** o SOC, que já está acordado às 22h, conduz e escala à diretoria quando confirma o incidente. Não custa nada a mais.

    Compare **A — condução contratada**, **B — condução interna com sobreaviso** e **C — condução pelo SOC** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Definir critérios de severidade e de ativação do comitê de crise, com decisões pré-autorizadas; cumprir o prazo de comunicação à ANPD a partir do desenho do processo.

**Entrega esperada:** Matriz ponderada preenchida, os critérios de severidade que acionam cada pessoa, duas decisões que já ficam autorizadas antes do incidente, com titular, substituto e limite, o momento em que o encarregado e o jurídico entram e o que a sua opção faz pior do que as outras, em até uma página.

**Critérios de avaliação:**

- O processo funciona numa sexta-feira às 22h, e a proposta diz quem decide naquela hora.
- Cada acionamento tem critério escrito, e o do encarregado respeita o prazo de três dias úteis.
- A fraqueza da opção escolhida é dita, com uma medida que a reduz.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Condução contratada | B — Condução interna | C — Condução pelo SOC |
    |:---|:---|:---|:---|:---|
    | Rapidez de contenção | 3 | 3 | 2 | 2 |
    | Decisões de negócio, obrigações legais e comunicação | 3 | 1 | 3 | 1 |
    | Capacidade técnica às 22h | 2 | 3 | 2 | 2 |
    | Custo | 1 | 1 | 2 | 3 |
    | **Total ponderado** | | **19** | **21** | **16** |

    - **Pesos:** o exercício falhou em decidir e em comunicar (peso 3 para cada); a capacidade técnica pesa 2; o custo pesa 1 diante do impacto de um incidente com dados de saúde.
    - **Recomendação: B,** por margem pequena. A contém mais rápido e tem mais técnica, mas não decide parar os laudos nem avisa a ANPD pela Lumen, que é a controladora, e só reporta no dia seguinte. C está acordado, mas espera confirmar para escalar, e foi assim que o encarregado soube tarde.
    - **Entrega de referência:** severidade 3 — serviço crítico atingido ou dado pessoal envolvido: aciona o gestor de sobreaviso, o encarregado e o jurídico, com a hora em que se soube registrada; severidade 4 — parada de serviço essencial ou exposição pública: aciona o comitê de crise. Decisão 1 — isolar servidor crítico: gestor de sobreaviso, com substituto nomeado, só com propagação ativa e o dono do serviço avisado. Decisão 2 — acionar a empresa de resposta: o mesmo gestor, a partir da severidade 3. O canal de comunicação fica fora do domínio.
    - **Trade-off aceito e risco residual:** B é mais lenta na técnica: até quatro horas sem especialista, com quatro pessoas cansadas no sobreaviso. O residual é tratado com a lista de ações reversíveis que o SOC executa sem esperar, com exercícios semestrais e com revisão de cada uso de alçada.
    - **O que mudaria a decisão:** sem quatro gestores para o sobreaviso, A com um decisor da Lumen sempre acionável seria o caminho; se o contrato de A incluísse avisar a Lumen na primeira hora, a nota em obrigações subiria para 2, e A venceria por 22 a 21; uma regulação setorial com prazo menor que o da ANPD anteciparia o acionamento do jurídico.

    **Erros comuns:**

    - Supor que a empresa contratada decide ou comunica pela Lumen, que é a controladora.
    - Escalar só quando o incidente está confirmado.
    - Pré-autorizar decisões sem limite nem revisão posterior.

## Pontos-chave

- A Rev. 3 integra a resposta à gestão de riscos pelas Funções do CSF 2.0.
- Papéis com titular e substituto, terceiros em contrato.
- Severidades e comitê de crise acionado por critério.
- Decisões pré-autorizadas e comunicação fora de banda.
- O relógio da LGPD começa no conhecimento do envolvimento de dados pessoais.

## Referências

### Fundamentação principal

- NIST. *SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile*. Abril de 2025. *(PDF lido em 2026-11-04: Sec. 1.1, 2.1 e 2.2.)*
- ANPD. *Resolução CD/ANPD nº 15/2024 — Regulamento de Comunicação de Incidente de Segurança* — arts. 5º, 6º, 9º e 10. *(Texto integral conferido em 2026-10-28.)*
- NIST. *IR 8374 Rev. 1 — Ransomware Risk Management: A CSF 2.0 Community Profile*. Junho de 2026. *(Sec. 1.2 lida em 2026-11-04.)*
- NIST. *Cybersecurity Framework 2.0*.
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — IR-4, IR-4(11), IR-5, IR-6, IR-7 e IR-8 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 17.

### Leitura complementar

- NIST. *SP 800-34 Rev. 1 — Contingency Planning Guide*.
- CISA. *#StopRansomware Guide*.

### Aplicação prática

- Escreva a tabela de decisões pré-autorizadas de uma organização que você conhece — decisão, titular, substituto e condição — e identifique a decisão que hoje ninguém pode tomar sem reunião.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
