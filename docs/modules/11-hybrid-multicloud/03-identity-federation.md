---
id: M11-L03
title: "Aula 03 — Identidade e federação entre Active Directory e provedores cloud"
public_title: "Módulo 11 — Aula 03 — Identidade e federação entre Active Directory e provedores cloud"
description: Arquitetura de identidade para ambientes com datacenter e várias nuvens — fonte autoritativa, IdP corporativo único, federação SAML e provisionamento SCIM para AWS e Google Cloud, sincronização versus federação sem sincronização, limitações conhecidas, acesso emergencial por nuvem e federação de workloads entre nuvens.
domain: hybrid-multicloud
tier: architect
status: published
prerequisites: [M06-L04, M06-L05, M10-L02, M09-L03]
objectives:
  - Definir fonte autoritativa, IdP corporativo e cadeia de provisionamento para todas as nuvens.
  - Escolher entre sincronização de identidades e federação sem sincronização.
  - Antecipar limitações de provisionamento e seus efeitos no ciclo de vida.
  - Proteger a cadeia de identidade como plano de controle e prever acesso emergencial.
minutes: 90
sources: [AWS-IDC-ENTRA, GCP-FEDERATION-ENTRA, GCP-WORKFORCE-IDF, MS-ENTRA-CLOUD-SYNC, MS-ENTRA-HYBRID-AUTHN, AWS-IAM-IDENTITY-CENTER, MS-ENTERPRISE-ACCESS-MODEL, MS-ENTRA-EMERGENCY-ACCESS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [MS-ENTRA-WORKLOAD-ID-FED, GCP-WORKLOAD-IDENTITY-FED, AWS-IAM-OIDC-ROLE, NIST-SP800-63-4]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 03 — Identidade e federação entre Active Directory e provedores cloud { #identidade-e-federacao-entre-active-directory-e-provedores-cloud }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">90 min · ID técnico: M11-L03</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Em um ambiente com datacenter e três nuvens, é fácil terminar com quatro diretórios, quatro processos de desligamento e quatro conjuntos de administradores. A arquitetura recomendada concentra a autenticação de pessoas em **um IdP corporativo**, alimentado por **uma fonte autoritativa**, e leva identidades às nuvens por **federação** (SAML ou OIDC) e **provisionamento** (SCIM ou sincronização) — ou, no Google Cloud, por **federação sem sincronização**. Isso simplifica o ciclo de vida e concentra o risco: a cadeia AD → IdP → nuvens passa a ser plano de controle de tudo. Esta aula mostra as decisões, as limitações documentadas e as proteções necessárias.

**Pré-requisitos:** [Federação](../06-iam/04-federation-saml-oauth-oidc.md), [Identidade híbrida](../06-iam/05-hybrid-identity.md), [Entra ID](../10-azure-gcp/02-entra-id-hybrid-identity.md) e [IAM e IAM Identity Center](../09-aws/03-iam-identity-center.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Definir fonte autoritativa, IdP corporativo e cadeia de provisionamento para todas as nuvens.
- Escolher entre sincronização de identidades e federação sem sincronização.
- Antecipar limitações de provisionamento e seus efeitos no ciclo de vida.
- Proteger a cadeia de identidade como plano de controle e prever acesso emergencial.

## Conceito

### Três papéis distintos

| Papel | Pergunta | Exemplo |
|:---|:---|:---|
| **Fonte autoritativa** | Quem é colaborador, desde quando, em qual função? | RH alimentando o Active Directory |
| **IdP corporativo** | Quem autentica e aplica políticas de acesso? | Microsoft Entra ID com acesso condicional |
| **Destinos** | Onde a identidade é usada e autorizada? | AWS IAM Identity Center, Google Cloud, Azure, SaaS |

Separar os papéis evita um erro comum: tratar cada nuvem como lugar onde se **criam** pessoas.

### Federação e provisionamento

Federação resolve a **autenticação** (o destino confia na asserção do IdP); provisionamento resolve a **existência** da identidade e dos grupos no destino.

- **AWS IAM Identity Center + Entra ID:** **SAML 2.0** para a entrada e **SCIM 2.0** para provisionar usuários e grupos. A documentação lembra que, só com SAML, os usuários teriam de ser criados manualmente, porque o protocolo não permite ao destino consultar o IdP. Atribuições a contas exigem a **instância de organização** do Identity Center.
- **Google Cloud + Entra ID, com Cloud Identity:** provisionamento **unidirecional** de usuários (e, opcionalmente, grupos) para o Cloud Identity, **sem senhas**, e **SSO por SAML**, de modo que MFA e políticas do Entra ID se aplicam.
- **Google Cloud com Workforce Identity Federation:** federação **sem sincronização** — as contas não são armazenadas no Google Cloud; o IdP pode ser OIDC ou SAML (Entra ID, AD FS, Okta); atributos são mapeados com CEL e podem ser usados em políticas do IAM.

### Limitações documentadas que afetam o ciclo de vida

| Integração | Limitação | Efeito |
|:---|:---|:---|
| Entra ID → IAM Identity Center | Grupos aninhados não são lidos nem provisionados; só membros diretos de grupos atribuídos | Desenho de grupos "achatado" para acesso à AWS |
| Entra ID → IAM Identity Center | Atributo removido no Entra ID não é removido no Identity Center | Atributos usados em ABAC podem ficar desatualizados |
| Entra ID → IAM Identity Center | Convidados (B2B) exigem mapeamento específico de claims | Identidades externas precisam de desenho próprio |
| Entra ID → Cloud Identity | Grupo excluído no Entra ID não é excluído no Google Cloud | Remover membros antes de excluir o grupo, para não deixar acesso residual |
| Entra ID → Cloud Identity | Convidados B2B têm limitações; suspensão no tenant de origem pode não revogar o acesso | Convidados com acesso à nuvem precisam de controle adicional |
| Workforce Identity Federation | Usuários em mais de 400 grupos falham na entrada; lista própria de produtos suportados | Validar a cobertura de produtos e a estrutura de grupos antes de escolher |

## Fundamentos técnicos

### A cadeia

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l03-identity.mmd"
```

<figcaption>Figura 1 — Cadeia de identidade: RH → AD (fonte) → Entra ID (IdP) → AWS IAM Identity Center (SAML + SCIM), Google Cloud (Cloud Identity ou Workforce Identity Federation) e Azure RBAC; acesso emergencial independente por nuvem; workloads com identidades nativas e federação.</figcaption>
</figure>

### A cadeia é plano de controle

Quem controla qualquer elo controla o acesso a todas as nuvens:

| Elo | Ameaça | Proteção |
|:---|:---|:---|
| RH / fonte | Inclusão indevida de colaborador fictício | Segregação de funções e reconciliação (Módulo 6 — Aula 08) |
| Active Directory | Comprometimento do domínio e de contas sincronizadas | Plano de controle, separação administrativa (Módulo 8 — Aula 03) |
| Sincronização | Servidor ou agente comprometido altera identidades | Tratado como ativo do plano de controle; Cloud Sync com conexões apenas de saída |
| IdP | Administrador global comprometido; política de acesso alterada | PIM, MFA resistente a phishing, alertas em mudanças (Módulo 10 — Aula 02) |
| Configuração SAML/SCIM | Certificado de assinatura ou token SCIM roubado | Rotação, armazenamento em cofre, monitoração de alterações |
| Destinos | Administradores locais fora do IdP | Somente acesso emergencial fora do IdP, monitorado |

Uma decisão relacionada: **contas administrativas de nuvem não devem ser sincronizadas do AD** quando o AD é um risco maior — muitas organizações usam contas administrativas nativas da nuvem (no próprio IdP de nuvem), para que um comprometimento do AD não leve automaticamente ao controle das nuvens. O Módulo 6 — Aula 05 discute esse desenho.

### Acesso emergencial por nuvem

O IdP corporativo é dependência de todo acesso humano. Cada destino precisa de um caminho que **não dependa dele**:

- AWS: identidade de emergência que não dependa do IdP — em geral um usuário IAM nominal de emergência, com MFA resistente a phishing, credencial em cofre e permissão só para assumir o papel de emergência —, com alerta a cada uso. O usuário root fica para as tarefas que só ele executa (Módulo 9 — Aula 03).
- Azure: duas ou mais contas de emergência com passkey (FIDO2) ou certificado, excluídas apenas das políticas de acesso condicional que bloqueiam ou restringem a entrada, com alerta crítico a cada uso (Módulo 10 — Aula 02).
- Google Cloud: superadministrador do Cloud Identity ou conta de emergência equivalente, protegida e monitorada.

Os procedimentos são testados — com o IdP simulado como indisponível — e cada uso dispara investigação.

### Workloads entre nuvens

Pessoas usam a cadeia acima; **workloads não**. Um workload no Azure que precisa chamar a AWS usa sua identidade gerenciada e **federação de workload** (OIDC) para assumir um papel na AWS, sem segredo compartilhado; o mesmo vale na direção do Google Cloud (Workload Identity Federation). As regras do Módulo 6 — Aula 07 valem integralmente: restringir *issuer*, *subject* e *audience* com exatidão.

## Exemplo empresarial

!!! example "Aurora Pagamentos — um IdP para três ambientes"

    Situação: usuários IAM na AWS, Entra ID para o Microsoft 365 e o Azure, e um projeto piloto no Google Cloud com contas pessoais.

    Decisões:

    - **Fonte:** RH → AD; **IdP:** Entra ID.
    - **AWS:** IAM Identity Center (instância de organização) com SAML e SCIM a partir do Entra ID; grupos de acesso à AWS "achatados", sem aninhamento, com prefixo `aws-`.
    - **Google Cloud:** avaliação entre Cloud Identity com provisionamento e Workforce Identity Federation (exercício abaixo).
    - **Administradores de nuvem:** contas administrativas nativas do Entra ID, não sincronizadas do AD, elegíveis no PIM.
    - **Emergência:** procedimento por nuvem, testado pelo menos a cada 90 dias — a cadência mínima que a Microsoft recomenda para as contas de emergência do Entra ID — e depois de mudanças na equipe ou na configuração de acesso.
    - **Monitoração:** alertas para mudanças em configurações SAML/SCIM, para entradas de contas de emergência e para criação de usuários locais em qualquer nuvem.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Identidades | Criadas em cada nuvem | Fonte autoritativa → IdP → provisionamento |
| Desligamento | Um processo por ambiente | Um evento no RH desativa o acesso em todos |
| Administradores | Contas sincronizadas do AD com privilégio em nuvem | Contas administrativas separadas, elegíveis, MFA resistente a phishing |
| Emergência | Inexistente ou não testada | Por nuvem, monitorada e testada |
| Workloads | Chaves trocadas entre nuvens | Federação de workload |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos dos provedores que os implementam:

| Controle ou padrão | Objetivo na cadeia de identidade | Referência |
|:---|:---|:---|
| Gestão de contas automatizada | Fonte autoritativa → IdP → provisionamento; desligamento em um único evento | SP 800-53: AC-2 (Account Management); AC-2(1) (Automated System Account Management); AC-2(3) (Disable Accounts) |
| Gestão de identificadores | Um identificador por pessoa em todos os destinos, sem contas duplicadas | SP 800-53: IA-4 (Identifier Management) |
| Autenticação federada com MFA | Acesso humano às nuvens federado ao IdP, com MFA resistente a phishing | SP 800-53: IA-2(1) e IA-2(2) (Multi-factor Authentication to Privileged / Non-privileged Accounts) |
| Gestão de autenticadores | Certificados de assinatura SAML e tokens SCIM em cofre, rotacionados e monitorados | SP 800-53: IA-5 (Authenticator Management) |
| Contas de emergência | Caminho de acesso por nuvem que não depende do IdP, monitorado e testado | SP 800-53: AC-2 (Account Management); AC-2(12) (Account Monitoring for Atypical Usage) |
| Identidade de workloads | Federação de workload entre nuvens, sem segredos compartilhados | SP 800-53: IA-9 (Service Identification and Authentication) |
| Gestão de contas e de acessos | Inventário de contas, revisão e revogação em todos os destinos | CIS v8.1: Controles 5 (Account Management) e 6 (Access Control Management) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o AD continua sendo fonte e, muitas vezes, alvo principal; sua proteção define a segurança das nuvens.
- **Cloud:** organizações sem AD podem usar o IdP de nuvem como fonte, com o RH integrado diretamente.
- **Multicloud:** o mesmo IdP federado com várias nuvens dá consistência e concentra risco — aceite consciente, documentado em ADR.

## Como especificar e implementar

- "Colaboradores são criados apenas na fonte autoritativa; nuvens recebem identidades por provisionamento a partir do IdP corporativo."
- "O acesso humano às nuvens é federado ao IdP corporativo com MFA resistente a phishing; usuários locais existem apenas para acesso emergencial."
- "Contas com privilégio administrativo em nuvem não são sincronizadas do AD."
- "Configurações de federação e provisionamento (certificados, tokens) são guardadas em cofre, rotacionadas e monitoradas."
- "Cada nuvem tem procedimento de acesso emergencial independente do IdP, testado pelo menos a cada 90 dias."
- "Workloads que acessam outra nuvem usam federação de workload, sem segredos."

## Trade-offs, limitações e antipadrões

- **Trade-off:** IdP único simplifica e concentra risco; múltiplos IdPs diluem risco e multiplicam processos.
- **Limitação:** provisionamento tem limitações por integração (grupos aninhados, exclusões, convidados) que precisam de compensação.
- **Antipadrão — contas de nuvem criadas à mão "porque é mais rápido".**
- **Antipadrão — administrador global sincronizado do AD.**
- **Antipadrão — token SCIM em arquivo de texto.**

## Como validar

- Desligar um colaborador de teste no RH e medir o tempo até a perda de acesso em cada nuvem.
- Listar usuários locais em cada nuvem e confrontar com o inventário de contas de emergência.
- Excluir um grupo de teste no IdP e verificar o efeito em cada destino.
- Executar o procedimento de emergência com o IdP simulado como indisponível.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Desligamento no RH remove o acesso em todas as nuvens dentro do prazo definido | Tempo medido por destino no teste com colaborador de laboratório |
| Usuários locais em cada nuvem são só as contas de emergência | Lista de usuários locais comparada ao inventário de contas de emergência |
| Exclusão de grupo no IdP não deixa acesso residual | Teste de exclusão com o estado de cada destino registrado |
| Acesso emergencial funciona sem o IdP e gera alerta | Registro do teste por nuvem, com o alerta recebido |
| Certificados e tokens de federação dentro da validade e em cofre | Inventário com datas de expiração e local de guarda |

## Como apresentar e justificar

- **Para a diretoria:** "Quando alguém sai da empresa, um único registro no RH encerra o acesso a todas as nuvens."
- **Para o comitê de riscos:** "Concentramos a autenticação em um IdP; por isso ele e o AD têm as proteções mais fortes da empresa, e cada nuvem tem uma porta de emergência monitorada."

## Checklist de revisão arquitetural

- [ ] Fonte autoritativa, IdP e destinos definidos.
- [ ] Federação e provisionamento por nuvem, com limitações conhecidas tratadas.
- [ ] Administradores de nuvem não sincronizados do AD.
- [ ] Segredos de federação em cofre, rotacionados e monitorados.
- [ ] Acesso emergencial por nuvem, testado.
- [ ] Workloads entre nuvens com federação.

## Questões de compreensão

**1.** Por que, só com SAML, o IAM Identity Center não basta?

??? success "Resposta comentada"

    Porque o SAML não oferece mecanismo para o destino consultar o IdP e criar usuários; sem SCIM, os usuários teriam de ser criados manualmente no Identity Center.

**2.** O que muda entre Cloud Identity com provisionamento e Workforce Identity Federation?

??? success "Resposta comentada"

    No primeiro, usuários são sincronizados (sem senhas) para contas gerenciadas no Cloud Identity e autenticam por SAML no Entra ID. No segundo, não há contas armazenadas no Google Cloud: a federação é sem sincronização, com mapeamento de atributos, sujeita à lista de produtos suportados e a limites como 400 grupos por usuário.

**3.** Por que excluir um grupo no Entra ID pode deixar acesso residual no Google Cloud?

??? success "Resposta comentada"

    Porque, na integração com Cloud Identity documentada pelo Google, a exclusão do grupo no Entra ID não exclui o grupo no Google Cloud; é preciso remover os membros antes.

## Exercício de tomada de decisão

!!! question "Cenário: Google Cloud na Aurora"

    A Aurora vai usar o Google Cloud para analytics (BigQuery, Cloud Storage) com 40 analistas e cinco engenheiros de plataforma. O IdP é o Entra ID; o piloto atual usa contas pessoais. Compare **A — Cloud Identity com provisionamento e SSO por SAML**, **B — Workforce Identity Federation** e **C — contas criadas manualmente no Cloud Identity, sem provisionamento** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério). Considere ciclo de vida, cobertura de produtos e operação, e recomende uma.

**Objetivos avaliados:** Escolher entre sincronização e federação sem sincronização; antecipar limitações de provisionamento.

**Entrega esperada:** Matriz ponderada preenchida, recomendação com o critério que desfaz o empate e o acesso emergencial, em até uma página.

**Critérios de avaliação:**

- O empate é explicado e tem uma verificação concreta que o resolve.
- As limitações de provisionamento aparecem com tratamento.
- As contas de superadministrador ficam fora do uso cotidiano.

??? success "Resolução de referência"

    | Critério | Peso | A — Cloud Identity + SAML | B — Workforce Identity Federation | C — Contas manuais |
    |:---|:---|:---|:---|:---|
    | Ciclo de vida sem contas duplicadas | 3 | 2 | 3 | 1 |
    | Cobertura dos produtos usados (console, BigQuery, Storage) | 3 | 3 | 2 | 3 |
    | Simplicidade de operação | 2 | 2 | 3 | 1 |
    | Maturidade e documentação para o cenário | 2 | 3 | 2 | 2 |
    | **Total ponderado** | | **25** | **25** | **18** |

    - **Pesos:** o ciclo de vida é o motivo da mudança — hoje o piloto usa contas pessoais —, e uma federação que não cubra um produto usado bloqueia o trabalho (peso 3); operação e maturidade pesam 2.
    - **Empate entre A e B.** A nota 2 de B em cobertura reflete uma incerteza, não uma falha conhecida: a Workforce Identity Federation tem lista própria de produtos e recursos suportados, e a decisão depende de conferi-la, na página oficial *Identity federation: products and limitations*, para cada produto e recurso que a Aurora usará. Se todos forem suportados, B elimina as contas duplicadas e a dependência de sincronização e passa à frente (28 a 25).
    - **Recomendação: A** como base enquanto a cobertura não for confirmada, com piloto de B para os 40 analistas; os cinco engenheiros de plataforma ficam em A. Registrar em ADR com o critério de revisão (resultado da conferência da lista e do piloto). Em qualquer opção, as contas de superadministrador do Cloud Identity (necessárias à organização) ficam fora do uso cotidiano, como acesso emergencial. C é descartada: repete o problema de ciclo de vida que motivou a mudança.
    - **Trade-off aceito e risco residual:** em A, o Google Cloud passa a depender do provisionamento a partir do Entra ID, com as limitações documentadas — a exclusão de um grupo no Entra ID não o exclui no Google Cloud, e convidados B2B têm limitações. O residual é tratado com o procedimento de remover membros antes de excluir grupos e com revisão periódica de grupos órfãos.
    - **O que mudaria a decisão:** a confirmação de que todos os produtos e recursos usados são suportados pela Workforce Identity Federation, e de que nenhum analista pertence a mais de 400 grupos, levaria a B para todos; um produto essencial sem suporte manteria A como solução definitiva.
    - **Escopo PCI DSS:** o piloto não usa dados de cartão, mas compartilha o Entra ID com o ambiente que usa. Antes de tratá-lo como fora do escopo, é preciso analisar conexões e componentes em comum ([Aula 11](11-hybrid-reference-models.md#modelo-c-aurora-multicloud-regulado)).

    **Erros comuns:**

    - Escolher a federação sem conferir a lista de produtos e recursos suportados.
    - Supor que excluir um grupo no Entra ID o exclui também no Google Cloud.
    - Resolver o empate ajustando pesos depois de ver a soma.

## Pontos-chave

- Fonte autoritativa, IdP e destinos são papéis distintos.
- Federação autentica; provisionamento faz a identidade existir no destino.
- Limitações de provisionamento (grupos aninhados, exclusões, convidados) exigem desenho.
- A cadeia de identidade é plano de controle de todas as nuvens.
- Acesso emergencial por nuvem e federação de workloads completam o desenho.

## Referências

### Fundamentação principal

- AWS. *Configure SAML and SCIM with Microsoft Entra ID and IAM Identity Center*. *(Lido em 2026-10-23.)*
- Google Cloud. *Federating Google Cloud with Microsoft Entra ID*. Revisado em 26/06/2024. *(Lido.)*
- Google Cloud. *Workforce Identity Federation*. Atualizado em 20/10/2026. *(Lido.)*
- Microsoft. *What is Microsoft Entra Cloud Sync?* *(Lido.)*
- Microsoft. *Authentication for Microsoft Entra hybrid identity solutions*. *(Lido.)*
- AWS. *What is IAM Identity Center?* *(Lido.)*
- Microsoft. *The enterprise access model*. *(Lido.)*
- Microsoft. *Manage emergency access admin accounts*. Atualizado em 05/06/2026. *(Lido em 2026-10-29.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AC-2, AC-2(1), AC-2(3), AC-2(12), IA-4, IA-2(1), IA-2(2), IA-5 e IA-9 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 5 e 6.

### Leitura complementar

- Microsoft. *Workload identity federation*.
- Google Cloud. *Workload Identity Federation*.
- AWS. *Create a role for OpenID Connect federation*.
- NIST. *SP 800-63-4*. 2025.

### Aplicação prática

- Desenhe a cadeia de identidade de uma organização com datacenter e duas nuvens, liste cada elo com sua ameaça e proteção e escreva o procedimento de acesso emergencial de uma das nuvens.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
