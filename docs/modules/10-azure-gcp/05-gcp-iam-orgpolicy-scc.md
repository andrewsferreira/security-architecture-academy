---
id: M10-L05
title: "Aula 05 — Google Cloud IAM, Organization Policy e Security Command Center"
public_title: "Módulo 10 — Aula 05 — Google Cloud IAM, Organization Policy e Security Command Center"
description: Controle de acesso e governança no Google Cloud — principais e papéis do IAM, políticas de permissão, de negação e de principal access boundary, contas de serviço sem chaves, Organization Policy como controle do que pode ser configurado, VPC Service Controls contra exfiltração e Security Command Center para postura e ameaças.
domain: cloud-security
tier: professional
status: published
prerequisites: [M10-L04, M06-L07]
objectives:
  - Distinguir políticas de permissão, de negação e de principal access boundary e usá-las em conjunto.
  - Projetar o uso de contas de serviço sem chaves, com impersonação limitada.
  - Separar o que é controle de quem (IAM) do que é controle do quê (Organization Policy).
  - Usar VPC Service Controls e Security Command Center como camadas de proteção de dados e de detecção.
minutes: 75
sources: [GCP-IAM-OVERVIEW, GCP-SA-BEST-PRACTICES, GCP-ORG-POLICY, GCP-VPC-SC, GCP-SCC-OVERVIEW, GCP-AUDIT-LOGS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [GCP-WORKLOAD-IDENTITY-FED, GCP-ENTERPRISE-FOUNDATIONS, AWS-DATA-PERIMETER]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 05 — Google Cloud IAM, Organization Policy e Security Command Center { #google-cloud-iam-organization-policy-e-security-command-center }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M10-L05</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O Google Cloud separa com clareza duas perguntas: **quem pode fazer o quê** — respondida pelo IAM — e **o que pode ser configurado** — respondida pela Organization Policy. Sobre elas vêm duas camadas de contexto e detecção: o **VPC Service Controls**, que cria perímetros em torno de serviços gerenciados para reduzir exfiltração, e o **Security Command Center**, que detecta vulnerabilidades, configurações inadequadas e ameaças. Esta aula mostra como essas camadas se combinam e onde cada uma é aplicada na hierarquia.

**Pré-requisitos:** [Hierarquia de recursos do Google Cloud](04-gcp-framework-hierarchy.md) e [Workload identity federation](../06-iam/07-workload-identity-federation.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Distinguir políticas de permissão, de negação e de principal access boundary e usá-las em conjunto.
- Projetar o uso de contas de serviço sem chaves, com impersonação limitada.
- Separar o que é controle de quem (IAM) do que é controle do quê (Organization Policy).
- Usar VPC Service Controls e Security Command Center como camadas de proteção de dados e de detecção.

## Conceito

### IAM: principais, papéis e políticas

**Principais** são identidades autenticadas: para pessoas, contas Google, grupos e identidades federadas em *workforce identity pools*; para workloads, **contas de serviço** e identidades federadas em *workload identity pools*. **Não se concedem permissões diretamente** a principais: concedem-se **papéis**.

| Tipo de papel | Característica | Uso |
|:---|:---|:---|
| **Básicos** — Admin, Writer e Reader; os legados Owner, Editor e Viewer continuam existindo | Muito permissivos | A documentação recomenda não concedê-los em produção, salvo sem alternativa |
| **Predefinidos** | Mantidos pelo Google por serviço e tarefa | Padrão |
| **Personalizados** | Montados com as permissões escolhidas | Quando nenhum predefinido serve; maior custo de manutenção |

Três tipos de política atuam em conjunto:

- **Políticas de permissão** (*allow*) — anexadas a recursos, com vínculos entre principais e papéis; a política efetiva é a **união** da política do recurso com as dos ancestrais.
- **Políticas de negação** (*deny*) — impedem principais de usar permissões **mesmo que um papel as conceda**.
- **Políticas de principal access boundary (PAB)** — definem quais recursos um principal é **elegível** a acessar; fora deles, não há acesso, mesmo com papel concedido.

**Condições** do IAM acrescentam controle por atributos (recurso, horário) às concessões. O **Privileged Access Manager** oferece acesso temporário e auditável. A API do IAM é **eventualmente consistente**: mudanças podem levar tempo para valer.

### Contas de serviço sem chaves

As boas práticas do Google para contas de serviço:

- **Evitar chaves de conta de serviço** sempre que possível — com chaves, não há forma confiável de saber quem usou a chave.
- Usar **contas de serviço anexadas** aos recursos, **Workload Identity Federation for GKE** e **Workload Identity Federation** para workloads externos.
- **Não usar contas de serviço padrão** com o papel Editor, que podem ser concedidos automaticamente; criar uma conta por aplicação e desabilitar as concessões automáticas por restrição organizacional — que, segundo o guia, **não remove** o Editor das contas padrão que já existem: é preciso revisá-las.
- **Limitar a impersonação** de contas mais privilegiadas — embora ela seja mais rastreável do que chaves, porque registra quem agiu como a conta de serviço.
- Aplicar as restrições que **desabilitam a criação e o upload de chaves**; em organizações criadas a partir de 03/05/2024, elas vêm aplicadas por padrão.

### Organization Policy: o quê, não quem

O **Organization Policy Service** oferece controle centralizado e programático sobre **configurações**. Enquanto o IAM decide quem age, a Organization Policy decide **quais configurações são permitidas**, independentemente de quem as faça. Pontos da documentação:

- Restrições **gerenciadas** (do Google), **personalizadas** (da organização) e **legadas** (listas e booleanas).
- Cada política aplica **uma** restrição em uma organização, pasta ou projeto, herdada pelos descendentes, que podem herdar ou sobrescrever conforme as regras.
- **Modo dry-run:** violações são registradas, mas não bloqueadas — para medir impacto.
- A aplicação de novas políticas normalmente **não é retroativa**.
- Exemplos: localização de recursos, restrições a contas de serviço, compartilhamento restrito por domínio, IP externo em VMs, acesso à porta serial.

### VPC Service Controls

Os **perímetros de serviço** reduzem riscos de exfiltração em serviços gerenciados como Cloud Storage e BigQuery: dentro do perímetro, a comunicação flui; através dele, chamadas aos serviços protegidos são bloqueadas por padrão. **Níveis de acesso** classificam requisições da internet por atributos (IP, dispositivo, geolocalização); **regras de entrada e saída** abrem exceções específicas; o **modo dry-run** observa sem bloquear. O Google recomenda usar **VPC Service Controls e IAM juntos**, como defesa em profundidade.

### Security Command Center

O **Security Command Center (SCC)** detecta configurações inadequadas, recursos expostos, credenciais vazadas e vulnerabilidades; detecta ameaças ativas, como malware e mineração de criptomoedas, inclusive em workloads em containers; acompanha posturas e conformidade (NIST, HIPAA, PCI DSS, CIS); e exporta achados para BigQuery e Pub/Sub. Há níveis **Standard**, **Premium** e **Enterprise** — este último **descontinuado**, com encerramento previsto para 21/05/2027 e migração para o Premium. A ativação pode ser por projeto ou pela organização.

## Fundamentos técnicos

### As camadas em conjunto

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l05-gcp-layers.mmd"
```

<figcaption>Figura 1 — Camadas independentes de controle no Google Cloud: principal access boundary, políticas de negação, política de permissão efetiva e perímetro de serviço precisam todos permitir; a Organization Policy restringe configurações; SCC e Cloud Audit Logs observam. A ordem desenhada é didática.</figcaption>
</figure>

| Camada | Pergunta | Onde aplicar |
|:---|:---|:---|
| Política de permissão | Quem tem qual papel neste recurso? | Projeto ou recurso; pastas para delegação |
| Política de negação | Que permissões ninguém (ou quase ninguém) pode usar? | Organização ou pastas |
| Principal access boundary | A quais recursos este principal pode chegar? | Para principais com alto risco (contas de serviço de pipelines, identidades federadas) |
| Organization Policy | Que configurações são proibidas ou obrigatórias? | Organização e pastas |
| VPC Service Controls | De onde e para onde os dados de serviços gerenciados podem fluir? | Projetos com dados sensíveis |
| SCC | Onde a postura falhou e há ameaça? | Organização |

### Guardrails típicos

| Objetivo | Mecanismo |
|:---|:---|
| Dados apenas em regiões aprovadas | Organization Policy de localização de recursos |
| Nenhum compartilhamento com identidades fora da empresa | Organization Policy de compartilhamento restrito por domínio |
| Nenhuma chave de conta de serviço | Organization Policy de criação e upload de chaves |
| Ninguém, exceto a plataforma, altera sinks de logs | Política de negação na organização com exceção para o grupo de plataforma |
| BigQuery de dados de clientes não acessível de fora | Perímetro de VPC Service Controls com regras de entrada explícitas |
| Contas de serviço do pipeline só alcançam projetos do workload | Principal access boundary |

## Exemplo empresarial

!!! example "Meridiana — protegendo o BigQuery de dados de clientes"

    Depois de levar o projeto de analytics para a organização (Aula 04), a Meridiana encontrou: a consultoria com papel Editor; três chaves de conta de serviço em notebooks; um dataset compartilhado com um e-mail pessoal.

    Medidas, em ordem:

    1. **Organization Policy** de compartilhamento restrito por domínio e de criação de chaves, primeiro em dry-run por duas semanas; depois aplicadas.
    2. **Contas de serviço** por pipeline, anexadas aos recursos; notebooks passam a usar a identidade do usuário; chaves revogadas.
    3. **Papéis predefinidos** de BigQuery por grupo; a consultoria perde Editor e recebe papel de leitura em datasets específicos.
    4. **Perímetro de VPC Service Controls** em torno dos projetos de dados, com nível de acesso para a rede corporativa e regra de entrada para o pipeline.
    5. **SCC** ativado na organização; achados enviados ao SIEM.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Papéis | Básicos (Admin, Writer ou os legados Owner e Editor) | Predefinidos por grupo; personalizados quando necessário |
| Contas de serviço | Padrão com Editor e chaves baixadas | Uma por aplicação, anexada, sem chaves |
| Configuração | Revisões manuais | Organization Policy herdada, com dry-run |
| Exfiltração | Confiança no IAM | IAM + VPC Service Controls |
| Postura | Consoles por projeto | SCC na organização integrado ao SIEM |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos do Google Cloud que os implementam:

| Controle ou padrão | Objetivo no acesso e na governança | Referência |
|:---|:---|:---|
| Privilégio mínimo | Papéis predefinidos por grupo, sem papéis básicos em produção; PAB para principais de alto risco | SP 800-53: AC-6 (Least Privilege) |
| Imposição de fluxos | Perímetros de serviço e regras de entrada e saída controlando o fluxo de dados | SP 800-53: AC-4 (Information Flow Enforcement) |
| Proteção de fronteira | Perímetro em torno dos serviços gerenciados com dados sensíveis | SP 800-53: SC-7 (Boundary Protection) |
| Sem chaves de longa duração | Contas de serviço anexadas e federação; criação de chaves bloqueada | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators); IA-9 (Service Identification and Authentication) |
| Parâmetros de configuração | Restrições organizacionais herdadas, com dry-run antes de aplicar | SP 800-53: CM-6 (Configuration Settings) |
| Monitoração | SCC na organização e logs de *Policy Denied* analisados | SP 800-53: SI-4 (System Monitoring); CA-7 (Continuous Monitoring) |
| Proteção de dados e gestão de acessos | Dados classificados e concessões revisadas | CIS v8.1: Controles 3 (Data Protection) e 6 (Access Control Management) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** workloads locais que acessam o Google Cloud usam Workload Identity Federation em vez de chaves (Módulo 6 — Aula 07).
- **Cloud:** os perímetros do VPC Service Controls têm paralelo no perímetro de dados da AWS (SCPs, RCPs e políticas de endpoint).
- **Híbrido:** níveis de acesso podem reconhecer a rede corporativa; acessos pela conexão privada precisam ser previstos nas regras do perímetro (Módulo 11).

## Como especificar e implementar

- "Papéis básicos não são concedidos em projetos de produção."
- "Contas de serviço são dedicadas por aplicação e sem chaves; a criação de chaves é bloqueada por Organization Policy, com exceções registradas."
- "Restrições organizacionais de localização e de compartilhamento por domínio são aplicadas na organização após período em dry-run."
- "Projetos com dados confidenciais ficam em perímetro de VPC Service Controls."
- "O Security Command Center é ativado na organização e seus achados são enviados ao SIEM."

## Trade-offs, limitações e antipadrões

- **Trade-off:** perímetros reduzem exfiltração e complicam integrações legítimas, que precisam de regras explícitas.
- **Limitação:** políticas organizacionais normalmente não corrigem o que já existe; é preciso inventariar e corrigir.
- **Limitação:** a consistência eventual do IAM pode atrasar o efeito de revogações — o plano de resposta deve considerar isso.
- **Antipadrão — Editor para "resolver rápido".**
- **Antipadrão — chave de conta de serviço em notebook ou repositório.**
- **Antipadrão — perímetro em modo dry-run para sempre.**

## Como validar

- Listar concessões de papéis básicos e de contas de serviço com chaves.
- Tentar compartilhar um dataset com e-mail externo: deve ser bloqueado.
- Tentar copiar dados de um projeto do perímetro para um projeto fora dele.
- Conferir logs de *Policy Denied* depois dos testes.
- Revisar achados do SCC e seu encaminhamento.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhum papel básico em projetos de produção | Consulta das políticas de permissão por projeto |
| Nenhuma chave de conta de serviço ativa sem exceção registrada | Inventário de chaves comparado ao registro de exceções |
| Compartilhamento com domínio externo bloqueado | Tentativa negada, com o log de *Policy Denied* |
| Cópia para projeto fora do perímetro bloqueada | Tentativa negada pelo VPC Service Controls, com o registro |
| Achados críticos do SCC chegam ao SIEM | Achado de teste com horário de chegada e caso aberto |

## Como apresentar e justificar

- **Para a diretoria:** "Mesmo com credencial válida, os dados de clientes não são copiados, pelos serviços protegidos, para um projeto fora do perímetro sem uma regra de saída aprovada. O perímetro não controla o resultado que uma pessoa autorizada recebe numa consulta: para isso, o acesso ao dado sensível parte de um ambiente controlado, e a saída de resultados é aprovada."
- **Para os times:** "Nada de chaves para guardar; cada pipeline tem a sua identidade."
- **Para o auditor:** "Restrições de localização e de compartilhamento herdadas da organização, com registro de cada tentativa negada."

## Checklist de revisão arquitetural

- [ ] Sem papéis básicos em produção.
- [ ] Contas de serviço dedicadas e sem chaves.
- [ ] Políticas de negação para invariantes.
- [ ] Organization Policy de localização, domínio e chaves.
- [ ] VPC Service Controls em projetos com dados sensíveis.
- [ ] SCC na organização, integrado ao SIEM.

## Questões de compreensão

**1.** Qual a diferença entre uma política de negação e uma política de principal access boundary?

??? success "Resposta comentada"

    A de negação impede que principais usem determinadas permissões, mesmo que papéis as concedam. A de PAB define quais recursos um principal é elegível a acessar; fora deles, o acesso é negado mesmo com papel concedido.

**2.** Por que a Organization Policy não substitui o IAM?

??? success "Resposta comentada"

    Porque controla o quê — quais configurações são permitidas —, não quem pode agir. Um usuário sem permissão continua sem acesso; um com permissão não consegue criar configuração proibida.

**3.** O VPC Service Controls substitui o IAM na proteção do BigQuery?

??? success "Resposta comentada"

    Não. O perímetro acrescenta controle por contexto e contra exfiltração; o IAM continua decidindo quem tem acesso. O Google recomenda usar os dois.

**4.** Por que evitar chaves de conta de serviço?

??? success "Resposta comentada"

    Porque são credenciais de longa duração que podem vazar e, segundo o Google, não há forma confiável de saber quem usou a chave; contas anexadas e federação eliminam o segredo.

## Exercício de tomada de decisão

!!! question "Cenário: parceiro acadêmico da Lumen"

    O parceiro acadêmico da Lumen (Aula 04) precisa executar consultas no BigQuery do projeto research-analytics-prod a partir da rede da universidade, e exportar apenas resultados agregados para um bucket no projeto do próprio parceiro, fora da organização da Lumen. Compare **A — acesso pelo IAM, sem perímetro**, **B — IAM, perímetro de VPC Service Controls com nível de acesso e regra de saída restrita, e visões agregadas** e **C — sem acesso do parceiro: a Lumen executa as consultas e envia os resultados** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e detalhe os controles.

**Objetivos avaliados:** Combinar IAM, Organization Policy e VPC Service Controls; separar o controle de quem acessa do controle de para onde o dado vai.

**Entrega esperada:** Matriz ponderada preenchida e o conjunto de controles (IAM, perímetro, dados e registro), com o risco residual, em até uma página.

**Critérios de avaliação:**

- A solução impede a cópia de dados granulares mesmo por usuário autorizado.
- A regra de saída usa destinos que o serviço aceita, e o limite dessa granularidade aparece como residual.
- As tentativas bloqueadas são registradas e acompanhadas.

??? success "Resolução de referência"

    | Critério | Peso | A — Só IAM | B — IAM, perímetro e visões agregadas | C — Lumen executa e envia |
    |:---|:---|:---|:---|:---|
    | Proteção contra exfiltração de dados granulares | 3 | 1 | 3 | 3 |
    | Autonomia de pesquisa do parceiro | 2 | 3 | 3 | 1 |
    | Esforço operacional da Lumen | 1 | 3 | 2 | 1 |
    | Rastreabilidade | 2 | 2 | 3 | 2 |
    | **Total ponderado** | | **16** | **23** | **16** |

    - **Pesos:** dados de pacientes, ainda que anonimizados, são o ativo do cenário (peso 3); a autonomia do parceiro e a rastreabilidade pesam 2 — a pesquisa depende de consultas iterativas; o esforço pesa 1.
    - **Recomendação: B.**
    - **IAM:** grupo de pesquisadores com papéis predefinidos de leitura e execução de consultas apenas no projeto e nos datasets de research; sem papéis básicos.
    - **Perímetro:** projetos de research em perímetro de VPC Service Controls; **nível de acesso** para a faixa de IP da universidade; **regra de saída** restrita ao projeto do parceiro que contém o bucket de resultados, ao grupo de pesquisadores e aos métodos de escrita do Cloud Storage — regras de saída aceitam projeto, pasta ou organização como destino, não um bucket; por isso o parceiro mantém esse bucket em projeto dedicado.
    - **Organization Policy:** compartilhamento restrito por domínio com exceção registrada para o domínio da universidade, apenas na pasta research.
    - **Dados:** apenas visões agregadas expostas ao grupo; dados granulares em dataset sem acesso do parceiro.
    - **Registro:** Data Access, que já vem ativo no BigQuery, habilitado também no Cloud Storage do projeto; logs de *Policy Denied* monitorados para tentativas fora da regra.
    - **Por que não A e C:** em A, qualquer pesquisador com papel de consulta pode exportar o resultado de qualquer consulta para qualquer destino que o IAM dele alcance; C protege os dados, mas transforma a Lumen em fila de atendimento da pesquisa, o que costuma gerar pressão por um atalho menos controlado.
    - **Sensibilidade:** acrescentar o privilégio mínimo como critério próprio (peso 3; nota 1 para A e 3 para B e C) aumenta a vantagem de B sobre A de 7 para 13 pontos e mantém os 7 pontos sobre C: entre as duas, decide a autonomia do parceiro.
    - **Trade-off aceito e risco residual:** o bucket de destino está fora da organização da Lumen, e a regra de saída alcança todo o projeto do parceiro — se o parceiro criar outros buckets nesse projeto, o perímetro não os distingue; depois que o resultado sai, o controle passa a ser contratual, inclusive a obrigação de manter o projeto dedicado. O residual é limitado pelas visões só agregadas e por uma revisão periódica do que foi exportado (eventos de dados).
    - **O que mudaria a decisão:** se a anonimização não fosse confirmada (pseudonimização apenas), a exportação para fora da organização deixaria de ser aceitável e C, ou um ambiente de pesquisa dentro do perímetro sem saída, passaria a ser a opção.

    **Erros comuns:**

    - Tratar o IAM como proteção contra exfiltração.
    - Supor que a regra de saída pode apontar para um bucket específico.
    - Considerar anonimizado um dado que só foi pseudonimizado.

## Pontos-chave

- IAM decide quem; Organization Policy decide o quê.
- Permissões vêm de papéis; políticas de negação e de PAB limitam o que eles concedem.
- Contas de serviço por aplicação, anexadas e sem chaves.
- VPC Service Controls complementa o IAM contra exfiltração.
- SCC na organização, com achados no SIEM; atenção à descontinuação do nível Enterprise.

## Referências

### Fundamentação principal

- Google Cloud. *IAM overview*. Atualizado em 20/10/2026. <https://docs.cloud.google.com/iam/docs/overview>. *(Lido em 2026-10-23.)*
- Google Cloud. *Best practices for using service accounts securely*. Atualizado em 26/10/2026. *(Lido; chaves, impersonação, contas padrão e restrições por padrão reconferidas em 2026-10-29.)*
- Google Cloud. *Introduction to the Organization Policy Service*. *(Lido.)*
- Google Cloud. *Overview of VPC Service Controls*. *(Lido.)*
- Google Cloud. *Supported products and limitations*, linha do BigQuery: com regra de entrada, o usuário consulta e salva o resultado em arquivo local pelo console. <https://docs.cloud.google.com/vpc-service-controls/docs/supported-products> *(Parcialmente verificada: só a linha do BigQuery, em 2026-12-17. Nenhum serviço foi testado.)*
- Google Cloud. *Security Command Center overview*. *(Lido.)*
- Google Cloud. *Cloud Audit Logs overview*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AC-6, AC-4, SC-7, IA-5(7), IA-9, CM-6, SI-4 e CA-7 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 3 e 6.

### Leitura complementar

- Google Cloud. *Workload Identity Federation*.
- Google Cloud. *Enterprise foundations blueprint*.
- AWS. *Building a Data Perimeter on AWS* — para comparação.

### Aplicação prática

- Para um projeto fictício com dados confidenciais, escreva as concessões de IAM, as políticas de negação, as restrições organizacionais e o perímetro de serviço, com os testes que provam cada um.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — a frase para a diretoria deixa de dizer que o perímetro impede qualquer cópia por quem tem acesso; ela diz o que o perímetro barra e o que ele não controla |
| Última atualização | 2026-12-17 |
