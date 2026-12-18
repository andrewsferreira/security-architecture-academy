---
id: ART-SMA
title: "Modelo: Security Maturity Assessment"
description: Modelo editável de avaliação de maturidade de capacidades de segurança — escopo, método e escala com evidência exigida por nível, capacidades organizadas pelas Funções do NIST CSF 2.0, nível atual e alvo justificado pelo risco, medida de eficácia associada a cada capacidade, perfil atual e alvo, prioridades e reavaliação —, com critérios de qualidade e exemplo preenchido.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Modelo: Security Maturity Assessment

A avaliação de maturidade caracteriza **como** a organização conduz cada capacidade de segurança — de práticas que dependem de pessoas a práticas aplicadas em todo o escopo, medidas e melhoradas com dados — e transforma a diferença entre o atual e o alvo em prioridades. Ela orienta a evolução; quem prova resultado são as medidas de eficácia e de impacto. Fundamentos no [Módulo 3 — Aula 01](../modules/03-governance-risk/01-governance-csf.md) (perfis e Tiers do CSF 2.0) e no [Módulo 3 — Aula 08](../modules/03-governance-risk/08-metrics-maturity-reporting.md) (medidas, maturidade e reporte).

## Quando usar

- Para estabelecer a linha de base antes de um programa ou de um roadmap de segurança.
- Para comparar unidades de negócio ou empresas de um grupo com o mesmo instrumento.
- Depois de uma aquisição, para entender o que a empresa adquirida realmente pratica.
- Na revisão anual do roadmap, para verificar se a evolução aconteceu onde o risco pedia.

## Modelo

```markdown
# Security Maturity Assessment — <Organização ou unidade>

**Versão:** <N> · **Data:** <AAAA-MM-DD> · **Avaliador:** <papel> · **Patrocinador:** <papel>

## 1. Escopo e objetivo

- **Unidade avaliada:** <organização, unidade, empresa do grupo>
- **Ambientes incluídos:** <lista>
- **Objetivo da avaliação:** <linha de base, comparação, aquisição, revisão do roadmap>
- **Decisões que a avaliação vai apoiar:** <lista>

## 2. Método

- **Escala:** níveis 0 a 4 (seção 3)
- **Evidência mínima por nível:** <regra>
- **Entrevistados:** <papéis>
- **Documentos e registros examinados:** <lista>
- **Testes executados:** <lista>
- **Limitações:** <o que não foi possível verificar>

## 3. Escala

| Nível | Descrição | Evidência mínima |
|:---|:---|:---|
| 0 — Inexistente | A prática não existe | — |
| 1 — Inicial | Existe, depende de pessoas, sem padrão | Entrevista |
| 2 — Definido | Documentada e aplicada em parte do escopo | Documento aprovado e amostra de aplicação |
| 3 — Gerenciado | Aplicada em todo o escopo, com dono e medida | Registros de operação em todo o escopo e medida acompanhada |
| 4 — Otimizado | Melhorada com base em medidas e incidentes | Tendência das medidas e melhorias implantadas a partir delas |

## 4. Capacidades e resultado

| Função do CSF 2.0 | Capacidade | Nível atual | Evidência | Nível-alvo | Justificativa do alvo (risco) | Medida de eficácia associada | Lacuna |
|:---|:---|:---|:---|:---|:---|:---|:---|
| <GOVERN / IDENTIFY / PROTECT / DETECT / RESPOND / RECOVER> | <capacidade> | <0–4> | <o que foi visto> | <0–4> | <por quê> | <medida> | <alvo − atual> |

## 5. Perfil e Tier

- **Perfil atual e perfil-alvo:** <resumo por Função, com as categorias do CSF 2.0 mais relevantes>
- **Tier que caracteriza a governança de riscos hoje:** <Partial / Risk Informed / Repeatable / Adaptive>, porque <evidência>
- **Tier pretendido e por quê:** <justificativa pelo risco e pelo custo>

## 6. Prioridades

| Prioridade | Capacidade | Lacuna | Risco reduzido | Esforço | Dono | Prazo |
|:---|:---|:---|:---|:---|:---|:---|

## 7. Cuidados de interpretação

<o que os níveis não dizem; capacidades com evidência fraca; comparações que não devem ser feitas>

## 8. Reavaliação

- **Próxima avaliação:** <data>
- **Gatilhos para reavaliar antes:** <incidente relevante, aquisição, mudança de ambiente>
```

