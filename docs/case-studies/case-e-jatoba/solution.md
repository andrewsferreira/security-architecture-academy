---
title: "Caso E — Solução de referência"
description: Solução de referência do Caso E (Jatobá Varejo) — análise do As-Is, riscos, requisitos do programa, alternativas para modelo operacional, priorização e cobertura das lojas, documento do programa, arquitetura To-Be, controles, plano em ondas, indicadores, riscos residuais e resumo executivo.
status: published
last_updated: 2026-12-17
sources: [PCI-DSS-401, PCI-SAQ-D-SP-401, PCI-FAQ-1597, CISA-BOD-26-04, CISA-KEV, FIRST-EPSS, FIRST-CVSS-4, NIST-SP800-40-R4]
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Caso E — Solução de referência

!!! warning "Faça o caso antes de ler"

    Esta página contém a solução de referência do [Caso E](index.md). Ela é **uma** solução defensável, não a única: propostas diferentes podem ser igualmente boas se estiverem bem justificadas. Use-a para comparar raciocínios, não para conferir respostas literais.

## Análise do As-Is

A Jatobá tem **ferramentas, não um programa** (Módulo 14 — Aula 01): um scanner que só conhece o datacenter, um EDR cujo inventário ninguém usa, uma postura na AWS sem dono e quatro ambientes sem nenhuma verificação. O incidente nasceu exatamente na lacuna entre o inventário e a superfície real.

| Domínio | Situação | Resultado | Evidência e método |
|:---|:---|:---|:---|
| Inventário | Scanner limitado às sub-redes conhecidas; 37 serviços expostos fora do inventário | Não atende | Varredura externa pontual comparada ao CMDB (testar) |
| Cobertura | Datacenter sem credenciais; Azure, Google Cloud, lojas e centros sem verificação | Não atende | Lista de alvos do scanner e do EDR comparada ao inventário (examinar) |
| Priorização | CVSS base ≥ 9, sem sinais de exploração | Não atende | Política e relatório mensal (examinar) |
| Donos | Fila única da infraestrutura | Não atende | Amostra de 50 chamados por tipo de achado (examinar) |
| Prazos | 9% cumpridos | Não atende | Relatório do ITSM (examinar) |
| Exceções | 410 linhas, 60% sem data, aprovadas pela segurança | Não atende | Planilha (examinar) |
| Fornecedores | Sem prazos de correção no contrato dos centros | Não atende | Contrato (examinar) |
| Medição | Total de achados e contagem por severidade | Parcial | Relatório ao conselho (examinar) |

### Cinco achados mais graves

| ID | Achado | Por que é grave |
|:---|:---|:---|
| SAA-01 | Superfície externa não descoberta; 37 serviços expostos fora do inventário | O incidente entrou por um deles; o próximo também pode |
| SAA-02 | Priorização só pelo CVSS base, sem KEV nem exposição | A vulnerabilidade explorada estava no KEV havia três semanas. Mesmo com o equipamento no inventário, ela seria só mais uma entre 7.800 "críticas" |
| SAA-03 | Lojas, centros de distribuição, Azure e Prumo sem verificação | Metade dos ambientes, incluindo os PDVs no escopo do PCI DSS, é invisível |
| SAA-04 | Fila única da infraestrutura para todos os achados | Achados chegam a quem não consegue corrigir; 9% de prazos cumpridos |
| SAA-05 | Exceções sem validade nem compensação; fornecedor dos centros sem prazos de correção | Riscos aceitos por ninguém, inclusive o do equipamento explorado |

## Análise de riscos

| ID | Risco (linguagem de negócio) | Probabilidade | Impacto | Achados |
|:---|:---|:---|:---|:---|
| R1 | Nova invasão por serviço exposto que a empresa não sabe que tem | Alta | Alto | SAA-01, SAA-02 |
| R2 | Ransomware nas lojas ou nos centros paralisando vendas e expedição | Média | Alto | SAA-03, SAA-05 |
| R3 | Vazamento de dados de cartão a partir de PDV ou do e-commerce, com consequências contratuais com as bandeiras e a adquirente | Média | Alto | SAA-03 |
| R4 | O conselho não consegue saber se a empresa está exposta nem cobrar quem responde | Alta | Médio | SAA-04, SAA-05 |
| R5 | Correções emergenciais em lojas no horário comercial derrubando o PDV | Média | Médio | Plano de transição |

