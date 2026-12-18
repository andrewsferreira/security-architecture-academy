---
title: "ADR-003 — Agente leve para a cobertura das lojas"
description: Decisão de arquitetura do Caso E sobre como verificar os PDVs e servidores das 140 lojas da Jatobá Varejo — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-12-17
sources: [PCI-DSS-401, PCI-SAQ-D-SP-401, PCI-FAQ-1597]
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-003 — Agente leve para a cobertura das lojas

**Status:** Aceita (exemplo do Caso E) · **Data:** 2026-11-04 · **Decisores:** arquiteto de segurança, gerente de lojas · **Consultados:** suporte de campo, fornecedor do PDV, responsável pela conformidade com o PCI DSS

## Contexto

As 140 lojas têm de 8 a 15 PDVs com sistema embarcado, um servidor de loja e estações, e nenhuma verificação. O link de cada loja tem 20 Mbps, compartilhado com o PDV; a manutenção só é aceita entre 23h e 6h. Trinta servidores de loja têm sistema operacional sem suporte, com troca prevista para 18 meses. Os PDVs estão no escopo do PCI DSS.

## Requisitos e riscos relacionados

- VMREQ-06 e VMREQ-13 da [solução do caso](solution.md#requisitos-do-programa).
- Riscos R2, R3 e R5.

## Alternativas consideradas

- **A — Varredura autenticada a partir do datacenter:** o scanner central varre as lojas pelos links, à noite, com credenciais.
- **B — Agente leve:** agente nos PDVs e servidores de loja, com inventário local e envio compactado na janela noturna; os 30 servidores sem suporte formam grupo sem correção.
- **C — Fornecedor do PDV:** o fornecedor do sistema de PDV relata as vulnerabilidades e aplica as correções, sob contrato.

| Critério | Peso | A — Varredura pelos links | B — Agente leve | C — Fornecedor do PDV |
|:---|:---|:---|:---|:---|
| Profundidade da cobertura | 3 | 2 | 3 | 2 |
| Impacto na operação da loja | 2 | 1 | 3 | 3 |
| Custo | 2 | 3 | 2 | 1 |
| Dependência de terceiros | 1 | 3 | 2 | 1 |
| **Total ponderado** | | **17** | **21** | **15** |

Pesos: o objetivo é enxergar o que roda nas lojas (peso 3); o impacto na operação e o custo pesam 2 — o link é compartilhado com o PDV e o orçamento é fixo; a dependência pesa 1. A fica com 1 no impacto porque a varredura de 140 lojas por links de 20 Mbps disputa banda com o PDV mesmo à noite, quando há fechamento de caixa; C fica com 2 na profundidade porque o fornecedor cobre o PDV, mas não o servidor de loja nem as estações.

## Decisão

Vamos usar **agente leve** nos PDVs e servidores de loja. O agente coleta o inventário de software e configuração localmente e envia os dados compactados entre 23h e 6h; a implantação começa por 10 lojas piloto, com medição do consumo do link, e segue em lotes de 20 lojas. As correções seguem o grupo de manutenção GM-LOJAS, com lote piloto de 5 lojas e reversão. Os 30 servidores sem suporte formam o grupo GM-LOJAS-SEM-SUPORTE: segmentação, bloqueio de saída à internet e EDR compatível até a troca. O fornecedor do PDV passa a ter prazos de correção no contrato, para o que só ele pode corrigir.

## Consequências

- **Positivas:** cobertura com profundidade de agente sem disputar banda no horário de venda; inventário das lojas reconciliado com o sistema central de PDV; evidência de verificação para o PCI DSS.
- **Negativas:** o agente precisa ser compatível com o sistema embarcado dos PDVs, o que só o piloto confirma; mais um agente para manter nas lojas; até o fim do piloto, as lojas seguem sem verificação.
- **Neutras:** a correção continua com o suporte de campo e o fornecedor do PDV; muda o que se sabe e quando.

## Risco residual

Se o agente não for compatível com parte dos PDVs, esses equipamentos ficam sem verificação de profundidade. O residual é tratado com varredura autenticada noturna como alternativa para esses modelos e com a cláusula de relatório do fornecedor do PDV. **Dono do risco:** gerente de lojas.

## Verificação

- Piloto em 10 lojas: consumo do link na janela e no horário de venda, comparado à linha de base.
- Inventário das 140 lojas na plataforma comparado ao sistema central de PDV.
- Revisão semestral do grupo sem suporte: segmentação e bloqueio de saída testados.
- Requisitos do PCI DSS da seção seguinte conferidos com o avaliador antes do fim do piloto.

## Requisitos do PCI DSS v4.0.1 para as lojas

| Requisito | O que pede | Nesta decisão |
|:---|:---|:---|
| 11.3.1 | Varredura interna ao menos a cada três meses, correção das vulnerabilidades altas e críticas, nova varredura que confirme e independência de quem executa | Coleta noturna do agente; relatório trimestral do programa, e não do suporte de campo |
| 11.3.1.2 | Varredura interna autenticada, com documentação dos sistemas que não aceitam credenciais. A ferramenta pode rodar no próprio host ou pela rede | Sustenta o agente como alternativa à varredura pelos links; PDV incompatível vai para a lista documentada |
| 11.3.1.3 | Nova varredura interna depois de mudança significativa | Troca dos 30 servidores e atualização do PDV disparam a coleta |
| 11.3.2 | Varredura externa ao menos a cada três meses, por fornecedor aprovado (ASV) | O agente **não** atende: e-commerce e endereços expostos ficam com a varredura externa |
| 6.3.3 | Patches e atualizações de segurança **aplicáveis**: os de vulnerabilidades críticas (classificação do 6.3.1), instalados em até um mês do lançamento do patch/atualização; os demais, no prazo que a entidade define conforme a sua avaliação de risco | Vale para os componentes **no escopo** e para o que tem patch. Se os 30 servidores estiverem nele, uma vulnerabilidade sem correção do fabricante não pode ser tratada por esta via. Os prazos por categoria do [ADR-002](adr-002-prioritization.md) são regra própria da Jatobá |
| 12.3.4 | Revisão, ao menos a cada 12 meses, das tecnologias em uso: se ainda recebem correções e, para as obsoletas, um plano aprovado pela alta direção | Se estiverem no escopo, os 30 servidores entram na revisão, com o plano de troca em 18 meses aprovado |

**O escopo dos 30 servidores não está definido no caso.** O enunciado confirma só o e-commerce e os PDVs. Antes de concluir, a Jatobá levanta se o servidor de loja armazena, processa ou transmite dado de cartão, se tem conexão sem restrição com os PDVs e se pode afetar a segurança deles. A segmentação e o EDR reduzem o risco, mas não provam que estão fora nem que estão conformes. Se estiverem no escopo, a Jatobá precisa levar ao avaliador um controle compensatório, tirá-los do escopo ou antecipar a troca.

Fonte: PCI SSC, *PCI DSS v4.0.1 — SAQ D for Service Providers*, r2, janeiro de 2025, p. 53, 54, 98 a 101 e 114, lido em 2026-12-16. Foi usado pelo texto dos requisitos; o questionário que a Jatobá preenche, como comerciante, é outro. O alcance do 6.3.3 foi conferido também no FAQ 1597 do PCI SSC, lido em 2026-12-17.

## Revisão

Ao fim do piloto e anualmente.

## Relacionamentos

- Depende do [ADR-001](adr-001-operating-model.md): os achados vão à fila do domínio lojas.
- Relaciona-se ao [ADR-002](adr-002-prioritization.md): PDVs no escopo PCI acessíveis a partir da rede de lojas podem entrar em "Agir".
