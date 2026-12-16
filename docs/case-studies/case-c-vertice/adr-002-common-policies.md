---
title: "ADR-002 — Políticas comuns como requisitos lógicos com realização nativa"
description: Decisão de arquitetura do Caso C sobre como sustentar uma política de segurança única no datacenter, no Azure e na AWS da Vértice Seguros — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-002 — Políticas comuns como requisitos lógicos com realização nativa

**Status:** Aceita (exemplo do Caso C) · **Data:** 2026-11-04 · **Decisores:** arquiteto de segurança, gerente de segurança · **Consultados:** gerente de plataforma, líder técnico da Rumo, auditoria interna

## Contexto

O conselho pediu "uma política de segurança só, valendo em todos os ambientes", verificável por auditoria. A Vértice tem uma política escrita para o datacenter e o Azure; a Rumo tem regras implementadas em SCPs que nunca foram documentadas. Os contratos de resseguro exigem evidência anual dos controles em todos os ambientes que tratam dados de apólices.

## Requisitos e riscos relacionados

- REQ-03, REQ-07, REQ-08, REQ-10 e REQ-12 da [solução do caso](solution.md#requisitos-logicos-com-realizacao-por-ambiente).
- Risco R4.

## Alternativas consideradas

- **A — Requisitos lógicos com realização nativa:** cada regra é escrita uma vez, como resultado verificável, com dono e teste; em cada ambiente, é realizada pelo mecanismo nativo — Azure Policy, SCPs e AWS Config, GPOs e configuração no datacenter. A matriz de requisitos registra a realização e a data do último teste.
- **B — Política como código de terceiro, multicloud:** uma ferramenta única avalia e bloqueia configurações nas duas nuvens, com regras na linguagem da ferramenta.
- **C — Cada time define as próprias regras:** a Vértice mantém sua política; a Rumo documenta as SCPs existentes; uma auditoria anual compara as duas.

| Critério | Peso | A — Requisitos com realização nativa | B — Ferramenta de terceiro | C — Regras por time |
|:---|:---|:---|:---|:---|
| Consistência verificável entre ambientes | 3 | 3 | 3 | 1 |
| Uso dos controles nativos de prevenção | 2 | 3 | 1 | 3 |
| Esforço para a equipe | 2 | 2 | 2 | 3 |
| Custo | 1 | 3 | 1 | 3 |
| **Total ponderado** | | **22** | **16** | **18** |

Pesos: a consistência verificável é o que o conselho e os contratos pedem (peso 3); o uso dos controles nativos pesa 2 porque só o mecanismo do provedor impede a ação antes que ela aconteça — uma SCP ou uma Azure Policy com `deny` —, enquanto uma avaliação externa detecta depois; o esforço pesa 2 pelo time da Rumo sem segurança dedicada; o custo pesa 1 porque as três cabem no orçamento. B fica com 1 nos controles nativos porque, como avaliador externo, depende dos mecanismos de cada nuvem para prevenir e acrescenta uma segunda linguagem a manter. C fica com 1 na consistência: duas políticas comparadas uma vez por ano não são uma política.

## Decisão

Vamos sustentar a política única como **requisitos lógicos com realização nativa em cada ambiente** (Módulo 10 — Aula 06). Cada requisito tem dono, mecanismo por ambiente e teste; a matriz de requisitos é a evidência para a auditoria e para os contratos de resseguro. As SCPs da Rumo são documentadas, revisadas contra os requisitos e mantidas quando realizam um deles; as que não correspondem a nenhum requisito são removidas ou geram um requisito novo. A postura das duas nuvens é avaliada pelo Defender for Cloud, com o conector para a AWS, contra a mesma referência.

## Consequências

- **Positivas:** a política é uma só no nível em que o conselho a lê e é realizada onde ela pode prevenir; cada requisito tem um teste que produz evidência; os mecanismos nativos não dependem de uma ferramenta adicional para bloquear.
- **Negativas:** a equipe precisa conhecer três mecanismos de realização; a equivalência entre a realização no Azure e na AWS é responsabilidade de quem escreve o requisito e o teste — o mesmo texto pode ser realizado de forma mais fraca em um dos lados; a matriz de requisitos precisa ser mantida a cada mudança.
- **Neutras:** nada impede adotar, mais tarde, uma ferramenta de avaliação multicloud como mais uma fonte de evidência, sem trocar os mecanismos de prevenção.

## Risco residual

Um requisito realizado de forma mais fraca em um ambiente passaria pela revisão se o teste não exercitasse essa diferença. O residual é tratado com testes que tentam a ação proibida em cada ambiente — e não apenas leem a configuração — e com revisão anual da matriz pela auditoria interna. **Dono do risco:** gerente de segurança.

## Verificação

- Para cada requisito preventivo, a tentativa da ação proibida é negada em cada ambiente onde ele se aplica — por exemplo, criar armazenamento em região não aprovada ou desligar a trilha.
- Matriz de requisitos com dono, realização e data do último teste para 100% dos requisitos.
- SCPs da Rumo: cada uma ligada a um requisito ou removida.

## Revisão

A cada novo ambiente ou serviço que trate dados de apólices, e anualmente, antes da evidência para os contratos de resseguro.

## Relacionamentos

- Depende do [ADR-001](adr-001-identity.md) para os requisitos de identidade e de acesso privilegiado.
- O [ADR-003](adr-003-legacy-integration.md) realiza o REQ-06 sobre esta estrutura.