## Orientação por seção

| Seção | Pergunta que responde | Erro comum |
|:---|:---|:---|
| Escopo | O que foi avaliado e para que decisão? | Avaliar "a segurança" sem unidade nem decisão |
| Método | Como o nível foi atribuído, e com que evidência? | Nível por autodeclaração em entrevista |
| Escala | O que diferencia um nível do outro? | Níveis sem evidência mínima, interpretados por cada avaliador |
| Capacidades | O que foi avaliado, em qual Função? | Lista de ferramentas no lugar de capacidades |
| Nível-alvo | Onde a organização precisa estar, e por quê? | Nível 4 em tudo como meta |
| Medida de eficácia | Como saber se a capacidade funciona, além de existir? | Maturidade alta sem medida de resultado |
| Perfil e Tier | Como a organização se descreve no vocabulário do CSF? | Tratar o Tier como nota de maturidade das capacidades |
| Prioridades | O que fazer primeiro? | Ordenar pelo tamanho da lacuna, e não pelo risco |
| Cuidados | O que o resultado não autoriza a concluir? | Comparar unidades avaliadas por métodos diferentes |

## Regras de construção

- **Evidência decide o nível.** Sem registro de operação em todo o escopo, o nível não passa de 2, por melhor que seja a entrevista.
- **O alvo vem do risco.** Cada nível-alvo tem justificativa: capacidade crítica para o risco da unidade pede alvo alto; capacidade de baixo risco pode ficar em 2 (Módulo 3 — Aula 01).
- **Cada capacidade tem uma medida de eficácia** — a maturidade orienta, a medida prova (Módulo 3 — Aula 08).
- **Tiers do CSF 2.0 caracterizam a governança de riscos**, em quatro níveis — Partial, Risk Informed, Repeatable e Adaptive —, e não substituem a escala das capacidades.
- **Mesma escala, mesmo método,** quando o objetivo é comparar unidades.
- A avaliação de uma solução específica é outro instrumento: o [Security Architecture Assessment](security-architecture-assessment.md).

## Critérios de qualidade

- [ ] Escopo, objetivo e decisões apoiadas estão declarados.
- [ ] A escala tem evidência mínima por nível.
- [ ] Cada nível atual cita a evidência que o sustenta.
- [ ] Cada nível-alvo tem justificativa pelo risco.
- [ ] Cada capacidade tem medida de eficácia associada.
- [ ] As prioridades seguem o risco, com dono e prazo.
- [ ] As limitações do método estão registradas.
- [ ] A data e os gatilhos de reavaliação estão definidos.

## Exemplo preenchido

Trecho da avaliação da **subsidiária de serviços financeiros do Grupo Horizonte** (organização fictícia do [Módulo 2](../modules/02-security-architecture/index.md) e do [Módulo 14 — Aula 08](../modules/14-vulnerability-management/08-multi-organization-program.md)), feita para a linha de base do programa federado do grupo.

**1. Escopo e objetivo**

- **Unidade avaliada:** subsidiária de serviços financeiros (crédito a lojistas e cartão próprio).
- **Ambientes:** datacenter próprio da subsidiária, conta própria na nuvem, três SaaS.
- **Objetivo:** linha de base para o perfil-alvo do grupo e para o orçamento do ano seguinte.
- **Decisões apoiadas:** prioridades do roadmap da subsidiária; aprovação do orçamento pelo conselho do grupo.

