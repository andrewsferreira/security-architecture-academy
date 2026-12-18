---
title: Estudos de caso
description: Os cinco estudos de caso obrigatórios da Security Architecture Academy, com organizações fictícias, cenários empresariais realistas, soluções de referência e rubrica de avaliação.
---

# Estudos de caso

Os estudos de caso colocam o estudante no papel de arquiteto diante de uma demanda real: entender o negócio, analisar o ambiente, comparar alternativas, desenhar o To-Be, decidir e defender a proposta. Cada caso tem **enunciado** e **solução de referência** em páginas separadas.

!!! note "Organizações fictícias"

    Todas as organizações, pessoas e dados dos estudos de caso são fictícios. Nenhum caso usa informações de empresas reais.

<!-- case-studies:start -->

| Caso | Cenário | Módulos | Status |
|:---|:---|:---|:---|
| [**Caso A — Datacenter tradicional (Meridiana Distribuidora)**](case-a-meridiana/index.md) | Meridiana Distribuidora: Active Directory, rede plana, VPN sem MFA, risco de ransomware e renovação do seguro | Módulos 2, 5, 6 e 8 | <span class="saa-status saa-status--published">Published</span> |
| [**Caso B — Migração para AWS (Ipê Educação)**](case-b-ipe/index.md) | Ipê Educação: saída de um colocation em doze meses, piloto em contas avulsas que expôs documentos de alunos, landing zone, identidade do pipeline, integração com o ERP e semana de provas | Módulos 9 e 11 | <span class="saa-status saa-status--published">Published</span> |
| [**Caso C — Arquitetura híbrida com Azure e AWS (Vértice Seguros)**](case-c-vertice/index.md) | Vértice Seguros: AD e sistema de apólices legado no datacenter, Azure, insurtech adquirida na AWS com outro IdP, integração por SFTP com credencial fixa e uma política para todos os ambientes | Módulos 10 e 11 | <span class="saa-status saa-status--published">Published</span> |
| **Caso D — Grupo empresarial com subsidiárias** | Holding com subsidiárias independentes, tecnologias heterogêneas e governança transversal | Módulo 16 | <span class="saa-status saa-status--planned">Planned</span> |
| [**Caso E — Programa corporativo de Vulnerability Management (Jatobá Varejo)**](case-e-jatoba/index.md) | Jatobá Varejo: datacenter, três nuvens, 140 lojas, centros de distribuição com automação de fornecedor e um marketplace adquirido; baixa cobertura de ativos, responsáveis difusos, priorização só pelo CVSS e uma invasão por VPN fora do inventário | Módulo 14 | <span class="saa-status saa-status--published">Published</span> |

<!-- case-studies:end -->

## Estrutura de cada caso

| Página | Conteúdo |
|:---|:---|
| **Enunciado** | Contexto e objetivos de negócio, restrições, arquitetura As-Is, problemas e ameaças, tarefas e rubrica |
| **Solução de referência** | Análise do As-Is, riscos, requisitos, alternativas e trade-offs, To-Be, controles, plano de implementação, indicadores, riscos residuais e resumo executivo |
| **ADRs** | Decisões estruturais do caso, no [modelo de ADR](../artifacts/architecture-decision-record.md) |

A avaliação usa a [rubrica padrão de projetos](../assessments/rubrics.md).