## Requisitos do programa

| ID | Requisito | Dono | Teste |
|:---|:---|:---|:---|
| VMREQ-01 | Toda a superfície externa da Jatobá e do Prumo é descoberta semanalmente e reconciliada com o inventário | Dono do programa | Serviço exposto de teste aparece na descoberta e gera ativo sem dono |
| VMREQ-02 | Vulnerabilidades do KEV em ativos expostos são identificadas em até 24 horas da inclusão no catálogo | Dono do programa | Inclusão simulada de um CVE presente no ambiente; tempo até o achado "Agir" |
| VMREQ-03 | Cada ativo do inventário tem dono, criticidade, exposição e grupo de manutenção | Gerente de infraestrutura | Amostra de 100 ativos sem campo vazio |
| VMREQ-04 | Servidores e estações do datacenter e das nuvens têm verificação autenticada ou por agente | Gerente de infraestrutura | Amplitude e profundidade medidas contra o total das fontes independentes |
| VMREQ-05 | Postura das três nuvens avaliada contra a mesma referência, com achados na plataforma | Gerente de plataforma | Achado de postura de cada nuvem na plataforma |
| VMREQ-06 | PDVs e servidores de loja têm verificação por agente leve, sem uso do link no horário de venda | Gerente de lojas | Consumo do link medido no piloto; achados de 10 lojas na plataforma |
| VMREQ-07 | Sistemas dos centros de distribuição são monitorados passivamente e o fornecedor reporta e corrige dentro de prazos contratuais | Diretor de logística | Inventário passivo comparado à lista do fornecedor; relatório mensal do fornecedor |
| VMREQ-08 | A prioridade segue o modelo de decisão com KEV, EPSS, exposição, criticidade e escopo PCI, com prazos por categoria | Dono do programa | Recalcular a categoria de uma amostra a partir dos sinais registrados |
| VMREQ-09 | Cada achado é encaminhado ao dono da correção pelo tipo e pelo inventário | Dono do programa | Amostra de 50 achados com dono coerente com o tipo |
| VMREQ-10 | Prazo vencido sem correção nem exceção escala no mesmo dia ao dono do ativo e ao dono do risco | Dono do programa | Registros de escalonamento no mês |
| VMREQ-11 | Exceções têm dono do risco na alçada, compensação validada, validade até o prazo-teto da categoria e reabertura por mudança de categoria | CISO | 100% das exceções completas; reabertura simulada |
| VMREQ-12 | Achados só fecham por verificação válida: coleta posterior à correção, sem erro e com profundidade equivalente | Operação da plataforma | Amostra de fechados com evidência; agente parado em uma loja de teste não fecha achado |
| VMREQ-13 | Ativos sem correção formam grupo de manutenção com alternativa aprovada e revisão semestral | Gerente de infraestrutura | Plano do grupo e registro da última revisão |
| VMREQ-14 | O conselho recebe trimestralmente cinco KRIs com fórmula e cobertura por ambiente | Dono do programa | Relatório trimestral com as fichas dos indicadores |

## Alternativas e trade-offs

**Modelo operacional do programa** ([ADR-001](adr-001-operating-model.md)) — pesos: responsabilização pela correção 3, visão única e resposta transversal 3, esforço com a equipe 2, custo 1.

| Alternativa | Total |
|:---|:---|
| A — Segurança opera tudo e acompanha todos os achados | 16 |
| B — Programa central, plataforma única e donos da correção por domínio | **24** |
| C — Cada área com sua ferramenta, relatório consolidado | 17 |

**Modelo de priorização** ([ADR-002](adr-002-prioritization.md)) — pesos: foco no risco real 3, explicação e auditoria 2, carga que a operação consegue cumprir 2, esforço de manutenção do modelo 1.

| Alternativa | Total |
|:---|:---|
| A — CVSS base ≥ 9,5 em 30 dias | 14 |
| B — Modelo de decisão com KEV, EPSS, exposição, criticidade e escopo PCI | **23** |
| C — Árvore do SSVC da CISA sem adaptação | 17 |

**Cobertura das lojas** ([ADR-003](adr-003-store-coverage.md)) — pesos: profundidade da cobertura 3, impacto na operação da loja 2, custo 2, dependência de terceiros 1.

