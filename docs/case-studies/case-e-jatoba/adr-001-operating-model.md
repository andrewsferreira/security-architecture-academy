---
title: "ADR-001 — Programa central com donos da correção por domínio"
description: Decisão de arquitetura do Caso E sobre o modelo operacional do programa de vulnerabilidades da Jatobá Varejo — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-001 — Programa central com donos da correção por domínio

**Status:** Aceita (exemplo do Caso E) · **Data:** 2026-11-04 · **Decisores:** arquiteto de segurança, CISO, diretor de tecnologia · **Consultados:** gerentes de infraestrutura, lojas e plataforma, diretor de logística, líder técnico do Prumo

## Contexto

Todos os achados de vulnerabilidade da Jatobá vão para a fila da infraestrutura, que não consegue corrigir aplicações, contas de nuvem, PDVs nem os sistemas do fornecedor dos centros. O e-commerce e o Prumo cuidam das suas nuvens por conta própria, sem relatório comum. A segurança tem sete pessoas, uma delas em meio período no tema, e duas vagas aprovadas. O conselho quer resposta em 24 horas sobre exposição e um relatório trimestral.

## Requisitos e riscos relacionados

- VMREQ-01, VMREQ-09, VMREQ-10 e VMREQ-14 da [solução do caso](solution.md#requisitos-do-programa).
- Riscos R1 e R4.

## Alternativas consideradas

- **A — Segurança opera tudo:** a segurança roda todas as ferramentas, acompanha todos os achados e cobra cada área.
- **B — Programa central com donos por domínio:** a segurança é dona do programa — plataforma única, modelo de priorização, descoberta externa, indicadores —; cada domínio (infraestrutura, lojas, nuvens, produtos, fornecedor dos centros) é dono da correção dos seus achados, com fila própria e prazos.
- **C — Cada área com sua ferramenta:** cada área escolhe e opera a sua verificação e envia um relatório mensal, consolidado pela segurança.

| Critério | Peso | A — Segurança opera tudo | B — Central com donos por domínio | C — Cada área por si |
|:---|:---|:---|:---|:---|
| Responsabilização pela correção | 3 | 1 | 3 | 2 |
| Visão única e resposta transversal | 3 | 3 | 3 | 1 |
| Esforço compatível com a equipe | 2 | 1 | 2 | 3 |
| Custo | 1 | 2 | 2 | 2 |
| **Total ponderado** | | **16** | **24** | **17** |

Pesos: o programa falhou porque o achado não chegava a quem corrige (peso 3) e porque ninguém via o todo quando o incidente aconteceu (peso 3); o esforço pesa 2, com sete pessoas na segurança; o custo pesa 1, porque a diferença entre as alternativas é pequena perto do impacto. A fica com 1 no esforço porque sete pessoas não acompanham 140 lojas, três nuvens e os centros; C fica com 1 na visão única porque relatórios mensais de ferramentas diferentes não respondem em 24 horas.

## Decisão

Vamos adotar um **programa central com donos da correção por domínio**. A segurança opera a plataforma do programa, a descoberta da superfície externa, o modelo de priorização e os indicadores, e responde ao conselho. Cada domínio tem fila própria no ITSM, prazos por categoria e escalonamento ao dono do ativo e ao dono do risco. O fornecedor dos centros entra como domínio, com prazos no contrato. O Prumo entra como domínio no mês 9, quando passa à estrutura de TI; até lá, seus achados chegam à plataforma e são acompanhados pela segurança.

## Consequências

- **Positivas:** o achado chega a quem consegue corrigir; a segurança responde a "estamos expostos?" a partir de uma plataforma única; cada diretor vê os seus prazos na mesma régua.
- **Negativas:** cada domínio precisa de um responsável com tempo para a fila — nas lojas, isso exige reorganizar o suporte de campo; a plataforma passa a ser ponto único do programa e precisa de monitoração da coleta; até o mês 9, o Prumo continua sem dono interno da correção.
- **Neutras:** as ferramentas de verificação podem continuar diferentes por ambiente; o que se unifica é a plataforma e a régua.

## Risco residual

Domínios com pouca capacidade podem acumular achados e transformar o escalonamento em ruído. O residual é tratado com o KPI de prazo cumprido por domínio no comitê mensal e com o modelo de priorização reduzindo a fila ao que importa. **Dono do risco:** CISO.

## Verificação

- Amostra de 50 achados: dono da correção coerente com o tipo.
- Inclusão simulada no KEV de um CVE presente em ativo exposto: achado "Agir" com dono em até 24 horas.
- Registros de escalonamento no mês, por domínio.

## Revisão

No mês 9, com a entrada do Prumo, e anualmente.

## Relacionamentos

- Base para o [ADR-002](adr-002-prioritization.md): o modelo de priorização define as categorias que cada fila recebe.
- Base para o [ADR-003](adr-003-store-coverage.md): a cobertura das lojas alimenta a fila do domínio lojas.
