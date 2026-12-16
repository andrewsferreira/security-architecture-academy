---
id: M10-L02
title: "Aula 02 — Microsoft Entra ID e identidade híbrida"
public_title: "Módulo 10 — Aula 02 — Microsoft Entra ID e identidade híbrida"
description: O Microsoft Entra ID como plano de controle de identidade do Azure e do Microsoft 365 — sincronização com o Active Directory (Cloud Sync e Connect Sync), métodos de autenticação híbrida, acesso condicional como motor de políticas, PIM para acesso privilegiado, Azure RBAC e identidades de workload sem segredos.
domain: cloud-security
tier: professional
status: published
prerequisites: [M06-L05, M06-L06, M10-L01]
objectives:
  - Escolher o modelo de sincronização e de autenticação híbrida, considerando dependências e contingência.
  - Projetar um conjunto base de políticas de acesso condicional alinhado a Zero Trust.
  - Aplicar PIM e o modelo de acesso corporativo aos papéis privilegiados do Entra ID e do Azure.
  - Eliminar segredos de workloads com identidades gerenciadas e federação de identidade de workload.
minutes: 75
sources: [MS-ENTRA-CLOUD-SYNC, MS-ENTRA-HYBRID-AUTHN, MS-ENTRA-CONDITIONAL-ACCESS, MS-ENTRA-PIM, MS-ENTRA-EMERGENCY-ACCESS, MS-AZURE-MANDATORY-MFA, AZURE-RBAC-OVERVIEW, AZURE-DENY-ASSIGNMENTS, MS-ENTRA-CROSS-TENANT-ACCESS, MS-ENTRA-MANAGED-IDENTITIES, MS-ENTRA-WORKLOAD-ID-FED, MS-ENTERPRISE-ACCESS-MODEL, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-63-4, NIST-SP800-207, MS-AD-FOREST-RECOVERY]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M10
---

# Aula 02 — Microsoft Entra ID e identidade híbrida { #microsoft-entra-id-e-identidade-hibrida }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 10 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M10-L02</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    No Azure, o **Microsoft Entra ID** não é apenas o diretório: é o plano de controle de acesso ao Azure, ao Microsoft 365 e a milhares de aplicações SaaS. Em organizações com Active Directory, ele recebe as identidades por sincronização, autentica com diferentes métodos e aplica **acesso condicional** a cada acesso. Esta aula retoma a identidade híbrida do Módulo 6 com foco nas decisões específicas do Entra ID: sincronização, autenticação e contingência, desenho de políticas de acesso condicional, **PIM** para privilégios, **Azure RBAC** e identidades de workload sem segredos.

