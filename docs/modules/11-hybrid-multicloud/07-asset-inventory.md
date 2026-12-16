---
id: M11-L07
title: "Aula 07 — Asset discovery e inventário corporativo"
public_title: "Módulo 11 — Aula 07 — Asset discovery e inventário corporativo"
description: Como construir e manter um inventário de ativos confiável em datacenter e nuvens — por que nenhuma fonte isolada é completa, inventários nativos (AWS Config, Azure Resource Graph, Cloud Asset Inventory), descoberta de rede, EDR, IdP e CMDB, reconciliação por identificadores, donos e classificação, e o inventário como insumo de vulnerabilidades, SOC, postura e risco.
domain: hybrid-multicloud
tier: professional
status: published
prerequisites: [M11-L06, M03-L06]
objectives:
  - Explicar por que o inventário é pré-condição para a gestão de riscos, com base no CIS Controls e na BOD 23-01.
  - Combinar fontes nativas de nuvem, descoberta de rede, EDR, IdP e CMDB.
  - Projetar a reconciliação e o tratamento de divergências.
  - Definir os atributos mínimos e os consumidores do inventário.
minutes: 60
sources: [CIS-CONTROLS-V8-1, CISA-BOD-23-01, AWS-CONFIG, AZURE-RESOURCE-GRAPH, GCP-CLOUD-ASSET-INVENTORY, NIST-SP800-53]
further_reading: [AZURE-ARC-OVERVIEW, NIST-CSF-2, AWS-SECURITY-HUB-GA-2025]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 07 — Asset discovery e inventário corporativo { #asset-discovery-e-inventario-corporativo }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M11-L07</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Não se protege o que não se conhece. O inventário é a primeira salvaguarda dos CIS Controls e a primeira ação exigida pela CISA às agências federais americanas na BOD 23-01 — que afirma que visibilidade contínua e abrangente de ativos é pré-condição básica para qualquer organização. Em ambientes híbridos, o desafio não é a falta de fontes, e sim a abundância delas: cada nuvem tem seu inventário, a rede tem descoberta, o EDR tem a lista de máquinas com agente, o IdP conhece as aplicações SaaS e a CMDB conhece donos. Esta aula mostra como reconciliá-las em um inventário confiável e útil.

**Pré-requisitos:** [Postura: CSPM, CNAPP, CIEM e DSPM](06-posture-cnapp.md) e [Avaliação de riscos e registro](../03-governance-risk/06-risk-assessment-register.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Explicar por que o inventário é pré-condição para a gestão de riscos, com base no CIS Controls e na BOD 23-01.
- Combinar fontes nativas de nuvem, descoberta de rede, EDR, IdP e CMDB.
- Projetar a reconciliação e o tratamento de divergências.
- Definir os atributos mínimos e os consumidores do inventário.

## Conceito

### O que as referências pedem

- **CIS Controls v8.1, Controle 1 — Inventário e controle de ativos corporativos:** estabelecer e manter inventário detalhado (1.1); tratar ativos não autorizados (1.2); usar ferramenta de descoberta ativa (1.3); usar logs de DHCP para atualizar o inventário (1.4); usar ferramenta de descoberta passiva (1.5).
- **CIS Controls v8.1, Controle 2 — Inventário e controle de software:** manter inventário de software (2.1); garantir que o software autorizado tenha suporte (2.2); tratar software não autorizado (2.3); usar ferramentas automatizadas de inventário (2.4); listas de permissão de software, bibliotecas e scripts (2.5–2.7).
- **CISA BOD 23-01** (03/10/2022): para sistemas do poder executivo civil federal dos EUA, descoberta automatizada de ativos a cada **7 dias** e enumeração de vulnerabilidades a cada **14 dias** em todos os ativos descobertos. Não é obrigação para empresas brasileiras, mas é uma referência concreta de **cadência**.

### Nenhuma fonte é completa

| Fonte | Vê | Não vê |
|:---|:---|:---|
| Inventários nativos (AWS Config, Azure Resource Graph, Cloud Asset Inventory) | Recursos de nuvem, configuração, políticas | Datacenter; contas/projetos fora da organização |
| Descoberta de rede (ativa, passiva, DHCP) | O que está conectado e responde | Recursos de nuvem sem alcance de rede; dono |
| EDR e gestão de dispositivos | Máquinas com agente | Máquinas sem agente — justamente as mais arriscadas |
| IdP | Identidades, aplicações SaaS federadas | SaaS sem SSO (*shadow IT*) |
| CMDB | Dono, serviço, criticidade | O que nunca foi cadastrado |

Propriedades das fontes nativas que afetam o desenho: o **Cloud Asset Inventory** mantém histórico de 35 dias, não foi projetado para consulta em tempo real e é eventualmente consistente; o **Azure Resource Graph** consulta em escala com KQL e mostra 14 dias de mudanças de configuração, sem consistência forte; o **AWS Config** registra configurações e histórico, com agregadores entre contas e regiões (Módulo 9 — Aula 06).

## Fundamentos técnicos

### Reconciliação

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l07-inventory.mmd"
```

<figcaption>Figura 1 — Inventário por reconciliação: fontes nativas de nuvem, descoberta de rede, EDR, IdP e CMDB cruzadas por identificadores; divergências tratadas; inventário único alimentando vulnerabilidades, SOC, postura e risco.</figcaption>
</figure>

A reconciliação cruza fontes por identificadores (ID de recurso de nuvem, hostname, endereço MAC, número de série, ID do agente) e produz três listas acionáveis:

| Divergência | Exemplo | Ação |
|:---|:---|:---|
| **Desconhecido** | Visto na rede, ausente na CMDB | Identificar, atribuir dono ou remover (CIS 1.2) |
| **Sem proteção** | Na CMDB e na rede, sem EDR | Instalar agente ou registrar exceção |
| **Sem dono** | Recurso de nuvem sem tag de dono | Atribuir pelo dono da conta/assinatura/projeto; política exigindo tag |

### Atributos mínimos

| Atributo | Por quê |
|:---|:---|
| Identificador único e ambiente | Reconciliar e localizar |
| Dono (pessoa ou time) e serviço de negócio | Atribuir achados e decisões |
| Criticidade e classificação dos dados | Priorizar (Aula 06, Módulo 14) |
| Exposição (internet, parceiros, interno) | Priorizar e modelar ameaças |
| Ciclo de vida de suporte | Planejar substituição (Módulo 8 — Aula 05) |
| Proteções presentes (EDR, backup, logs) | Medir cobertura |

### Contas e assinaturas fora da organização

Uma lacuna típica de ambientes híbridos são contas AWS, assinaturas Azure e projetos Google Cloud **fora** da organização corporativa — criados com cartão corporativo ou contas pessoais. Fontes para encontrá-los: faturas e despesas de cartão, domínios de e-mail corporativo em cadastros de provedores, consultas ao IdP por aplicações federadas e varredura de certificados e DNS públicos.

### Consumidores

O inventário só tem valor se for usado: gestão de vulnerabilidades (cobertura de varredura e dono do achado), SOC (enriquecimento de alertas — Aula 04), postura (atribuição — Aula 06), risco (ativos por processo crítico — Módulo 3), continuidade (o que restaurar primeiro — Aula 08) e auditoria.

## Exemplo empresarial

!!! example "Meridiana — o servidor que ninguém sabia que existia"

    Durante a resposta a um incidente, a Meridiana encontrou um servidor Windows sem EDR, no CD de Contagem, que hospedava uma cópia antiga do banco do WMS. Não estava na CMDB nem no EDR; aparecia só nos logs de DHCP.

    Programa de inventário:

    - **Fontes:** AWS Config agregado, descoberta ativa semanal nas redes dos CDs e do datacenter, logs de DHCP, EDR, IdP e CMDB.
    - **Reconciliação** diária com relatório de desconhecidos, sem proteção e sem dono.
    - **Cadência** inspirada na BOD 23-01: descoberta semanal e varredura de vulnerabilidades quinzenal em todos os ativos descobertos.
    - **Meta trimestral:** zero ativos críticos sem dono; cobertura de EDR acima de 98% dos servidores, com exceções registradas.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Fonte | CMDB atualizada à mão | Reconciliação automatizada de várias fontes |
| Nuvem | Planilha por conta | Inventários nativos agregados por organização |
| Divergências | Ignoradas | Listas acionáveis com dono e prazo |
| Cadência | Anual, para auditoria | Contínua, com descoberta periódica |
| Uso | Documento | Insumo de vulnerabilidades, SOC, postura e risco |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, além da diretiva da CISA como referência de cadência:

| Controle ou padrão | Objetivo no inventário corporativo | Referência |
|:---|:---|:---|
| Inventário de componentes | Inventário reconciliado de datacenter e nuvens | SP 800-53: CM-8 (System Component Inventory); PM-5 (System Inventory) |
| Manutenção automatizada | Reconciliação automática a partir das fontes | SP 800-53: CM-8(2) (Automated Maintenance) |
| Detecção de componentes não autorizados | Lista de desconhecidos gerada pela descoberta | SP 800-53: CM-8(3) (Automated Unauthorized Component Detection) |
| Responsabilização | Dono registrado para cada ativo | SP 800-53: CM-8(4) (Accountability Information) |
| Inventário de ativos e de software | Safeguards 1.1 a 1.5 e 2.1 a 2.7 | CIS v8.1: Controles 1 (Inventory and Control of Enterprise Assets) e 2 (Inventory and Control of Software Assets) |
| Cadência de descoberta | Descoberta semanal e varredura quinzenal como referência | CISA BOD 23-01 (obrigatória só para agências federais civis dos EUA) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** descoberta ativa e passiva e logs de DHCP são as fontes para o que não tem agente — equipamentos médicos, coletores, impressoras.
- **Cloud:** inventários nativos são completos dentro da organização; o risco está fora dela.
- **Híbrido:** Azure Arc projeta servidores do datacenter no inventário do Azure; ferramentas de terceiros podem consolidar várias nuvens.

## Como especificar e implementar

- "O inventário corporativo é produzido por reconciliação automatizada de inventários de nuvem, descoberta de rede, EDR, IdP e CMDB, no mínimo diariamente."
- "Descoberta de ativos ocorre ao menos semanalmente em todas as redes corporativas."
- "Todo ativo tem dono, criticidade, classificação dos dados, exposição e situação de suporte."
- "Ativos desconhecidos, sem proteção ou sem dono geram tarefa com prazo."
- "Recursos de nuvem sem tag de dono são bloqueados ou sinalizados por política."

## Trade-offs, limitações e antipadrões

- **Trade-off:** mais fontes aumentam a cobertura e o esforço de reconciliação.
- **Limitação:** inventários nativos são eventualmente consistentes e têm histórico limitado (14 a 35 dias nos casos vistos); retenção longa exige exportação.
- **Antipadrão — CMDB como única verdade.**
- **Antipadrão — inventário só para auditoria.**
- **Antipadrão — ignorar contas de nuvem fora da organização.**

## Como validar

- Escolher dez ativos aleatórios de cada fonte e verificar se aparecem no inventário reconciliado.
- Conectar um equipamento de teste a uma rede e medir o tempo até aparecer como desconhecido.
- Criar um recurso de nuvem sem tag de dono e verificar a reação da política.
- Conferir a cobertura de EDR e de varredura sobre o inventário, não sobre a lista da própria ferramenta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Ativos amostrados de cada fonte aparecem no inventário reconciliado | Resultado da amostra de dez ativos por fonte |
| Equipamento novo aparece como desconhecido dentro da cadência definida | Tempo medido no teste com equipamento de laboratório |
| Ativos críticos têm dono | Consulta do inventário por criticidade e dono |
| Cobertura de EDR e de varredura medida sobre o inventário | Indicador calculado com o inventário como denominador |
| Contas e projetos de nuvem fora da organização procurados no período | Registro da busca (faturas, cadastros, IdP) com o resultado |

## Como apresentar e justificar

- **Para a diretoria:** "O servidor do incidente não existia para nenhuma ferramenta. Agora qualquer equipamento conectado aparece em até uma semana, com dono."
- **Para os times:** "O inventário não é burocracia: é por ele que o achado de vulnerabilidade chega a vocês, e não a outro time."

## Checklist de revisão arquitetural

- [ ] Fontes de nuvem, rede, EDR, IdP e CMDB integradas.
- [ ] Reconciliação automatizada com listas de divergências.
- [ ] Atributos mínimos definidos e preenchidos.
- [ ] Busca de contas de nuvem fora da organização.
- [ ] Consumidores conectados ao inventário.

## Questões de compreensão

**1.** Por que o EDR não serve como inventário único?

??? success "Resposta comentada"

    Porque só vê máquinas com agente; equipamentos sem agente — muitas vezes os mais arriscados — ficam de fora. A descoberta de rede e os logs de DHCP cobrem essa lacuna.

**2.** O que a BOD 23-01 exige e como usá-la fora do governo americano?

??? success "Resposta comentada"

    Exige das agências civis federais dos EUA descoberta automatizada de ativos a cada 7 dias e enumeração de vulnerabilidades a cada 14 dias. Para outras organizações, não é obrigação, mas serve como referência concreta de cadência.

**3.** Que três listas de divergência a reconciliação deve produzir?

??? success "Resposta comentada"

    Ativos desconhecidos (vistos na rede, ausentes no cadastro), ativos sem proteção (sem EDR, backup ou logs) e ativos sem dono.

## Exercício de tomada de decisão

!!! question "Cenário: inventário nas clínicas da Lumen"

    As 20 clínicas da Lumen têm servidores locais, estações, impressoras e equipamentos de imagem. Há EDR em estações e servidores, CMDB desatualizada e NAC em implantação (Módulo 5 — Aula 06). Compare **A — atualizar a CMDB manualmente e usar o EDR como inventário**, **B — reconciliação de EDR, Azure Arc, NAC e DHCP, descoberta passiva no segmento de equipamentos médicos e CMDB** e **C — descoberta ativa semanal em todas as redes, inclusive a dos equipamentos médicos** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e detalhe fontes, cadência e o tratamento dos equipamentos de imagem, que não aceitam agente.

**Objetivos avaliados:** Combinar fontes de descoberta e reconciliá-las; tratar dispositivos que não aceitam agente.

**Entrega esperada:** Matriz ponderada preenchida, tabela de fontes com cadência e o tratamento dos equipamentos de imagem, em até uma página.

**Critérios de avaliação:**

- Os dispositivos sem agente são cobertos por fonte adequada.
- A descoberta não põe em risco os equipamentos médicos.
- Todo ativo crítico tem dono, e os desconhecidos têm prazo de tratamento.

??? success "Resolução de referência"

    | Critério | Peso | A — CMDB manual e EDR | B — Reconciliação com descoberta passiva | C — Descoberta ativa em tudo |
    |:---|:---|:---|:---|:---|
    | Cobertura de dispositivos sem agente | 3 | 1 | 3 | 3 |
    | Segurança operacional dos equipamentos médicos | 3 | 3 | 3 | 1 |
    | Esforço | 1 | 1 | 2 | 2 |
    | Atribuição de dono | 2 | 2 | 3 | 2 |
    | **Total ponderado** | | **17** | **26** | **18** |

    - **Pesos:** os dispositivos sem agente são justamente os que o inventário atual não vê, e uma varredura ativa que afete um equipamento de imagem interrompe atendimento (peso 3); a atribuição de dono pesa 2; o esforço pesa 1. A tem a pior nota em esforço porque a atualização manual da CMDB é trabalho recorrente; B e C exigem integração inicial e depois rodam automaticamente.
    - **Recomendação: B.**
    - **Fontes:** EDR (estações e servidores), Azure Arc (servidores, Aula 03 do Módulo 10), NAC com perfilamento e logs de DHCP (todos os dispositivos conectados), descoberta passiva no segmento de equipamentos, CMDB para dono e criticidade.
    - **Cadência:** reconciliação diária; descoberta ativa semanal fora do segmento de equipamentos médicos (onde varreduras ativas podem afetar equipamentos sensíveis — usar descoberta passiva e o perfilamento do NAC).
    - **Equipamentos de imagem:** registrados pelo perfilamento do NAC e pelo contrato com o fabricante; atributos de suporte e compensatórios (Módulo 8 — Aula 05); qualquer equipamento novo no segmento gera tarefa.
    - **Meta:** zero dispositivos desconhecidos com mais de sete dias; dono para 100% dos ativos críticos.
    - **Trade-off aceito e risco residual:** a descoberta passiva só vê equipamentos que se comunicam; um dispositivo silencioso no segmento médico pode passar dias sem aparecer. O residual é coberto pelo perfilamento do NAC na conexão e pela conferência com os contratos de manutenção dos fabricantes.
    - **O que mudaria a decisão:** se o fabricante validasse por escrito uma varredura ativa de baixo impacto para seus equipamentos, ela poderia entrar no segmento médico em janela combinada; se o NAC não entrasse em produção, B perderia sua principal fonte para esse segmento.

    **Erros comuns:**

    - Usar o EDR como inventário e não ver o que não tem agente.
    - Rodar varredura ativa no segmento de equipamentos de imagem sem validação do fabricante.
    - Reconciliar fontes sem definir qual prevalece em cada atributo.

## Pontos-chave

- Inventário é pré-condição: CIS Controls 1 e 2, BOD 23-01.
- Nenhuma fonte é completa — reconcilie.
- Divergências viram tarefas: desconhecido, sem proteção, sem dono.
- Procure contas de nuvem fora da organização.
- Inventário vale pelo uso em vulnerabilidades, SOC, postura e risco.

## Referências

### Fundamentação principal

- CIS. *CIS Critical Security Controls v8.1* — Controles 1 e 2; títulos das safeguards conferidos na *CIS Controls Assessment Specification for Controls v8.1* em 2026-11-04.
- CISA. *BOD 23-01: Improving Asset Visibility and Vulnerability Detection on Federal Networks*. 03/10/2022. *(Lido; cadências reconferidas em 2026-11-04.)*
- AWS. *What is AWS Config?* *(Lido.)*
- Microsoft. *What is Azure Resource Graph?* Atualizado em 19/08/2026. *(Lido; histórico de 14 dias e consistência reconferidos em 2026-11-04.)*
- Google Cloud. *Cloud Asset Inventory overview*. Atualizado em 26/10/2026. *(Lido; histórico de 35 dias reconferido em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CM-8, CM-8(2), CM-8(3), CM-8(4) e PM-5 conferidos no catálogo OSCAL.

### Leitura complementar

- Microsoft. *Azure Arc overview*.
- NIST. *Cybersecurity Framework 2.0* — categoria de gestão de ativos.
- AWS. *AWS Security Hub now generally available*. 2025.

### Aplicação prática

- Para um ambiente real ou fictício, liste as fontes de inventário, o identificador de reconciliação de cada uma e as três listas de divergência que serão produzidas, com dono e prazo.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
