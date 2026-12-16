---
id: CS-B
title: "Caso B — Migração para AWS: Ipê Educação"
description: Estudo de caso de uma instituição de ensino que precisa sair de um colocation em doze meses e levar o ambiente virtual de aprendizagem e o portal do aluno para a AWS — com landing zone, identidade, rede, integração com o ERP que fica on-premises, proteção de dados de alunos, logging e recuperação.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Caso B — Migração para AWS: Ipê Educação

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Estudo de caso · CS-B</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">5 a 7 h</span>
</div>

!!! note "Cenário fictício"

    A Ipê Educação, as pessoas e todos os dados deste estudo são fictícios. Qualquer semelhança com organizações reais é coincidência. A Ipê Educação não tem relação com a Livraria Ipê da avaliação final de Fundamentals.

## Resumo

Você é a arquiteta de segurança da Ipê Educação, uma instituição de ensino superior com cursos presenciais e a distância. O contrato do colocation onde roda a plataforma de ensino termina em doze meses, e a diretoria decidiu migrar para a AWS. Um piloto feito pelos desenvolvedores já está em três contas AWS avulsas — e já expôs documentos de alunos. Sua tarefa é desenhar a fundação na AWS, a migração dos sistemas, a integração com o ERP acadêmico que fica no colocation e a proteção dos dados dos alunos, e defender a proposta para a diretoria.

**Pré-requisitos:** Módulo 9 completo e Aulas 01 a 05, 07, 08 e 10 do Módulo 11. O nível de detalhe esperado é **arquitetural**: estrutura, mecanismos e decisões, não configuração.

**Como fazer este caso:**