**2. Método (trecho)**

- **Entrevistados:** gerente de TI, responsável por segurança, dono do sistema de crédito, gerente de risco.
- **Testes executados:** desligamento de teste de um usuário; tentativa de exclusão de backup com conta de produção; amostra de 30 achados de vulnerabilidade.
- **Limitações:** o SaaS de atendimento não forneceu relatório de configuração; a capacidade de recuperação foi avaliada só por documento e por um teste de restauração de arquivo.

**4. Capacidades e resultado (trecho)**

| Função | Capacidade | Atual | Evidência | Alvo | Justificativa do alvo | Medida de eficácia | Lacuna |
|:---|:---|:---|:---|:---|:---|:---|:---|
| GOVERN | Gestão de riscos com donos no negócio | 2 | Registro de riscos aprovado, sem revisão nos últimos 12 meses | 3 | Crédito e cartão concentram o risco do grupo | Riscos críticos revistos no prazo | 1 |
| IDENTIFY | Inventário de ativos | 2 | CMDB sem reconciliação; 18% dos servidores do EDR fora do CMDB | 3 | Base de toda a gestão de vulnerabilidades | Ativos do EDR e da nuvem ausentes do inventário | 1 |
| PROTECT | Acesso privilegiado | 2 | No datacenter e na nuvem, PIM em todos os papéis, aprovações registradas, revisão trimestral; nos três SaaS, não avaliado | 3 | Concentra o risco de comprometimento amplo | Atribuições permanentes fora das contas de emergência | 1 |
| IDENTIFY | Gestão de vulnerabilidades (ID.RA-01; correção em PR.PS-02) | 1 | Varredura mensal sem credenciais; prioridade pelo CVSS base; sem prazos acompanhados | 3 | Cartão próprio no escopo do PCI DSS | Achados "Agir" corrigidos no prazo | 2 |
| DETECT | Monitoramento e detecção | 2 | Eventos no SIEM do grupo; regras padrão; nenhuma técnica testada | 3 | Fraude e acesso indevido a dados de crédito | Técnicas priorizadas detectadas no último teste | 1 |
| RESPOND | Resposta a incidentes | 1 | Plano do grupo, não adaptado; nenhum exercício | 3 | Obrigações de comunicação e impacto em clientes | Tempo até as decisões no tabletop | 2 |
| RECOVER | Recuperação | 2 | Backups diários; teste de restauração de arquivo; cofre na conta de produção | 3 | Disponibilidade do sistema de crédito | Tempo de restauração medido contra o RTO | 1 |

**5. Perfil e Tier**

- **Tier hoje:** *Risk Informed* — práticas de risco aprovadas pela gestão, mas não estabelecidas como política em toda a subsidiária.
- **Tier pretendido:** *Repeatable* em dois anos, porque a subsidiária concentra o risco financeiro do grupo; *Adaptive* não se justifica pelo custo neste ciclo.

**6. Prioridades (trecho)**

| Prioridade | Capacidade | Lacuna | Risco reduzido | Esforço | Dono | Prazo |
|:---|:---|:---|:---|:---|:---|:---|
| 1 | Gestão de vulnerabilidades | 2 | Exploração de vulnerabilidade conhecida no ambiente de cartão | Médio | Gerente de TI | 6 meses |
| 2 | Resposta a incidentes | 2 | Atraso em decisões e comunicações num incidente com dados de clientes | Baixo | Responsável por segurança | 3 meses |
| 3 | Inventário de ativos | 1 | Ativos fora de qualquer controle | Médio | Gerente de TI | 6 meses |

**7. Cuidados de interpretação**

O acesso privilegiado ficou em 2 porque os três SaaS não foram avaliados; no datacenter e na nuvem, a prática atende ao nível 3, e a avaliação dos SaaS pode levá-la ao alvo sem mudança de prática. A recuperação ficou em 2 por falta de teste em escala — o nível real pode ser menor.