| Alternativa | Total |
|:---|:---|
| A — Varredura autenticada a partir do datacenter, pelos links das lojas | 17 |
| B — Agente leve em PDVs e servidores, com coleta na janela noturna | **21** |
| C — Fornecedor do PDV relata e corrige, sob contrato | 15 |

## Documento do programa (trechos)

Os trechos abaixo seguem o [modelo de Vulnerability Management Program](../../artifacts/vulnerability-management-program.md).

**Cobertura por superfície — alvo do mês 12**

O total vem de fontes que **não são** a ferramenta que verifica. Se o agente dissesse quantas estações existem, a cobertura do agente daria 100% sempre. O que a ferramenta encontra fora do total vira ativo sem dono e entra no denominador do mês seguinte.

| Superfície | Fonte do total (denominador) | Técnica | Amplitude alvo | Profundidade | Frequência | Dono da cobertura |
|:---|:---|:---|:---|:---|:---|:---|
| Superfície externa | Registros de domínio, DNS, faixas de IP e contas de nuvem da Jatobá e do Prumo | Descoberta e varredura externas | 100% do registrado nessas fontes | Não autenticada | Semanal | Segurança |
| Datacenter | CMDB, AD, virtualizador e DHCP | Agente e varredura autenticada | 98% do total dessas fontes | Autenticada | Semanal | Infraestrutura |
| Estações | AD e registro de patrimônio | Inventário do agente | 98% das estações dessas fontes, inclusive as das lojas (hoje, 72% de estações e servidores) | Agente | Contínua | Suporte |
| AWS, Azure, Google Cloud | Contas, assinaturas e projetos da organização e das faturas | Postura e imagens | 100% das contas, assinaturas e projetos | Configuração e imagem | Contínua | Plataforma; e-commerce e Prumo para as suas cargas |
| Lojas | Sistema central de PDV e registro de patrimônio | Agente leve | 100% dos PDVs e servidores | Agente | Diária, coleta entre 23h e 6h | Gerência de lojas |
| Centros de distribuição | Lista contratual do fornecedor e tabelas dos switches | Monitoração passiva e relatório do fornecedor | 100% dos ativos de rede dos centros | Passiva | Contínua | Logística, com o fornecedor |
| SaaS | Contratos, faturas e entradas pelo provedor de identidade | Postura de configuração e avisos do fornecedor | SaaS críticos | Configuração | Mensal | Donos dos SaaS |

**Grupos de manutenção (trecho)**

| Grupo | Ativos | Janela | Cenários | Plano |
|:---|:---|:---|:---|:---|
| GM-LOJAS | PDVs e servidores de loja com suporte | 23h–6h, em lotes de 20 lojas | Rotina, emergência | Rotina semanal; emergência com lote piloto de 5 lojas e reversão |
| GM-LOJAS-SEM-SUPORTE | 30 servidores de loja sem suporte | — | Sem correção | Segmentação do servidor, bloqueio de saída à internet, agente de EDR compatível, troca em 18 meses |
| GM-CD | WMS e automação dos centros | Janela do fornecedor | Rotina, mitigação de emergência | Correção pelo fornecedor no prazo contratual; mitigação por bloqueio do acesso remoto |
| GM-ECOMMERCE | Cargas do e-commerce | Implantação contínua | Rotina, emergência | Nova imagem pelo pipeline |

**Modelo de priorização**

| Categoria | Condição | Prazo-teto | Ação adicional |
|:---|:---|:---|:---|
| Agir | Exploração confirmada (KEV ou outra fonte confiável) em ativo exposto à internet; ou em ativo no escopo PCI acessível a partir da rede de lojas; ou exploração automatizável **e** com controle total em ativo exposto, mesmo fora do KEV | 3 dias | Verificação de comprometimento do ativo; indício abre incidente |
| Atender | Exploração confirmada (KEV ou outra fonte confiável) em ativo interno; ou, em ativo exposto, exploração automatizável **ou** com controle total, mas não os dois; ou EPSS acima do limiar aprovado em ativo crítico | 14 dias | — |
| Acompanhar de perto | CVSS-BTE alto em ativo crítico, sem sinal de exploração | 30 dias | — |
| Acompanhar | Demais | Ciclo de rotina do grupo, de até um mês, com teto de 60 dias se o ativo é exposto ou a exploração é automatizável, e de 90 dias nos demais casos | — |

