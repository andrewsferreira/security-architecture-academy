---
id: M11-L06
title: "Aula 06 — Políticas consistentes e postura: CSPM, CNAPP, CWPP, CIEM e DSPM"
public_title: "Módulo 11 — Aula 06 — Políticas consistentes e postura: CSPM, CNAPP, CWPP, CIEM e DSPM"
description: Como manter políticas consistentes e medir a postura em vários ambientes — o que são CSPM, CWPP, CIEM, DSPM e CNAPP, onde cada capacidade se encaixa, requisitos lógicos com realização por nuvem, priorização por exposição e um processo de tratamento com dono, prazo e exceções.
domain: hybrid-multicloud
tier: architect
status: published
prerequisites: [M10-L06, M09-L06, M11-L04]
objectives:
  - Distinguir CSPM, CWPP, CIEM, DSPM e varredura de IaC e situá-las em uma CNAPP.
  - Traduzir uma política única em controles verificáveis por ambiente.
  - Priorizar achados por exposição, dado e caminho de ataque.
  - Desenhar o processo de tratamento de achados com dono, prazo e exceção.
minutes: 90
sources: [MS-WHAT-IS-CNAPP, MS-WHAT-IS-DSPM, IBM-WHAT-IS-CIEM, MS-DEFENDER-FOR-CLOUD, AWS-SECURITY-HUB-GA-2025, GCP-SCC-OVERVIEW, AZURE-POLICY-EFFECTS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-SECURITY-HUB-CSPM, AWS-MACIE, AWS-INSPECTOR, CIS-BENCHMARKS]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 06 — Políticas consistentes e postura: CSPM, CNAPP, CWPP, CIEM e DSPM { #politicas-consistentes-e-postura-cspm-cnapp-cwpp-ciem-e-dspm }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">90 min · ID técnico: M11-L06</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O mercado de segurança de nuvem é cheio de siglas — CSPM, CWPP, CIEM, DSPM, CNAPP — e de painéis com milhares de achados. Para o arquiteto, a pergunta não é qual sigla comprar, e sim **quais capacidades o ambiente precisa, onde cada uma já existe e como os achados viram ação**. Esta aula define as capacidades com fontes de fornecedores (que deixam claro que são categorias de mercado, não normas), mostra como sustentar **uma política com realizações por ambiente**, como **priorizar por exposição** em vez de severidade nominal e como desenhar o processo que leva o achado até quem pode corrigi-lo.

**Pré-requisitos:** [Equivalências entre nuvens](../10-azure-gcp/06-cloud-equivalences.md), [Detecção e governança na AWS](../09-aws/06-detection-governance.md) e [Logs e SOC multiambiente](04-logs-siem-soc.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Distinguir CSPM, CWPP, CIEM, DSPM e varredura de IaC e situá-las em uma CNAPP.
- Traduzir uma política única em controles verificáveis por ambiente.
- Priorizar achados por exposição, dado e caminho de ataque.
- Desenhar o processo de tratamento de achados com dono, prazo e exceção.

## Conceito

### As capacidades

| Sigla | O que faz | Definição de referência |
|:---|:---|:---|
| **CSPM** — cloud security posture management | Avalia configurações, conformidade e permissões dos recursos de nuvem | Microsoft: integra-se aos provedores para analisar configurações, conformidade e permissões de identidade |
| **CWPP** — cloud workload protection platform | Protege workloads em execução: VMs, containers, funções | Microsoft: visibilidade de execução com e sem agente |
| **CIEM** — cloud infrastructure entitlement management | Dá visão única das permissões entre nuvens e aplica privilégio mínimo | IBM: compara permissões concedidas e usadas para achar acesso desnecessário |
| **DSPM** — data security posture management | Descobre, classifica e protege dados sensíveis e quem os acessa | Microsoft: DSPM é centrado em dados; CSPM, em infraestrutura |
| **Varredura de IaC** | Encontra problemas antes da implantação | Microsoft: analisa scripts de IaC em busca de vulnerabilidades e configurações inadequadas |
| **CNAPP** — cloud-native application protection platform | Plataforma que reúne essas capacidades ao longo do ciclo de vida da aplicação | Microsoft e IBM: categoria "guarda-chuva"; CIEM frequentemente entregue como módulo de uma CNAPP |

!!! note "Categorias de mercado, não normas"

    As definições acima vêm de páginas de fornecedores e de analistas de mercado; variam entre fontes e evoluem com os produtos. Use-as para organizar capacidades, não como requisito normativo.

### Onde essas capacidades já existem

| Capacidade | AWS | Azure | Google Cloud |
|:---|:---|:---|:---|
| CSPM | Security Hub CSPM, Config | Defender for Cloud (Foundational e Defender CSPM) | Security Command Center |
| CWPP | GuardDuty (planos de proteção), Inspector | Planos do Defender for Cloud | Detecção de ameaças do SCC |
| CIEM | IAM Access Analyzer (permissões não usadas, acesso externo) | Capacidades de permissões (CIEM) do Defender CSPM — habilitáveis também no conector da AWS, que, para uma organização, é implantado a partir da conta de gerenciamento | Recomendações de IAM e SCC |
| DSPM | Macie | Postura de dados do Defender CSPM; Purview | Descoberta de dados sensíveis (Sensitive Data Protection); o DSPM do SCC foi descontinuado em 14/09/2026, com encerramento a partir de 01/02/2027 |
| Correlação e exposição | Novo Security Hub (exposições, caminhos de ataque, OCSF) | Defender CSPM (caminhos de ataque) | SCC |

Antes de comprar uma CNAPP, o inventário das capacidades nativas já contratadas costuma revelar que a lacuna real é **processo**, não ferramenta.

## Fundamentos técnicos

### O conjunto

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l06-cnapp.mmd"
```

<figcaption>Figura 1 — Políticas comuns alimentando CSPM, CWPP, CIEM, DSPM e varredura de IaC (reunidas ou não em uma CNAPP), aplicadas aos ambientes; achados priorizados por exposição seguem aos donos com prazo e ao SIEM.</figcaption>
</figure>

### Política única, controles por ambiente

O método do Módulo 10 — Aula 06 aplicado à postura:

| Requisito lógico | Prevenção | Detecção |
|:---|:---|:---|
| Nenhum armazenamento de dados acessível publicamente | SCP/RCP (AWS), Azure Policy `deny`, Organization Policy | CSPM em cada nuvem; DSPM para priorizar os que têm dados sensíveis |
| Nenhuma identidade humana com privilégio permanente em produção | PIM, permission sets elegíveis, Privileged Access Manager | CIEM: atribuições permanentes e permissões não usadas |
| Nenhuma vulnerabilidade crítica explorável exposta à internet | Pipeline bloqueando imagens vulneráveis | CWPP + exposição de rede |
| IaC sem configurações proibidas | Varredura no pipeline com bloqueio | CSPM confirmando em execução |

A **prevenção** (guardrails) reduz o volume de achados; a **detecção** (postura) encontra o que escapou e o legado. Uma organização madura mede as duas.

### Priorização por exposição

Severidade nominal não basta. Um achado sobe de prioridade quando combina:

1. **Exposição** — alcançável da internet ou por identidade externa.
2. **Dado** — o recurso guarda ou acessa dados sensíveis (DSPM).
3. **Identidade** — a identidade do workload tem permissões amplas (CIEM).
4. **Explorabilidade** — vulnerabilidade com exploração conhecida (CWPP, Módulo 14).
5. **Caminho de ataque** — o achado é um elo em um caminho até um ativo crítico.

O Inspector ajusta a pontuação conforme a exposição de rede; o novo Security Hub e o Defender CSPM mostram caminhos de ataque; o SCC correlaciona achados. Onde a ferramenta não faz isso, a regra de priorização vai para o processo.

### O processo de tratamento

| Etapa | Definição |
|:---|:---|
| Dono | Cada achado é atribuído ao dono do recurso pelo inventário (Aula 07) |
| Prazo | Por prioridade (por exemplo, crítico exposto em dias; baixo interno em trimestres) |
| Exceção | Registrada, com compensatório, dono do risco e vencimento (Módulo 2 — Aula 04) |
| Verificação | O achado só fecha quando a ferramenta confirma a correção |
| Métrica | Tempo de correção por prioridade e volume recorrente por causa raiz (Módulo 3 — Aula 08) |
| Retroalimentação | Achado recorrente vira guardrail preventivo |

## Exemplo empresarial

!!! example "Lumen Saúde — 14 mil achados"

    Ao ligar o CSPM no Azure e no Google Cloud, a Lumen recebeu 14 mil achados. O time de dois analistas tentou tratá-los por severidade e, em um mês, fechou 300.

    Mudança:

    - **Prevenção primeiro:** cinco políticas `deny` (armazenamento público, IP público em Corp, regiões, criptografia, logs de diagnóstico) e restrições organizacionais equivalentes no Google Cloud eliminaram a geração de novos achados dessas classes.
    - **Priorização:** combinação de exposição à internet, dados de saúde (DSPM) e caminhos de ataque; 214 achados de prioridade alta.
    - **Donos:** atribuição automática pelo inventário; prazos por prioridade; exceções com vencimento.
    - **Retroalimentação:** as três causas mais recorrentes viraram módulos de IaC padrão.

    Em três meses, os 214 de prioridade alta estavam tratados, e o volume total caiu para 4 mil, quase todos de baixa prioridade.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Ferramenta | Comprar a sigla do momento | Mapear capacidades necessárias e as já existentes |
| Política | Uma por ferramenta | Requisitos lógicos com prevenção e detecção por ambiente |
| Priorização | Severidade nominal | Exposição, dado, identidade, explorabilidade e caminho |
| Tratamento | Painel visto pelo time de segurança | Dono, prazo, exceção e verificação |
| Aprendizado | Corrigir o mesmo erro sempre | Achado recorrente vira guardrail |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, que dão nome comum às capacidades de mercado:

| Controle ou padrão | Objetivo na postura multiambiente | Referência |
|:---|:---|:---|
| Monitoração contínua | Postura avaliada continuamente contra requisitos lógicos, em todos os ambientes | SP 800-53: CA-7 (Continuous Monitoring) |
| Parâmetros de configuração | Guardrails preventivos e detecção do que escapou (CSPM) | SP 800-53: CM-6 (Configuration Settings) |
| Vulnerabilidades | Workloads avaliados e priorizados por exposição (CWPP) | SP 800-53: RA-5 (Vulnerability Monitoring and Scanning) |
| Revisão de privilégios | Permissões concedidas comparadas às usadas, entre nuvens (CIEM) | SP 800-53: AC-6(7) (Review of User Privileges) |
| Testes do desenvolvedor | Varredura de IaC no pipeline, com bloqueio | SP 800-53: SA-11 (Developer Testing and Evaluation) |
| Resposta a risco e plano de ação | Achado com dono, prazo, exceção e verificação | SP 800-53: RA-7 (Risk Response); CA-5 (Plan of Action and Milestones) |
| Configuração segura e vulnerabilidades | Baselines e gestão contínua de vulnerabilidades | CIS v8.1: Controles 4 (Secure Configuration of Enterprise Assets and Software) e 7 (Continuous Vulnerability Management) |
| Capacidades de mercado | Organização das ferramentas, não requisito | CSPM, CWPP, CIEM, DSPM e CNAPP, conforme as definições de fornecedores citadas |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** baselines e gestão de vulnerabilidades (Módulo 8 — Aula 02, Módulo 14) cumprem o papel de CSPM e CWPP; Azure Arc e Defender for Servers estendem a visão.
- **Cloud:** serviços nativos cobrem a maior parte das capacidades com profundidade.
- **Multicloud:** uma CNAPP de terceiro ou uma ferramenta de provedor com conectores dá visão única; a escolha segue o critério do SOC (Módulo 10 — Aula 06).

## Como especificar e implementar

- "Requisitos de postura são lógicos, com prevenção e detecção documentadas por ambiente."
- "Achados são priorizados por exposição, sensibilidade dos dados, permissões e caminho de ataque, não apenas por severidade nominal."
- "Todo achado tem dono pelo inventário e prazo por prioridade; exceções seguem o processo corporativo."
- "Classes de achados recorrentes são convertidas em guardrails preventivos."
- "Antes de adquirir uma CNAPP, as capacidades nativas existentes são mapeadas e a lacuna é registrada em ADR."

## Trade-offs, limitações e antipadrões

- **Trade-off:** plataforma única simplifica a visão e reduz profundidade em algumas nuvens; ferramentas nativas são profundas e fragmentadas.
- **Limitação:** definições de mercado variam; não use sigla como requisito de contrato sem descrever a capacidade.
- **Antipadrão — painel com milhares de achados sem dono.**
- **Antipadrão — secure score como meta de desempenho.**
- **Antipadrão — detecção sem prevenção:** o mesmo achado reaparece toda semana.

## Como validar

- Criar um recurso de teste propositalmente inadequado e acompanhar: foi bloqueado? Se não, foi detectado, priorizado e atribuído?
- Medir tempo de correção por prioridade e comparar com os prazos.
- Listar exceções vencidas.
- Verificar se as classes mais recorrentes do trimestre anterior têm guardrail.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Recurso proibido é bloqueado ou, se escapar, detectado, priorizado e atribuído | Registro do teste com o caminho do achado até o dono |
| Todo achado de prioridade alta tem dono e prazo | Consulta da fila de achados por prioridade |
| Tempo de correção dentro dos prazos definidos | Métrica de tempo de correção por prioridade no período |
| Nenhuma exceção vencida | Lista de exceções com data de vencimento |
| Classes recorrentes do trimestre anterior viraram guardrail | Lista das classes com o guardrail correspondente |

## Como apresentar e justificar

- **Para a diretoria:** "Tínhamos 14 mil alertas e tratávamos 300 por mês. Hoje evitamos que os mais comuns aconteçam e tratamos primeiro os que expõem dados de pacientes."
- **Para os times:** "Vocês recebem poucos achados, com prazo e explicação, e os mesmos erros param de ser possíveis."

## Checklist de revisão arquitetural

- [ ] Capacidades necessárias mapeadas às existentes.
- [ ] Requisitos lógicos com prevenção e detecção.
- [ ] Priorização por exposição e dado.
- [ ] Dono, prazo e exceção para cada achado.
- [ ] Achados recorrentes convertidos em guardrails.

## Questões de compreensão

**1.** Qual a diferença entre CSPM e DSPM?

??? success "Resposta comentada"

    CSPM é centrado em infraestrutura — configurações, conformidade e permissões dos recursos. DSPM é centrado em dados — descobre e classifica dados sensíveis e acompanha quem os acessa e como são usados.

**2.** O que um CIEM acrescenta ao IAM de cada nuvem?

??? success "Resposta comentada"

    Uma visão única das permissões das identidades entre nuvens e a comparação entre permissões concedidas e usadas, para identificar e remover acesso desnecessário.

**3.** Por que priorizar por exposição em vez de severidade nominal?

??? success "Resposta comentada"

    Porque o risco depende do contexto: uma vulnerabilidade média em recurso exposto, com dados sensíveis e identidade ampla, pode ser mais urgente que uma crítica em recurso isolado.

## Exercício de tomada de decisão

!!! question "Cenário: CNAPP para a Aurora?"

    Um fornecedor propõe à Aurora uma CNAPP para AWS e Azure. A Aurora já usa Security Hub, GuardDuty, Inspector e Macie na AWS e Defender for Cloud (Foundational CSPM) no Azure. O SOC opera um SIEM único. Faça a análise prévia e compare **A — adquirir a CNAPP**, **B — ativar capacidades nativas que faltam (como o Defender CSPM e os recursos do novo Security Hub), com o processo de tratamento antes** e **C — não mudar as ferramentas e investir só no processo** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério). Recomende uma.

**Objetivos avaliados:** Situar CSPM, CWPP, CIEM e DSPM em uma CNAPP; desenhar o tratamento de achados antes de ampliar ferramentas.

**Entrega esperada:** Análise prévia de capacidades e lacunas, matriz ponderada preenchida e recomendação com a sequência de adoção, em até uma página.

**Critérios de avaliação:**

- A análise compara capacidades por ambiente, e não nomes de produtos.
- O processo de tratamento, com dono e prazo, vem antes da ferramenta.
- O empate entre as opções é explicado e resolvido por argumento.

??? success "Resolução de referência"

    Análise prévia:

    1. **Mapear capacidades × ambientes** (tabela desta aula): o que já existe, com que profundidade.
    2. **Identificar lacunas reais:** por exemplo, CIEM entre nuvens e visão única de caminhos de ataque que cruzem AWS e Azure.
    3. **Verificar o processo:** se os achados atuais já têm dono e prazo; se não, a CNAPP não resolve.
    4. **Avaliar alternativas para a lacuna:** ativar Defender CSPM, usar recursos do novo Security Hub, ou CNAPP de terceiro.
    5. **Critérios:** uso efetivo pelo SOC, profundidade por nuvem, custo, integração ao SIEM e ao inventário, sobreposição com o que já é pago.
    6. **Registrar em ADR**, com piloto em escopo limitado e métrica de sucesso (por exemplo, redução do tempo de correção de achados de prioridade alta).

    | Critério | Peso | A — Adquirir a CNAPP | B — Ativar capacidades nativas, com processo | C — Só processo |
    |:---|:---|:---|:---|:---|
    | Cobertura das lacunas reais | 3 | 3 | 2 | 1 |
    | Uso efetivo pelo SOC | 3 | 2 | 3 | 3 |
    | Custo e sobreposição com o que já é pago | 2 | 1 | 2 | 3 |
    | Esforço de integração | 1 | 1 | 2 | 3 |
    | **Total ponderado** | | **18** | **21** | **21** |

    - **Pesos:** fechar lacunas reais e ser usada pelo SOC são as condições para qualquer ferramenta gerar ação (peso 3); custo e sobreposição pesam 2; o esforço de integração pesa 1.
    - **Empate entre B e C**, por motivos opostos: C é barata e usável, mas deixa a lacuna de permissões e caminhos de ataque entre nuvens; B fecha parte dela com o que já está contratado. A sequência resolve o empate: o processo de C vem primeiro, porque sem dono e prazo nenhuma ferramenta resolve, e as capacidades de B entram em seguida.
    - **Sensibilidade:** a matriz sozinha não sustenta B: com o custo em peso 3 ou o esforço em peso 2, C passa à frente (24 a 23); com o custo em peso 1, B (19 a 18). O que sustenta a recomendação é o argumento da sequência, que contém C inteira como primeiro passo.
    - **Recomendação: B**, com o processo de tratamento implantado antes da ativação.
    - **Trade-off aceito e risco residual:** a visão de caminhos de ataque que cruzem AWS e Azure continua parcial, porque cada ferramenta nativa enxerga principalmente o seu provedor — o CIEM do Defender CSPM pode cobrir também a AWS pelo conector, mas o conector de organização exige a conta de gerenciamento da AWS, um acesso a controlar como privilegiado. O residual é registrado no ADR, com a correlação entre nuvens feita no SIEM.
    - **O que mudaria a decisão:** uma terceira nuvem, ou um piloto mostrando que os caminhos de ataque entre nuvens são frequentes e não aparecem nas ferramentas nativas, favoreceriam A; se o SOC não conseguir operar mais um painel, mesmo B deve esperar o processo amadurecer.

    **Erros comuns:**

    - Comprar a plataforma para resolver achados que ninguém trata.
    - Ignorar a sobreposição com o que já está contratado.
    - Supor que cada ferramenta nativa enxerga caminhos de ataque entre nuvens.

## Pontos-chave

- CSPM, CWPP, CIEM, DSPM e IaC são capacidades; CNAPP é a plataforma que as reúne.
- As definições são de mercado — descreva capacidades, não siglas.
- Prevenção reduz o volume; detecção encontra o que escapou.
- Priorize por exposição, dado, identidade, explorabilidade e caminho.
- Sem dono, prazo e verificação, postura é só painel.

## Referências

### Fundamentação principal

- Microsoft. *What is a cloud-native application protection platform (CNAPP)?* *(Lido em 2026-10-23.)*
- Microsoft. *What is data security posture management (DSPM)?* *(Lido.)*
- A. Badman, M. Kosinski. *What is cloud infrastructure entitlement management (CIEM)?* IBM Think, 17/06/2026. *(Lido.)*
- Microsoft. *What is Microsoft Defender for Cloud?* *(Lido.)*
- E. Kayabali. *AWS Security Hub now generally available*. AWS News Blog, 2025. *(Lido.)*
- Google Cloud. *Security Command Center overview*. *(Lido; descontinuação do DSPM conferida na página de descontinuações do produto em 2026-12-16.)*
- Microsoft. *Azure Policy definitions effect basics*. *(Lido; reconferido em 2026-10-29.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CA-7, CM-6, RA-5, AC-6(7), SA-11, RA-7 e CA-5 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 4 e 7.

### Leitura complementar

- AWS. *What is AWS Security Hub CSPM?*
- AWS. *What is Amazon Macie?*
- AWS. *What is Amazon Inspector?*
- CIS. *CIS Benchmarks*.

### Aplicação prática

- Monte a matriz capacidades × ambientes da sua organização (real ou fictícia), marque lacunas e escreva o processo de tratamento de achados com prazos por prioridade.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
