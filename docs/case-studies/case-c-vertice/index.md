---
id: CS-C
title: "Caso C — Arquitetura híbrida com Azure e AWS: Vértice Seguros"
description: Estudo de caso de uma seguradora com Active Directory e sistema de apólices legado no datacenter, Microsoft 365 e plataforma de dados no Azure e uma insurtech adquirida operando na AWS com outro provedor de identidade — com identidade única, políticas comuns, integração com o legado, conectividade e SOC multiambiente.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Caso C — Arquitetura híbrida com Azure e AWS: Vértice Seguros

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Estudo de caso · CS-C</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">5 a 7 h</span>
</div>

!!! note "Cenário fictício"

    A Vértice Seguros, a Rumo, as pessoas e todos os dados deste estudo são fictícios. Qualquer semelhança com organizações reais é coincidência.

## Resumo

Você é o arquiteto de segurança da Vértice Seguros. A empresa tem o datacenter com o Active Directory e o sistema legado de emissão de apólices, o Microsoft 365 e uma plataforma de dados no Azure, e acabou de comprar a Rumo, uma insurtech que opera o aplicativo de sinistros na AWS, com outro provedor de identidade, outro time e outras regras. O conselho pediu "uma política de segurança só, valendo em todos os ambientes", e a primeira auditoria depois da aquisição encontrou dados de apólices viajando por SFTP com credencial fixa. Sua tarefa é desenhar a identidade, as políticas comuns, a integração com o legado, a conectividade e a visão do SOC, e defender a proposta.

**Pré-requisitos:** Módulo 10 completo e Aulas 01 a 06, 09 e 11 do Módulo 11. O nível de detalhe esperado é **arquitetural**.

**Como fazer este caso:**

