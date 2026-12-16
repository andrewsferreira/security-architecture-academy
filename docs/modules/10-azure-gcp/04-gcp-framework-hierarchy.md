---
id: M10-L04
title: "Aula 04 — Google Cloud: Well-Architected Framework e hierarquia de recursos"
public_title: "Módulo 10 — Aula 04 — Google Cloud: Well-Architected Framework e hierarquia de recursos"
description: Os fundamentos de segurança no Google Cloud — o pilar de segurança, privacidade e conformidade do Well-Architected Framework, a hierarquia de organização, pastas e projetos com herança de políticas, a dependência de Cloud Identity ou Google Workspace e o enterprise foundations blueprint como referência de fundação.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L02, M10-L01]
objectives:
  - Explicar os princípios e as áreas de foco do pilar de segurança do Google Cloud.
  - Desenhar organização, pastas e projetos considerando herança de políticas.
  - Usar o enterprise foundations blueprint como referência de fundação.
  - Comparar a hierarquia do Google Cloud com as da AWS e do Azure.
minutes: 60
sources: [GCP-WAF-SECURITY, GCP-RESOURCE-HIERARCHY, GCP-ENTERPRISE-FOUNDATIONS, GCP-AUDIT-LOGS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [GCP-ARCH-CENTER, GCP-ORG-POLICY, GCP-IAM-OVERVIEW]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 04 — Google Cloud: Well-Architected Framework e hierarquia de recursos { #google-cloud-well-architected-framework-e-hierarquia-de-recursos }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M10-L04</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    No Google Cloud, quase toda decisão de segurança passa pela **hierarquia de recursos**: a organização, as pastas e os projetos determinam onde políticas de acesso e de configuração são aplicadas e herdadas. A organização depende de uma conta **Cloud Identity** ou **Google Workspace**, o que faz da identidade o primeiro passo de qualquer fundação. Esta aula apresenta o pilar de segurança, privacidade e conformidade do Well-Architected Framework do Google Cloud, a hierarquia e suas regras de herança e o **enterprise foundations blueprint**, referência do Google para uma fundação corporativa.

**Pré-requisitos:** [Organizations e landing zones na AWS](../09-aws/02-organizations-landing-zones.md) e [Azure Landing Zones](01-azure-waf-caf-landing-zones.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Explicar os princípios e as áreas de foco do pilar de segurança do Google Cloud.
- Desenhar organização, pastas e projetos considerando herança de políticas.
- Usar o enterprise foundations blueprint como referência de fundação.
- Comparar a hierarquia do Google Cloud com as da AWS e do Azure.

## Conceito

### O pilar de segurança, privacidade e conformidade

O Google Cloud Well-Architected Framework (página revisada em 13/10/2026) lista **sete princípios** no pilar:

1. **Segurança desde a concepção** (*security by design*).
2. **Zero Trust** — "nunca confie, sempre verifique".
3. **Shift-left** — controles cedo no desenvolvimento.
4. **Defesa cibernética preventiva** (*preemptive cyber defense*) — fortalecer fundamentos como inteligência de ameaças.
5. **Usar IA de forma segura e responsável.**
6. **Usar IA para a segurança.**
7. **Atender a requisitos regulatórios, de conformidade e de privacidade.**

As recomendações se distribuem por **oito áreas de foco**: segurança de infraestrutura; IAM; segurança de dados; segurança de IA e ML; operações de segurança; segurança de aplicações; governança, risco e conformidade; e logs, auditoria e monitoração.

### A hierarquia de recursos

| Nível | Papel |
|:---|:---|
| **Organização** | Raiz; normalmente representa a empresa; ancestral de tudo |
| **Pastas** | Opcionais; agrupam projetos e outras pastas; funcionam como sub-organizações (departamentos, ambientes, aplicações) |
| **Projetos** | Entidade fundamental: APIs, faturamento e permissões; todo recurso pertence a um projeto |
| **Recursos** | VMs, buckets, bancos, etc. |

Regras centrais da documentação:

- Todo recurso, exceto a raiz, tem **exatamente um pai**.
- **Políticas de permissão do IAM, políticas de negação e políticas organizacionais** aplicadas em um nível são **herdadas** pelos descendentes; a política efetiva combina o que é aplicado no recurso e o que vem dos ancestrais.
- A organização exige uma conta **Google Workspace** ou **Cloud Identity**, associada a **exatamente uma** organização; ela é criada automaticamente quando um usuário dessa conta cria o primeiro projeto.

### O enterprise foundations blueprint

O **enterprise foundations blueprint** (antes *security foundations blueprint*) é a referência do Google para a fundação de ambientes corporativos, com guia e repositório Terraform. As decisões principais descritas na visão geral:

- **Organização única com pastas por ambiente** e rótulos em projetos para governança e custos.
- **Infraestrutura como código** em Terraform, com GitOps: revisão em controle de versão e implantação por pipeline, com verificações de política como código.
- **Restrições organizacionais** para impedir configurações de alto risco.
- **Sinks agregados** de logs para um projeto central.
- **Security Command Center** e detecções próprias.
- **Shared VPC** gerenciada centralmente, **sem tráfego de ou para a internet por padrão**.
- **Cloud Identity** sincronizada com o IdP existente; acesso concedido a **grupos por função**.
- **Projetos centrais** para Secret Manager e Cloud KMS, geridos por times dedicados.

## Fundamentos técnicos

### Desenhando a hierarquia

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l04-gcp-hierarchy.mmd"
```

<figcaption>Figura 1 — Estrutura ilustrativa inspirada no enterprise foundations blueprint: organização associada à Cloud Identity, pasta comum com logs, chaves e rede compartilhada, pastas por ambiente com projetos de workload e pasta de sandbox; políticas herdadas e logs convergindo para o projeto central.</figcaption>
</figure>

Diferentemente do Azure, onde a Microsoft recomenda não criar management groups por ambiente (Aula 01), no Google Cloud o blueprint agrupa projetos em **pastas por ambiente**. As duas recomendações não se contradizem: em ambos, o ambiente é separado pela unidade de isolamento (assinatura ou projeto); a diferença está em onde cada fornecedor sugere aplicar as políticas comuns.

Critérios para desenhar pastas:

- **Políticas diferentes** justificam pastas diferentes (ambiente regulado, produção, sandbox).
- **Delegação** — conceder papéis de administração de uma pasta a um time.
- **Profundidade mínima** — cada nível a mais é mais um lugar onde uma política herdada pode surpreender.

### Herança: o que ela permite e o que ela arrisca

| Situação | Efeito |
|:---|:---|
| Papel concedido na organização | Vale em **todos** os projetos — uso restrito a poucos papéis de plataforma |
| Papel concedido em uma pasta | Vale em todas as subpastas e projetos — útil para delegação por ambiente |
| Política de negação na organização | Bloqueia permissões em toda a hierarquia, mesmo concedidas abaixo |
| Política organizacional em uma pasta | Restringe configurações em todos os projetos abaixo, salvo sobrescrita permitida |

Como as políticas de permissão se somam ao descer na hierarquia, **um papel amplo concedido no alto não pode ser retirado embaixo** por outra política de permissão — só por políticas de negação ou pela remoção da concessão original (Aula 05).

### Registro desde o primeiro dia

Os **Cloud Audit Logs** de *Admin Activity* e *System Event* são **sempre gravados** e não podem ser desabilitados; *Data Access* fica **desabilitado por padrão** (exceto no BigQuery) e deve ser habilitado conforme a classificação dos dados; *Policy Denied* é gerado por padrão. As entradas são imutáveis. Sinks agregados na organização levam tudo ao projeto de logs.

## Exemplo empresarial

!!! example "Meridiana — analytics no Google Cloud"

    A Meridiana contratou uma consultoria que montou o ambiente de analytics no Google Cloud em um único projeto criado com a conta pessoal de um dos consultores, fora de qualquer organização. Dados de vendas e de clientes estão em BigQuery e Cloud Storage.

    Plano de correção:

    1. Criar **Cloud Identity** no domínio da Meridiana, sincronizada com o IdP corporativo; a organização passa a existir.
    2. **Migrar o projeto** para a organização, sob uma pasta production; criar pastas nonproduction, development, common e sandbox.
    3. Aplicar restrições organizacionais de **localização de recursos** e de **compartilhamento restrito por domínio** na organização (Aula 05).
    4. Configurar **sinks agregados** para o projeto de logs e habilitar *Data Access* no Cloud Storage com dados de clientes — no BigQuery, ele já vem ativo.
    5. Remover papéis básicos concedidos à consultoria e substituí-los por papéis predefinidos em grupos.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Identidade | Contas pessoais criando projetos | Cloud Identity da empresa, sincronizada com o IdP |
| Estrutura | Projetos soltos | Organização, pastas por política e projetos por workload e ambiente |
| Concessões | Papéis amplos na organização | Papéis por grupo na menor pasta ou projeto possível |
| Logs | Padrão de cada projeto | Sinks agregados e Data Access onde a classificação exige |
| Fundação | Manual | Infraestrutura como código, com referência no blueprint |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos do Google Cloud que os implementam:

| Controle ou padrão | Objetivo na fundação do Google Cloud | Referência |
|:---|:---|:---|
| Arquitetura de segurança | Fundação comparada ao enterprise foundations blueprint, com desvios registrados | SP 800-53: PL-8 (Security and Privacy Architectures) |
| Particionamento | Projetos por workload e ambiente; pastas por política | SP 800-53: SC-32 (System Partitioning) |
| Privilégio mínimo na hierarquia | Concessões no menor nível possível; papéis na organização só para a plataforma | SP 800-53: AC-6 (Least Privilege) |
| Registro de eventos | Admin Activity sempre gravado; Data Access habilitado conforme a classificação | SP 800-53: AU-2 (Event Logging) |
| Proteção dos registros | Sinks agregados para projeto de logs administrado separadamente | SP 800-53: AU-9 (Protection of Audit Information) |
| Configuração de referência | Fundação como código, com restrições organizacionais herdadas | SP 800-53: CM-2 (Baseline Configuration) |
| Proteção de dados, acessos e logs | Dados classificados, concessões por grupo e logs de auditoria | CIS v8.1: Controles 3 (Data Protection), 6 (Access Control Management) e 8 (Audit Log Management) |
| Referências do provedor | Pilar de segurança e fundação corporativa | Google Cloud Well-Architected Framework; enterprise foundations blueprint |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a Cloud Identity sincronizada com o IdP corporativo (frequentemente o Entra ID ou o AD) liga os dois mundos (Módulo 11 — Aula 03).
- **Cloud:** a lógica de herança é a mais forte entre os três provedores e exige cuidado com concessões no alto.
- **Híbrido:** Shared VPC no projeto host da pasta comum concentra a conectividade com o datacenter (Módulo 11 — Aula 01).

## Como especificar e implementar

- "A organização Google Cloud está associada à Cloud Identity da empresa, sincronizada com o IdP corporativo."
- "Projetos são criados por pipeline, sob a pasta correspondente ao ambiente e à classificação."
- "Papéis na organização são restritos à plataforma e à segurança; times recebem papéis em pastas ou projetos, por grupo."
- "Sinks agregados enviam logs de auditoria ao projeto central; Data Access é habilitado para dados classificados."
- "A fundação segue o enterprise foundations blueprint; desvios são registrados em ADR."

## Trade-offs, limitações e antipadrões

- **Trade-off:** pastas profundas permitem delegação fina e tornam a herança difícil de prever.
- **Limitação:** o blueprint é referência; adaptar exige entender o que cada módulo Terraform cria.
- **Antipadrão — projetos fora da organização**, criados com contas pessoais.
- **Antipadrão — papel amplo na organização "para facilitar".**
- **Antipadrão — Data Access desligado em dados sensíveis**, impedindo investigação de acesso.

## Como validar

- Listar projetos sem organização associados ao domínio: deve ser zero.
- Listar concessões na organização e nas pastas de nível superior.
- Conferir o destino dos sinks agregados e uma consulta de *Admin Activity* de um projeto qualquer.
- Confirmar que *Data Access* está habilitado nos serviços que guardam dados classificados (no BigQuery vem ativo; no Cloud Storage, não).

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhum projeto do domínio fora da organização | Consulta de projetos associados ao domínio |
| Concessões na organização restritas a papéis de plataforma e segurança | Lista de concessões por nível, com grupo e justificativa |
| Logs de auditoria de todos os projetos chegam ao projeto central | Consulta de *Admin Activity* de um projeto escolhido ao acaso, feita no projeto de logs |
| *Data Access* ativo nos dados classificados | Configuração de auditoria por serviço e projeto |
| Projetos criados só por pipeline | Eventos de criação de projeto comparados às execuções do pipeline |

## Como apresentar e justificar

- **Para a diretoria:** "Os dados de clientes estavam num projeto criado com a conta pessoal de um consultor. Agora pertencem à empresa, com regras e registro."
- **Para os times:** "Cada projeto nasce no lugar certo, com logs e regras de localização já aplicados."
- **Para o auditor:** "Herança de políticas a partir da organização, registro administrativo imutável e de acesso a dados onde a classificação exige."

## Checklist de revisão arquitetural

- [ ] Organização associada à Cloud Identity da empresa.
- [ ] Pastas desenhadas por política e delegação.
- [ ] Concessões no alto da hierarquia restritas.
- [ ] Sinks agregados e Data Access conforme classificação.
- [ ] Fundação como código, comparada ao blueprint.

## Questões de compreensão

**1.** Por que a organização Google Cloud depende de Cloud Identity ou Google Workspace?

??? success "Resposta comentada"

    Porque a organização é associada a exatamente uma conta Google Workspace ou Cloud Identity, criada automaticamente quando um usuário dessa conta cria o primeiro projeto; a identidade é o ponto de partida da hierarquia.

**2.** Um papel de Editor concedido na pasta production pode ser retirado de um projeto específico por uma política de permissão no projeto?

??? success "Resposta comentada"

    Não. Políticas de permissão se somam ao descer na hierarquia; para bloquear, é preciso remover a concessão na pasta ou usar uma política de negação.

**3.** Quais Cloud Audit Logs não podem ser desabilitados?

??? success "Resposta comentada"

    Admin Activity e System Event, sempre gravados. Data Access é desabilitado por padrão (exceto no BigQuery), e Policy Denied é gerado por padrão.

**4.** Um time publica um modelo treinado com dados de clientes, sem registrar a origem dos dados, em um projeto em que todos têm papel de Editor. Que princípios do pilar de segurança do Google Cloud foram desrespeitados, e em que diferem princípio e área de foco?

??? success "Resposta comentada"

    Pelo menos três: segurança desde o projeto, porque o controle ficou para depois; *zero trust*, porque o acesso vem de estar no projeto, e não da necessidade verificada; e usar IA de forma segura e responsável, porque ninguém sabe de onde vieram os dados do modelo. Se houver dado pessoal, também o de atender a requisitos regulatórios e de privacidade. O **princípio** diz como decidir e vale para qualquer tema; a **área de foco** — IAM, segurança de dados, segurança de IA e ML, entre as oito — diz onde aplicar a recomendação. Um mesmo princípio atravessa várias áreas.

## Exercício de tomada de decisão

!!! question "Cenário: hierarquia para a Lumen no Google Cloud"

    A Lumen vai usar o Google Cloud para um projeto de pesquisa com dados anonimizados de pacientes e para um ambiente de IA para triagem, que usará dados identificados. Há um time de pesquisa (parceiro acadêmico) e um time interno de IA. Compare **A — pastas por ambiente, como no blueprint** (production, nonproduction, development), com os dois workloads dentro delas, **B — pastas por política** (research e clinical-ai), mais common, nonproduction e sandbox, e **C — um projeto por time, sem pastas** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e defina projetos e acessos.

**Objetivos avaliados:** Desenhar organização, pastas e projetos considerando a herança de políticas; justificar um desvio da arquitetura de referência.

**Entrega esperada:** Matriz ponderada preenchida, hierarquia proposta com projetos e acessos e o desvio a registrar em ADR, em até uma página.

**Critérios de avaliação:**

- A hierarquia separa dados anonimizados e identificados de forma que a herança trabalhe a favor.
- O parceiro acadêmico não herda acesso ao ambiente de IA clínica.
- O desvio do blueprint está justificado.

??? success "Resolução de referência"

    | Critério | Peso | A — Pastas por ambiente | B — Pastas por política | C — Projeto por time, sem pastas |
    |:---|:---|:---|:---|:---|
    | Isolamento dos dados identificados | 3 | 2 | 3 | 2 |
    | Delegação ao parceiro sem herança indevida | 3 | 2 | 3 | 3 |
    | Aderência à referência do provedor | 1 | 3 | 2 | 1 |
    | Previsibilidade da herança de políticas | 2 | 2 | 2 | 1 |
    | **Total ponderado** | | **19** | **24** | **18** |

    - **Pesos:** dados identificados de pacientes e um parceiro externo são os dois riscos centrais (peso 3); a previsibilidade da herança pesa 2; a aderência ao blueprint pesa 1, porque a referência admite adaptação com desvio registrado.
    - **Recomendação: B**, registrando em ADR o desvio em relação às pastas por ambiente do blueprint: aqui a diferença de política entre dados anonimizados e identificados é maior que a diferença entre ambientes.
    - **Pastas:** common (logs, chaves, rede), research (dados anonimizados), clinical-ai (dados identificados, políticas mais restritivas), nonproduction, sandbox.
    - **Projetos:** research-data-prod, research-analytics-prod sob research; triage-ai-prod e triage-data-prod sob clinical-ai; equivalentes de desenvolvimento sob nonproduction, sem dados identificados.
    - **Acesso:** parceiro acadêmico com papéis predefinidos apenas nos projetos de research, via grupo; time de IA com papéis nos projetos de clinical-ai, elegíveis para acesso temporário quando envolver dados identificados.
    - **Políticas:** restrição de localização e de compartilhamento por domínio na organização; em clinical-ai, políticas adicionais e perímetro de serviço (Aula 05).
    - **Registro:** Data Access habilitado em clinical-ai e no Cloud Storage de research (no BigQuery já vem ativo).
    - **Sensibilidade:** acrescentar o isolamento do ambiente não produtivo (peso 2; nota 3 para A e B) e a simplicidade de operação (peso 1; nota 3 para A e 2 para B) reduz a vantagem de B sobre A de 5 para 4 pontos e não muda a escolha.
    - **Trade-off aceito e risco residual:** com pastas por política, a separação entre produção e não produção depende da pasta nonproduction e da disciplina de não levar dados identificados para ela; o residual é tratado com restrição organizacional e verificação periódica dos datasets de não produção. A "anonimização" dos dados de pesquisa precisa ser confirmada pelo encarregado de dados — se for apenas pseudonimização, research passa a exigir as mesmas políticas de clinical-ai.
    - **O que mudaria a decisão:** se os dois workloads tivessem a mesma classificação de dados, as pastas por ambiente do blueprint (A) seriam a escolha natural; se o parceiro acadêmico exigisse organização própria, a fronteira passaria a ser entre organizações, com compartilhamento controlado.
    - **E depois:** esta hierarquia é o plano inicial. No [Módulo 11 — Aula 10](../11-hybrid-multicloud/10-responsibility-sovereignty-lockin.md#exemplo-empresarial), a análise de transferência internacional e a forma de entrega do modelo levam a triagem para o Azure; a pasta clinical-ai deixa de ser criada, e o Google Cloud fica só com a pesquisa.

    **Erros comuns:**

    - Copiar as pastas por ambiente do blueprint sem perguntar onde a política muda.
    - Conceder papel ao parceiro em pasta que contém os dois workloads.
    - Levar dados identificados para projetos de não produção.

## Pontos-chave

- O pilar de segurança do Google Cloud tem sete princípios e oito áreas de foco.
- Organização, pastas e projetos: tudo herda de cima para baixo.
- A organização nasce da Cloud Identity ou do Workspace — identidade primeiro.
- O enterprise foundations blueprint é a referência de fundação, como código.
- Concessões no alto da hierarquia valem em tudo abaixo.

## Referências

### Fundamentação principal

- Google Cloud. *Well-Architected Framework: Security, privacy, and compliance pillar*. Revisado em 13/10/2026. <https://docs.cloud.google.com/architecture/framework/security>. *(Lido em 2026-10-23.)*
- Google Cloud. *Resource hierarchy*. Atualizado em 22/10/2026. *(Lido.)*
- Google Cloud. *Enterprise foundations blueprint* — visão geral e decisões principais. *(Lido.)*
- Google Cloud. *Cloud Audit Logs overview*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PL-8, SC-32, AC-6, AU-2, AU-9 e CM-2 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 3, 6 e 8.

### Leitura complementar

- Google Cloud. *Architecture Center*.
- Google Cloud. *Introduction to the Organization Policy Service*.
- Google Cloud. *IAM overview*.

### Aplicação prática

- Desenhe a hierarquia de uma organização fictícia com dois workloads e um ambiente regulado, indicando em cada nível as concessões e as políticas aplicadas, e justifique cada pasta.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
