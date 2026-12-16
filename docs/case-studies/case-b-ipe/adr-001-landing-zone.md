---
title: "ADR-001 — Landing zone com AWS Control Tower e guardrails próprios"
description: Decisão de arquitetura do Caso B sobre a fundação da Ipê Educação na AWS — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-001 — Landing zone com AWS Control Tower e guardrails próprios

**Status:** Aceita (exemplo do Caso B) · **Data:** 2026-11-04 · **Decisores:** arquiteta de segurança, diretor de TI · **Consultados:** líder de desenvolvimento, encarregado de dados

## Contexto

O piloto da Ipê está em três contas AWS avulsas, sem organização, sem guardrails e sem trilha protegida, e já expôs documentos de alunos. A migração do AVA e do portal precisa terminar em doze meses, e a equipe de 14 pessoas não tem experiência de operação de produção em AWS. Os requisitos mínimos são trilha protegida, regiões permitidas, bloqueio de acesso público a dados e acesso federado ao Entra ID.

## Requisitos e riscos relacionados

- REQ-01, REQ-02, REQ-03 e REQ-05 da [solução do caso](solution.md#requisitos-de-seguranca).
- Riscos R1 e R2.

## Alternativas consideradas

- **A — AWS Control Tower com SCPs próprias:** landing zone orquestrada pelo serviço, com os controles da biblioteca e SCPs próprias versionadas em repositório.
- **B — Landing zone própria com AWS Organizations e infraestrutura como código:** estrutura, guardrails e baseline escritos e mantidos pela equipe.
- **C — Manter as contas avulsas e endurecê-las:** configuração manual de trilhas, MFA e políticas em cada conta.

| Critério | Peso | A — Control Tower | B — Landing zone própria | C — Contas avulsas |
|:---|:---|:---|:---|:---|
| Prazo até os guardrails mínimos | 3 | 3 | 2 | 1 |
| Aderência a requisitos específicos | 2 | 2 | 3 | 1 |
| Esforço contínuo para uma equipe sem experiência em AWS | 2 | 3 | 1 | 2 |
| Governança e evidência centralizadas | 3 | 3 | 3 | 1 |
| **Total ponderado** | | **28** | **23** | **12** |

Pesos: o prazo do colocation e a necessidade de evidência centralizada depois do incidente são as restrições dominantes (peso 3); aderência e esforço pesam 2. C não oferece trilha que a conta não possa alterar nem guardrails sobre contas novas — falha no próprio requisito que motivou a mudança.

## Decisão

Vamos adotar o **AWS Control Tower** para criar a landing zone, com a estrutura de OUs da solução (Security, Infrastructure, Workloads com Prod e NonProd, Sandbox, Suspended), e complementar os controles do serviço com **SCPs próprias versionadas em repositório** — proteção das trilhas fora do papel de plataforma, regiões permitidas e proibição de criar chaves de acesso nas OUs de workloads. As contas do piloto são convidadas para a organização e movidas para Suspended depois da migração do que for útil.

## Consequências

- **Positivas:** guardrails e trilha protegida até o fim da Onda 0 (mês 2); contas novas nascem com a baseline pelo Account Factory; evidência centralizada para o encarregado e para auditorias.
- **Negativas:** a Ipê aceita o modelo do serviço e o ciclo de atualização da landing zone, e precisa acompanhar as notas de versão. A versão 4.0 mostra por quê: deixou de implantar os controles obrigatórios que protegiam as trilhas por conta e unificou parte dos controles da Log Archive, e as páginas da própria documentação divergem sobre os controles obrigatórios continuarem ou não aplicados por padrão (Módulo 9 — Aula 02). Por isso, a proteção da trilha da organização é conferida explicitamente a cada atualização. Além disso, a conta de gerenciamento fica fora do alcance das SCPs.
- **Neutras:** a conta de backup na Security OU é um desvio da AWS SRA, registrado neste ADR para separar a administração dos backups da produção.

## Risco residual

A conta de gerenciamento continua sem guardrails de SCP; o residual é tratado com acesso restrito a duas pessoas, MFA resistente a phishing e alerta a cada uso. **Dono do risco:** gerente de plataforma.

## Verificação

- Tentativa de alterar a trilha e de criar recurso em região não permitida a partir de uma conta de workload: negadas.
- Lista de contas comparada ao inventário: todas na organização, na OU correta.
- Alertas de uso da conta de gerenciamento chegando ao SIEM.

## Revisão

Depois do primeiro ano, ou se um requisito não couber no modelo do serviço.

## Relacionamentos

- Base para o [ADR-002](adr-002-pipeline-identity.md), cujas SCPs dependem das OUs desta decisão.
- A conta Network desta estrutura sustenta o [ADR-003](adr-003-erp-integration.md).
