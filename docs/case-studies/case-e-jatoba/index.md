---
id: CS-E
title: "Caso E — Programa corporativo de Vulnerability Management: Jatobá Varejo"
description: Estudo de caso de uma rede varejista com datacenter, três nuvens, 140 lojas, centros de distribuição com automação de fornecedor e um marketplace adquirido — baixa cobertura de ativos, responsáveis difusos, priorização só pelo CVSS e um incidente por uma VPN fora do inventário —, com desenho do programa, priorização, cobertura das lojas e dos centros, plano em ondas e indicadores.
status: published
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Caso E — Programa corporativo de Vulnerability Management: Jatobá Varejo

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Estudo de caso · CS-E</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">5 a 7 h</span>
</div>

!!! note "Cenário fictício"

    A Jatobá Varejo, o marketplace Prumo, as pessoas e todos os dados deste estudo são fictícios. Qualquer semelhança com organizações reais é coincidência.

## Resumo

Você é o arquiteto de segurança da Jatobá Varejo, uma rede de lojas de materiais de construção e casa. Há dois meses, um invasor entrou por um equipamento de VPN de um centro de distribuição que não constava do inventário, com uma vulnerabilidade que estava no catálogo KEV havia três semanas. O EDR de um servidor detectou a movimentação e a contenção levou seis horas. O conselho perguntou por que a vulnerabilidade não tinha sido corrigida, e ninguém conseguiu responder com números. Sua tarefa é desenhar o programa corporativo de gestão de vulnerabilidades e de exposição — cobertura, priorização, donos, prazos, exceções, plataforma e indicadores — para todos os ambientes, e defender a proposta.

**Pré-requisitos:** Módulo 14 completo e as Aulas 01, 03 e 06 do Módulo 15. O nível de detalhe esperado é **arquitetural**.

**Como fazer este caso:**