1. Leia este enunciado inteiro.
2. Produza os entregáveis da seção [Tarefas](#tarefas) **sem consultar a solução**.
3. Autoavalie-se com a [rubrica](#rubrica).
4. Compare com a [solução de referência](solution.md) e com os ADRs.

## Contexto e objetivos de negócio

A Ipê tem quatro campi e um polo de ensino a distância. A plataforma de ensino — o ambiente virtual de aprendizagem (AVA) — concentra aulas, materiais, entregas de trabalhos e provas online; o portal do aluno mostra notas, financeiro e documentos.

| Indicador | Valor |
|:---|:---|
| Alunos ativos | 85 mil, dos quais 60% a distância |
| Pico de acesso | Semana de provas, quatro vezes por ano: cerca de 12 vezes o acesso médio |
| Equipe de TI | 14 pessoas, das quais 2 dedicadas à segurança; 6 desenvolvedores |
| Indisponibilidade | Na semana de provas, mais de 2 horas de AVA fora do ar obriga a remarcar provas de dezenas de milhares de alunos; fora dela, a diretoria tolera até 8 horas |
| Dados tratados | Dados pessoais de alunos e responsáveis financeiros; notas e histórico; documentos de matrícula; laudos médicos de alunos que pedem atendimento educacional especializado |

**Objetivos declarados pela diretoria:**

1. **Sair do colocation** até o fim do contrato, em doze meses, sem interromper um semestre letivo.
2. **Aguentar a semana de provas** sem quedas — a última teve duas interrupções de mais de uma hora.
3. **Não repetir a exposição de documentos** do piloto, que gerou reclamações de alunos e uma notificação ao encarregado de dados.
4. **Dar autonomia aos desenvolvedores** para publicar várias vezes por semana, sem que isso aumente o risco.

## Restrições

| Tipo | Restrição |
|:---|:---|
| Financeira | Orçamento aprovado de R$ 2,4 milhões para 12 meses, somando migração, serviços e o primeiro ano de nuvem. Valores ilustrativos. |
| Prazo | Contrato do colocation termina no mês 12. Nenhuma mudança relevante na semana de provas nem nas duas semanas anteriores. |
| Equipe | 14 pessoas de TI; nenhuma com experiência prévia de operação de produção em AWS. Uma contratação adicional autorizada. |
| Contratual | O ERP acadêmico permanece no colocation por mais 24 meses, em espaço residual contratado — a renovação já foi negociada só para ele. |
| Tecnológica | O AVA é uma aplicação PHP monolítica; o portal do aluno é uma aplicação Java que lê o ERP diretamente pelo banco. Ambos compartilham um MySQL. |
| Identidade | O Microsoft Entra ID, sincronizado com o Active Directory, já autentica alunos, professores e funcionários no Microsoft 365. |
| Regulatória | LGPD para dados de alunos, responsáveis e funcionários; os laudos médicos são dados de saúde, sensíveis (LGPD, art. 5º, II). |

## Arquitetura As-Is

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/case-b-as-is.mmd"
```

<figcaption>Figura 1 — Arquitetura As-Is da Ipê Educação.</figcaption>
</figure>

### Inventário e observações

| Componente | Situação atual |
|:---|:---|
| **AVA** | PHP monolítico em quatro VMs no colocation, atrás de um balanceador; sessões guardadas no disco local, o que impede escalar horizontalmente sem perder sessões. |
| **Portal do aluno** | Java; consulta o banco Oracle do ERP com uma conta de banco de privilégios amplos e grava no MySQL compartilhado com o AVA. |
| **MySQL compartilhado** | Um servidor para AVA e portal; backup diário em disco do próprio colocation. |
| **ERP acadêmico** | Oracle no colocation; matrículas, notas oficiais, financeiro. Fica por mais 24 meses. |
| **Identidade** | AD sincronizado com o Entra ID; MFA obrigatório só para funcionários administrativos; professores e alunos sem MFA. |
| **Piloto na AWS** | Três contas criadas com cartões corporativos por desenvolvedores, fora de qualquer organização. Doze usuários IAM, sete com chaves de acesso; o pipeline do GitHub usa uma dessas chaves, com `AdministratorAccess`, guardada como segredo do repositório. |
| **Exposição** | Um bucket com documentos de matrícula exportados para testes do piloto ficou com acesso público por cinco semanas; os registros de acesso aos objetos não estavam habilitados. |
| **Conectividade** | VPN IPsec de túnel único entre uma das contas do piloto e o colocation, com rotas para toda a rede do colocation. |
| **Logs** | Logs locais nos servidores do colocation, por 15 dias; nas contas AWS, apenas a trilha padrão de cada conta, sem envio a lugar nenhum. Não há SIEM. |

### Problemas e ameaças observados

- O pipeline tem uma chave de longa duração com privilégio total — quem obtiver o segredo do repositório controla a conta.
- Sem organização, não há guardrail que impeça repetir a exposição do bucket, nem trilha que um administrador da conta não possa apagar.
- A VPN de túnel único com rotas para toda a rede faz do piloto um caminho para o ERP e para o AD.
- O portal lê o ERP com conta de banco ampla; um portal comprometido entrega o banco do ERP.
- Alunos e professores sem MFA são o alvo mais provável de roubo de credenciais — e o AVA guarda provas e notas.
- A exposição do bucket não pode ser investigada por falta de registro de acesso aos objetos.

## Tarefas

Produza os entregáveis abaixo. Tempo total sugerido: 5 a 7 horas.

| # | Entregável | Competências | Referência |
|:---|:---|:---|:---|
| 1 | **Análise do As-Is** com os cinco achados mais graves, usando o [modelo de Security Architecture Assessment](../../artifacts/security-architecture-assessment.md) | C3 | Módulo 9 — Aula 01; Módulo 11 — Aula 11 |
| 2 | **Cinco riscos principais em linguagem de negócio**, com probabilidade e impacto qualitativos, incluindo o tratamento do incidente do bucket | C4 | Módulo 3 — Aula 06 |
| 3 | **Requisitos de segurança** — ao menos doze, classificados e rastreáveis — usando a [Security Requirements Specification](../../artifacts/security-requirements-specification.md) | C2 | Módulo 4 — Aula 06 |
| 4 | **Estratégia de migração** por sistema (AVA, portal, MySQL, ERP), com uma das estratégias dos 7 Rs e a justificativa | C5 | Módulo 8 — Aula 07 |
| 5 | **Alternativas** para três decisões — fundação da landing zone, identidade do pipeline e integração com o ERP —, com matriz de decisão ponderada para cada uma | C5 | Módulo 9 — Aulas 02 e 03; Módulo 11 — Aulas 01 e 09 |
| 6 | **Arquitetura To-Be** nas visões conceitual e lógica, com a estrutura de contas e OUs | C6 | Módulo 9 — Aulas 02 e 07 |
| 7 | **Três ADRs**, um para cada decisão do item 5 | C8 | Módulo 2 — Aula 08 |
| 8 | **Controles recomendados** por camada, com referência à SP 800-53 e aos CIS Controls | C7 | Módulo 9 |
| 9 | **Plano de implementação** em ondas até o mês 12, respeitando a semana de provas | C9 | Módulo 11 — Aula 11 |
| 10 | **Indicadores de sucesso**, **riscos residuais** com dono e **resumo executivo** de uma página | C8, C10 | Módulo 3 — Aula 08 |

## Rubrica

Use a [rubrica padrão de projetos](../../assessments/rubrics.md). Expectativas específicas deste caso:

| Critério | O que diferencia *Excelente* de *Adequado* |
|:---|:---|
| Segurança | Trata a fundação (organização, guardrails, trilha protegida) antes dos workloads e elimina as credenciais de longa duração do pipeline e das pessoas. |
| Cobertura de requisitos | Requisitos cobrem os quatro objetivos, inclusive a autonomia dos desenvolvedores e a semana de provas. |
| Justificativas | As matrizes consideram a equipe sem experiência em AWS e o prazo do colocation; requisitos obrigatórios funcionam como filtro. |
| Viabilidade operacional | O plano respeita a semana de provas e não depende de uma equipe que a Ipê não tem. |
| Resiliência | A recuperação cumpre as tolerâncias declaradas para a semana de provas e fora dela, com backup que sobrevive a uma conta de workload comprometida. |
| Proteção de dados | Laudos médicos tratados como dados sensíveis; exposição do bucket tratada também como incidente, não só como correção técnica. |
| Documentação | ADRs com consequências negativas; resumo executivo legível por quem não é técnico. |

## Referências

- AWS. *AWS Security Reference Architecture*. <https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/welcome.html> — gratuito.
- AWS. *Security best practices in IAM*. <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html> — gratuito.
- GitHub. *OpenID Connect reference — GitHub Actions* — formatos do `sub` por ambiente e por ramo — gratuito.
- AWS. *About the migration strategies (7 Rs)* — AWS Prescriptive Guidance — gratuito.
- AWS. *Disaster Recovery of Workloads on AWS* — gratuito.
- Brasil. *Lei nº 13.709/2018 (LGPD)*; ANPD. *Resolução CD/ANPD nº 15/2024* — comunicação de incidente de segurança.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-11-04 |