1. Leia este enunciado inteiro.
2. Produza os entregáveis da seção [Tarefas](#tarefas) **sem consultar a solução**.
3. Autoavalie-se com a [rubrica](#rubrica).
4. Compare com a [solução de referência](solution.md) e com os ADRs.

## Contexto e objetivos de negócio

A Vértice vende seguros de automóvel e residenciais por corretores e por canais digitais. A Rumo, comprada há três meses, trouxe um aplicativo de sinistros com boa avaliação dos clientes, que a Vértice quer usar para toda a sua carteira.

| Indicador | Valor |
|:---|:---|
| Funcionários | 1.900 na Vértice; 120 na Rumo |
| Apólices ativas | 1,4 milhão |
| Equipe de TI | 70 pessoas na Vértice (8 em segurança); 15 na Rumo (nenhuma dedicada à segurança) |
| Aplicativo de sinistros | Hoje atende só clientes da Rumo; meta de atender toda a carteira da Vértice em 12 meses |
| Dados tratados | Dados pessoais de segurados; dados de veículos e endereços; fotos e documentos de sinistros; laudos médicos em sinistros com vítimas |

**Objetivos declarados pelo conselho e pela diretoria:**

1. **Uma política de segurança, valendo em todos os ambientes** — datacenter, Azure e AWS —, verificável por auditoria.
2. **Integrar a Rumo** em 12 meses, com o aplicativo de sinistros atendendo toda a carteira.
3. **Acabar com as integrações por arquivo** com credencial fixa, apontadas pela auditoria.
4. **Uma visão única para o SOC**, que hoje não vê nada do que acontece na AWS.

## Restrições

| Tipo | Restrição |
|:---|:---|
| Financeira | Orçamento de integração de R$ 3,5 milhões em 12 meses. Valores ilustrativos. |
| Tecnológica | O sistema de apólices é legado e só tem integração por arquivos ou por consultas ao banco; o fornecedor aceita desenvolver uma camada de API em seis meses. |
| Organizacional | O time da Rumo continua responsável pelo aplicativo; a Vértice centraliza segurança, identidade e plataforma. |
| Identidade | A Vértice usa o Entra ID sincronizado com o AD; a Rumo usa outro IdP de nuvem, contratado até o mês 9. |
| Conectividade | O ExpressRoute entre o datacenter e o Azure existe e não é cifrado; não há conexão privada com a AWS da Rumo. |
| Contratual | Contratos de resseguro exigem evidência anual de controles de segurança em todos os ambientes que tratam dados de apólices. |
| Regulatória | LGPD para dados de segurados; laudos médicos são dados de saúde, sensíveis (LGPD, art. 5º, II). |

## Arquitetura As-Is

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/case-c-as-is.mmd"
```

<figcaption>Figura 1 — Arquitetura As-Is da Vértice Seguros.</figcaption>
</figure>

### Inventário e observações

| Componente | Situação atual |
|:---|:---|
| **Active Directory** | Floresta única; sincronizado com o Entra ID por Connect Sync; 14 contas com privilégio de domínio. |
| **Entra ID** | Acesso condicional com MFA para todos os funcionários; PIM só para Global Administrator. |
| **Azure** | Assinaturas da plataforma de dados e das apps internas, sem landing zone; Azure Policy com poucas atribuições; Defender for Cloud no nível gratuito. |
| **Organização AWS da Rumo** | Organização própria com sete contas; trilha da organização ativa, mas os logs ficam em uma conta administrada pelo mesmo time do aplicativo. Acesso humano por outro IdP, federado ao IAM Identity Center, com MFA por SMS. |
| **Aplicativo de sinistros** | Containers na AWS; recebe todas as noites um arquivo com as apólices ativas, enviado por SFTP a partir do datacenter com usuário e senha fixos. Fotos e documentos de sinistros em bucket privado. |
| **Sistema de apólices** | Legado no datacenter; gera o arquivo noturno; sem API. |
| **Conectividade** | ExpressRoute sem cifragem entre o datacenter e o Azure; o SFTP da Rumo é acessado pela internet. |
| **Políticas** | A Vértice tem uma política de segurança escrita para o datacenter e o Azure; a Rumo tem um conjunto próprio de regras, implementadas em SCPs e nunca documentadas. |
| **SOC** | SIEM no datacenter, com eventos do AD, do datacenter, do Entra ID e do Azure; nada da AWS nem do IdP da Rumo. |

### Problemas e ameaças observados

- Dados de 1,4 milhão de apólices atravessam a internet todas as noites com uma credencial fixa que três pessoas conhecem.
- Dois IdPs, dois processos de desligamento: um funcionário da Rumo desligado no RH da Vértice continua com acesso à AWS até alguém lembrar de removê-lo do outro IdP.
- MFA por SMS para administradores da AWS.
- Os logs da AWS são administrados pelo mesmo time que administra o aplicativo.
- O SOC não vê a AWS; um ataque que comece pelo IdP da Rumo é invisível.
- O ExpressRoute transporta dados de segurados sem cifragem.
- "A política" só existe para metade dos ambientes; a outra metade tem regras sem documentação.

## Tarefas

Produza os entregáveis abaixo. Tempo total sugerido: 5 a 7 horas.

| # | Entregável | Competências | Referência |
|:---|:---|:---|:---|
| 1 | **Análise do As-Is** com os cinco achados mais graves, usando o [modelo de Security Architecture Assessment](../../artifacts/security-architecture-assessment.md) | C3 | Módulo 11 — Aula 11 |
| 2 | **Cinco riscos principais em linguagem de negócio**, com probabilidade e impacto qualitativos | C4 | Módulo 3 — Aula 06 |
| 3 | **Requisitos lógicos de segurança** — ao menos doze — com a realização em cada ambiente (datacenter, Azure, AWS) e o teste de cada um | C2 | Módulo 10 — Aula 06 |
| 4 | **Alternativas** para três decisões — provedor de identidade, mecanismo das políticas comuns e integração com o sistema de apólices —, com matriz de decisão ponderada para cada uma | C5 | Módulo 11 — Aulas 03, 06 e 09 |
| 5 | **Arquitetura To-Be** nas visões conceitual e lógica | C6 | Módulo 11 — Aula 11 |
| 6 | **Três ADRs**, um para cada decisão do item 4 | C8 | Módulo 2 — Aula 08 |
| 7 | **Controles recomendados** por camada, com referência à SP 800-53 e aos CIS Controls | C7 | Módulos 10 e 11 |
| 8 | **Plano de implementação** em ondas até o mês 12, com critério de saída por onda | C9 | Módulo 11 — Aula 11 |
| 9 | **Indicadores de sucesso** e **riscos residuais** com dono | C8 | Módulo 3 — Aula 08 |
| 10 | **Resumo executivo** de uma página para o conselho | C10 | Módulo 3 — Aula 08 |

## Rubrica

Use a [rubrica padrão de projetos](../../assessments/rubrics.md). Expectativas específicas deste caso:

| Critério | O que diferencia *Excelente* de *Adequado* |
|:---|:---|
| Segurança | Trata a cadeia de identidade como plano de controle dos dois ambientes de nuvem e elimina a transferência noturna com credencial fixa. |
| Cobertura de requisitos | "Uma política" vira requisitos lógicos com realização e teste em cada ambiente — não um documento único sem verificação. |
| Justificativas | As matrizes consideram o time da Rumo sem segurança dedicada, o contrato do IdP até o mês 9 e o prazo da API do legado. |
| Viabilidade operacional | O plano mantém o aplicativo de sinistros funcionando durante a migração de identidade e de integração. |
| Detecção | O SOC passa a ver a AWS e o IdP, com o cenário de ataque pela identidade testado de ponta a ponta. |
| Proteção de dados | Laudos médicos dos sinistros tratados como dados sensíveis; ExpressRoute cifrado no trecho exigido. |
| Documentação | ADRs com consequências negativas; resumo executivo legível pelo conselho. |

## Referências

- Microsoft. *Shared responsibility in the cloud* — gratuito.
- AWS. *Configure SAML and SCIM with Microsoft Entra ID and IAM Identity Center* — gratuito.
- Microsoft. *About encryption for Azure ExpressRoute* — gratuito.
- Microsoft. *What is Microsoft Defender for Cloud?* — gratuito.
- OCSF Project. *Understanding the Open Cybersecurity Schema Framework* — gratuito.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-11-04 |