1. Leia este enunciado inteiro.
2. Produza os entregáveis da seção [Tarefas](#tarefas) **sem consultar a solução**.
3. Autoavalie-se com a [rubrica](#rubrica).
4. Compare com a [solução de referência](solution.md) e com os ADRs.

## Contexto e objetivos de negócio

A Jatobá vende materiais de construção, acabamento e itens para casa em 140 lojas e pelo e-commerce. Há dez meses comprou o Prumo, um marketplace de serviços de reforma que conecta clientes a profissionais.

| Indicador | Valor |
|:---|:---|
| Funcionários | 8.500 na Jatobá; 60 no Prumo |
| Lojas | 140, cada uma com 8 a 15 PDVs, um servidor de loja e estações |
| Centros de distribuição | 3, com sistema de gestão de armazém (WMS) e automação de esteiras operados por um fornecedor |
| Equipe de TI | 110 pessoas na Jatobá (7 em segurança, uma delas dedicada a vulnerabilidades em meio período); 12 no Prumo, sem segurança dedicada |
| Ambientes | Datacenter (ERP, sistema central de PDV, AD); e-commerce na AWS; plataforma de dados e Microsoft 365 no Azure; Prumo no Google Cloud |
| Dados tratados | Dados pessoais de clientes e profissionais do marketplace; dados de cartão no e-commerce e nos PDVs |

**Objetivos declarados pelo conselho e pela diretoria:**

1. **Responder em 24 horas** se a empresa está exposta a uma vulnerabilidade com exploração conhecida — e corrigi-la no prazo.
2. **Cobrir todos os ambientes** em 12 meses, inclusive lojas, centros de distribuição e o Prumo.
3. **Prazos que são cumpridos**, em vez de uma política que ninguém consegue seguir.
4. **Um relatório trimestral** ao conselho com poucos números que levem a decisões.

## Restrições

| Tipo | Restrição |
|:---|:---|
| Financeira | Orçamento do programa de R$ 2,4 milhões em 12 meses, incluindo duas vagas novas já aprovadas. Valores ilustrativos. |
| Operacional | Lojas só aceitam manutenção entre 23h e 6h; o link de cada loja tem 20 Mbps, compartilhado com o PDV. |
| Tecnológica | 30 lojas têm servidores com sistema operacional sem suporte; a substituição está prevista para 18 meses. |
| Fornecedor | O WMS e a automação dos centros são atualizados só pelo fornecedor, com acesso remoto por VPN própria; o contrato renova no mês 7. |
| Organizacional | O time do Prumo continua independente até o mês 9, quando passa à estrutura de TI da Jatobá. |
| Contratual e regulatória | E-commerce e PDVs estão no escopo do PCI DSS; dados pessoais sob a LGPD. |

## Arquitetura As-Is

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/case-e-as-is.mmd"
```

<figcaption>Figura 1 — Ambientes da Jatobá e a cobertura atual de verificação: o datacenter é varrido mensalmente sem credenciais; o EDR cobre 72% de estações e servidores; a AWS tem postura configurada pelo time do e-commerce; Azure, Google Cloud, lojas e centros de distribuição não têm verificação; a superfície externa não é descoberta.</figcaption>
</figure>

### Inventário e observações

| Componente | Situação atual |
|:---|:---|
| **Scanner de rede** | Licença para 4.000 IPs; varre mensalmente as sub-redes do datacenter, sem credenciais. Relatório mensal com 61 mil achados, 7.800 deles com CVSS base 9 ou mais. |
| **EDR** | Em 72% das estações e servidores; o inventário de software do agente não é usado pela segurança. Servidores de loja não têm agente. |
| **AWS (e-commerce)** | Postura configurada pelo time do e-commerce; os alertas vão a uma caixa de e-mail que ninguém acompanha. |
| **Azure** | Plataforma de dados e Microsoft 365; nenhuma verificação de postura ativa. |
| **Google Cloud (Prumo)** | Organização própria com 9 projetos; nenhuma verificação; o time do Prumo aplica correções quando lembra. |
| **Lojas** | PDVs com sistema embarcado, servidor de loja e estações; nenhuma verificação; o suporte de campo aplica atualizações do fornecedor do PDV quando chegam. |
| **Centros de distribuição** | WMS e automação de esteiras do fornecedor, com VPN própria do fornecedor; a VPN explorada no incidente era de um dos centros. |
| **Superfície externa** | Nunca descoberta; depois do incidente, uma varredura pontual encontrou 37 serviços expostos fora do inventário, 9 deles do Prumo. |
| **Política** | "Vulnerabilidades críticas corrigidas em 15 dias"; cumprida em 9% dos casos no último trimestre. |
| **Donos** | Todos os achados vão para a fila da infraestrutura; o e-commerce e o Prumo cuidam das suas nuvens por conta própria; nas lojas, ninguém responde. |
| **Exceções** | Planilha com 410 linhas, 60% sem data de término, aprovadas por e-mail pela segurança. |

### Problemas e ameaças observados

- O ativo explorado não estava no inventário; o scanner não sabia que ele existia.
- A vulnerabilidade estava no KEV havia três semanas, mas o critério de prioridade era só o CVSS base.
- 7.800 "críticas" fazem com que nenhuma seja tratada como urgente.
- A infraestrutura recebe achados de aplicações, da nuvem e das lojas que não consegue corrigir.
- O Prumo e os centros de distribuição estão fora de qualquer verificação.
- 30 lojas têm servidores sem suporte, sem plano formal.
- O fornecedor dos centros controla atualizações e acesso, sem prazos de correção no contrato.
- Exceções sem validade nem compensação.

## Tarefas

Produza os entregáveis abaixo. Tempo total sugerido: 5 a 7 horas.

| # | Entregável | Competências | Referência |
|:---|:---|:---|:---|
| 1 | **Análise do As-Is** com os cinco achados mais graves, usando o [modelo de Security Architecture Assessment](../../artifacts/security-architecture-assessment.md) | C3 | Módulo 14 — Aulas 01 e 02 |
| 2 | **Cinco riscos principais em linguagem de negócio**, com probabilidade e impacto qualitativos | C4 | Módulo 3 — Aula 06 |
| 3 | **Requisitos do programa** — ao menos doze — com dono e teste de cada um | C2 | Módulo 14 — Aulas 02, 05 e 06 |
| 4 | **Alternativas** para três decisões — modelo operacional do programa, modelo de priorização e cobertura das lojas —, com matriz de decisão ponderada para cada uma | C5 | Módulo 14 — Aulas 01, 03 e 05 |
| 5 | **Documento do programa** no [modelo de Vulnerability Management Program](../../artifacts/vulnerability-management-program.md), com cobertura, grupos de manutenção, priorização, exceções e indicadores | C6 | Módulo 14 — Aulas 01 a 07 |
| 6 | **Três ADRs**, um para cada decisão do item 4 | C8 | Módulo 2 — Aula 08 |
| 7 | **Controles recomendados**, com referência à SP 800-53 e aos CIS Controls | C7 | Módulo 14 |
| 8 | **Plano de implementação** em ondas até o mês 12, com critério de saída por onda | C9 | Módulo 14 — Aula 04 |
| 9 | **Indicadores** — KPIs e KRIs com fórmula — e **riscos residuais** com dono | C8 | Módulo 14 — Aula 07 |
| 10 | **Resumo executivo** de uma página para o conselho | C10 | Módulo 3 — Aula 08 |

## Rubrica

Use a [rubrica padrão de projetos](../../assessments/rubrics.md), com os sete critérios e os pesos dela (nota final de 0 a 100). Expectativas específicas deste caso:

| Critério (peso) | O que diferencia *Excelente* de *Adequado* |
|:---|:---|
| Segurança (20) | Começa pela superfície externa e pelo KEV em ativos expostos, que explicam o incidente, antes de ampliar a cobertura interna. |
| Cobertura de requisitos (15) | Cobertura medida por superfície, com denominador que não vem da ferramenta que verifica; lojas, centros, Prumo e SaaS no escopo; KRIs e KPIs com fórmula, denominador e mediana, e metas condicionadas ao que já é visto. |
| Justificativas (20) | As matrizes consideram a janela e o link das lojas, o contrato do fornecedor no mês 7, o Prumo independente até o mês 9 e a equipe pequena. |
| Viabilidade operacional (15) | Prazos que a operação consegue cumprir, com grupos de manutenção e ativos sem correção tratados como grupo; dono da correção por tipo de achado; exceções com alçada, compensação e validade que não passa do prazo. |
| Resiliência (10) | A plataforma do programa e a descoberta externa têm monitoração de coleta; o plano não depende de uma única pessoa; o fornecedor dos centros tem alternativa de mitigação quando não corrige no prazo. |
| Custo (10) | O plano cabe nos R$ 2,4 milhões, com custos de implantação e de operação estimados, inclusive depois do primeiro ano, e as alternativas comparadas também pelo custo. |
| Documentação (10) | ADRs com consequências negativas; resumo executivo legível pelo conselho. |

## Referências

- NIST. *SP 800-40 Rev. 4 — Guide to Enterprise Patch Management Planning* — gratuito.
- CISA. *Known Exploited Vulnerabilities Catalog* — gratuito.
- FIRST. *Exploit Prediction Scoring System (EPSS)* e *CVSS v4.0 Specification Document* — gratuitos.
- CISA. *BOD 26-04 — Prioritizing Security Updates Based on Risk* — gratuito; obrigatória apenas para agências federais dos EUA.
- PCI SSC. *PCI DSS v4.0.1 — SAQ D for Service Providers* (r2, janeiro de 2025) — texto dos requisitos 6.3, 11.3 e 12.3.4, usado na solução, no ADR-002 e no ADR-003 — gratuito. O *FAQ 1597* esclarece o alcance do 6.3.3.
- NIST. *SP 800-161 Rev. 1 (Update 1)* — para as cláusulas com o fornecedor dos centros — gratuito.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