**Exploração confirmada** é a falha no KEV **ou** o registro de exploração real por fonte confiável — aviso do fabricante, de um CERT ou inteligência própria —, com fonte e data. Varredura, pesquisa e prova de conceito não bastam. Quando um achado cabe em mais de uma linha, vale a de menor prazo.

**Caso de conferência.** Ativo interno, não crítico, com segmentação testada; falha fora do KEV, EPSS baixo; o fabricante avisa que ela está sendo explorada: **Atender**, 14 dias. Sem segmentação testada: prazo de **Agir**, 3 dias.

O modelo relê o KEV e o EPSS diariamente, recebe os avisos dos fornecedores críticos e registra o valor usado e a data; a revisão do limiar do EPSS e das condições é trimestral, com os dados da própria Jatobá.

Duas condições limitam os prazos ([ADR-002](adr-002-prioritization.md)):

- **Segmentação:** os 14 dias de "Atender" supõem segmentação testada; onde ela falta, vale o prazo de "Agir".
- **PCI DSS, requisito 6.3.3:** nos componentes no escopo, o patch ou a atualização de segurança aplicável a uma vulnerabilidade crítica é instalado em até **um mês do lançamento do patch/atualização**, qualquer que seja a categoria. O requisito não fala de falha sem patch, de erro de configuração nem de prazo contado da descoberta. Nesses casos, os prazos da tabela são **regra própria da Jatobá**, e não do padrão.

**Encaminhamento**

| Tipo de achado | Dono da correção |
|:---|:---|
| Sistema operacional e middleware no datacenter | Infraestrutura |
| PDV e servidor de loja | Gerência de lojas, com o suporte de campo |
| Postura e imagens de nuvem | Time dono da conta, assinatura ou projeto |
| Aplicações e dependências | Time do produto |
| WMS e automação | Fornecedor, acompanhado pela logística |
| Identidade e privilégios | Gerência de identidade |

**Exceções**

| Categoria | Quem aprova | Validade máxima |
|:---|:---|:---|
| Agir | CISO e diretor do serviço | 3 dias, com compensação validada |
| Atender | Diretor da área, com ciência do CISO | 14 dias |
| Acompanhar de perto | Dono do ativo | 30 dias |
| Acompanhar | Dono do ativo | Próximo ciclo; em ativo exposto ou com exploração automatizável, prazo + exceção não passam de 60 dias no total; nos demais casos, de 90 |

A validade **nunca passa do prazo-teto** da categoria. Mais tempo pede nova decisão, uma alçada acima, com o teste da compensação refeito. No escopo do PCI DSS, a exceção interna não estende o mês do requisito 6.3.3, contado do lançamento do patch/atualização. Os 30 servidores sem suporte não usam esta tabela: seguem o plano do grupo GM-LOJAS-SEM-SUPORTE.

As 410 linhas da planilha são revistas na Onda 1: as que forem de ativos sem correção migram para grupos de manutenção; as demais recebem dono do risco, compensação e validade ou são encerradas.

