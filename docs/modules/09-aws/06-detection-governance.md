---
id: M09-L06
title: "Aula 06 — Detecção e governança: CloudTrail, Config, GuardDuty, Security Hub, Inspector e Macie"
public_title: "Módulo 9 — Aula 06 — Detecção e governança: CloudTrail, Config, GuardDuty, Security Hub, Inspector e Macie"
description: Como montar a camada de detecção e governança de uma organização AWS — trilha da organização e AWS Config como registro, GuardDuty para ameaças, Inspector para vulnerabilidades, Macie para dados sensíveis, Security Hub CSPM para postura e o Security Hub para correlação — com administração delegada, integração ao SIEM e Security Lake.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L02, M04-L04]
objectives:
  - Distinguir registro, detecção de ameaças, gestão de vulnerabilidades, descoberta de dados e postura.
  - Configurar a trilha da organização e o AWS Config como base de evidência protegida.
  - Organizar GuardDuty, Inspector, Macie e Security Hub com administração delegada.
  - Integrar achados ao SIEM e à resposta, com priorização por exposição.
minutes: 90
sources: [AWS-CLOUDTRAIL-ORG-TRAIL, AWS-CONFIG, AWS-GUARDDUTY, AWS-SECURITY-HUB-CSPM, AWS-SECURITY-HUB-GA-2025, AWS-INSPECTOR, AWS-MACIE, AWS-SECURITY-LAKE, AWS-SRA, MITRE-ATTACK, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-SECURITY-PILLAR, NIST-SP800-61-R3, NIST-SP800-92]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 06 — Detecção e governança: CloudTrail, Config, GuardDuty, Security Hub, Inspector e Macie { #deteccao-e-governanca-cloudtrail-config-guardduty-security-hub-inspector-e-macie }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">90 min · ID técnico: M09-L06</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Em nuvem, quase tudo é chamada de API — o que significa que quase tudo pode ser registrado. O desafio não é falta de dados, e sim organizá-los: garantir que o registro exista em todas as contas e não possa ser apagado por quem é investigado, separar o que é ameaça, vulnerabilidade, dado exposto e configuração fora do padrão, e entregar ao SOC poucos achados priorizados em vez de milhares de alertas. Esta aula monta essa camada com os serviços nativos da AWS, administrados a partir da conta Security Tooling, e mostra como ela se conecta ao SIEM corporativo.

**Pré-requisitos:** [Organizations e landing zones](02-organizations-landing-zones.md) e [Cenários com MITRE ATT&CK](../04-threat-modeling/04-mitre-attack-scenarios.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Distinguir registro, detecção de ameaças, gestão de vulnerabilidades, descoberta de dados e postura.
- Configurar a trilha da organização e o AWS Config como base de evidência protegida.
- Organizar GuardDuty, Inspector, Macie e Security Hub com administração delegada.
- Integrar achados ao SIEM e à resposta, com priorização por exposição.

## Conceito

### Perguntas, funções e serviços

| Pergunta | Função | Serviço |
|:---|:---|:---|
| Quem fez o quê, quando e de onde? | **Registro de atividade** | AWS CloudTrail |
| Como estava configurado, e o que mudou? | **Registro de configuração** | AWS Config |
| Há atividade maliciosa em curso? | **Detecção de ameaças** | Amazon GuardDuty |
| Há vulnerabilidades exploráveis? | **Gestão de vulnerabilidades** | Amazon Inspector |
| Onde estão os dados sensíveis, e estão expostos? | **Descoberta de dados** | Amazon Macie |
| A configuração segue os padrões? | **Postura** | AWS Security Hub CSPM |
| O que importa primeiro? | **Correlação e priorização** | AWS Security Hub |

### Os serviços, segundo a documentação

- **Trilha da organização (CloudTrail):** criada pela conta de gerenciamento ou pelo administrador delegado, registra eventos de todas as contas da organização; contas-membro veem a trilha, mas **não podem alterá-la nem excluí-la**; os logs vão para um bucket central organizado por conta.
- **AWS Config:** registra a configuração dos recursos e seu histórico, avalia regras, agrupa regras em *conformance packs*, permite remediação e consolida dados de várias contas e regiões em agregadores.
- **Amazon GuardDuty:** analisa as **fontes fundamentais** — eventos de gerenciamento do CloudTrail, VPC Flow Logs e logs de DNS — e oferece **planos de proteção** adicionais (entre eles S3, EKS, Runtime Monitoring, Malware Protection, RDS e Lambda); a gestão multi-conta é recomendada via Organizations.
- **Amazon Inspector:** descobre e avalia continuamente instâncias EC2, imagens em repositórios ECR e funções Lambda, e **ajusta a pontuação CVSS** ao ambiente — por exemplo, rebaixando uma vulnerabilidade de rede quando não há caminho a partir da internet.
- **Amazon Macie:** descobre dados sensíveis em S3 com identificadores gerenciados e personalizados, mantém inventário e postura dos buckets e gera achados de dados sensíveis e de política.
- **AWS Security Hub CSPM:** avalia controles contra padrões — AWS Foundational Security Best Practices, CIS, PCI DSS, NIST —, depende do AWS Config para a maioria dos controles e agrega achados em formato ASFF.
- **AWS Security Hub** (o novo serviço, disponível de forma geral desde 02/12/2025): correlaciona sinais de GuardDuty, Inspector, Macie e Security Hub CSPM, identifica **exposições** em tempo quase real, mostra **caminhos de ataque potenciais** e usa o formato **OCSF**.
- **Amazon Security Lake:** data lake de segurança na conta do cliente, que normaliza dados em OCSF e Parquet, coleta nativamente fontes como CloudTrail, VPC Flow Logs, consultas do Route 53 Resolver, logs de auditoria do EKS e achados do Security Hub CSPM, aceita fontes personalizadas e permite consolidar regiões.

## Fundamentos técnicos

### A arquitetura de detecção

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l06-detection.mmd"
```

<figcaption>Figura 1 — Fontes nas contas-membro; trilha da organização e Security Lake na Log Archive; serviços de detecção administrados por delegação na Security Tooling; Security Hub correlacionando e alimentando o SIEM e a automação de resposta.</figcaption>
</figure>

Quatro decisões estruturais:

1. **Proteção do registro.** Trilha da organização com destino na Log Archive, bucket com versionamento e bloqueio de exclusão, cifragem com chave KMS da conta Log Archive e SCP que impede alterações (Aula 02). Quem administra workloads não administra logs.
2. **Habilitação automática.** Serviços de detecção habilitados para **todas as contas e regiões** pelo administrador delegado, inclusive contas novas — uma região esquecida é onde o atacante cria recursos.
3. **Eventos de dados seletivos.** Eventos de gerenciamento cobrem o plano de controle; eventos de dados (por exemplo, leitura de objetos S3) têm custo e volume maiores e devem ser habilitados onde a classificação justifica.
4. **Um ponto de saída para o SOC.** Achados consolidados no Security Hub; logs brutos via Security Lake ou integração do SIEM com o bucket central.

### Priorização: de alertas a exposições

Milhares de achados de postura não ajudam o SOC. Três técnicas reduzem o ruído:

- **Contexto de exposição:** a vulnerabilidade crítica em uma instância sem caminho de rede da internet pesa menos do que uma média em um serviço exposto — o Inspector ajusta a pontuação, e o Security Hub correlaciona sinais em exposições.
- **Classificação do dado:** um bucket público com dados sensíveis (Macie) é mais urgente que um bucket público com arquivos de site.
- **Padrão por ambiente:** controles mais rígidos na produção e no ambiente regulado; em sandbox, só os achados críticos.

### Detecções que todo ambiente AWS deveria ter

| Comportamento | Fonte | Tática ou técnica ATT&CK v20 relacionada |
|:---|:---|:---|
| Uso do usuário root | CloudTrail | T1078.004 — Valid Accounts: Cloud Accounts |
| Login de console sem MFA | CloudTrail | T1078.004 |
| Tentativa de parar a trilha ou desativar detecção | CloudTrail | Tática Defense Impairment (TA0112) |
| Credencial usada de local anômalo | GuardDuty | T1078.004 |
| Criação de usuário IAM ou chave de acesso fora do pipeline | CloudTrail / Config | T1136.003 — Create Account: Cloud Account (Persistence); para a chave de acesso, T1098.001 — Account Manipulation: Additional Cloud Credentials (Persistence, Privilege Escalation) |
| Bucket tornado público | Config / Security Hub CSPM / Macie | Exposição que habilita T1530 — Data from Cloud Storage (Collection) |
| Mudança em política de chave KMS ou novo *grant* | CloudTrail | Sem mapeamento direto; detecção do limite da separação de funções (Aula 05) |
| Instância comunicando com destino malicioso | GuardDuty (DNS e fluxos) | Tática Command and Control |

### Governança contínua

O AWS Config e o Security Hub CSPM transformam a baseline em verificação contínua. A ordem prática: começar pelo padrão de boas práticas do provedor (FSBP), acrescentar o padrão exigido pelo contexto (PCI DSS para o ambiente de cartão, por exemplo), desabilitar controles que não se aplicam **com justificativa registrada**, e tratar desvios como exceções com prazo (Módulo 2 — Aula 04). Lembre que conformidade com um padrão técnico não é conformidade legal.

## Exemplo empresarial

!!! example "Aurora Pagamentos — do GuardDuty em uma região à detecção da organização"

    Antes: GuardDuty em uma região de uma conta, trilha local alterável, nenhum envio ao SIEM.

    Depois, em três ondas:

    1. **Registro:** trilha da organização na Log Archive, com bucket versionado, retenção de um ano em acesso imediato e cinco em arquivamento; AWS Config em todas as contas e regiões com agregador na Security Tooling.
    2. **Detecção:** GuardDuty, Inspector e Security Hub CSPM habilitados pela Security Tooling para todas as contas e regiões; Macie nos buckets do ambiente de cartão e de analytics; padrões FSBP em toda a organização e PCI DSS na OU PCI.
    3. **Operação:** achados do Security Hub enviados ao SIEM corporativo; regras de automação para os oito comportamentos da tabela acima; runbooks para credencial vazada e bucket exposto, testados em simulação.

    O primeiro relatório consolidado encontrou um bucket de exportação de analytics com política pública contendo dados pessoais — fechado em uma hora, com análise dos eventos de dados para verificar acesso.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Trilha | Por conta, alterável pelos administradores | Trilha da organização em conta dedicada, protegida por SCP |
| Cobertura | Algumas contas e regiões | Todas as contas e regiões, inclusive novas, automaticamente |
| Achados | Em consoles separados | Consolidados e correlacionados, enviados ao SIEM |
| Priorização | Por severidade nominal | Por exposição e classificação de dados |
| Postura | Auditoria anual | Avaliação contínua contra padrões, com exceções registradas |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os serviços da AWS que os implementam:

| Controle ou padrão | Objetivo na detecção e governança | Referência |
|:---|:---|:---|
| Registro de eventos | Eventos de gerenciamento de todas as contas e regiões; eventos de dados onde a classificação justifica | SP 800-53: AU-2 (Event Logging) |
| Proteção dos registros | Trilha e logs fora do alcance de quem administra workloads | SP 800-53: AU-9 (Protection of Audit Information) |
| Retenção | Prazos de retenção definidos pelos requisitos aplicáveis | SP 800-53: AU-11 (Audit Record Retention) |
| Revisão e correlação | Achados consolidados e correlacionados com os do IdP e do datacenter no SIEM | SP 800-53: AU-6 (Audit Record Review, Analysis, and Reporting); AU-6(3) (Correlate Audit Record Repositories) |
| Monitoração do sistema | Detecção de ameaças em todas as contas e regiões | SP 800-53: SI-4 (System Monitoring) |
| Vulnerabilidades | Avaliação contínua de instâncias, imagens e funções, priorizada por exposição | SP 800-53: RA-5 (Vulnerability Monitoring and Scanning) |
| Monitoração contínua de controles | Postura avaliada contra padrões, com exceções registradas | SP 800-53: CA-7 (Continuous Monitoring) |
| Tratamento de incidentes | Achado com dono, runbook e resposta testada | SP 800-53: IR-4 (Incident Handling) |
| Logs, vulnerabilidades e defesa de rede | Gestão de logs de auditoria, vulnerabilidades e monitoração | CIS v8.1: Controles 7 (Continuous Vulnerability Management), 8 (Audit Log Management) e 13 (Network Monitoring and Defense) |
| Mapeamento de comportamento adversário | Detecções ligadas a táticas e técnicas, com versão registrada | MITRE ATT&CK v20 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a lógica é a do SIEM corporativo (Módulo 15); os serviços AWS cobrem o que acontece na AWS.
- **Cloud:** Azure (Defender for Cloud, Activity Log) e Google Cloud (Security Command Center, Cloud Audit Logs) têm funções equivalentes (Módulo 10).
- **Híbrido:** o SOC precisa de **uma** visão; o Security Lake e o OCSF ajudam a normalizar; os eventos de identidade (IdP corporativo) e de conectividade (VPN, Direct Connect) precisam ser correlacionados com os da AWS (Módulo 11 — Aula 04).

## Como especificar e implementar

- "Uma trilha da organização registra eventos de gerenciamento de todas as contas e regiões em bucket da conta Log Archive, protegido por SCP, versionamento e bloqueio de exclusão."
- "AWS Config, GuardDuty, Inspector e Security Hub CSPM são habilitados pela conta Security Tooling para todas as contas e regiões, com habilitação automática para contas novas."
- "Macie avalia buckets com dados classificados como confidenciais ou restritos."
- "Achados são enviados ao SIEM corporativo; os comportamentos da lista mínima têm regra e runbook."
- "Controles de padrão desabilitados têm justificativa registrada."

## Trade-offs, limitações e antipadrões

- **Trade-off:** cobertura total tem custo; eventos de dados e Macie devem ser dirigidos pela classificação.
- **Limitação:** serviços nativos cobrem a AWS; ameaças que atravessam IdP, endpoint e datacenter exigem correlação no SIEM.
- **Limitação:** a detecção depende de alguém agir — sem runbook e responsável, achado é só registro.
- **Antipadrão — detecção habilitada só na região "principal".**
- **Antipadrão — logs na mesma conta e sob a mesma administração do workload.**
- **Antipadrão — enviar todos os achados de postura ao SOC sem priorização.**

## Como validar

- Gerar achados de exemplo nos serviços (recurso disponível em vários deles) e acompanhar o caminho até o SIEM.
- Tentar, de uma conta-membro, parar a trilha: deve ser negado e alertado.
- Criar recurso em uma região pouco usada e conferir se aparece no inventário e na detecção.
- Simular credencial usada fora do padrão em ambiente de laboratório e cronometrar detecção e resposta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Toda conta e região tem os serviços de detecção ativos | Relatório do administrador delegado comparado à lista de contas e regiões habilitadas |
| Achado de exemplo chega ao SIEM e abre caso | Achado gerado, com horário de chegada e caso aberto |
| Comportamentos da lista mínima têm regra e runbook | Lista com regra, responsável e data do último teste |
| Trilha não é alterável a partir das contas-membro nem da administradora delegada fora do papel de plataforma | Tentativas negadas, com o evento e o alerta |
| Tempo de detecção e resposta medido | Cronometragem do exercício com credencial simulada |

## Como apresentar e justificar

- **Para a diretoria:** "Hoje sabemos o que acontece em uma conta e uma região. Depois do projeto, em todas — e ninguém que administra sistemas consegue apagar o registro."
- **Para o SOC:** "Vocês recebem achados correlacionados e priorizados, com runbook, em vez de quatro consoles."
- **Para o auditor:** "Trilha protegida, retenção definida, avaliação contínua contra PCI DSS na OU do ambiente de cartão."

## Checklist de revisão arquitetural

- [ ] Trilha da organização protegida na Log Archive.
- [ ] AWS Config com agregador.
- [ ] Serviços de detecção em todas as contas e regiões, com habilitação automática.
- [ ] Macie dirigido pela classificação.
- [ ] Padrões de postura escolhidos e exceções registradas.
- [ ] Integração com SIEM e runbooks testados.

## Questões de compreensão

**1.** Qual a diferença entre o que o GuardDuty e o Security Hub CSPM detectam?

??? success "Resposta comentada"

    O GuardDuty detecta atividade potencialmente maliciosa a partir de eventos, fluxos e DNS. O Security Hub CSPM avalia a configuração dos recursos contra padrões. Um detecta ameaça em curso; o outro, configuração fora do padrão.

**2.** Por que a trilha deve estar em uma conta diferente da do workload?

??? success "Resposta comentada"

    Para que quem administra o workload — e um atacante que comprometa essa administração — não consiga alterar ou apagar o registro. Na trilha da organização, contas-membro não podem alterá-la nem excluí-la.

**3.** Como o Inspector ajusta a severidade de uma vulnerabilidade?

??? success "Resposta comentada"

    Considerando o ambiente: por exemplo, uma vulnerabilidade explorável pela rede recebe pontuação menor quando a instância não tem caminho de rede a partir da internet.

**4.** O que o Security Lake acrescenta em relação a mandar logs direto ao SIEM?

??? success "Resposta comentada"

    Normalização em OCSF e Parquet, retenção no bucket do próprio cliente, consolidação de regiões e consumo por vários assinantes em paralelo — útil quando há mais de uma ferramenta consumidora ou requisitos de residência.

## Exercício de tomada de decisão

!!! question "Cenário: ordem de habilitação com orçamento limitado"

    A Meridiana colocou o portal B2B em três contas AWS e tem orçamento para começar a detecção com três ações neste trimestre. Candidatas: (a) trilha da organização protegida; (b) GuardDuty em todas as contas e regiões; (c) Macie em todos os buckets; (d) Security Hub CSPM com FSBP; (e) eventos de dados de S3 em todos os buckets; (f) integração dos achados com o SIEM. O time propôs três pacotes: **A — (a), (b) e (f)**; **B — (a), (d) e (e)**; **C — (b), (c) e (d)**. Compare os pacotes com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende um e justifique a ordem de execução.

**Objetivos avaliados:** Distinguir registro, detecção de ameaças, postura e descoberta de dados; integrar achados ao SIEM e à resposta.

**Entrega esperada:** Matriz ponderada preenchida, pacote recomendado, ordem de execução justificada e o que fica para o trimestre seguinte, em até uma página.

**Critérios de avaliação:**

- A ordem segue a dependência registrar, detectar e responder, e não só a pontuação.
- A recomendação explica a função de cada ação escolhida.
- O risco residual diz o que deixa de ser visto enquanto postura e descoberta de dados não entram.

??? success "Resolução de referência"

    | Critério | Peso | A — Trilha, GuardDuty e SIEM | B — Trilha, postura e eventos de dados | C — GuardDuty, Macie e postura |
    |:---|:---|:---|:---|:---|
    | Capacidade de investigar com registro confiável | 3 | 3 | 3 | 1 |
    | Detecção de ameaça em curso | 3 | 3 | 1 | 3 |
    | Achados chegam a quem responde | 2 | 3 | 1 | 1 |
    | Custo dentro do orçamento do trimestre | 1 | 3 | 1 | 1 |
    | **Total ponderado** | | **27** | **15** | **15** |

    - **Pesos:** investigar e detectar são as funções que faltam por completo (peso 3); a chegada ao responsável pesa 2, porque sem ela os achados existem mas não geram ação; custo pesa 1, porque o orçamento já limita a três ações. B e C empatam em 15 por motivos opostos: B registra sem detectar; C detecta sem registro confiável nem resposta.
    - **Recomendação: A**, nesta ordem:
        1. **(a) Trilha da organização protegida** — sem registro confiável, nenhuma investigação é possível; custo baixo.
        2. **(b) GuardDuty em todas as contas e regiões** — detecção de ameaças com as fontes fundamentais, sem agentes.
        3. **(f) Integração com o SIEM** — sem isso, os achados não chegam a quem responde.
    - **Conferência por ação:** pontuar as seis ações em separado, com critérios próprios, leva à mesma seleção:

    | Critério | Peso | (a) Trilha | (b) GuardDuty | (c) Macie | (d) Security Hub CSPM | (e) Data events S3 | (f) SIEM |
    |:---|:---|:---|:---|:---|:---|:---|:---|
    | Viabiliza investigação e evidência | 3 | 3 | 2 | 1 | 1 | 2 | 2 |
    | Cobertura de ameaças ativas | 3 | 1 | 3 | 1 | 1 | 1 | 2 |
    | Custo e esforço no trimestre (3 = baixo) | 2 | 3 | 3 | 1 | 3 | 1 | 2 |
    | Faz o achado chegar a quem responde | 2 | 1 | 1 | 1 | 1 | 1 | 3 |
    | Independência de outras ações | 1 | 3 | 3 | 2 | 2 | 2 | 1 |
    | **Total ponderado** | | **23** | **26** | **12** | **16** | **15** | **23** |

    As três maiores notas são (b), (a) e (f), exatamente o pacote A. A matriz escolhe **quais** ações; a **ordem** segue a dependência registrar → detectar → responder: a trilha vem primeiro porque é pré-requisito de qualquer investigação, ainda que o GuardDuty pontue mais.

    - **Trade-off aceito e risco residual:** a postura (d) e a descoberta de dados (c) ficam para o trimestre seguinte; até lá, um bucket exposto por configuração só é percebido se gerar atividade que o GuardDuty detecte ou se alguém o encontrar. Eventos de dados (e) ficam restritos, quando entrarem, aos buckets com dados de clientes.
    - **O que mudaria a decisão:** uma auditoria contratual de configuração já marcada para o trimestre anteciparia (d) no lugar de (f), com o SIEM logo depois; um incidente recente de exposição de dados em bucket anteciparia (c), dirigido aos buckets com dados de clientes.

    **Erros comuns:**

    - Escolher o serviço com mais recursos sem garantir que o achado chegue a quem responde.
    - Habilitar eventos de dados em todos os buckets sem avaliar volume e custo.
    - Tratar achados de postura como detecção de ameaça em curso.

## Pontos-chave

- Registro, ameaças, vulnerabilidades, dados e postura são funções diferentes.
- Trilha da organização em conta dedicada, protegida contra quem é investigado.
- Detecção em todas as contas e regiões, administrada por delegação.
- Priorize por exposição e classificação, não só por severidade.
- Achado sem SIEM, runbook e responsável não é detecção.

## Referências

### Fundamentação principal

- AWS. *Creating a trail for an organization* — CloudTrail User Guide. *(Lido em 2026-10-23.)*
- AWS. *What is AWS Config?* *(Lido.)*
- AWS. *What is Amazon GuardDuty?* *(Lido.)*
- AWS. *What is Amazon Inspector?* *(Lido.)*
- AWS. *What is Amazon Macie?* *(Lido.)*
- AWS. *What is AWS Security Hub CSPM?* *(Lido.)*
- E. Kayabali. *AWS Security Hub now generally available with near real-time analytics and risk prioritization*. AWS News Blog, 02/12/2025. *(Lido.)*
- AWS. *What is Amazon Security Lake?* *(Lido.)*
- AWS. *AWS Security Reference Architecture* — conta Security Tooling. *(Lido.)*
- MITRE. *ATT&CK v20* — TA0112, T1078.004, T1136.003 e T1530 conferidas em 2026-10-28 e 2026-10-29; T1098.001 conferida em 2026-11-04 (revisão independente).
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AU-2, AU-6, AU-6(3), AU-9, AU-11, SI-4, RA-5, CA-7 e IR-4 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 7, 8 e 13.

### Leitura complementar

- AWS. *Security Pillar* — áreas *detection* e *incident response*.
- NIST. *SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management*. 2025.
- NIST. *SP 800-92 — Guide to Computer Security Log Management*. 2006.

### Aplicação prática

- Para um ambiente AWS de laboratório, escreva a lista mínima de detecções com fonte, regra, responsável e runbook, e a política de retenção de logs justificada pelos requisitos aplicáveis.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
