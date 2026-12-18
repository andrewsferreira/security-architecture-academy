---
title: Avaliações
description: Estratégia de avaliação baseada em competências da Security Architecture Academy — tipos de avaliação, formatos de questão, critérios de aprovação e gabaritos separados.
---

# Avaliações

As avaliações verificam **competências**, não memorização. Elas pedem que o estudante analise diagramas, encontre erros, escolha controles, compare propostas e defenda decisões — as mesmas tarefas de um arquiteto de segurança.

## Tipos de avaliação

<!-- assessments:start -->

| Avaliação | Quando | Objetivo | Status |
|:---|:---|:---|:---|
| [Avaliação diagnóstica de fundamentos](diagnostic-fundamentals.md) | Antes do Módulo 2 | Identificar lacunas do Módulo Inicial e do Módulo 1 | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação do Módulo Inicial](m00-foundations.md) | Fim do Módulo Inicial | Infraestrutura, redes, segmentação e leitura de diagramas | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação do Módulo 1](m01-security-fundamentals.md) | Fim do Módulo 1 | Propriedades, princípios, criptografia, risco e modelos | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação integradora do Módulo Inicial ao Módulo 2](fundamentals-final.md) | Ao fim do Módulo 2 | Integrar Módulo Inicial, Módulo 1 e Módulo 2 em um cenário empresarial | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação do Módulo 2](m02-security-architecture.md) | Fim do Módulo 2 | Verificar o raciocínio arquitetural básico | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação integradora do Nível 1](level-1-integrative.md) | Fim do Módulo 4 | Integrar governança, riscos, controles e threat modeling (Módulos 2, 3 e 4) em um cenário empresarial | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação intermediária (Níveis 1 e 2)](level-2-intermediate.md) | Fim do Módulo 8 | Integrar rede, identidade, Zero Trust, legados e recuperação (Módulos 5 a 8), com risco e threat modeling dos Módulos 3 e 4, em um cenário empresarial | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud](level-3-integrative.md) | Fim do Módulo 11 | Avaliação integradora do Nível 3: AWS, Azure, Google Cloud e arquitetura híbrida (Módulos 9 a 11) em um cenário empresarial, inclusive a decisão de adotar ou não mais uma nuvem | <span class="saa-status saa-status--published">Published</span> |
| [Avaliação Integradora — Arquitetura de Segurança Aplicada](level-4-integrative.md) | Fim do Módulo 15 | Avaliação integradora do Nível 4: aplicações, dados, vulnerabilidades e operações (Módulos 12 a 15) em um cenário empresarial, inclusive o que é caso de correção e o que é incidente | <span class="saa-status saa-status--published">Published</span> |

<!-- assessments:end -->

Estão planejadas a avaliação **final**, após o Nível 5, com cenários executivos, e a **avançada em inglês**, no estilo de raciocínio do CISSP e do ISSAP, sem reproduzir questões oficiais. Os módulos sem avaliação própria são verificados pelas avaliações integradoras e pelos estudos de caso.

## Formatos de questão

| Formato | O que verifica | Exemplo |
|:---|:---|:---|
| Fundamentos | Conceitos e terminologia | Diferença entre padrão e baseline |
| Situacional | Aplicação a um cenário | Qual controle compensatório para um sistema sem suporte |
| Análise de diagrama | Leitura de arquitetura | Quais fluxos cruzam trust boundaries sem autenticação |
| Identificação de erros | Senso crítico | O que está errado neste ADR |
| Seleção de controles | Raciocínio por camadas | Combinação mínima de controles para um risco |
| Justificativa de decisão | Argumentação | Defender a alternativa B diante de restrição de orçamento |
| Estudo de caso executivo | Comunicação com o negócio | Resumo de uma página para o CISO |

## Regras de toda questão

- Alternativas **plausíveis**: distratores representam erros que profissionais realmente cometem.
- Gabarito com **resposta correta, explicação técnica, justificativa de cada alternativa incorreta** e a aula ou referência relacionada.
- **Gabaritos em arquivos separados**, na seção [Gabaritos](answers/diagnostic-fundamentals.md), para que a avaliação possa ser feita sem ver as respostas.
- Questões **originais**, em português, com terminologia técnica em inglês.

## Critérios de aprovação

| Avaliação | Mínimo para avançar |
|:---|:---|
| Diagnóstica | 70% em cada seção |
| De módulo | 70% no total e nenhuma questão dissertativa avaliada como *Insuficiente* |
| Intermediária e final | 70% no total |
| Integradoras dos Níveis 3 e 4 | 70% no total, nenhuma tarefa *Insuficiente* e nenhum erro crítico |
| Estudos de caso e projeto final | Nenhum critério *Insuficiente* na [rubrica](rubrics.md) |

O resultado não é uma nota de certificação: é um **sinal de progresso**. Quem não atinge o mínimo recebe, no gabarito, a indicação das aulas a revisar.
