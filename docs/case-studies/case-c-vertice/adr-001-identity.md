---
title: "ADR-001 — Entra ID como provedor de identidade único"
description: Decisão de arquitetura do Caso C sobre o provedor de identidade da Vértice Seguros e da Rumo — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-001 — Entra ID como provedor de identidade único

**Status:** Aceita (exemplo do Caso C) · **Data:** 2026-11-04 · **Decisores:** arquiteto de segurança, diretor de TI · **Consultados:** gerente de identidade, líder técnico da Rumo, RH

## Contexto

A Vértice autentica os funcionários no Entra ID, sincronizado com o AD. A Rumo usa outro IdP de nuvem, federado ao IAM Identity Center da sua organização AWS, com MFA por SMS para os administradores; o contrato desse IdP termina no mês 9. São dois ciclos de vida: um desligamento registrado no RH da Vértice não chega ao IdP da Rumo.

## Requisitos e riscos relacionados

- REQ-01 e REQ-02 da [solução do caso](solution.md#requisitos-logicos-com-realizacao-por-ambiente).
- Risco R2.

## Alternativas consideradas

- **A — Entra ID como IdP único:** usuários da Rumo passam a existir no Entra ID; o IAM Identity Center da organização AWS é federado ao Entra ID por SAML, com provisionamento por SCIM; o IdP da Rumo é desativado antes do fim do contrato.
- **B — Manter os dois IdPs, federados entre si:** o IdP da Rumo continua sendo a fonte de identidade da AWS e passa a confiar no Entra ID para os funcionários da Vértice.
- **C — Terceiro IdP para todos:** contratar um IdP independente das duas nuvens e federar o Entra ID e o IAM Identity Center a ele.

| Critério | Peso | A — Entra ID único | B — Dois IdPs federados | C — Terceiro IdP |
|:---|:---|:---|:---|:---|
| Ciclo de vida único, alimentado pelo RH | 3 | 3 | 2 | 3 |
| Concentração de risco e dependência | 2 | 2 | 3 | 2 |
| Esforço de migração em 12 meses | 2 | 3 | 2 | 1 |
| Maturidade dos controles para administradores | 1 | 2 | 2 | 1 |
| **Total ponderado** | | **21** | **18** | **16** |

Pesos: o ciclo de vida único é o problema a resolver e o pedido do conselho (peso 3); concentração de risco e esforço pesam 2 — o time da Rumo não tem segurança dedicada e o contrato do IdP termina no mês 9; a maturidade dos controles para administradores pesa 1 porque os três caminhos oferecem MFA resistente a phishing e acesso sob demanda. B fica com 2 no ciclo de vida porque a federação entre IdPs só resolve o desligamento se as duas pontas forem mantidas em sincronia; C fica com 1 no esforço porque exige migrar os dois lados e ainda contratar e operar um terceiro serviço.

## Decisão

Vamos usar o **Entra ID como provedor de identidade único** dos três ambientes. O IAM Identity Center da organização AWS passa a usar o Entra ID como fonte de identidade, com SAML para autenticação e SCIM para provisionamento de usuários e grupos. Os permission sets privilegiados exigem sessão curta e são atribuídos a grupos elegíveis; no Entra ID e no Azure, os papéis privilegiados passam ao PIM. Administradores usam MFA resistente a phishing. Os usuários da Rumo são criados no Entra ID a partir do RH da Vértice antes da troca da fonte de identidade.

## Consequências

- **Positivas:** um desligamento no RH remove o acesso aos três ambientes; o acesso condicional do Entra ID passa a valer para a AWS; o SOC correlaciona eventos dos dois provedores de nuvem pela mesma identidade; o contrato do IdP da Rumo deixa de ser renovado.
- **Negativas:** o Entra ID e o AD concentram o risco dos três ambientes — um comprometimento do plano de identidade alcança tudo; o provisionamento por SCIM do Entra ID para o IAM Identity Center não propaga grupos aninhados, então as atribuições precisam usar grupos diretos; na troca da fonte de identidade entre dois IdPs externos, o IAM Identity Center preserva usuários, grupos e atribuições, mas só continuam funcionando se o Entra ID enviar nas asserções os mesmos nomes de usuário já cadastrados — os UPNs criados para o pessoal da Rumo precisam casar com esses nomes, e o casamento de usuários e grupos pelo SCIM precisa ser conferido antes da troca; as sessões ativas continuam até o fim da duração máxima configurada e precisam ser encerradas na janela da troca, planejada para não interromper o aplicativo de sinistros.
- **Neutras:** a Rumo continua administrando o aplicativo; muda só de onde vem a identidade dos seus administradores.

## Risco residual

Um comprometimento do Entra ID, do Connect Sync ou de uma conta privilegiada de domínio alcançaria os três ambientes. O residual é tratado com a proteção da cadeia de identidade como plano de controle (Módulo 11 — Aula 03): redução das 14 contas com privilégio de domínio, contas de emergência guardadas fora do fluxo normal e monitoradas, e um caminho de emergência na AWS que não dependa do Entra ID, testado e alertado no SIEM. **Dono do risco:** gerente de identidade.

## Verificação

- Desligamento de teste no RH: perda de acesso no AD, no Entra ID, no Azure e na AWS em até 4 horas.
- Antes da troca: nomes de usuário enviados pelo Entra ID conferidos contra os do IAM Identity Center, e grupos provisionados pelo SCIM conferidos contra as atribuições existentes.
- Tentativa de login pelo IdP antigo da Rumo depois da troca: negada; nenhuma sessão iniciada pelo IdP antigo ativa depois do encerramento das sessões na janela.
- Lista de atribuições permanentes a papéis privilegiados no Entra ID, no Azure e na AWS: zero, fora as contas de emergência.
- Uso do caminho de emergência da AWS em exercício: gera alerta no SIEM.

## Revisão

No mês 9, antes do fim do contrato do IdP da Rumo, e anualmente.

## Relacionamentos

- Base para o [ADR-002](adr-002-common-policies.md): os requisitos de acesso privilegiado são realizados sobre esta identidade.