**Pré-requisitos:** [Identidade híbrida](../06-iam/05-hybrid-identity.md), [Identidades privilegiadas e de máquina](../06-iam/06-privileged-machine-identities.md) e [Azure Landing Zones](01-azure-waf-caf-landing-zones.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher o modelo de sincronização e de autenticação híbrida, considerando dependências e contingência.
- Projetar um conjunto base de políticas de acesso condicional alinhado a Zero Trust.
- Aplicar PIM e o modelo de acesso corporativo aos papéis privilegiados do Entra ID e do Azure.
- Eliminar segredos de workloads com identidades gerenciadas e federação de identidade de workload.

## Conceito

### Sincronização

Duas ferramentas levam identidades do AD ao Entra ID:

- **Microsoft Entra Cloud Sync** — **agentes leves** de provisionamento no ambiente local, com **conexões apenas de saída** e atualização automática; a orquestração acontece **na nuvem**; vários agentes ativos dão alta disponibilidade; lida nativamente com **florestas desconectadas** (fusões e aquisições).
- **Microsoft Entra Connect Sync** — o servidor de sincronização tradicional, instalado on-premises.

A documentação não apresenta o Cloud Sync como substituto direto de toda implantação do Connect Sync: a migração passa por um **guia de decisão**, e quem não atende aos pré-requisitos continua no Connect Sync. Em ambos, o servidor ou agente de sincronização é um **ativo do plano de controle** (Módulo 6 — Aula 06): quem o compromete influencia identidades na nuvem.

### Autenticação híbrida

Os métodos — sincronização de hash de senha (PHS), autenticação de passagem (PTA) e federação — foram comparados no Módulo 6 — Aula 05. A recomendação da Microsoft, lida naquela aula, é **habilitar PHS em qualquer cenário**, como contingência quando o ambiente local falha e para detecção de credenciais vazadas; PTA e federação dependem da disponibilidade do ambiente local. Atenção ao que "contingência" significa aqui: **a passagem de PTA para PHS não é automática**. A documentação diz que é preciso trocar o método de entrada manualmente, pelo Microsoft Entra Connect — por isso o procedimento, quem o executa e o servidor de onde ele parte precisam existir e ser testados com o ambiente local indisponível.

### Acesso condicional

O **acesso condicional** é descrito pela Microsoft como o **motor de políticas de Zero Trust** do Entra ID. Cada política é um "se… então":

- **Sinais:** usuário, grupo ou agente; localização por IP; dispositivo (plataforma, estado, filtros); aplicação; risco em tempo real e calculado (via ID Protection); sessões monitoradas pelo Defender for Cloud Apps.
- **Decisões:** **bloquear** ou **conceder com requisitos** — MFA, **força de autenticação**, dispositivo compatível ou ingressado no Entra híbrido, aplicativo aprovado, política de proteção de app, troca de senha, termos de uso.
- **Momento:** as políticas são aplicadas **após o primeiro fator** de autenticação; não são a primeira linha contra negação de serviço.
- **Licença:** exige Entra ID P1; políticas baseadas em risco exigem ID Protection (P2).

Independentemente das políticas da organização, a Microsoft passou a **exigir MFA** para administrar o Azure: desde outubro de 2024, para operações no portal do Azure, no Entra admin center e no Intune admin center (e, desde fevereiro de 2025, no Microsoft 365 admin center); desde 1º de outubro de 2025, para operações de criação, alteração e exclusão via Azure CLI, Azure PowerShell, aplicativo móvel, ferramentas de IaC e REST API. Identidades de workload — identidades gerenciadas e service principals — não são afetadas; **contas de usuário usadas em automação são**, e a Microsoft orienta migrá-las para identidades de workload. Para o arquiteto, a consequência é dupla: scripts e pipelines que usam contas de usuário quebram, e as contas de emergência também precisam de MFA.

### PIM

O **Privileged Identity Management** oferece ativação de papéis **just-in-time**, com **prazo**, **aprovação**, **MFA na ativação**, **justificativa**, **notificações**, **revisões de acesso** e **histórico de auditoria**, para papéis do Entra ID, papéis de recursos do Azure e associação a grupos (PIM for Groups). Atribuições **elegíveis** dão o mesmo acesso que as permanentes — só que apenas quando ativadas.

### Azure RBAC

O acesso a recursos do Azure é concedido por **atribuições de função**: principal + definição de função + **escopo** (management group, assinatura, grupo de recursos ou recurso). O modelo é **aditivo** — as permissões efetivas são a soma das atribuições —, e uma **deny assignment** aplicável bloqueia a ação mesmo quando uma atribuição a concede. Atenção ao desenho: o cliente **não cria deny assignments diretamente** — elas são criadas e gerenciadas pelo Azure, e o caminho disponível ao cliente são as configurações de negação de uma *deployment stack* (as gerenciadas pelo cliente estavam em *private preview* na data da leitura). Para limitar o que se pode fazer, o instrumento usual continua sendo o escopo mínimo das atribuições e o Azure Policy. Associações a grupos são transitivas.

### Identidades de workload

- **Identidades gerenciadas** eliminam a gestão de credenciais: o código obtém tokens do Entra ID sem segredos, e as credenciais nem ficam acessíveis ao desenvolvedor. **System-assigned** vive e morre com o recurso; **user-assigned** é um recurso independente, compartilhável, recomendado pela Microsoft para serviços Microsoft.
- **Federação de identidade de workload** permite que workloads externos (GitHub Actions, Kubernetes, outras nuvens) troquem tokens próprios por tokens do Entra ID, com correspondência exata de *issuer*, *subject* e *audience* (Módulo 6 — Aula 07).

## Fundamentos técnicos

### A arquitetura

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m10-l02-entra-hybrid.mmd"
```

<figcaption>Figura 1 — Identidade híbrida com Entra ID: AD como fonte, agente de sincronização com conexões de saída, PHS como contingência, acesso condicional decidindo cada acesso, PIM para papéis privilegiados, workloads com identidades gerenciadas ou federação.</figcaption>
</figure>

### Um conjunto base de políticas de acesso condicional

Um desenho comum organiza as políticas por **persona** e começa em modo de relatório antes de aplicar:

| Política | Alvo | Decisão |
|:---|:---|:---|
| Bloquear autenticação legada | Todos | Bloquear |
| MFA para todos | Todos os usuários, todas as aplicações | Conceder com MFA |
| Força de autenticação resistente a phishing para administradores | Papéis privilegiados | Conceder com FIDO2, Windows Hello for Business ou certificado |
| Dispositivo compatível para dados sensíveis | Aplicações classificadas | Conceder com dispositivo compatível |
| Risco de entrada alto | Todos | Bloquear ou exigir MFA forte (P2) |
| Acesso de convidados | Identidades externas | MFA e termos de uso; sessões curtas |
| Exclusão das contas de emergência | Contas *break-glass* | Excluídas das políticas que bloqueiam ou restringem a entrada, por um grupo dedicado; autenticação resistente a phishing própria; alerta crítico em cada uso |

Três cuidados de arquitetura: **toda exclusão é uma exceção registrada**; contas de emergência existem, são monitoradas e testadas (Módulo 6 — Aula 09); e as políticas são versionadas e revisadas como código.

A orientação atual da Microsoft para contas de emergência é mais precisa do que "excluir de tudo": **duas ou mais** contas; autenticação sem senha que atenda à MFA obrigatória — **passkey (FIDO2)**, recomendada, ou **certificado** —, com métodos diferentes dos usados pelos administradores comuns; exclusão **apenas** das políticas que bloqueiam ou restringem a entrada (políticas em modo de relatório não exigem exclusão); alerta de severidade crítica a cada uso; e validação **pelo menos a cada 90 dias** e depois de mudanças na equipe.

### Separação por planos no Entra ID e no Azure

O **modelo de acesso corporativo** da Microsoft (Módulo 6 — Aula 06) separa planos de controle, gestão e dados/workload. No Entra ID e no Azure, isso se traduz em:

| Plano | Exemplos de papéis | Controles |
|:---|:---|:---|
| Controle | Global Administrator, Privileged Role Administrator, Owner no intermediate root | PIM com aprovação, estações de acesso privilegiado, poucas pessoas |
| Gestão | Contributor e Owner em assinaturas de workload; administradores de aplicações | PIM, sessões curtas |
| Dados/workload | Papéis de dados (por exemplo, leitura de blobs) e de aplicação | Atribuição por grupo, revisão periódica |

O PIM impede, por desenho, a remoção da última atribuição ativa de **Global Administrator**, e uma atribuição temporária desse papel não expira se for a última — salvaguardas contra autobloqueio que não substituem as contas de emergência; a própria página do PIM recomenda manter uma conta de emergência com atribuição **ativa permanente** de Global Administrator. A página não descreve a mesma proteção para Privileged Role Administrator.

## Exemplo empresarial

!!! example "Aurora Pagamentos — acesso condicional e PIM"

    A Aurora tinha trocado a federação com servidores locais ([Módulo 6 — Aula 05](../06-iam/05-hybrid-identity.md)) por PTA, sem PHS, ao sincronizar o AD com o Entra ID para o Microsoft 365. Em uma falha do datacenter, ninguém conseguiu acessar o e-mail nem o portal do Azure.

    Mudanças:

    - **PHS habilitado** como contingência, mantendo PTA como método principal até a avaliação de migrar para autenticação na nuvem; procedimento de troca manual escrito e ensaiado, com um segundo servidor do Entra Connect, em modo de preparo (*staging*), fora do datacenter.
    - **Cloud Sync** avaliado pelo guia de decisão para a subsidiária adquirida, com floresta desconectada.
    - **Acesso condicional** em modo de relatório por quatro semanas, depois aplicado: bloqueio de autenticação legada, MFA para todos, força resistente a phishing para administradores e para o portal do Azure, dispositivo compatível para o sistema de conciliação.
    - **PIM** para todos os papéis do Entra ID e para Owner e Contributor nas assinaturas de produção; ativação de Global Administrator com aprovação obrigatória por um aprovador do grupo de segurança — o PIM resolve a solicitação na primeira aprovação e não oferece aprovação em várias etapas, então uma exigência de dois aprovadores precisa de outro mecanismo (por exemplo, um pacote de acesso com várias etapas de aprovação) ou de um controle de processo.
    - **Duas contas de emergência** com chaves FIDO2 guardadas em cofres distintos, com Global Administrator ativo permanente, excluídas das políticas de acesso condicional que bloqueiam ou restringem a entrada, com alerta crítico no SIEM a cada entrada e teste trimestral.
    - **Automação:** dois scripts de implantação que usavam uma conta de usuário foram migrados para identidade gerenciada antes da fase 2 da MFA obrigatória.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Autenticação híbrida | PTA ou federação sem contingência | PHS habilitado como contingência em qualquer cenário |
| MFA | Por aplicação, com exceções informais | Acesso condicional por persona, com exceções registradas |
| Administradores | Global Administrator permanente | PIM com aprovação e força resistente a phishing |
| Acesso ao Azure | Owner na assinatura para muitos | RBAC por grupo e escopo mínimo, elegível no PIM |
| Workloads | Segredos de aplicação no código | Identidades gerenciadas e federação |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos do Entra ID e do Azure que os implementam:

| Controle ou padrão | Objetivo na identidade do Azure | Referência |
|:---|:---|:---|
| MFA para todo acesso humano | Acesso condicional por persona, com força resistente a phishing para administradores | SP 800-53: IA-2(1) e IA-2(2) (Multi-factor Authentication to Privileged / Non-privileged Accounts) |
| Usuários externos | Fornecedores e parceiros como identidades externas nominais, com políticas próprias | SP 800-53: IA-8 (Identification and Authentication (Non-organizational Users)) |
| Imposição de acesso | Acesso condicional como ponto de decisão; RBAC com escopo mínimo | SP 800-53: AC-3 (Access Enforcement) |
| Privilégio sob demanda | Papéis elegíveis no PIM, com aprovação, prazo e MFA na ativação | SP 800-53: AC-2(6) (Dynamic Privilege Management); AC-6(5) (Privileged Accounts) |
| Contas de emergência | Contas de emergência controladas, monitoradas e testadas | SP 800-53: AC-2 (Account Management); AC-2(12) (Account Monitoring for Atypical Usage) — o AC-2(2) exige remover ou desabilitar automaticamente contas de emergência após um prazo, o que não se aplica às contas de emergência permanentes desta aula |
| Identidade de workloads | Identidades gerenciadas e federação, sem segredos | SP 800-53: IA-9 (Service Identification and Authentication); IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Gestão de contas e de acessos | Ciclo de vida, revisões de acesso e revogação | CIS v8.1: Controle 5 (Account Management); Controle 6 (Access Control Management) |
| Modelo do provedor | Separação por planos de controle, gestão e dados | Microsoft, *enterprise access model* |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o AD continua sendo a fonte e precisa ser protegido como plano de controle (Módulo 8 — Aula 03); o comprometimento do AD ou do servidor de sincronização afeta a nuvem.
- **Cloud:** organizações nativas de nuvem podem usar o Entra ID como fonte, sem AD.
- **Híbrido e multicloud:** o Entra ID frequentemente é o IdP também para AWS (via IAM Identity Center) e Google Cloud (via federação com Cloud Identity) — o que concentra risco e exige as mesmas proteções (Módulo 11 — Aula 03).

## Como especificar e implementar

- "A sincronização com o AD usa Cloud Sync ou Connect Sync conforme o guia de decisão; servidores e agentes de sincronização são ativos do plano de controle."
- "PHS fica habilitado em qualquer método de autenticação, como contingência; onde PTA ou federação for o método principal, há procedimento de troca manual testado, com responsável."
- "Políticas de acesso condicional são organizadas por persona, testadas em modo de relatório e versionadas; exclusões são registradas."
- "Papéis privilegiados do Entra ID e do Azure são elegíveis no PIM, com MFA resistente a phishing na ativação."
- "Workloads no Azure usam identidades gerenciadas; workloads externos usam federação de identidade de workload."

## Trade-offs, limitações e antipadrões

- **Trade-off:** políticas granulares aumentam a precisão e o risco de lacunas e conflitos; poucas políticas amplas são mais fáceis de entender e mais rígidas.
- **Limitação:** acesso condicional atua após o primeiro fator e depende de licenças; sem P2, não há políticas por risco.
- **Antipadrão — exclusões "temporárias" do acesso condicional sem prazo.**
- **Antipadrão — Global Administrator permanente para o time de suporte.**
- **Antipadrão — conta de emergência sem monitoração** ou nunca testada.
- **Antipadrão — conta de usuário em automação**, que a MFA obrigatória do Azure passou a quebrar.
- **Antipadrão — segredo de aplicação** onde caberia identidade gerenciada.

## Como validar

- Revisar o relatório de entradas com autenticação legada: deve ser zero após o bloqueio.
- Usar a ferramenta de simulação de políticas (*What If*) para personas típicas.
- Ativar um papel no PIM e conferir aprovação, MFA, notificação e registro.
- Testar o acesso com o ambiente local simulado como indisponível.
- Inventariar segredos e certificados de aplicações e o plano para substituí-los.
- Entrar com cada conta de emergência e conferir o alerta crítico; listar contas de usuário usadas em automação.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhuma entrada com autenticação legada após o bloqueio | Relatório de entradas do período, filtrado por protocolo |
| Toda persona tem política aplicada, testada em modo de relatório | Resultado do *What If* por persona e histórico do modo de relatório |
| Nenhum papel privilegiado com atribuição ativa permanente, exceto as contas de emergência | Lista de atribuições do PIM |
| Contas de emergência entram e geram alerta | Registro do teste trimestral, com o alerta recebido |
| Nenhuma conta de usuário usada em automação | Inventário de automações com a identidade de cada uma |
| Autenticação na nuvem volta a funcionar, dentro do prazo definido, com o ambiente local indisponível | Teste com o ambiente local simulado como indisponível, com o tempo até a troca para PHS medido |

## Como apresentar e justificar

- **Para a diretoria:** "Quando o datacenter caiu, ninguém acessou o e-mail. Com a contingência habilitada e o procedimento de troca ensaiado, a autenticação passa para a nuvem em minutos, e não quando o datacenter voltar."
- **Para os administradores:** "Vocês continuam com os mesmos papéis, ativados quando precisam, por algumas horas, com registro."
- **Para o auditor:** "Privilégio sob demanda com aprovação e MFA resistente a phishing; revisão de acesso trimestral no PIM."

## Checklist de revisão arquitetural

- [ ] Sincronização escolhida pelo guia de decisão e protegida como ativo do plano de controle.
- [ ] PHS habilitado como contingência, com a troca manual documentada e testada.
- [ ] Acesso condicional por persona, versionado, com exceções registradas.
- [ ] PIM para papéis privilegiados do Entra ID e do Azure.
- [ ] Contas de emergência monitoradas e testadas.
- [ ] Workloads sem segredos.

## Questões de compreensão

**1.** Por que o acesso condicional não substitui proteções contra negação de serviço?

??? success "Resposta comentada"

    Porque as políticas são aplicadas após o primeiro fator de autenticação; a Microsoft afirma que o acesso condicional não é a primeira linha de defesa para esses cenários, embora possa usar sinais deles.

**2.** Qual a diferença prática entre uma atribuição elegível e uma ativa no PIM?

??? success "Resposta comentada"

    O acesso concedido é o mesmo; a elegível só vale quando ativada — com prazo, justificativa, MFA e, se configurado, aprovação —, reduzindo o tempo de exposição do privilégio.

**3.** Um usuário tem Contributor na assinatura e Reader em um grupo de recursos dela. O que ele pode fazer no grupo de recursos?

??? success "Resposta comentada"

    Tudo o que o Contributor permite, porque o Azure RBAC é aditivo: as permissões efetivas são a soma das atribuições, e a de Reader não restringe nada.

**4.** Quando preferir identidade gerenciada user-assigned?

??? success "Resposta comentada"

    Quando vários recursos precisam da mesma identidade ou quando recursos são recriados com frequência e precisam manter as mesmas permissões; a Microsoft também a recomenda para serviços Microsoft.

## Exercício de tomada de decisão

!!! question "Cenário: acesso de terceiros ao portal do Azure da Lumen"

    Um fornecedor de prontuário precisa operar as máquinas do sistema na assinatura prontuario-prod duas vezes por semana. Hoje usa uma conta compartilhada "fornecedor@lumen" com senha, sem MFA, com Owner na assinatura. Compare **A — manter a conta compartilhada, acrescentando MFA**, **B — identidades externas nominais (B2B) com papel mínimo elegível no PIM** e **C — contas internas criadas pela Lumen para cada técnico, com Contributor permanente no grupo de recursos** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e detalhe o modelo de acesso.

**Objetivos avaliados:** Aplicar PIM e acesso condicional a usuários externos; substituir contas compartilhadas por identidades nominais.

**Entrega esperada:** Matriz ponderada preenchida e modelo de acesso do fornecedor (identidade, autenticação, privilégio e encerramento), em até uma página.

**Critérios de avaliação:**

- Cada técnico tem identidade própria, e a conta compartilhada deixa de existir.
- O privilégio tem escopo mínimo, prazo e aprovação.
- O encerramento do acesso está ligado ao contrato e a uma revisão periódica.

??? success "Resolução de referência"

    | Critério | Peso | A — Conta compartilhada com MFA | B — B2B nominal com PIM | C — Contas internas com Contributor permanente |
    |:---|:---|:---|:---|:---|
    | Rastreabilidade individual | 3 | 1 | 3 | 3 |
    | Privilégio limitado no tempo e no escopo | 3 | 1 | 3 | 2 |
    | Ciclo de vida ligado ao contrato | 2 | 1 | 3 | 2 |
    | Esforço de implantação | 1 | 3 | 2 | 2 |
    | **Total ponderado** | | **11** | **26** | **21** |

    - **Pesos:** quem fez o quê e por quanto tempo teve privilégio são as perguntas que a conta compartilhada não responde (peso 3); o ciclo de vida pesa 2, porque contratos terminam e contas esquecidas ficam; o esforço pesa 1.
    - **Recomendação: B.**
    - **Identidade:** contas nominais do fornecedor como identidades externas (B2B) no Entra ID da Lumen; fim da conta compartilhada.
    - **Acesso condicional:** política para o grupo de convidados do fornecedor exigindo MFA (preferencialmente resistente a phishing), sessões curtas e, se possível, localização da empresa contratada.
    - **Privilégio:** papel com escopo mínimo (por exemplo, operador de máquinas virtuais no grupo de recursos do sistema), **elegível no PIM**, com aprovação pelo time de plataforma e duração de quatro horas; sem Owner.
    - **Administração:** acesso às máquinas por Azure Bastion ou solução de acesso privilegiado com gravação (Módulo 5 — Aula 04).
    - **Governança:** revisão de acesso trimestral no PIM; término automático da elegibilidade ao fim do contrato; eventos no SIEM.
    - **Sensibilidade:** acrescentar a MFA resistente a phishing como critério (peso 2; nota 2 para A e 3 para B e C) mantém os 5 pontos entre B e C: com contas nominais, as duas aceitam MFA forte. O que decide é o privilégio sob demanda e o ciclo de vida — C ainda cria contas e credenciais que a Lumen precisa gerir e encerrar ao fim do contrato.
    - **Trade-off aceito e risco residual:** a Lumen depende do processo de desligamento do fornecedor para saber quando um técnico sai; a revisão trimestral e a expiração da elegibilidade limitam a janela. Durante a ativação, o técnico tem o papel completo no grupo de recursos — o residual é tratado com a gravação das sessões e o alerta de ativações fora da janela combinada.
    - **O que mudaria a decisão:** se o fornecedor tivesse tenant próprio do Entra ID com MFA resistente a phishing e processo de desligamento auditado, as configurações de confiança de entrada do acesso entre locatários permitiriam aceitar a MFA feita no tenant dele — as políticas da Lumen continuam aplicadas, mas o técnico não repete a MFA; se o acesso passasse a ser diário e contínuo, a aprovação a cada ativação poderia virar aprovação semanal, sem perder o prazo.

    **Erros comuns:**

    - Acrescentar MFA à conta compartilhada e considerar a rastreabilidade resolvida.
    - Criar contas internas para terceiros sem dono nem data de saída.
    - Conceder papel permanente porque o acesso acontece toda semana.

## Pontos-chave

- O Entra ID é o plano de controle de acesso ao Azure e ao Microsoft 365.
- Cloud Sync tem agentes leves com saída apenas; a migração do Connect Sync segue um guia de decisão.
- PHS como contingência em qualquer método de autenticação — a troca a partir de PTA é manual e precisa ser ensaiada.
- Acesso condicional é o motor de políticas de Zero Trust — por persona, com exceções registradas.
- PIM, RBAC aditivo com escopo mínimo e workloads sem segredos completam o desenho.

## Referências

### Fundamentação principal

- Microsoft. *What is Microsoft Entra Cloud Sync?* Atualizado em 21/10/2026. *(Lido em 2026-10-23.)*
- Microsoft. *Authentication for Microsoft Entra hybrid identity solutions*. *(Lido; troca manual de PTA para PHS conferida em 2026-12-16.)*
- Microsoft. *What is Conditional Access in Microsoft Entra ID?* Atualizado em 27/04/2026. *(Lido.)*
- Microsoft. *What is Microsoft Entra Privileged Identity Management?* Atualizado em 23/04/2026. *(Lido.)* *Assign Microsoft Entra roles in Privileged Identity Management* — proteção da última atribuição de Global Administrator. *(Lido em 2026-10-29.)*
- Microsoft. *Manage emergency access admin accounts*. Atualizado em 05/06/2026. *(Lido em 2026-10-29.)*
- Microsoft. *Overview: Cross-tenant access with Microsoft Entra External ID*. Atualizado em 28/03/2025. *(Lido em 2026-10-29.)*
- Microsoft. *Planning for mandatory multifactor authentication for Azure and other admin portals*. Atualizado em 03/04/2026. *(Lido em 2026-10-29.)*
- Microsoft. *What is Azure role-based access control?* *(Lido.)* *Understand Azure deny assignments*. Atualizado em 06/10/2026. *(Lido em 2026-10-29.)*
- Microsoft. *What are managed identities for Azure resources?* *(Lido.)*
- Microsoft. *Workload identity federation*. *(Lido.)*
- Microsoft. *The enterprise access model*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — IA-2(1), IA-2(2), IA-8, AC-3, AC-2, AC-2(2), AC-2(6), AC-2(12), AC-6(5), IA-9 e IA-5(7) conferidos no catálogo OSCAL (AC-2(2) citado só para explicar por que não se aplica às contas de emergência permanentes).
- CIS. *CIS Critical Security Controls v8.1* — Controles 5 e 6.

### Leitura complementar

- NIST. *SP 800-63-4 — Digital Identity Guidelines*. 2025.
- NIST. *SP 800-207 — Zero Trust Architecture*. 2020.
- Microsoft. *Active Directory Forest Recovery Guide*.

### Aplicação prática

- Escreva o conjunto base de políticas de acesso condicional de uma organização fictícia por persona (colaboradores, administradores, convidados, contas de emergência), com sinais, decisões, exclusões e plano de teste em modo de relatório.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
