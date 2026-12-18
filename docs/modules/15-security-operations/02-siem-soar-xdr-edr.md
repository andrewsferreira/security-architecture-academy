---
id: M15-L02
title: "Aula 02 — SIEM, SOAR, XDR e EDR"
public_title: "Módulo 15 — Aula 02 — SIEM, SOAR, XDR e EDR"
description: O que cada plataforma faz e onde as fronteiras se sobrepõem — EDR, XDR, SIEM, SOAR e serviço gerenciado de detecção e resposta; arquiteturas centradas no SIEM ou no XDR; custo por ingestão e repositório primeiro; automação com níveis de autonomia; implantação, linha de base, equipe e contrato com o provedor gerenciado.
domain: security-operations
tier: professional
status: published
prerequisites: [M15-L01, M04-L04]
objectives:
  - Distinguir EDR, XDR, SIEM, SOAR e MDR pelo que cada um coleta, correlaciona e executa.
  - Escolher a arquitetura de detecção pelo porte, pela equipe e pelas fontes da organização.
  - Definir níveis de autonomia para a automação de resposta, com limites de impacto.
  - Especificar o contrato e a divisão de responsabilidades com um serviço gerenciado.
minutes: 75
sources: [ASD-SIEM-SOAR-2025, ASD-EVENT-LOGGING-2024, NIST-SP800-61-R3, NIST-SP800-53, CIS-CONTROLS-V8-1, MITRE-ATTACK]
further_reading: [CISA-LOTL-2024, OCSF-UNDERSTANDING]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 02 — SIEM, SOAR, XDR e EDR { #siem-soar-xdr-e-edr }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M15-L02</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    EDR, XDR, SIEM e SOAR aparecem em toda proposta de fornecedor, muitas vezes descrevendo o mesmo produto com nomes diferentes. Para o arquiteto, a pergunta é funcional: **o que coleta, o que correlaciona, o que executa e quem opera**. Esta aula separa as cinco peças — incluindo o serviço gerenciado de detecção e resposta (MDR) —, compara arquiteturas centradas no SIEM e no XDR e usa o guia de 2025 das agências da Austrália, dos EUA e de parceiros sobre SIEM e SOAR: custo proporcional ao volume ingerido, repositório primeiro, ajuste contínuo das regras, linha de base de semanas na implantação, SOAR que "nunca vai substituir" o analista e equipe que costuma exigir várias pessoas em tempo integral.

**Pré-requisitos:** [Arquitetura de logging e telemetria](01-logging-telemetry-architecture.md) e [MITRE ATT&CK para cenários de ataque](../04-threat-modeling/04-mitre-attack-scenarios.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Distinguir EDR, XDR, SIEM, SOAR e MDR pelo que cada um coleta, correlaciona e executa.
- Escolher a arquitetura de detecção pelo porte, pela equipe e pelas fontes da organização.
- Definir níveis de autonomia para a automação de resposta, com limites de impacto.
- Especificar o contrato e a divisão de responsabilidades com um serviço gerenciado.

## Conceito

### As cinco peças

As definições abaixo são funcionais, para uso no curso; os produtos de mercado se sobrepõem.

| Peça | Coleta | Correlaciona | Executa |
|:---|:---|:---|:---|
| **EDR** | Telemetria contínua do endpoint por agente | Comportamento no próprio host | Isolar o host, encerrar processo, coletar evidência |
| **XDR** | Telemetria das fontes do fornecedor — endpoint, identidade, e-mail, nuvem | Entre essas fontes, gerando incidentes agrupados | Ações nas ferramentas do próprio fornecedor |
| **SIEM** | Logs e eventos de qualquer fonte | Entre todas as fontes, com regras e análises | Alertas e casos; pouca ação direta |
| **SOAR** | Alertas e casos do SIEM ou do XDR | Enriquecimento com contexto | Playbooks: consultar, pedir aprovação, conter |
| **MDR** | O que o contrato der acesso | Analistas do provedor, em regime contínuo | O que o contrato autorizar |

### Arquiteturas

- **Centrada no SIEM:** todas as fontes vão ao SIEM, que correlaciona e abre casos; o EDR é uma fonte e um executor. Dá visibilidade ampla e exige engenharia de detecção própria.
- **Centrada no XDR:** a correlação principal acontece no XDR do fornecedor de endpoint e identidade; o SIEM, ou um repositório, recebe as demais fontes e guarda a retenção longa. Reduz o esforço e aumenta a dependência do fornecedor.
- **Repositório primeiro:** os logs vão primeiro a um repositório central; SIEM e XDR recebem o que tem valor de detecção. O guia recomenda preservar os logs originais para investigação e enviar os sem valor de segurança para armazenamento mais barato.

### O que o guia de 2025 recomenda

- **Escopo e prova de conceito,** com um dono do sistema responsável.
- **Custo:** a maioria dos modelos de preço de SIEM se baseia no volume de registros que a plataforma recebe.
- **Retenção:** para quem começa, um ponto de partida de um ano para eventos administrativos e de segurança e 90 dias para eventos informativos, ajustado ao risco e às obrigações.
- **Lacunas de cobertura** aceitas apenas com avaliação de risco documentada.
- **Ajuste contínuo** das regras, equilibrando falsos negativos e falsos positivos, com retirada de regras obsoletas.
- **SOAR:** nunca substitui as pessoas que respondem a incidentes; em geral inadequado para ambientes imaturos — antes, um SIEM bem estabelecido e análise eficaz.
- **Implantação em fases:** aquisição, estabelecimento com linha de base de semanas — durante a qual atividade maliciosa pode ser tomada por normal — e manutenção.
- **Equipe:** a operação interna costuma exigir várias pessoas em tempo integral; terceirizar pode criar lacunas de visibilidade e custos.

## Fundamentos técnicos

### Uma arquitetura de detecção e resposta

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l02-detection-stack.mmd"
```

<figcaption>Figura 1 — As fontes enviam ao repositório central; o XDR correlaciona endpoint, identidade e e-mail e envia incidentes ao SIEM, que correlaciona com as demais fontes e abre casos; o SOAR enriquece, pede aprovação e executa ações no EDR, no provedor de identidade e no firewall; o analista — interno ou do serviço gerenciado — decide os casos e as ações de maior impacto.</figcaption>
</figure>

### Níveis de autonomia da automação

| Nível | O que o playbook faz | Exemplo | Quem decide |
|:---|:---|:---|:---|
| **1 — Enriquecer** | Consulta contexto, sem mudar nada | Dono e criticidade do ativo, histórico do usuário, reputação do domínio | Ninguém precisa aprovar |
| **2 — Recomendar** | Propõe a ação e espera aprovação | "Isolar a estação X?" | Analista |
| **3 — Conter com limite** | Executa ações reversíveis e de baixo impacto em casos de alta confiança | Isolar uma estação de usuário; revogar sessões de uma conta comum | Regra aprovada, com notificação |
| **4 — Conter amplo** | Ações com grande impacto | Bloquear um serviço, isolar um servidor crítico, desabilitar uma conta de serviço | Sempre humano, com dono do serviço |

O guia alerta que automação mal mantida pode confundir comportamento normal com malicioso e interromper serviços; por isso o nível 3 tem lista fechada de ações e de alvos, e o nível 4 nunca é automático. No desenho dos playbooks, o guia recomenda envolver segurança, engenharia de plataforma, desenvolvimento e jurídico ou conformidade.

### O contrato com o serviço gerenciado

A SP 800-61 Rev. 3 lembra que terceiros, como MSSPs e provedores de nuvem, compartilham responsabilidades de resposta que devem estar definidas em contrato. Para um MDR, o contrato responde:

- **Dados:** a quem pertencem a telemetria e os logs; acesso da organização aos dados brutos; devolução ao fim do contrato.
- **Autoridade:** que ações o provedor executa sem ligar — por exemplo, isolar estações de usuário — e quais exigem aprovação.
- **Prazos:** tempo para notificar e para agir por severidade; escalonamento fora do horário.
- **Cobertura:** que fontes o provedor monitora; o que fica fora e quem cobre.
- **Passagem:** como o caso volta à organização para erradicação e recuperação.

### Testar a plataforma

O guia recomenda exercícios regulares com técnicas conhecidas para acompanhar a evolução, citando alterações no Active Directory, dump do LSASS, Golden Ticket, DCSync, tráfego de comando e controle e reconhecimento interno. A Aula 06 trata desses testes.

## Exemplo empresarial

!!! example "Meridiana Distribuidora — dois analistas e um alerta às 3h"

    Depois do programa de vulnerabilidades do [Módulo 14](../14-vulnerability-management/index.md), a Meridiana contratou um segundo analista; agora são dois analistas de segurança em horário comercial, EDR em todas as estações e servidores e um SIEM contratado depois da revisão de arquitetura do Caso A, que recebia 40 fontes e gerava 900 alertas por dia. Um ransomware começou numa sexta-feira às 3h; o EDR alertou, o SIEM também, e ninguém viu até as 8h.

    O que a revisão mostrou:

    - **Alertas:** dos 900 por dia, os analistas abriam cerca de 60. Doze regras geravam 80% do volume.
    - **Autoridade:** o fornecedor do EDR ligou às 3h20 para o número de plantão. Ninguém atendeu, e o contrato não o autorizava a agir.
    - **Cobertura:** ERP, firewalls e VPN só aparecem no SIEM; o EDR não os vê.
    - **Dados:** os registros brutos do EDR expiram em 30 dias, e a Meridiana não tem cópia.
    - **Em aberto:** que arquitetura adotar, com dois analistas e orçamento para um ano, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Escolha | Pela lista de recursos do fornecedor | Pelo que coleta, correlaciona e executa, e por quem opera |
| Ingestão | Tudo no SIEM | Repositório primeiro; SIEM e XDR com o que detecta |
| Regras | Padrão do produto, nunca revistas | Ajuste contínuo e retirada de regras obsoletas |
| Automação | Nenhuma, ou bloqueio automático de tudo | Níveis de autonomia com limites de impacto |
| Fora do horário | Ninguém | MDR ou plantão com autoridade definida |
| Contrato de serviço | Genérico | Dados, autoridade, prazos, cobertura e passagem |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na plataforma de detecção e resposta | Referência |
|:---|:---|:---|
| Análise em tempo real | Correlação automatizada no SIEM e no XDR | SP 800-53: SI-4(2) (Automated Tools and Mechanisms for Real-time Analysis); SI-4(16) (Correlate Monitoring Information) |
| Correlação de repositórios | Investigação entre fontes | SP 800-53: AU-6(3) (Correlate Audit Record Repositories); IR-4(4) (Information Correlation) |
| Tratamento automatizado | Playbooks de SOAR | SP 800-53: IR-4 (Incident Handling); IR-4(1) (Automated Incident Handling Processes) |
| Serviço externo | Contrato com o MDR | SP 800-53: SA-9 (External System Services); IR-7 (Incident Response Assistance) |
| Alertas centralizados | Eventos de segurança em uma visão | CIS v8.1: Controle 13 (Network Monitoring and Defense), salvaguarda 13.1 |
| Guia de referência | Implantação de SIEM e SOAR | ASD's ACSC, CISA e parceiros — *Implementing SIEM and SOAR Platforms* (2025) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o EDR e a identidade (AD) são as fontes de maior valor; o SIEM recebe a borda e as aplicações legadas.
- **Cloud:** os serviços nativos de detecção dos provedores atuam como fontes e, às vezes, como XDR da nuvem (Módulos 9 e 10).
- **Híbrido:** a correlação entre identidade local, identidade em nuvem e plano de controle é o que justifica SIEM ou XDR com conectores para todos os ambientes (Aula 03).

## Como especificar e implementar

- "A arquitetura de detecção define, para cada fonte, onde é coletada, onde é correlacionada e quem responde."
- "Todos os logs vão ao repositório central; SIEM e XDR recebem as fontes com valor de detecção, e lacunas exigem avaliação de risco documentada."
- "Playbooks têm nível de autonomia declarado; ações de nível 3 têm lista fechada de ações e alvos; ações de nível 4 exigem decisão humana e do dono do serviço."
- "O contrato com o serviço gerenciado define a propriedade e o acesso aos dados brutos, a autoridade de resposta, os prazos por severidade, a cobertura e a passagem."
- "As regras de detecção são revistas trimestralmente e testadas com técnicas conhecidas."

## Trade-offs, limitações e antipadrões

- **Trade-off:** o XDR reduz o esforço e aumenta a dependência de um fornecedor; o SIEM dá independência e exige engenharia de detecção.
- **Limitação:** o MDR enxerga o que o contrato e as integrações permitem; o que fica fora precisa de dono.
- **Antipadrão — SOAR antes de SIEM estável,** que automatiza ruído.
- **Antipadrão — 900 alertas por dia sem dono,** em que o alerta verdadeiro se perde.
- **Antipadrão — contrato de MDR sem autoridade de resposta,** em que o provedor vê o ataque e só manda e-mail.

## Como validar

- Executar, em ambiente de teste, uma técnica do modelo de ameaças e medir o tempo até o caso aberto e até a ação.
- Conferir que um playbook de nível 3 não executa ação fora da lista fechada.
- Simular um alerta crítico fora do horário e medir a resposta do MDR.
- Pedir ao MDR uma exportação dos dados brutos de um dia.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Detecção ponta a ponta | Técnica de teste gerando caso e ação no tempo definido |
| Limites da automação | Playbook de nível 3 recusando alvo fora da lista |
| Cobertura fora do horário | Registro da resposta do MDR na simulação |
| Propriedade dos dados | Exportação dos dados brutos recebida |
| Regras mantidas | Registro da última revisão e das regras retiradas |

## Como apresentar e justificar

- **Para a diretoria:** "O ataque foi detectado às 3h e ninguém agiu até as 8h. Não foi falta de ferramenta: faltou alguém acordado com autoridade para agir. A proposta diz quem será, o que pode fazer sem ligar para vocês e quanto custa."
- **Para os times:** "Nenhuma ação automática entra sem que vocês aprovem a lista de alvos. Comecem dizendo o que nunca pode ser isolado."

## Checklist de revisão arquitetural

- [ ] Papel de cada peça definido: coleta, correlação, ação, operação.
- [ ] Repositório primeiro; lacunas com avaliação de risco.
- [ ] Níveis de autonomia com limites de impacto.
- [ ] Cobertura fora do horário com autoridade definida.
- [ ] Contrato com dados, autoridade, prazos, cobertura e passagem.
- [ ] Regras revistas e testadas.

## Questões de compreensão

**1.** Qual a diferença essencial entre SIEM e XDR?

??? success "Resposta comentada"

    O SIEM coleta e correlaciona logs de qualquer fonte, com regras da organização; o XDR correlaciona a telemetria das fontes do próprio fornecedor — endpoint, identidade, e-mail, nuvem — e age nessas ferramentas. Um dá amplitude e independência; o outro, profundidade com menos esforço e mais dependência.

**2.** Por que o SOAR não deve vir antes de um SIEM estável?

??? success "Resposta comentada"

    Porque a automação executa sobre alertas; se os alertas são ruidosos e a linha de base não existe, o SOAR automatiza erros e pode interromper serviços. O guia de 2025 considera o SOAR em geral inadequado para ambientes imaturos.

**3.** O que um contrato de MDR precisa dizer sobre autoridade?

??? success "Resposta comentada"

    Que ações o provedor executa sozinho, em que alvos e em que severidades, e quais exigem aprovação. Sem isso, o provedor detecta e apenas notifica, e a contenção espera alguém atender.

## Exercício de tomada de decisão

!!! question "Cenário: a plataforma de detecção da Meridiana"

    A Meridiana tem dois analistas em horário comercial, EDR em todos os ativos e orçamento para um ano. Compare **A — SIEM próprio com SOAR implantado no primeiro ano**, **B — SIEM próprio, SOAR só depois da linha de base, e MDR apenas fora do horário** e **C — XDR do fornecedor do EDR com MDR 24x7 autorizado a conter, mais repositório central para retenção** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escolher a arquitetura de detecção pelo porte, pela equipe e pelas fontes; especificar a divisão de responsabilidades com um serviço gerenciado.

**Entrega esperada:** Matriz ponderada preenchida, as ações que o serviço pode executar sem consulta e as que exigem autorização e três cláusulas que preservam a saída do contrato, em até uma página.

**Critérios de avaliação:**

- A solução age fora do horário comercial, que foi a falha do incidente.
- A autoridade para conter está escrita, com limites de impacto.
- A margem pequena entre as alternativas é reconhecida, com o que inverteria a escolha.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — SIEM e SOAR já | B — SIEM, SOAR depois, MDR noturno | C — XDR com MDR 24x7 |
    |:---|:---|:---|:---|:---|
    | Detecção e contenção 24x7 | 3 | 1 | 2 | 3 |
    | Visibilidade além do endpoint | 2 | 3 | 3 | 2 |
    | Independência de fornecedor | 2 | 2 | 2 | 1 |
    | Custo e equipe disponíveis | 2 | 1 | 2 | 3 |
    | **Total ponderado** | | **15** | **20** | **21** |

    - **Pesos:** o incidente mostrou que a falha foi não agir fora do horário (peso 3); visibilidade, dependência e custo com dois analistas pesam 2.
    - **Recomendação: C,** por margem pequena: se a visibilidade além do endpoint passar a pesar 3, B empata em 23. A escolha depende de o contrato dar ao serviço autoridade para conter. A exige uma equipe que a Meridiana não tem e automatiza sobre alertas não ajustados; B é equilibrada, mas a engenharia de detecção do SIEM próprio recai sobre os mesmos dois analistas.
    - **Entrega de referência:** sem consulta — isolar estação de usuário e revogar sessão de conta comum; com autorização — isolar servidor crítico, bloquear serviço e desabilitar conta de serviço. Cláusulas — os dados e os registros brutos são da Meridiana, com exportação em formato aberto; prazos por severidade; transição assistida na saída.
    - **Trade-off aceito e risco residual:** a Meridiana passa a depender do fornecedor do EDR para correlação e do MDR para resposta. O residual é tratado com o repositório central e o acesso aos dados brutos — que permitem trocar de fornecedor —, com o SIEM reduzido para ERP, firewall e VPN e com cláusula de saída no contrato.
    - **O que mudaria a decisão:** com quatro ou mais analistas e plantão, B passaria à frente; se a maior parte das fontes críticas estivesse fora do ecossistema do fornecedor (OT, aplicações próprias), a visibilidade pesaria mais e o SIEM voltaria ao centro.

    **Erros comuns:**

    - Automatizar a resposta sobre alertas ainda não ajustados.
    - Contratar monitoração 24x7 que só pode avisar.
    - Perder o acesso aos próprios dados ao trocar de fornecedor.

## Pontos-chave

- Escolha pelo que coleta, correlaciona, executa e quem opera.
- Repositório primeiro; custo proporcional à ingestão.
- SOAR depois de SIEM estável, com níveis de autonomia e limites.
- MDR com dados, autoridade, prazos, cobertura e passagem em contrato.
- Regras ajustadas e testadas continuamente.

## Referências

### Fundamentação principal

- ASD's ACSC, CISA e parceiros. *Implementing SIEM and SOAR Platforms: Practitioner Guidance*. Maio de 2025. *(Lido em 2026-11-04.)*
- ASD's ACSC, CISA e parceiros. *Best Practices for Event Logging and Threat Detection*. 2024.
- NIST. *SP 800-61 Rev. 3*. Abril de 2025. *(Sec. 2.2 lida em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SI-4(2), SI-4(16), AU-6(3), IR-4, IR-4(1), IR-4(4), SA-9 e IR-7 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 13.
- MITRE. *ATT&CK*.

### Leitura complementar

- CISA, NSA, FBI e parceiros. *Identifying and Mitigating Living Off the Land Techniques*.
- OCSF. *Understanding OCSF*.

### Aplicação prática

- Para uma organização que você conhece, preencha a tabela das cinco peças com o que existe hoje, quem opera e o que acontece com um alerta crítico às 3h de um sábado.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
