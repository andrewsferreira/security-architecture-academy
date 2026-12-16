---
id: M09-L02
title: "Aula 02 — AWS Organizations, multi-account, landing zones e Control Tower"
public_title: "Módulo 9 — Aula 02 — AWS Organizations, multi-account, landing zones e Control Tower"
description: Por que a conta AWS é a principal fronteira de isolamento, como estruturar uma organização multi-conta com unidades organizacionais inspiradas na AWS Security Reference Architecture, como SCPs e RCPs funcionam como guardrails que limitam — sem conceder — permissões, e o papel da landing zone e do AWS Control Tower.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L01, M05-L01, M03-L07]
objectives:
  - Justificar a conta como fronteira de isolamento e unidade de raio de impacto.
  - Desenhar uma estrutura de OUs com contas de segurança, infraestrutura e workloads.
  - Escrever e testar guardrails com SCPs e RCPs, conhecendo seus limites.
  - Decidir entre AWS Control Tower e uma landing zone construída com Organizations e código.
minutes: 90
sources: [AWS-SRA, AWS-ORG-SCP, AWS-ORG-RCP, AWS-CONTROL-TOWER, AWS-IAM-POLICY-EVALUATION, AWS-CLOUDTRAIL-ORG-TRAIL, AWS-GUARDDUTY-ORG-MEMBERS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-SECURITY-PILLAR, AWS-DATA-PERIMETER]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 02 — AWS Organizations, multi-account, landing zones e Control Tower { #aws-organizations-multi-account-landing-zones-e-control-tower }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">90 min · ID técnico: M09-L02</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Na AWS, a segmentação mais forte não é uma sub-rede: é a **conta**. Recursos, permissões, cotas e trilhas pertencem a uma conta, e o acesso entre contas só existe quando as duas partes permitem. Uma organização bem desenhada usa contas para separar workloads, ambientes e funções de segurança; unidades organizacionais (OUs) para aplicar guardrails em grupo; e uma **landing zone** para que toda conta nova já nasça com identidade, logs, detecção e rede padronizados. Esta aula mostra a estrutura de referência da AWS SRA, o funcionamento e os limites de SCPs e RCPs, e quando usar o AWS Control Tower.

**Pré-requisitos:** [Security Pillar e responsabilidade compartilhada](01-security-pillar-shared-responsibility.md), [Zonas e segmentação](../05-network-security/01-zones-segmentation.md) e [Catálogo de controles e arquitetura de riscos](../03-governance-risk/07-control-catalog-risk-architecture.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Justificar a conta como fronteira de isolamento e unidade de raio de impacto.
- Desenhar uma estrutura de OUs com contas de segurança, infraestrutura e workloads.
- Escrever e testar guardrails com SCPs e RCPs, conhecendo seus limites.
- Decidir entre AWS Control Tower e uma landing zone construída com Organizations e código.

## Conceito

### A conta como fronteira

Uma conta AWS agrupa recursos, identidades, cotas e faturamento. Para a segurança, três propriedades importam:

- **Isolamento por padrão.** Principais de uma conta não acessam recursos de outra sem que a política de identidade, na conta de origem, e a política de recurso ou o papel, na conta de destino, permitam. A AWS documenta que, entre contas, a requisição só é permitida se a avaliação nas duas contas permitir.
- **Raio de impacto.** Uma credencial administrativa comprometida em uma conta de desenvolvimento não alcança a produção se estiverem em contas diferentes sem confiança entre elas.
- **Unidade de governança.** Guardrails, trilhas e serviços de detecção são habilitados e delegados por conta.

Por isso a recomendação recorrente é usar **múltiplas contas** — por workload e por ambiente — em vez de uma conta grande com muitos projetos separados só por tags ou VPCs.

### Organização, OUs e contas especiais

O **AWS Organizations** agrupa contas em uma hierarquia de **OUs** sob uma raiz, com uma **conta de gerenciamento** que cria e administra a organização. A **AWS Security Reference Architecture (SRA)** — que a própria AWS apresenta como referência a adaptar, não como prescrição, e como documento vivo — propõe esta estrutura:

| Unidade | Contas | Função |
|:---|:---|:---|
| Raiz | **Org Management** | Administra a organização e o faturamento; não hospeda workloads |
| **Security OU** | **Security Tooling** | Administradora delegada dos serviços de segurança da organização |
| | **Log Archive** | Recebe e preserva os logs da organização |
| **Infrastructure OU** | **Network** | Conectividade compartilhada, inspeção, DNS |
| | **Shared Services** | Serviços compartilhados, como diretório; administradora delegada do IAM Identity Center |
| **Workloads OU** | **Application** (uma por workload e ambiente) | Workloads de negócio |

Na SRA, a conta Security Tooling é administradora delegada de serviços como CloudTrail, Security Hub e Security Hub CSPM, GuardDuty, Config, Macie, IAM Access Analyzer, Inspector, Detective, Firewall Manager e Audit Manager; o Security Lake fica delegado à Log Archive e o IAM Identity Center à Shared Services. O motivo da **administração delegada** é tirar da conta de gerenciamento — a mais poderosa e menos restringível da organização — o uso cotidiano.

### Guardrails: SCPs e RCPs

Dois tipos de política da organização limitam o que pode acontecer nas contas-membro:

| | **Service control policy (SCP)** | **Resource control policy (RCP)** |
|:---|:---|:---|
| Limita | Principais IAM das contas-membro | Recursos das contas-membro, qualquer que seja o principal — inclusive externos à organização e o usuário root |
| Concede permissões? | **Não** — define o máximo disponível | **Não** — define o máximo disponível |
| Quando usar (orientação da AWS) | Limitar o que principais da organização podem fazer | Restringir o que principais externos podem fazer com recursos da organização |
| Não afeta | Conta de gerenciamento; service-linked roles | Conta de gerenciamento; service-linked roles; chaves KMS gerenciadas pela AWS |
| Alcance | Todos os serviços | Lista de serviços suportados, que a AWS amplia ao longo do tempo (entre eles S3, STS, KMS, SQS, Secrets Manager, DynamoDB, ECR e CloudWatch Logs) — conferir a lista atual antes de contar com a RCP |

As permissões efetivas são a **interseção** do que SCPs e RCPs permitem com o que as políticas de identidade e de recurso concedem. Uma SCP que "permite tudo" não dá acesso a ninguém; um usuário sem política continua sem acesso. Uma **negação explícita** em qualquer delas prevalece.

## Fundamentos técnicos

### Estrutura de referência

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l02-multi-account.mmd"
```

<figcaption>Figura 1 — Estrutura multi-conta inspirada na AWS SRA: conta de gerenciamento sem workloads; Security, Infrastructure, Workloads e Sandbox OUs; guardrails por OU; logs e achados convergindo para a Security OU.</figcaption>
</figure>

Decisões de desenho que aparecem em quase toda organização:

- **Produção e não produção em OUs distintas**, para aplicar guardrails mais restritivos à produção (regiões, serviços, exclusões).
- **Uma OU para ambientes regulados** (por exemplo, o ambiente de dados de cartão), quando os requisitos diferem do restante da produção.
- **Sandbox** sem conectividade com a rede corporativa e sem dados reais, com orçamento e limpeza periódica.
- **Contas de suspensão** (uma OU com SCP que nega tudo) para contas em desativação.

### Guardrails típicos

Uma SCP não substitui permissões bem desenhadas; ela protege **invariantes** que nenhuma conta deve violar. Exemplos comuns:

| Invariante | Mecanismo |
|:---|:---|
| Trilhas não são desligadas nem alteradas fora do papel de plataforma | SCP negando ações do CloudTrail, exceto para um papel de plataforma (ver a nota abaixo) |
| Workloads só em regiões aprovadas | SCP negando ações fora das regiões, com exceção para serviços globais |
| Contas não saem da organização | SCP negando `organizations:LeaveOrganization` |
| Serviços de segurança não são desabilitados | SCP negando desativação de GuardDuty, Config e Security Hub |
| Recursos não são acessados por identidades de fora da organização | RCP com condição sobre a organização do principal (perímetro de dados, Aula 05) |

A **trilha da organização** já tem uma proteção própria: segundo a documentação do CloudTrail, usuários das contas-membro a veem, mas não conseguem excluí-la, ligar ou desligar o registro nem mudar os eventos registrados; só a conta de gerenciamento ou a conta administradora delegada do CloudTrail alteram a trilha. A SCP abaixo cobre o que essa proteção não cobre: a **conta administradora delegada**, que é uma conta-membro e portanto está sujeita a SCPs, e as **trilhas locais** que as contas mantenham. A conta de gerenciamento continua fora do alcance de qualquer SCP.

Exemplo de SCP para proteger as trilhas, com exceção para o papel que as gerencia:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ProtegerTrilhaDaOrganizacao",
      "Effect": "Deny",
      "Action": [
        "cloudtrail:StopLogging",
        "cloudtrail:DeleteTrail",
        "cloudtrail:UpdateTrail",
        "cloudtrail:PutEventSelectors"
      ],
      "Resource": "*",
      "Condition": {
        "ArnNotLike": {
          "aws:PrincipalArn": "arn:aws:iam::*:role/plataforma-seguranca-admin"
        }
      }
    }
  ]
}
```

!!! warning "Teste antes de anexar à raiz"

    A AWS recomenda fortemente não anexar RCPs à raiz da organização sem testar o impacto, começando por contas de teste e subindo pelas OUs. A mesma disciplina vale para SCPs: uma negação mal escrita pode interromper produção em todas as contas.

### Landing zone e AWS Control Tower

Uma **landing zone** é o ambiente multi-conta padronizado em que novas contas são criadas já com: estrutura de OUs, guardrails, acesso federado, trilha da organização, logs centralizados, serviços de detecção e rede base. Pode ser construída com Organizations e infraestrutura como código ou com o **AWS Control Tower**, que, segundo a documentação:

- **orquestra** Organizations, Service Catalog e IAM Identity Center para criar a landing zone;
- oferece **controles** (guardrails) com três comportamentos — **preventivos**, implementados com SCPs, RCPs e políticas declarativas; **detectivos**, com regras do AWS Config; e **proativos**, com hooks do CloudFormation, que avaliam o recurso antes de provisioná-lo — e três categorias de orientação: **mandatory**, **strongly recommended** e **elective**. Sobre os controles mandatory, as páginas da documentação não dizem o mesmo: *Control behavior and guidance* registra que, a partir da versão 4.0 da landing zone, eles deixaram de ser aplicados por padrão; *Mandatory controls* ainda os descreve como aplicados por padrão e lista os que a versão 4.0 deixa de implantar, substitui ou acrescenta (entre eles, controles das trilhas por conta e do bucket da Log Archive). Conferir a versão da landing zone em uso e a lista atual de controles antes de contar com eles;
- oferece o **Account Factory** para provisionar contas padronizadas.

| Critério | Control Tower | Landing zone própria |
|:---|:---|:---|
| Tempo até guardrails mínimos | Curto | Médio a longo |
| Controles prontos | Biblioteca do serviço | Escritos e mantidos pela equipe |
| Flexibilidade | Dentro do modelo do serviço | Total |
| Operação | Atualizações do serviço a acompanhar | Código e pipeline próprios a manter |

### Vending de contas

Toda conta nova deve sair de um **processo** — e não de um clique avulso: solicitação com dono, classificação e ambiente; criação na OU correta; baseline aplicada (logs, detecção, acesso, rede); registro no inventário e no CMDB. Contas criadas fora desse processo viram "nuvem sombra": ficam fora do inventário, dos guardrails e da detecção.

## Exemplo empresarial

!!! example "Aurora Pagamentos — de duas contas para uma organização"

    A Aurora tinha duas contas criadas por projetos diferentes: "producao", com pagamentos e testes juntos, e "analytics". A trilha de auditoria era local e os administradores da conta podiam desligá-la; o GuardDuty estava ativo em uma região de uma das contas.

    A nova estrutura, inspirada na SRA:

    | OU | Contas |
    |:---|:---|
    | Security | security-tooling, log-archive |
    | Infrastructure | network, shared-services |
    | Workloads/PCI | pagamentos-prod |
    | Workloads/Prod | analytics-prod, portal-prod |
    | Workloads/NonProd | pagamentos-hml, portal-dev |
    | Sandbox | sandbox-01..05 |
    | Suspended | contas em desativação |

    Guardrails: proteção da trilha, regiões permitidas (São Paulo para os workloads e uma região nos EUA para recuperação, com exceção para serviços globais), proibição de sair da organização e de desativar serviços de segurança. Na OU PCI, uma SCP adicional nega a criação de gateways de internet fora do padrão de rede. A Aurora escolheu o Control Tower para acelerar a base e complementou com SCPs próprias versionadas em repositório.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Separação | Uma conta com VPCs e tags por projeto | Contas por workload e ambiente, agrupadas em OUs |
| Conta de gerenciamento | Usada para tudo | Sem workloads; serviços delegados à Security Tooling e à Shared Services |
| Guardrails | Inexistentes ou só documentados | SCPs e RCPs versionadas, testadas e aplicadas por OU |
| Novas contas | Criadas manualmente | Vending com baseline automática |
| Logs | Por conta, alteráveis localmente | Trilha da organização em conta dedicada |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, ao lado dos mecanismos da AWS que os implementam:

| Controle ou padrão | Objetivo na estrutura multi-conta | Referência |
|:---|:---|:---|
| Particionamento do sistema | Contas por workload e ambiente como domínios separados, que limitam o raio de impacto | SP 800-53: SC-32 (System Partitioning) |
| Separação de funções | Conta de gerenciamento sem uso cotidiano; serviços de segurança delegados à Security Tooling e logs na Log Archive | SP 800-53: AC-5 (Separation of Duties) |
| Contas privilegiadas | Acesso à conta de gerenciamento e aos papéis de plataforma restrito a poucas pessoas, com MFA | SP 800-53: AC-6(5) (Privileged Accounts) |
| Proteção da informação de auditoria | Trilha da organização e logs centrais que as contas-membro não alteram | SP 800-53: AU-9 (Protection of Audit Information); AU-9(4) (Access by Subset of Privileged Users) |
| Configuração de referência | Baseline de toda conta nova aplicada e mantida por código | SP 800-53: CM-2 (Baseline Configuration); CM-2(2) (Automation Support for Accuracy and Currency) |
| Inventário | Toda conta registrada com dono, classificação e OU | SP 800-53: CM-8 (System Component Inventory) |
| Configuração segura | Guardrails e baseline como configuração segura padrão | CIS v8.1: Controle 4 (Secure Configuration of Enterprise Assets and Software) |
| Gestão de logs de auditoria | Coleta centralizada e retenção dos logs da organização | CIS v8.1: Controle 8 (Audit Log Management) |
| Mecanismos da AWS | Guardrails e landing zone | AWS Organizations (SCPs e RCPs); AWS Control Tower; AWS SRA |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o paralelo é a separação por domínios, florestas ou ambientes físicos — menos granular e mais cara.
- **Cloud:** Azure usa grupos de gerenciamento e assinaturas; Google Cloud, organização, pastas e projetos (Módulo 10 — Aula 06 compara).
- **Híbrido:** a conta Network concentra a conectividade com o datacenter, e a Shared Services a integração com o diretório e o IdP corporativos (Aula 07 e Módulo 11).

## Como especificar e implementar

- "Workloads de produção e de não produção ficam em contas distintas, em OUs distintas."
- "A conta de gerenciamento não hospeda workloads; serviços de segurança são administrados por delegação a partir da conta Security Tooling."
- "Guardrails são SCPs e RCPs versionadas em repositório, com revisão por pares e teste em OU de teste antes da produção."
- "Toda conta é criada pelo processo de vending, com dono, classificação e baseline de segurança."
- "A SCP da organização impede desativar a trilha e os serviços de detecção."

## Trade-offs, limitações e antipadrões

- **Trade-off:** muitas contas aumentam isolamento e clareza de custos, mas exigem automação para baseline, acesso e rede — sem automação, viram dispersão.
- **Limitação:** SCPs não afetam a conta de gerenciamento nem service-linked roles; proteja a conta de gerenciamento com acesso mínimo e MFA, e não dependa de SCP para ela.
- **Limitação:** RCPs só valem para os serviços da lista suportada, que muda com o tempo — confira a lista atual antes de contar com uma RCP.
- **Antipadrão — SCP como substituto de privilégio mínimo.** A SCP é o teto; o piso continua sendo a política de cada papel.
- **Antipadrão — workloads na conta de gerenciamento.**
- **Antipadrão — guardrails aplicados direto na raiz sem teste.**

## Como validar

- Tentar, a partir de um papel administrativo da conta administradora delegada do CloudTrail, alterar a trilha da organização, e, a partir de uma conta de workload, desativar o GuardDuty: as duas ações devem ser negadas, com o evento de negação no CloudTrail. No GuardDuty gerenciado pela organização, a própria relação administrador–membro já impede a conta-membro de suspender ou desabilitar o serviço; a SCP é uma camada adicional, útil sobretudo para Config e Security Hub e para contas ainda fora da administração delegada. Para testar a SCP isoladamente, use uma ação que só ela bloqueia.
- Tentar criar um recurso em região não aprovada.
- Listar contas e conferir se cada uma está na OU correta, com dono e classificação no inventário.
- Conferir que a conta de gerenciamento não tem workloads nem usuários IAM de uso cotidiano.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Guardrails críticos negam a ação proibida | Registro do teste com o evento `AccessDenied` correspondente, por guardrail |
| Toda conta está na OU correta e tem dono | Lista de contas da organização comparada ao inventário |
| Conta de gerenciamento sem workloads e com acesso restrito | Inventário de recursos da conta vazio de workloads; lista de quem pode acessá-la, com MFA |
| Nenhuma conta criada fora do vending no período | Eventos de criação de conta conferidos contra as solicitações aprovadas |
| SCPs e RCPs versionadas e testadas antes de chegar às OUs de produção | Histórico do repositório com revisão e registro do teste na OU de teste |

## Como apresentar e justificar

- **Para a diretoria:** "Separar contas é como separar prédios: um incêndio no laboratório não chega ao cofre."
- **Para os times de produto:** "Vocês recebem contas prontas, com acesso e logs configurados, em horas — e alguns limites que valem para todos."
- **Para o auditor:** "Nenhuma conta-membro consegue desligar ou alterar a trilha da organização — pela proteção do próprio CloudTrail e pelos nossos guardrails; a conta de gerenciamento, que nenhuma SCP alcança, tem acesso restrito e alertas. Aqui estão a política e o teste."

## Checklist de revisão arquitetural

- [ ] Contas separadas por workload e ambiente.
- [ ] Conta de gerenciamento sem workloads e com acesso mínimo.
- [ ] Security Tooling e Log Archive dedicadas.
- [ ] SCPs e RCPs versionadas e testadas em OU de teste.
- [ ] Vending de contas com baseline.
- [ ] OU para contas suspensas.

## Questões de compreensão

**1.** Por que uma SCP que permite todas as ações não concede acesso a ninguém?

??? success "Resposta comentada"

    Porque SCPs só definem o máximo de permissões disponíveis. As permissões efetivas são a interseção das SCPs e RCPs com as políticas de identidade e de recurso; sem uma política que conceda, não há acesso.

**2.** Por que delegar a administração dos serviços de segurança à conta Security Tooling?

??? success "Resposta comentada"

    Para reduzir o uso cotidiano da conta de gerenciamento, que é a mais poderosa da organização e não é afetada por SCPs, e para concentrar a operação de segurança em uma conta com acesso restrito à equipe de segurança.

**3.** Quando usar uma RCP em vez de uma SCP?

??? success "Resposta comentada"

    Quando o objetivo é restringir o que principais externos à organização podem fazer com recursos da organização. A SCP limita principais das contas-membro; a RCP limita recursos, inclusive diante de acessos externos.

**4.** O que torna uma conta criada fora do vending um risco?

??? success "Resposta comentada"

    Ela pode ficar sem trilha, detecção, acesso federado e guardrails da OU correta, e sem dono registrado — uma "nuvem sombra" fora do inventário.

## Exercício de tomada de decisão

!!! question "Cenário: como construir a landing zone da Lumen"

    A Lumen Saúde vai usar a AWS para um workload específico — o portal de laudos para hospitais parceiros — e para o arquivo de longo prazo das imagens de exames; o portal do paciente e o prontuário ficam no Azure (Módulo 10). Tem um time de plataforma de três pessoas, pouca experiência em AWS e prazo de quatro meses para o primeiro workload em produção. Requisitos: logs centralizados e protegidos, guardrails de região, acesso federado com o IdP atual. As alternativas são **A — AWS Control Tower com controles complementares próprios**, **B — landing zone própria com Organizations e infraestrutura como código** e **C — contas avulsas configuradas manualmente**. Compare as três com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Decidir entre AWS Control Tower e uma landing zone própria; desenhar uma estrutura de contas com guardrails, conhecendo seus limites.

**Entrega esperada:** Matriz ponderada preenchida, recomendação e a lista do que precisa ser complementado com controles próprios, em até uma página.

**Critérios de avaliação:**

- Os pesos refletem o prazo de quatro meses e a equipe de três pessoas.
- Os três requisitos declarados — logs protegidos, guardrails de região e acesso federado — aparecem atendidos na opção recomendada.
- O risco residual trata a conta de gerenciamento, que as SCPs não alcançam.

??? success "Resolução de referência"

    | Critério | Peso | A — Control Tower | B — Landing zone própria | C — Contas avulsas |
    |:---|:---|:---|:---|:---|
    | Tempo até guardrails mínimos | 3 | 3 | 2 | 1 |
    | Aderência a requisitos específicos | 2 | 2 | 3 | 1 |
    | Esforço operacional contínuo para três pessoas | 2 | 3 | 1 | 1 |
    | Governança e evidência centralizadas | 3 | 3 | 3 | 1 |
    | **Total ponderado** | | **28** | **23** | **10** |

    - **Pesos:** o prazo de quatro meses e a exigência de logs protegidos e guardrails são as restrições duras (peso 3); a aderência a requisitos específicos e o esforço de uma equipe de três pessoas pesam 2, porque os requisitos declarados são comuns e cabem nos controles do serviço.
    - **Recomendação: A.** Com equipe pequena e prazo curto, a biblioteca de controles e o Account Factory entregam a base mais rápido; requisitos específicos entram como SCPs próprias versionadas. B é razoável para equipes maiores com necessidades que o serviço não cobre. C não atende a governança centralizada. Registrar em ADR, com revisão após o primeiro ano.
    - **Trade-off aceito e risco residual:** a Lumen aceita o modelo do serviço — estrutura de OUs, ciclo de atualização da landing zone e controles com o comportamento que o serviço oferece — e passa a depender de acompanhar essas atualizações. A conta de gerenciamento continua fora do alcance das SCPs; o residual é tratado com acesso restrito, MFA e alerta de uso.
    - **O que mudaria a decisão:** um requisito que o serviço não suporte (por exemplo, uma estrutura de OUs ou de regiões que conflite com a landing zone) ou uma equipe de plataforma maior, já fluente em infraestrutura como código, favoreceriam B.

    **Erros comuns:**

    - Escolher a landing zone própria pela flexibilidade sem contar quem vai mantê-la.
    - Supor que o Control Tower dispensa SCPs próprias e o acompanhamento das versões da landing zone.
    - Tratar contas avulsas endurecidas como equivalentes a uma organização com governança centralizada.

## Pontos-chave

- A conta é a fronteira de isolamento mais forte da AWS; use várias.
- A SRA propõe Security, Infrastructure e Workloads OUs, com Security Tooling e Log Archive dedicadas.
- SCPs e RCPs não concedem permissões: definem o teto, e a negação explícita prevalece.
- SCPs não afetam a conta de gerenciamento — mantenha-a vazia e protegida.
- Landing zone com vending garante que toda conta nasça com a baseline.

## Referências

### Fundamentação principal

- AWS. *AWS Security Reference Architecture* — páginas de boas-vindas, arquitetura e conta Security Tooling. <https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/welcome.html>. *(Lidas em 2026-10-23.)*
- AWS. *Service control policies (SCPs)* — AWS Organizations User Guide. *(Lido.)*
- AWS. *Resource control policies (RCPs)* — AWS Organizations User Guide. *(Lido; lista de serviços e recomendação de teste reconferidas em 2026-10-29.)*
- AWS. *Creating a trail for an organization* — CloudTrail User Guide. *(Lido; permissões das contas-membro reconferidas em 2026-10-29.)*
- AWS. *Understanding the relationship between GuardDuty administrator account and member accounts* — Amazon GuardDuty User Guide. <https://docs.aws.amazon.com/guardduty/latest/ug/administrator_member_relationships.html>. *(Lido em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — controles SC-32, AC-5, AC-6(5), AU-9, AU-9(4), CM-2, CM-2(2) e CM-8 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 4 e 8.
- AWS. *What is AWS Control Tower?*, *Control behavior and guidance* e *Mandatory controls* — AWS Control Tower. *(Lidos; comportamentos e categorias de controles reconferidos em 2026-10-29; as duas páginas sobre controles mandatory e a versão 4.0, em 2026-11-13.)*
- AWS. *Policy evaluation logic* e *Cross-account policy evaluation logic* — IAM User Guide. *(Lidos.)*

### Leitura complementar

- AWS. *Security Pillar — Well-Architected Framework* — área *security foundations*.
- AWS. *Building a Data Perimeter on AWS*. 2023.

### Aplicação prática

- Desenhe a estrutura de OUs e contas de uma organização fictícia com três workloads, um deles regulado, e escreva três SCPs que protejam invariantes, com o teste de cada uma.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
