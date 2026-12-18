---
id: M10-L06
title: "Aula 06 — Equivalências e particularidades entre AWS, Azure e Google Cloud"
public_title: "Módulo 10 — Aula 06 — Equivalências e particularidades entre AWS, Azure e Google Cloud"
description: Um mapa de equivalência entre as três principais nuvens públicas por camada de arquitetura de segurança — hierarquia, guardrails, identidade humana e de workload, rede, chaves, registro e postura — e as particularidades de cada uma que tornam traduções diretas perigosas.
domain: cloud-security
tier: architect
status: published
prerequisites: [M09-L07, M10-L02, M10-L03, M10-L05]
objectives:
  - Mapear mecanismos equivalentes por camada nas três nuvens.
  - Identificar particularidades que mudam o comportamento de um controle "equivalente".
  - Escrever requisitos agnósticos de provedor e suas realizações por nuvem.
  - Decidir a abordagem de postura e detecção em ambientes com mais de uma nuvem.
minutes: 60
sources: [AWS-ORG-SCP, AWS-IAM-POLICY-EVALUATION, AWS-KMS, AWS-CLOUDTRAIL-ORG-TRAIL, AZURE-RBAC-OVERVIEW, AZURE-DENY-ASSIGNMENTS, AZURE-LZ-MANAGEMENT-GROUPS, AZURE-POLICY-EFFECTS, AZURE-POLICY-DENYACTION, GCP-IAM-OVERVIEW, GCP-RESOURCE-HIERARCHY, GCP-AUDIT-LOGS, NIST-SP800-53, CIS-CONTROLS-V8-1, AWS-S3-SSE-KMS, AWS-RDS-ENCRYPTION, GCP-STORAGE-CMEK, GCP-BQ-CMEK, GCP-BQ-COLUMN-ENCRYPTION, AZURE-STORAGE-CMK]
further_reading: [MS-DEFENDER-FOR-CLOUD, GCP-SCC-OVERVIEW, AWS-SECURITY-HUB-GA-2025, CSA-GUIDANCE-V5]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 06 — Equivalências e particularidades entre AWS, Azure e Google Cloud { #equivalencias-e-particularidades-entre-aws-azure-e-google-cloud }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">60 min · ID técnico: M10-L06</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Tabelas de equivalência entre nuvens são úteis e perigosas. Úteis porque as três implementam as mesmas camadas — hierarquia, guardrails, identidade, rede, chaves, registro e postura. Perigosas porque mecanismos com nomes parecidos se comportam de forma diferente: uma SCP não afeta a conta de gerenciamento, o RBAC do Azure é aditivo e herda pela mesma hierarquia das políticas, uma permissão concedida no alto da hierarquia do Google Cloud não pode ser retirada embaixo. Esta aula entrega o mapa e as armadilhas, e mostra como escrever requisitos agnósticos com realizações por provedor.

**Pré-requisitos:** [AWS SRA e integração](../09-aws/07-sra-onprem-integration.md), [Entra ID e identidade híbrida](02-entra-id-hybrid-identity.md), [Defender for Cloud, Azure Policy e Arc](03-defender-policy-arc.md) e [Google Cloud IAM, Organization Policy e SCC](05-gcp-iam-orgpolicy-scc.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Mapear mecanismos equivalentes por camada nas três nuvens.
- Identificar particularidades que mudam o comportamento de um controle "equivalente".
- Escrever requisitos agnósticos de provedor e suas realizações por nuvem.
- Decidir a abordagem de postura e detecção em ambientes com mais de uma nuvem.

## Conceito

### O mapa por camada

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l06-hierarchies.mmd"
```

<figcaption>Figura 1 — Hierarquias comparadas: organização, OUs e contas na AWS; tenant, management groups, assinaturas e grupos de recursos no Azure; organização, pastas e projetos no Google Cloud. Em todas, o que é aplicado em cima é herdado embaixo.</figcaption>
</figure>

| Camada | AWS | Azure | Google Cloud |
|:---|:---|:---|:---|
| Unidade de isolamento | Conta | Assinatura | Projeto |
| Agrupamento | OUs | Management groups | Pastas |
| Guardrails de permissão e de configuração | SCPs e RCPs (limitam permissões); AWS Config e controles proativos e detectivos do Control Tower (avaliam configuração) | Azure Policy | Organization Policy |
| Autorização | Políticas IAM (identidade e recurso) | Azure RBAC (atribuições de função) | IAM (políticas de permissão) |
| Negação e limites | Negação explícita; permissions boundaries; SCPs e RCPs | Escopo mínimo das atribuições; deny assignments só criados pelo Azure (por exemplo, por deployment stacks) | Políticas de negação; principal access boundary |
| Identidade humana | IAM Identity Center federado | Microsoft Entra ID | Cloud Identity federada; workforce identity pools |
| Identidade de workload | Papéis IAM; Roles Anywhere fora da AWS | Identidades gerenciadas; federação de workload | Contas de serviço anexadas; Workload Identity Federation |
| Acesso privilegiado temporário | Permission sets com sessões curtas; soluções de elevação | PIM | Privileged Access Manager |
| Rede | VPC, security groups, NACLs, Transit Gateway | VNet, NSG, Azure Firewall, hub | VPC global, regras de firewall, Shared VPC |
| Perímetro de dados | SCPs, RCPs, políticas de endpoint | Políticas e endpoints privados | VPC Service Controls |
| Chaves e segredos | KMS, Secrets Manager | Key Vault | Cloud KMS, Secret Manager |
| Registro de atividade | CloudTrail (trilha da organização) | Logs de atividade e diagnóstico | Cloud Audit Logs |
| Postura e ameaças | Security Hub (CSPM), GuardDuty, Inspector, Macie | Defender for Cloud | Security Command Center |
| Referência de fundação | AWS SRA, Control Tower | Azure Landing Zones | Enterprise foundations blueprint |

## Fundamentos técnicos

### Particularidades que mudam o comportamento

| Particularidade | Consequência |
|:---|:---|
| **AWS:** SCPs não afetam a conta de gerenciamento nem service-linked roles | A conta de gerenciamento precisa de proteção própria; não hospede workloads nela |
| **AWS:** na mesma conta, identidade e recurso formam **união**; entre contas, as **duas** precisam permitir | Uma política de bucket ampla concede acesso mesmo sem política de identidade |
| **AWS:** política de chave KMS é o controle principal da chave; IAM só vale se ela permitir | Revisar quem usa a chave exige ler a política de chave; quem lê o dado depende do serviço (tabela abaixo) |
| **Azure:** RBAC é **aditivo** e herda pela mesma hierarquia das políticas | Um Contributor em management group alcança todas as assinaturas abaixo; Reader abaixo não restringe |
| **Azure:** deny assignments bloqueiam ações mesmo com papel concedido, mas o cliente **não os cria diretamente** — são criados e gerenciados pelo Azure, e o caminho disponível são as configurações de negação de deployment stacks | Na prática, não há no Azure um equivalente geral da política de negação do Google Cloud ou da negação explícita da AWS à disposição do cliente: o limite vem do escopo mínimo das atribuições, de PIM e, para configuração, do Azure Policy |
| **Azure:** Azure Policy controla configuração, não acesso | Uma política `deny` não impede leitura de dados por quem tem papel; e `denyAction` só bloqueia **exclusão** (`DELETE`), não alteração |
| **Google Cloud:** política de permissão efetiva é a **união** com os ancestrais | Papel concedido em pasta não pode ser retirado no projeto por outra política de permissão — só por negação ou remoção |
| **Google Cloud:** papéis básicos são muito amplos | Writer — ou o legado Editor — equivale, na prática, a acesso de escrita amplo ao projeto |
| **Google Cloud:** Data Access desabilitado por padrão (exceto BigQuery) | Sem habilitar, não há registro de leitura de dados na maioria dos serviços |
| **Todas:** guardrails de **configuração** normalmente não corrigem o que já existe; guardrails de **permissão** (SCPs e RCPs, políticas de negação) valem para toda requisição a partir da aplicação, mas também não alteram recursos | Recursos existentes precisam de inventário e correção; guardrails de permissão precisam de teste antes, porque podem interromper o que já funciona |

### Chaves: mesma função, autorização diferente

KMS, Key Vault e Cloud KMS ocupam a mesma linha do mapa porque **cumprem a mesma função**: guardar chaves e controlar o uso delas. Isso não diz **quem é conferido na chave** quando alguém lê um dado. A resposta muda por serviço, inclusive dentro do mesmo provedor:

| Serviço e configuração | Quem usa a chave | Quem só tem permissão no dado consegue ler? |
|:---|:---|:---|
| Amazon S3 com SSE-KMS | Quem baixa o objeto precisa de `kms:Decrypt` | Não |
| Amazon RDS com chave do cliente | O serviço, de forma transparente | Sim, com um usuário do banco |
| Cloud Storage e BigQuery com CMEK | A conta de serviço do produto | Sim |
| BigQuery com cifragem de coluna e chave no Cloud KMS | Quem consulta precisa de permissão na chave | Não: vê o texto cifrado |
| Azure Storage com chave do cliente | A identidade gerenciada da conta de armazenamento | Sim |

- **A tabela não vale para o provedor inteiro.** Ela cobre só esses serviços e configurações. Para qualquer outro, procure na documentação quem recebe a permissão na chave.
- **Desativar a chave também difere:** no Azure Storage, as leituras passam a falhar para todos; no RDS, a instância para. Compare o efeito antes de usar a chave como corte.
- **Requisito agnóstico:** "leitura de dado Restrito exige autorização do leitor na chave" só pode ser realizado onde a tabela diz "Não", ou cifrando na aplicação.

### Requisitos agnósticos, realizações por provedor

A técnica do Módulo 2 — Aula 03 — conceitual, lógico, físico — evita que a arquitetura fique presa a nomes de serviços. Exemplo:

| Requisito lógico | AWS | Azure | Google Cloud |
|:---|:---|:---|:---|
| Ninguém fora da plataforma desliga o registro de atividade | Trilha da organização (contas-membro não a alteram) e SCP para a conta administradora delegada e as trilhas locais, exceto papel de plataforma; conta de gerenciamento com acesso restrito (Módulo 9 — Aula 02) | RBAC mínimo sobre configurações de diagnóstico e workspace; Azure Policy `deployIfNotExists` para restaurar a configuração e `denyAction` contra a exclusão | Política de negação na organização para alterar sinks, exceto grupo de plataforma |
| Workloads sem credenciais de longa duração | Papéis; SCP negando criação de chaves de acesso | Identidades gerenciadas; política sobre segredos de aplicação | Contas anexadas; restrição de criação de chaves |
| Dados apenas em regiões aprovadas | SCP com condição de região | Azure Policy `deny` de localização | Organization Policy de localização de recursos |
| Acesso privilegiado só sob demanda | Permission sets elegíveis com aprovação (solução de elevação) | PIM | Privileged Access Manager |

O requisito é o que o auditor verifica; a realização é o que cada equipe implementa — e testa.

### Postura e detecção com mais de uma nuvem

Três abordagens aparecem na prática:

1. **Ferramentas nativas de cada nuvem, consolidadas no SIEM** — máxima profundidade por nuvem; o SOC lida com formatos diferentes (padrões como OCSF ajudam).
2. **Ferramenta de um provedor cobrindo os outros** — por exemplo, o Defender for Cloud com conectores para AWS e Google Cloud, ou o Security Command Center com conectores no nível Enterprise (em descontinuação).
3. **CNAPP de terceiro** — visão única independente de provedor; mais um contrato e mais uma integração.

## Exemplo empresarial

!!! example "Aurora Pagamentos — AWS e Azure ao mesmo tempo"

    A Aurora tem pagamentos na AWS (Módulo 9) e o Microsoft 365 e algumas aplicações internas no Azure. O auditor pediu "evidência de que ninguém fora da equipe de segurança pode desligar os logs em nenhuma nuvem".

    A arquiteta escreveu o requisito lógico uma vez, com duas realizações (SCP na AWS; `denyAction` e RBAC no Azure) e dois testes executados trimestralmente — e descobriu que, no Azure, três pessoas de um time de aplicação tinham Owner herdado de um management group, o que lhes permitia alterar configurações de diagnóstico. Mover a atribuição para a assinatura do time, com PIM, não bastava: Owner na assinatura continua podendo alterar e excluir configurações de diagnóstico. A correção completa foi dar ao time um papel personalizado sem as ações `Microsoft.Insights/diagnosticSettings/*`, manter `Owner` só com a plataforma, via PIM, e combinar `denyAction` contra a exclusão com `deployIfNotExists` para restaurar alterações — com o residual declarado de que a alteração por quem tem a permissão só é revertida depois.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Requisitos | Escritos com nomes de serviços de uma nuvem | Lógicos, com realização e teste por provedor |
| Tradução | "O equivalente do X é o Y" | Equivalência mais as particularidades que mudam o comportamento |
| Postura multicloud | Um console por nuvem sem consolidação | Abordagem escolhida pelo SOC, com formato comum |
| Revisão | Por especialista de cada nuvem, isoladamente | Mesma checklist lógica para todas as nuvens |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, usados como linguagem comum entre os provedores:

| Controle ou padrão | Objetivo na arquitetura multicloud | Referência |
|:---|:---|:---|
| Arquitetura de segurança | Requisitos lógicos com realização por provedor, desvios registrados | SP 800-53: PL-8 (Security and Privacy Architectures) |
| Princípios de engenharia | Equivalência acompanhada das particularidades que mudam o comportamento | SP 800-53: SA-8 (Security and Privacy Engineering Principles) |
| Avaliação de controles | Cada realização testada, não só documentada | SP 800-53: CA-2 (Control Assessments) |
| Monitoração contínua | Postura e detecção consolidadas em uma abordagem operada pelo SOC | SP 800-53: CA-7 (Continuous Monitoring) |
| Proteção dos registros | O mesmo requisito de proteção de logs realizado em cada nuvem | SP 800-53: AU-9 (Protection of Audit Information) |
| Configuração segura e logs | Baselines e gestão de logs por provedor | CIS v8.1: Controles 4 (Secure Configuration of Enterprise Assets and Software) e 8 (Audit Log Management) |
| Referência neutra de provedor | Orientação de segurança em nuvem independente de fornecedor | CSA, *Security Guidance* v5 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o mesmo método vale para o datacenter — o requisito lógico "ninguém desliga o registro" também tem realização no SIEM e nos servidores.
- **Cloud:** o mapa ajuda times que operam uma nuvem a revisar outra sem copiar mecanismos.
- **Híbrido e multicloud:** o Módulo 11 aplica esse mapa a conectividade, identidade, logs, chaves e inventário entre ambientes.

## Como especificar e implementar

- "Requisitos de segurança de nuvem são escritos em linguagem lógica; cada provedor tem realização documentada e teste."
- "Revisões de arquitetura usam a mesma checklist lógica em todas as nuvens, com anexos por provedor."
- "A abordagem de postura e detecção multicloud é decidida em ADR, com critério de uso pelo SOC."

## Trade-offs, limitações e antipadrões

- **Trade-off:** requisitos lógicos dão consistência e exigem esforço de tradução e teste por provedor.
- **Limitação:** as nuvens evoluem; o mapa precisa de revisão periódica e datas de verificação.
- **Antipadrão — "é igual à AWS"** aplicado ao RBAC do Azure ou ao IAM do Google Cloud.
- **Antipadrão — copiar o critério de aceite da chave** de um serviço para outro, sem conferir quem decifra.
- **Antipadrão — ferramenta multicloud que ninguém opera.**
- **Antipadrão — menor denominador comum** que ignora controles fortes de uma nuvem só porque a outra não tem.

## Como validar

- Escolher três requisitos lógicos e executar o teste em cada nuvem.
- Verificar herança de acesso a partir do topo de cada hierarquia (organização, management group, organização Google).
- Com uma identidade que lê o dado e não tem permissão na chave, tentar a leitura em cada serviço e registrar o resultado.
- Conferir se o registro de acesso a dados está habilitado onde a classificação exige, em cada nuvem.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Todo requisito lógico tem realização e teste por provedor | Matriz requisito × provedor com o resultado do último teste |
| Nenhuma concessão ampla no topo de cada hierarquia fora da plataforma | Lista de concessões em organização, management groups e pastas superiores |
| Registro de acesso a dados ativo nos dados classificados de cada nuvem | Configuração de eventos de dados, diagnóstico e *Data Access* por provedor |
| Decisão de postura multicloud registrada e operada | ADR e evidência de achados tratados pelo SOC |

## Como apresentar e justificar

- **Para a diretoria:** "Temos uma regra e três formas de cumpri-la — e testamos as três."
- **Para os times:** "Vocês continuam usando os recursos de cada nuvem; o requisito é o mesmo."
- **Para o auditor:** "Requisito lógico, realização por provedor e evidência de teste para cada um."

## Checklist de revisão arquitetural

- [ ] Requisitos lógicos com realização por provedor.
- [ ] Particularidades de cada nuvem consideradas.
- [ ] Herança de acesso revisada a partir do topo.
- [ ] Registro de acesso a dados conforme classificação.
- [ ] Abordagem de postura multicloud decidida em ADR.

## Questões de compreensão

**1.** Por que "Azure Policy é o equivalente das SCPs" é uma tradução incompleta?

??? success "Resposta comentada"

    Porque SCPs limitam permissões de principais (o que podem fazer), enquanto Azure Policy controla configurações de recursos. O Azure tem deny assignments, mas o cliente não os cria diretamente — eles vêm do próprio Azure, por exemplo de deployment stacks —; na prática, a combinação de escopo mínimo no RBAC, PIM e Azure Policy cumpre o papel que, na AWS, é dividido entre SCPs, Config e políticas IAM.

**2.** Em qual nuvem uma concessão no alto da hierarquia não pode ser retirada por uma política de permissão mais abaixo, e o que usar?

??? success "Resposta comentada"

    No Google Cloud, onde a política efetiva é a união com os ancestrais. Usa-se política de negação ou a remoção da concessão original. O RBAC do Azure também é aditivo, mas lá o cliente não cria deny assignments: o remédio é remover ou reescopar a atribuição, com PIM para o acesso que continuar necessário.

**3.** O que é um requisito agnóstico de provedor?

??? success "Resposta comentada"

    Um requisito escrito em termos lógicos — o que deve ser verdade — com realizações e testes documentados para cada provedor, em vez de nomes de serviços de uma nuvem.

## Exercício de tomada de decisão

!!! question "Cenário: postura multicloud da Lumen"

    A Lumen tem o portal do paciente e o prontuário no Azure, onde está a maior parte do ambiente, e um projeto de pesquisa no Google Cloud. O SOC é terceirizado, opera um SIEM único e já recebe os alertas do Defender for Cloud do Azure. Avalie: **A — ferramentas nativas de cada nuvem consolidadas no SIEM**, **B — Defender for Cloud cobrindo o Google Cloud por conector** e **C — CNAPP de terceiro**, com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), e recomende uma.

**Objetivos avaliados:** Decidir a abordagem de postura e detecção em ambientes com mais de uma nuvem; reconhecer os limites de um controle "equivalente".

**Entrega esperada:** Matriz ponderada preenchida, recomendação e a lista do que precisa de complemento no Google Cloud, em até uma página.

**Critérios de avaliação:**

- A recomendação parte de quem vai operar a ferramenta.
- A diferença de profundidade de cobertura entre as nuvens está declarada.
- Postura e registro de atividade aparecem como capacidades distintas.

??? success "Resolução de referência"

    | Critério | Peso | A — Nativas + SIEM | B — Defender com conector | C — CNAPP de terceiro |
    |:---|:---|:---|:---|:---|
    | Uso efetivo pelo SOC terceirizado | 3 | 2 | 3 | 2 |
    | Profundidade de cobertura por nuvem | 2 | 3 | 2 | 2 |
    | Custo e número de contratos | 2 | 2 | 3 | 1 |
    | Esforço de integração | 1 | 1 | 3 | 2 |
    | **Total ponderado** | | **17** | **22** | **14** |

    - **Pesos:** uma ferramenta que o SOC terceirizado não opera não produz ação (peso 3); profundidade e custo pesam 2; o esforço de integração pesa 1, porque é pontual.
    - **Recomendação: B**, porque a maior parte do ambiente está no Azure e o SOC já recebe os alertas do Defender no SIEM; o projeto do Google Cloud é menor. Complementar com os Cloud Audit Logs do Google Cloud enviados ao SIEM, já que a postura não substitui o registro de atividade.
    - **Trade-off aceito e risco residual:** a cobertura do Google Cloud pelo conector tende a ser menos profunda que a do Security Command Center; detecções específicas do Google Cloud podem faltar. O residual é tratado com os Cloud Audit Logs no SIEM e casos de uso próprios para o projeto de pesquisa, e com a conferência da matriz de suporte do conector.
    - **O que mudaria a decisão:** crescimento do Google Cloud até deixar de ser o ambiente menor, ou uma detecção exigida que o conector não cubra, favoreceriam A; uma terceira nuvem ou a troca do SOC por um que já opere uma CNAPP poderiam favorecer C.

    **Erros comuns:**

    - Supor que um conector cobre a outra nuvem com a mesma profundidade da ferramenta nativa.
    - Comprar uma ferramenta que o SOC contratado não opera.
    - Trocar os logs de auditoria do Google Cloud pelo relatório de postura.

## Pontos-chave

- As três nuvens têm as mesmas camadas com mecanismos diferentes.
- Particularidades — SCPs e conta de gerenciamento, RBAC aditivo, herança por união, quem decifra em cada serviço — mudam o comportamento.
- Escreva requisitos lógicos e documente realização e teste por provedor.
- A abordagem de postura multicloud é decidida pelo uso real do SOC.
- O mapa envelhece: revise com datas de verificação.

## Referências

### Fundamentação principal

- AWS. *Service control policies*; *Policy evaluation logic*; *AWS KMS key policies*. *(Lidos em 2026-10-23.)*
- Microsoft. *What is Azure RBAC?*; *Management groups design area*; *Azure Policy effect basics*. *(Lidos.)* *Understand Azure deny assignments* e *Azure Policy definitions denyAction effect*. *(Lidos em 2026-10-29.)*
- AWS. *Creating a trail for an organization* — permissões das contas-membro. *(Reconferido em 2026-10-29.)*
- Google Cloud. *IAM overview*; *Resource hierarchy*; *Cloud Audit Logs overview*. *(Lidos.)*
- AWS. *Using server-side encryption with AWS KMS keys (SSE-KMS)* e *Encrypting Amazon RDS resources*; Google Cloud. *Customer-managed encryption keys* (Cloud Storage e BigQuery) e *Column-level encryption with Cloud KMS keys*; Microsoft. *Customer-managed keys for Azure Storage encryption*. *(Lidos em 2026-12-16 e 2026-12-17. A verificação foi documental: nenhum serviço foi testado.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PL-8, SA-8, CA-2, CA-7 e AU-9 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 4 e 8.

### Leitura complementar

- Microsoft. *What is Microsoft Defender for Cloud?*
- Google Cloud. *Security Command Center overview*.
- AWS. *AWS Security Hub now generally available*. 2025.
- Cloud Security Alliance. *Security Guidance v5*.

### Aplicação prática

- Escreva cinco requisitos lógicos de segurança de nuvem para sua organização (real ou fictícia), com realização e teste em pelo menos duas nuvens.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — Chaves: serviços com a mesma função diferem em quem é conferido na chave, inclusive dentro do mesmo provedor |
| Última atualização | 2026-12-17 |
