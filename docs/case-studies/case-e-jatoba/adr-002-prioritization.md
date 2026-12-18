---
title: "ADR-002 — Modelo de decisão para a priorização"
description: Decisão de arquitetura do Caso E sobre como a Jatobá Varejo prioriza vulnerabilidades — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-12-17
sources: [PCI-DSS-401, PCI-SAQ-D-SP-401, PCI-FAQ-1597, CISA-BOD-26-04, CISA-KEV, CISA-SSVC, FIRST-EPSS, FIRST-CVSS-4]
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-002 — Modelo de decisão para a priorização

**Status:** Aceita (exemplo do Caso E) · **Data:** 2026-11-04 · **Decisores:** arquiteto de segurança, CISO · **Consultados:** donos dos domínios, responsável pela conformidade com o PCI DSS

## Contexto

A política manda corrigir em 15 dias toda vulnerabilidade com CVSS base 9 ou mais. São 7.800 achados; o prazo é cumprido em 9% dos casos. A vulnerabilidade explorada no incidente estava no KEV havia três semanas, num equipamento fora do inventário; mesmo que ele fosse verificado, ela seria só mais uma entre as 7.800. O e-commerce e os PDVs estão no escopo do PCI DSS.

## Requisitos e riscos relacionados

- VMREQ-02 e VMREQ-08 da [solução do caso](solution.md#requisitos-do-programa).
- Riscos R1 e R3.

## Alternativas consideradas

- **A — CVSS base com limiar maior:** manter o critério, subir o limiar para 9,5 e o prazo para 30 dias.
- **B — Modelo de decisão:** quatro categorias com KEV, EPSS, exposição do ativo, criticidade e escopo PCI, cada uma com prazo-teto (Módulo 14 — Aula 05).
- **C — Árvore do SSVC da CISA sem adaptação:** usar os pontos de decisão e os resultados *Track*, *Track\**, *Attend* e *Act* tal como publicados.

| Critério | Peso | A — CVSS base com limiar maior | B — Modelo de decisão | C — SSVC sem adaptação |
|:---|:---|:---|:---|:---|
| Foco no risco real | 3 | 1 | 3 | 2 |
| Explicação e auditoria | 2 | 3 | 3 | 2 |
| Carga que a operação consegue cumprir | 2 | 1 | 3 | 3 |
| Esforço de manutenção do modelo | 1 | 3 | 2 | 1 |
| **Total ponderado** | | **14** | **23** | **17** |

Pesos: o incidente expôs uma falha de cobertura, tratada no [ADR-001](adr-001-operating-model.md) e no [ADR-003](adr-003-store-coverage.md), e uma de foco, tratada aqui (peso 3); explicar por que um achado tem aquele prazo e cumprir a carga pesam 2 — o conselho quer prazos cumpridos; manter o modelo pesa 1. C fica com 2 no foco porque a árvore publicada não traz o escopo PCI nem os grupos de manutenção da Jatobá, e com 1 na manutenção porque, mesmo sem adaptar a árvore, o SSVC exige definir e manter, ativo a ativo, a prevalência na missão e o impacto no bem-estar público — trabalho que a equipe não tem no primeiro ano.

## Decisão

Vamos adotar um **modelo de decisão em quatro categorias**: **Agir** (exploração confirmada em ativo exposto à internet, ou em ativo no escopo PCI acessível a partir da rede de lojas, ou exploração automatizável e com controle total em ativo exposto, mesmo fora do KEV; 3 dias, com verificação de comprometimento); **Atender** (exploração confirmada em ativo interno, ou, em ativo exposto, exploração automatizável ou com controle total, mas não os dois, ou EPSS acima do limiar aprovado em ativo crítico; 14 dias); **Acompanhar de perto** (CVSS-BTE alto em ativo crítico, sem sinal de exploração; 30 dias); **Acompanhar** (ciclo de rotina do grupo, de até um mês, com teto de 60 dias se o ativo é exposto ou a exploração é automatizável, e de 90 dias nos demais casos). As condições são as do Módulo 14 — Aula 05, mais a do escopo PCI, que é própria da Jatobá; a aula compara o modelo, linha a linha, com a BOD 26-04 da CISA, que é referência, e não obrigação para a empresa. O modelo relê o KEV e o EPSS diariamente, registra o valor e a data usados e é revisto trimestralmente.

**Exploração confirmada** é a falha no KEV **ou** o registro de exploração real por fonte confiável — aviso do fabricante, de um CERT ou inteligência própria —, com fonte e data. Varredura, pesquisa e prova de conceito não bastam. Quando um achado cabe em mais de uma linha, vale a de menor prazo.

A verificação em "Agir" não substitui a resposta a incidentes: **indício de comprometimento abre um incidente**, com registro próprio, e o achado segue aberto até a correção ser validada. O prazo de 14 dias de "Atender" supõe segmentação testada; onde ela falta, vale o prazo de "Agir".

**No escopo do PCI DSS, as categorias não substituem o requisito 6.3.3.** Ele tem alcance exato: nos componentes no escopo, o patch ou a atualização de segurança **aplicável** a uma vulnerabilidade crítica, pela classificação que o requisito 6.3.1 exige, é instalado em até **um mês do lançamento do patch/atualização** — e não da descoberta. Vale também quando o achado está em "Acompanhar de perto" ou "Acompanhar".

**O resto é regra própria da Jatobá, e não do padrão:** os prazos das quatro categorias; o prazo de falhas sem patch, de erros de configuração e de componentes fora do escopo; e a escolha do menor prazo quando os dois diferem. O 6.3.3 pede prazo definido pela entidade, conforme a avaliação de risco, para os demais patches aplicáveis: as categorias cumprem esse papel. A exceção interna não dispensa a conversa com o avaliador.

## Consequências

- **Positivas:** a fila urgente deixa de ter 7.800 achados e passa a ter só os que trazem sinal de exploração ou exposição — a estimativa é de dezenas em "Agir", a confirmar na primeira classificação; cada prazo tem uma justificativa auditável; a entrada de um CVE no KEV reclassifica o achado no mesmo dia.
- **Negativas:** o modelo depende do inventário — exposição e criticidade erradas geram categoria errada; o limiar do EPSS não tem dados próprios no primeiro ano; para falhas exploradas antes de entrar no KEV, o modelo depende dos avisos dos fornecedores e de CERTs, porque inteligência própria a Jatobá ainda não tem.
- **Neutras:** o CVSS continua no modelo, com a nomenclatura CVSS-BTE declarada, para ordenar dentro das categorias.

## Risco residual

Uma falha explorada fora do KEV **de que ninguém avisou a Jatobá** continua em "Acompanhar" se o ativo é interno e não crítico. É uma lacuna de inteligência: quando o aviso chega, o achado passa a "Atender" no mesmo dia. Em ativo exposto, o risco é outro: o modelo depende de saber se a exploração é automatizável e se dá controle total, e, sem esse dado, assume o pior caso. O residual é tratado com a assinatura de avisos dos fornecedores críticos como fonte de "exploração confirmada", com a revisão trimestral do modelo e com a detecção na borda (Módulo 15 — Aula 03). **Dono do risco:** dono do programa.

## Verificação

- Recalcular a categoria de uma amostra de 30 achados a partir dos sinais registrados.
- Inclusão simulada de um CVE no KEV: reclassificação em até 24 horas.
- Aviso simulado de um fornecedor, sobre falha fora do KEV, em ativo interno não crítico e com EPSS baixo: o achado sai de "Acompanhar" e vai a "Atender", 14 dias; se a segmentação do ativo não foi testada, ao prazo de "Agir", 3 dias.
- Relatório trimestral com a distribuição por categoria e os achados que mudaram de categoria.

Fonte do alcance do requisito 6.3.3: PCI SSC, *SAQ D for Service Providers* (PCI DSS v4.0.1, r2), p. 53 e 54, lido em 2026-12-16, e *FAQ 1597*, <https://www.pcisecuritystandards.org/faqs/1597/>, lido em 2026-12-17. O padrão integral exige aceite de licença e não foi lido.

## Revisão

Trimestral no primeiro ano; depois, semestral.

## Relacionamentos

- Depende do [ADR-001](adr-001-operating-model.md): as categorias definem os prazos de cada fila.
- Relaciona-se ao [ADR-003](adr-003-store-coverage.md): os PDVs são ativos no escopo PCI.