## Arquitetura To-Be

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/case-e-to-be.mmd"
```

<figcaption>Figura 1 — To-Be: a descoberta externa, o inventário reconciliado e as fontes de cada ambiente — agentes, varredura autenticada, postura das nuvens, agente leve nas lojas e monitoração passiva nos centros — alimentam a plataforma do programa, que normaliza, enriquece com KEV e EPSS e aplica o modelo de decisão; os achados vão às filas dos donos da correção por domínio; a validação na fonte fecha ou reabre; exceções sobem ao dono do risco; os KRIs vão ao conselho.</figcaption>
</figure>

### Comparação As-Is × To-Be

| Aspecto | As-Is | To-Be |
|:---|:---|:---|
| Superfície externa | Nunca descoberta | Descoberta semanal, Jatobá e Prumo |
| Cobertura | Datacenter, sem credenciais | Todos os ambientes, com profundidade por superfície |
| Prioridade | CVSS base ≥ 9 | Modelo de decisão com KEV, EPSS, exposição, criticidade e PCI |
| Donos | Fila da infraestrutura | Dono da correção por tipo e domínio |
| Lojas | Sem verificação | Agente leve, coleta na janela, lotes com reversão |
| Centros | Fora do programa | Monitoração passiva e prazos no contrato do fornecedor |
| Exceções | Planilha sem validade | Alçada, compensação, validade e reabertura |
| Relatório | 61 mil achados | Cinco KRIs com cobertura por ambiente |

## Controles recomendados

| Camada | Controle | Requisitos | CIS Controls v8.1 | NIST SP 800-53 Rev. 5 |
|:---|:---|:---|:---|:---|
| Inventário | Descoberta externa e reconciliação | VMREQ-01, VMREQ-03 | 1, 2 | CM-8, CM-8(3) |
| Verificação | Varredura autenticada e agentes | VMREQ-04, VMREQ-06 | 7 | RA-5, RA-5(5) |
| Postura | Avaliação das três nuvens | VMREQ-05 | 4, 7 | CA-7, CM-6 |
| Priorização | Modelo com sinais de exploração | VMREQ-02, VMREQ-08 | 7 | RA-5, SI-5, RA-3 |
| Correção | Encaminhamento, prazos e escalonamento | VMREQ-09, VMREQ-10, VMREQ-12 | 7 | SI-2, SI-2(2), SI-2(3) |
| Exceções | Aceitação de risco temporária | VMREQ-11, VMREQ-13 | 7 | CA-5, RA-7, SA-22 |
| Fornecedores | Prazos e monitoração do fornecedor | VMREQ-07 | 15 | SA-9, SR-6 |
| Governança | Indicadores ao conselho | VMREQ-14 | — | PM-6 |

## Plano de implementação

### Onda 1 — meses 1 a 3: o que explica o incidente

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| Descoberta externa contratada para Jatobá e Prumo; 37 serviços tratados (dono, desligamento ou correção) | VMREQ-01 | Nenhum serviço exposto sem dono por mais de 7 dias |
| VPN dos três centros: correção pelo fornecedor ou acesso remoto bloqueado, liberado só por atendimento; verificação de comprometimento das três, com indício encaminhado à resposta a incidentes | VMREQ-02, VMREQ-07 | Nenhuma VPN exposta com vulnerabilidade do KEV; resultado da verificação registrado |
| Modelo de priorização v1 com KEV diário e exposição; "Agir" acompanhado pelo CISO | VMREQ-02, VMREQ-08 | Inclusão simulada no KEV gera achado em 24 horas |
| Inventário reconciliado (CMDB, EDR, AD, provedores) com dono e grupo | VMREQ-03 | Amostra de 100 ativos sem campo vazio |
| Revisão das 410 exceções | VMREQ-11, VMREQ-13 | Nenhuma exceção sem dono, compensação e validade |

### Onda 2 — meses 3 a 7: cobertura e donos

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| Plataforma do programa com normalização, deduplicação, fechamento por validação e monitoração da coleta | VMREQ-09, VMREQ-12 | Achados de todas as fontes na plataforma; amostra fechada com evidência; alerta quando uma fonte para de enviar |
| Varredura autenticada no datacenter; postura nas três nuvens | VMREQ-04, VMREQ-05 | Amplitude e profundidade dentro do alvo |
| Agente leve em 10 lojas piloto, depois nas 140, em lotes | VMREQ-06 | Consumo do link aceito no piloto; 140 lojas reportando |
| Filas por domínio no ITSM, prazos e escalonamento | VMREQ-09, VMREQ-10 | Escalonamentos registrados no mês |
| Cláusulas de prazo de correção e de acesso no contrato do fornecedor dos centros (renovação no mês 7) | VMREQ-07 | Contrato assinado com prazos por categoria |

### Onda 3 — meses 6 a 12: centros, Prumo e medição

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| Monitoração passiva nos três centros; acesso do fornecedor por PAM sob demanda | VMREQ-07 | Inventário passivo reconciliado; VPN própria do fornecedor desligada |
| Prumo integrado ao programa no mês 9, com filas próprias | VMREQ-04, VMREQ-09 | Achados do Prumo com donos e prazos |
| KRIs e KPIs com fichas; primeiro relatório trimestral ao conselho | VMREQ-14 | Relatório aprovado pelo comitê |
| Validação do programa: purple team com as técnicas de entrada pela borda (Módulo 15 — Aula 06) | VMREQ-02 | Técnica testada detectada e achado gerado |

### Orçamento ilustrativo

| Item | Valor estimado no ano 1 (R$) |
|:---|:---|
| Plataforma do programa e integrações | 520.000 |
| Serviço de descoberta da superfície externa | 180.000 |
| Agente leve para lojas e licenças de varredura autenticada | 410.000 |
| Monitoração passiva nos centros de distribuição | 350.000 |
| Duas vagas aprovadas (engenheiro de vulnerabilidades e analista) | 600.000 |
| Serviços de integração e reconciliação do inventário | 240.000 |
| Reserva | 100.000 |
| **Total** | **2.400.000** |

Valores fictícios, apenas para exercitar a priorização dentro do orçamento.

**E depois do primeiro ano?** O orçamento aprovado cobre 12 meses. Quase tudo se repete, e o conselho precisa saber disso antes de aprovar o começo:

| Item | Valor estimado por ano, a partir do ano 2 (R$) |
|:---|:---|
| Plataforma: licença e suporte | 380.000 |
| Serviço de descoberta da superfície externa | 180.000 |
| Agente das lojas e licenças de varredura | 340.000 |
| Monitoração passiva nos centros de distribuição | 110.000 |
| Duas pessoas, o ano inteiro | 640.000 |
| Manutenção das integrações e da reconciliação | 60.000 |
| Reserva | 90.000 |
| **Total recorrente** | **1.800.000** |

São três quartos do primeiro ano, todo ano, também fictícios. Sem essa aprovação, o programa perde a cobertura das lojas e dos centros no mês 13.

## Indicadores de sucesso

| ID | Indicador | Tipo | Fórmula | Meta | Público |
|:---|:---|:---|:---|:---|:---|
| KRI-01 | Vulnerabilidades do KEV em ativos expostos além do prazo | KRI | Contagem e idade da mais antiga, **nos ambientes já cobertos**, com a lista dos que ainda não são vistos | Zero em cada ambiente, a partir da onda que o cobre | Conselho |
| KRI-02 | Serviços expostos sem dono | KRI | Contagem | Zero por mais de 7 dias | Conselho |
| KRI-03 | Cobertura por ambiente | KRI | Ativos verificados ÷ total das fontes independentes, por ambiente | Alvos da tabela de cobertura no mês 12 | Conselho |
| KRI-04 | Exceções vencidas ou sem compensação | KRI | Contagem, por diretor | Zero | Conselho e comitê |
| KRI-05 | Tempo até identificar exposição a uma nova vulnerabilidade do KEV | KRI | Horas entre a inclusão e o achado, nos ambientes já cobertos | Até 24 horas | Conselho |
| KPI-01 | Achados corrigidos no prazo | KPI | Corrigidos e validados no prazo ÷ achados com prazo encerrado no período, por categoria e grupo | 90% em "Agir" e "Atender" | Donos |
| KPI-02 | Tempo mediano de correção | KPI | Mediana de abertura até validação, por categoria e grupo | Dentro do prazo-teto | Donos |
| KPI-03 | Achados sem dono | KPI | Contagem e idade | Zero por mais de 2 dias | Operação |

### O que o KRI-01 enxerga em cada onda

Um zero só diz algo sobre o que é verificado. O relatório mostra os dois lados:

| Momento | Já coberto | Ainda cego | O que um zero quer dizer |
|:---|:---|:---|:---|
| Mês 3, fim da Onda 1 | Superfície externa da Jatobá e do Prumo, inclusive as VPNs dos centros | Interior do datacenter com credencial, as três nuvens, as 140 lojas e o interior dos centros | Nada atrasado no que está exposto à internet e foi descoberto. Não fala do resto |
| Mês 7, fim da Onda 2 | Mais o datacenter, as três nuvens e as lojas | Interior dos centros | Vale também para os PDVs no escopo do PCI DSS |
| Mês 12, fim da Onda 3 | Mais os centros e as filas do Prumo | O que nenhuma fonte do total conhece, como um SaaS contratado por fora | Vale para todos os ambientes da tabela de cobertura |

Ambiente sem cobertura aparece como **"não medido"**, e nunca como zero.

## Decisões

- [ADR-001 — Programa central com donos da correção por domínio](adr-001-operating-model.md)
- [ADR-002 — Modelo de decisão para a priorização](adr-002-prioritization.md)
- [ADR-003 — Agente leve para a cobertura das lojas](adr-003-store-coverage.md)

## Riscos residuais

| Risco residual | Por que permanece | Dono proposto | Revisão |
|:---|:---|:---|:---|
| 30 servidores de loja sem suporte até a troca; escopo do PCI DSS a confirmar com o avaliador | Prazo de 18 meses da substituição | Gerente de lojas | Semestral, com a revisão do grupo sem correção |
| Correção nos centros depende do fornecedor | Contrato e responsabilidade do WMS | Diretor de logística | Mensal, pelo relatório do fornecedor |
| Prumo fora das filas da Jatobá até o mês 9 | Decisão organizacional | Diretor de tecnologia | Mensal até a integração |
| Limiar do EPSS ainda sem dados próprios | Primeiro ano do modelo | Dono do programa | Trimestral |
| Equipe pequena para a engenharia da plataforma | Mercado e orçamento | CISO | Trimestral |

## Resumo executivo

!!! abstract "Para o conselho da Jatobá — uma página"

    **Situação.** A invasão de dois meses atrás entrou por um equipamento que não estava no inventário, com uma falha que atacantes já exploravam havia três semanas. A empresa tinha 7.800 falhas classificadas como "críticas" e corrigia no prazo menos de uma em cada dez. Metade dos ambientes — lojas, centros de distribuição, o Prumo e uma das nuvens — não era verificada.

    **Proposta.** Em 12 meses, dentro do orçamento de R$ 2,4 milhões:

    1. **Ver tudo o que está exposto à internet** a cada semana, já nos três primeiros meses.
    2. **Corrigir primeiro o que está sendo explorado**, em três dias, e saber em 24 horas se uma falha nova nos afeta.
    3. **Cada falha com um dono que consegue corrigi-la**, com prazos que a operação consegue cumprir — nas lojas, à noite.
    4. **Todos os ambientes verificados**, com o fornecedor dos centros obrigado por contrato a prazos de correção.

    **Resultado esperado.** Cinco números trimestrais ao conselho, cada um com um dono, e nenhuma falha explorada além do prazo nos ambientes já verificados. O relatório diz, em cada trimestre, o que ainda não é visto: no mês 3, as lojas, as nuvens e o interior do datacenter e dos centros.

    **Custo depois do primeiro ano.** Cerca de R$ 1,8 milhão por ano, estimado, para manter o que foi montado.

    **Decisões necessárias do conselho.** Aprovar o custo recorrente a partir do ano 2; aprovar as alçadas de exceção por categoria; aceitar os riscos residuais com os donos indicados; apoiar a renegociação do contrato dos centros no mês 7.

## Autoavaliação desta solução pela rubrica

| Critério | Nível | Justificativa |
|:---|:---|:---|
| Segurança | Excelente | Superfície externa, VPN dos centros e KEV na Onda 1, que explicam o incidente |
| Cobertura de requisitos | Adequado | Catorze requisitos com dono e teste e denominadores independentes; mas as lojas ficam sem verificação até o piloto, e as fontes do total ainda não foram reconciliadas de fato |
| Justificativas | Excelente | Três ADRs com as restrições das lojas, do fornecedor e do Prumo |
| Viabilidade operacional | Adequado | Donos por domínio, alçadas e validade; mas a Onda 2 concentra muitas entregas e depende das duas vagas |
| Resiliência | Adequado | Monitoração da coleta prevista na plataforma; dependência do fornecedor dos centros mitigada pelo bloqueio do acesso remoto, sem alternativa de correção |
| Custo | Adequado | Orçamento dentro do limite e custo recorrente estimado; mas sem cotação, e a continuidade depende de aprovação nova |
| Documentação | Excelente | Documento do programa, ADRs, residuais e resumo executivo |

Soma: 20 + 10,5 + 20 + 10,5 + 7 + 7 + 10 = **85** de 100 possíveis. *Adequado* vale 70% do peso do critério.

**É uma autoavaliação:** quem deu a nota escreveu a solução, e ninguém de fora a conferiu. Use-a para ver como a rubrica se aplica, e não como a nota a alcançar. Outro avaliador pode chegar a um valor diferente, e uma solução sua pode ficar acima.

A solução não é perfeita: as lojas ficam sem verificação até o fim do piloto, e o risco R3 depende do agente leve funcionar no sistema embarcado dos PDVs. Uma alternativa defensável seria antecipar a varredura autenticada noturna em 20 lojas com link maior, enquanto o piloto do agente roda.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
