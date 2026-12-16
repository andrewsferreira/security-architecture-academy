---
title: "ADR-002 — Pipeline com federação OIDC e papel por ambiente"
description: Decisão de arquitetura do Caso B sobre a identidade do pipeline de implantação da Ipê Educação — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-002 — Pipeline com federação OIDC e papel por ambiente

**Status:** Aceita (exemplo do Caso B) · **Data:** 2026-11-04 · **Decisores:** arquiteta de segurança, líder de desenvolvimento · **Consultados:** gerente de plataforma

## Contexto

O pipeline do GitHub implanta o piloto com uma chave de acesso de longa duração, com `AdministratorAccess`, guardada como segredo do repositório. Os desenvolvedores querem publicar várias vezes por semana, nos ambientes de homologação e produção do AVA e do portal.

## Requisitos e riscos relacionados

- REQ-04 da [solução do caso](solution.md#requisitos-de-seguranca).
- Risco R1.

## Alternativas consideradas

- **A — Chave com rotação e permissões mínimas:** manter a chave, reduzir as permissões e rotacionar a cada 90 dias.
- **B — Federação OIDC:** o pipeline troca o token do GitHub por credenciais temporárias de um papel por ambiente, com `aud` e `sub` restritos a repositório e a ambiente ou ramo.
- **C — Runners próprios em EC2:** o pipeline roda em instâncias da Ipê, com perfil de instância.

| Critério | Peso | A — Chave com rotação | B — OIDC por ambiente | C — Runners próprios |
|:---|:---|:---|:---|:---|
| Credencial de longa duração a proteger | 3 | 1 | 3 | 2 |
| Raio de impacto de um workflow comprometido | 2 | 2 | 2 | 1 |
| Esforço de implantação e operação | 2 | 3 | 3 | 1 |
| Rastreabilidade por execução | 1 | 2 | 3 | 2 |
| **Total ponderado** | | **15** | **22** | **12** |

Pesos: a chave de longa duração é o problema a resolver e contraria a SCP do [ADR-001](adr-001-landing-zone.md) (peso 3); raio de impacto e esforço pesam 2; rastreabilidade pesa 1. Em B, o raio de impacto continua 2 porque um workflow modificado no ramo autorizado ainda assume o papel — o limite vem da proteção do ramo, não da federação.

## Decisão

Vamos usar **federação OIDC** do GitHub com a AWS, com um papel por ambiente e por sistema. A política de confiança restringe `aud` e `sub`. Como o job de produção referencia o ambiente protegido do GitHub, o `sub` emitido tem a forma `repo:ORGANIZACAO/REPOSITORIO:environment:production` e não traz o ramo: o papel de produção aceita só esse valor, e o ramo fica garantido pela regra de ramos de implantação do ambiente, que admite só `main`, com aprovação obrigatória. Os papéis de homologação, cujos jobs não referenciam ambiente, restringem o `sub` a `repo:ORGANIZACAO/REPOSITORIO:ref:refs/heads/RAMO`. Repositórios criados depois de 15 de julho de 2026 recebem por padrão um formato imutável, com os identificadores do dono e do repositório (`repo:DONO@ID/REPOSITORIO@ID:…`), e as políticas de confiança dos repositórios novos da Ipê precisam usar esse formato. O IAM rejeita `sub` ausente, nulo ou só curinga para esse provedor, mas aceita valores amplos como `repo:organizacao/*`, então a restrição a repositório, ambiente e ramo é responsabilidade de quem escreve a política. As permissões de cada papel são as mínimas para a implantação daquele sistema.

## Consequências

- **Positivas:** nenhuma credencial de longa duração; cada execução aparece no CloudTrail com a sessão do papel; a SCP que nega criar chaves de acesso nas OUs de workloads passa a valer sem exceção.
- **Negativas:** a segurança passa a depender da proteção dos ramos e dos ambientes no GitHub — quem puder alterar o workflow no ramo de produção, ou a regra de ramos do ambiente, assume o papel; a tentação, quando a política falha por causa do formato do `sub`, é alargá-la para `repo:organizacao/*`, o que precisa ser bloqueado na revisão; as políticas de confiança precisam ser revisadas a cada novo repositório.
- **Neutras:** os desenvolvedores continuam publicando sem pedir permissão; a aprovação de produção acontece no próprio GitHub.

## Risco residual

Um workflow malicioso mesclado no ramo de produção usaria o papel legitimamente. O residual é tratado com revisão obrigatória de mudanças em workflows, proteção de ramo e alerta para ações fora do padrão do papel de implantação. **Dono do risco:** líder de desenvolvimento.

## Verificação

- Tentativa de assumir o papel de produção a partir de outro repositório, de um job sem o ambiente `production` e de outro ramo (barrado pela regra de ramos do ambiente): negadas.
- Inventário de chaves de acesso nas contas de workload: zero.
- Mudança em arquivo de workflow sem revisão: bloqueada pela proteção de ramo.

## Revisão

A cada novo repositório que implante na AWS, e anualmente.

## Relacionamentos

- Depende das OUs e SCPs do [ADR-001](adr-001-landing-zone.md).
