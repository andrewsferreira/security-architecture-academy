---
id: M11-L04
title: "Aula 04 — Logs, observabilidade, SIEM e SOC multiambiente"
public_title: "Módulo 11 — Aula 04 — Logs, observabilidade, SIEM e SOC multiambiente"
description: Como dar ao SOC uma visão única de datacenter e nuvens — fontes mínimas por ambiente, coleta e normalização com esquema comum (OCSF), separação entre consulta quente e retenção longa, correlação entre identidade, rede e nuvem, cobertura medida com MITRE ATT&CK e proteção dos próprios logs.
domain: hybrid-multicloud
tier: professional
status: published
prerequisites: [M09-L06, M10-L03, M11-L03]
objectives:
  - Definir as fontes mínimas de logs em datacenter, AWS, Azure e Google Cloud.
  - Projetar coleta, normalização e retenção com esquema comum e custos controlados.
  - Escrever correlações que atravessem ambientes, começando pela identidade.
  - Medir a cobertura de detecção e proteger a cadeia de logs.
minutes: 75
sources: [OCSF-UNDERSTANDING, AWS-SECURITY-LAKE, AWS-CLOUDTRAIL-ORG-TRAIL, GCP-AUDIT-LOGS, MS-DEFENDER-FOR-CLOUD, MITRE-ATTACK, ANPD-RES-15-2024, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-61-R3, NIST-SP800-92, AWS-SECURITY-HUB-GA-2025, GCP-SCC-OVERVIEW]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 04 — Logs, observabilidade, SIEM e SOC multiambiente { #logs-observabilidade-siem-e-soc-multiambiente }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M11-L04</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Um ataque moderno atravessa ambientes: credencial roubada no IdP, acesso a uma conta de nuvem, movimento para o datacenter pela conexão híbrida. Se cada ambiente tem seus logs em um console diferente, o SOC vê três incidentes pequenos — ou nenhum. Esta aula define as fontes mínimas, mostra como normalizar eventos com um **esquema comum** como o **OCSF**, separa o que precisa estar disponível para consulta imediata do que precisa ser retido por anos, e propõe correlações que começam pela identidade — o fio que liga os ambientes.

**Pré-requisitos:** [Detecção e governança na AWS](../09-aws/06-detection-governance.md), [Defender for Cloud](../10-azure-gcp/03-defender-policy-arc.md) e [Identidade e federação](03-identity-federation.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Definir as fontes mínimas de logs em datacenter, AWS, Azure e Google Cloud.
- Projetar coleta, normalização e retenção com esquema comum e custos controlados.
- Escrever correlações que atravessem ambientes, começando pela identidade.
- Medir a cobertura de detecção e proteger a cadeia de logs.

## Conceito

### Fontes mínimas

| Ambiente | Fonte | O que responde |
|:---|:---|:---|
| Identidade | Logs de entrada e de auditoria do IdP | Quem autenticou, de onde, com qual MFA; quem mudou políticas |
| Datacenter | Controladores de domínio, servidores críticos, firewalls, EDR, DNS | Autenticação local, execução, rede |
| AWS | Trilha da organização, achados do Security Hub, VPC Flow Logs, consultas do Resolver | Chamadas de API, ameaças e postura, rede, DNS |
| Azure | Logs de atividade, logs de diagnóstico, alertas do Defender for Cloud | Plano de controle, recursos, ameaças |
| Google Cloud | Cloud Audit Logs (Admin Activity sempre; Data Access onde habilitado), achados do SCC | Plano de controle, acesso a dados, ameaças |
| Conectividade | VPNs, links dedicados, firewalls de hub | Quedas, mudanças de rota, tráfego entre ambientes |

Lembretes do Módulo 9 e do Módulo 10: na AWS, a trilha da organização protege o registro contra alteração pelas contas-membro; no Google Cloud, Admin Activity e System Event não podem ser desabilitados, mas **Data Access vem desabilitado** (exceto BigQuery).

### Esquema comum: OCSF

O **Open Cybersecurity Schema Framework (OCSF)** é um esquema aberto para eventos de segurança, **agnóstico** a formato de armazenamento, coleta e ETL. Organiza eventos em **classes** (cada uma com atributos definidos), agrupadas em **categorias** — atividade de sistema, atividade de rede, identidade e acesso, achados, descoberta e atividade de aplicação —, com **perfis** que acrescentam atributos transversais e **extensões** para necessidades próprias. O Amazon Security Lake e o novo Security Hub da AWS já usam OCSF (Módulo 9 — Aula 06). O valor arquitetural é escrever correlações uma vez, sobre campos comuns, em vez de uma vez por fonte.

## Fundamentos técnicos

### O pipeline

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l04-soc.mmd"
```

<figcaption>Figura 1 — Fontes de quatro ambientes, normalização em esquema comum com enriquecimento por inventário e identidade, SIEM para correlação, retenção longa imutável separada e SOC operando casos com runbooks.</figcaption>
</figure>

Decisões de desenho:

| Decisão | Opções | Critério |
|:---|:---|:---|
| Onde normalizar | Na coleta, no data lake, no SIEM | Quantos consumidores; custo de reprocessamento |
| Quente × frio | Tudo no SIEM; SIEM para dias/semanas e data lake para anos | Custo de ingestão; requisito de retenção (PCI DSS, LGPD, contratos) |
| Enriquecimento | Inventário (dono, criticidade), identidade (cargo, gestor) | Sem enriquecimento, a triagem é lenta (Aula 07) |
| Coleta de nuvem | Conectores nativos do SIEM; exportação para data lake; Security Lake | Latência necessária; formatos; custo de saída de dados |

### Correlações que atravessam ambientes

A identidade é o identificador comum. Exemplos de regras:

| Cenário | Sequência | Técnicas ATT&CK |
|:---|:---|:---|
| Credencial roubada usada na nuvem | Entrada de risco no IdP → assumir papel ou ativar privilégio em nuvem em minutos | T1078.004 — Valid Accounts: Cloud Accounts |
| Persistência na nuvem após acesso inicial | Entrada anômala → criação de chave de acesso, conta de serviço ou aplicação federada | T1078.004; T1136.003 — Create Account: Cloud Account (nova conta); T1098.001 — Account Manipulation: Additional Cloud Credentials (nova chave ou credencial em identidade existente) |
| Movimento da nuvem para o datacenter | Workload em nuvem com achado de ameaça → conexões novas pela conexão híbrida para servidores do datacenter | T1021 — Remote Services |
| Desativação de defesas | Alteração em trilha, sink de logs ou diagnóstico em qualquer ambiente | Tática Defense Impairment (TA0112) |
| Exfiltração | Acesso incomum a dados (Data Access, eventos de dados do S3) → transferência para destino externo | T1530 — Data from Cloud Storage (Collection), seguida da tática Exfiltration |

### Cobertura e qualidade

- **Cobertura:** mapear as regras ativas para técnicas do MITRE ATT&CK e para os cenários de ameaça do Módulo 4; lacunas viram backlog.
- **Saúde das fontes:** alertar quando uma fonte para de enviar — o silêncio é o primeiro sinal de desativação de defesas.
- **Tempo:** relógios sincronizados (NTP) e fuso explícito; sem isso, a sequência entre ambientes não se reconstrói.

### Protegendo os logs

| Ameaça | Controle |
|:---|:---|
| Apagar ou alterar logs | Armazenamento imutável em conta/assinatura/projeto separado; administração distinta |
| Desligar a fonte | Guardrails (SCP na AWS; RBAC mínimo e Azure Policy no Azure — o `denyAction` só impede a exclusão; políticas de negação no Google Cloud) e alerta de silêncio |
| Ler dados sensíveis nos logs | Minimização na coleta; acesso por papel no SIEM; mascaramento de dados pessoais quando possível |

## Exemplo empresarial

!!! example "Aurora Pagamentos — um caso, três ambientes"

    Antes: o SOC recebia apenas eventos do datacenter. Um teste de intrusão autorizado usou uma credencial de um desenvolvedor obtida por phishing: entrada no Entra ID de um país incomum, acesso à AWS pelo Identity Center, criação de chave de acesso em uma conta de não produção e conexão ao datacenter pela VPN da conta. Nenhum alerta.

    Depois: logs do Entra ID, trilha da organização e achados do Security Hub da AWS, logs do Azure e do datacenter normalizados em OCSF; regras de correlação por identidade; alerta de silêncio por fonte. No reteste, a sequência gerou um único caso em 12 minutos, com a linha do tempo dos três ambientes.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Visão | Um console por ambiente | SIEM com fontes de todos os ambientes |
| Formato | Um parser por fonte, regras duplicadas | Esquema comum e regras sobre campos comuns |
| Retenção | Tudo no SIEM ou quase nada | Quente para investigação, frio imutável para retenção |
| Correlação | Por IP | Por identidade, enriquecida por inventário |
| Saúde | Ninguém percebe fonte parada | Alerta de silêncio |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo no SOC multiambiente | Referência |
|:---|:---|:---|
| Registro de eventos | Fontes mínimas definidas para identidade, datacenter, nuvens e conectividade | SP 800-53: AU-2 (Event Logging) |
| Falha do registro | Alerta de silêncio quando uma fonte para de enviar | SP 800-53: AU-5 (Response to Audit Logging Process Failures) |
| Carimbos de tempo | Relógios sincronizados e fuso explícito para reconstruir a sequência | SP 800-53: AU-8 (Time Stamps) |
| Correlação entre repositórios | Regras por identidade sobre campos comuns, atravessando ambientes | SP 800-53: AU-6(3) (Correlate Audit Record Repositories) |
| Proteção e separação dos logs | Armazenamento imutável fora das contas de workload, com administração distinta | SP 800-53: AU-9 (Protection of Audit Information); AU-9(2) (Store on Separate Physical Systems or Components) |
| Retenção | Prazos definidos pelos requisitos aplicáveis, não pelo orçamento | SP 800-53: AU-11 (Audit Record Retention) |
| Monitoração | Detecções mapeadas ao ATT&CK, com cobertura revisada | SP 800-53: SI-4 (System Monitoring) |
| Gestão de logs | Coleta, retenção e revisão centralizadas | CIS v8.1: Controle 8 (Audit Log Management) |
| Esquema comum | Normalização para escrever regras uma vez | OCSF |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** controladores de domínio e EDR continuam as fontes mais valiosas para movimento lateral.
- **Cloud:** os serviços nativos de detecção (GuardDuty, Defender, SCC) geram achados; o registro de atividade (trilha, atividade, Audit Logs) é a evidência.
- **Híbrido:** os logs de conectividade e DNS são o elo entre ambientes — sem eles, a sequência se perde.

## Como especificar e implementar

- "O SIEM recebe as fontes mínimas de identidade, datacenter, AWS, Azure, Google Cloud e conectividade, normalizadas em esquema comum."
- "Logs ficam disponíveis para consulta imediata por pelo menos 90 dias e retidos em armazenamento imutável pelo prazo exigido pelos requisitos aplicáveis."
- "Correlações entre ambientes usam a identidade como chave; a cobertura é mapeada para o MITRE ATT&CK e revisada trimestralmente."
- "A interrupção de qualquer fonte gera alerta."
- "Logs são armazenados fora das contas e assinaturas dos workloads, com administração distinta."

## Trade-offs, limitações e antipadrões

- **Trade-off:** ingerir tudo no SIEM é simples e caro; separar quente e frio reduz custo e exige consulta em dois lugares.
- **Limitação:** conectores e formatos mudam; a normalização precisa de manutenção.
- **Limitação:** transferir logs entre nuvens pode gerar custo de saída de dados.
- **Antipadrão — SIEM sem logs de identidade.**
- **Antipadrão — retenção definida pelo orçamento, não pelos requisitos.**
- **Antipadrão — regras escritas uma vez por fonte**, impossíveis de manter.

## Como validar

- Executar cenários de ponta a ponta (como o do exemplo) e medir tempo até o alerta.
- Desligar uma fonte de teste e medir o tempo até o alerta de silêncio.
- Conferir a imutabilidade tentando apagar um objeto de log de teste.
- Revisar o mapa de cobertura ATT&CK contra os cenários do Módulo 4.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Toda fonte mínima chega ao SIEM, normalizada | Lista de fontes com a data do último evento recebido |
| Cenário de ponta a ponta gera um único caso dentro do tempo-alvo | Tempo medido no exercício, com a linha do tempo do caso |
| Fonte desligada gera alerta de silêncio | Tempo até o alerta no teste |
| Logs retidos não podem ser apagados por quem administra workloads | Tentativa de exclusão negada, com o registro |
| Cobertura mapeada ao ATT&CK e revisada no prazo | Mapa de cobertura com a data da última revisão |

## Como apresentar e justificar

- **Para a diretoria:** "O teste de intrusão atravessou três ambientes sem nenhum alerta. Agora vira um caso único em minutos."
- **Para o SOC:** "Uma regra sobre campos comuns vale para todas as nuvens; não é preciso reescrevê-la para cada fonte."

## Checklist de revisão arquitetural

- [ ] Fontes mínimas de todos os ambientes.
- [ ] Esquema comum e enriquecimento.
- [ ] Retenção quente e fria conforme requisitos.
- [ ] Correlação por identidade.
- [ ] Alerta de silêncio por fonte.
- [ ] Logs imutáveis e fora das contas de workload.

## Questões de compreensão

**1.** O que o OCSF resolve em um SOC multiambiente?

??? success "Resposta comentada"

    Oferece um esquema comum e agnóstico de formato e ETL — classes, atributos, categorias, perfis e extensões —, permitindo escrever correlações sobre os mesmos campos para fontes diferentes.

**2.** Por que a identidade é a melhor chave de correlação entre ambientes?

??? success "Resposta comentada"

    Porque o mesmo usuário ou papel aparece no IdP, nas nuvens e no datacenter, enquanto endereços IP mudam, passam por NAT e não identificam quem agiu.

**3.** O que é um alerta de silêncio e por que importa?

??? success "Resposta comentada"

    Um alerta disparado quando uma fonte para de enviar eventos; é frequentemente o primeiro sinal de desativação de defesas ou de falha de coleta.

## Exercício de tomada de decisão

!!! question "Cenário: retenção e custo na Lumen"

    O SIEM da Lumen custa por volume ingerido. O time propõe enviar ao SIEM apenas alertas dos serviços nativos (Defender, SCC) e descartar logs de atividade e de entrada após 30 dias, para caber no orçamento. Os requisitos incluem investigar incidentes com dados de saúde. Compare **A — a proposta do time**, **B — separação entre consulta quente no SIEM e retenção longa imutável, com filtragem na coleta** e **C — tudo no SIEM por um ano** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Projetar coleta e retenção com custo controlado; preservar a evidência necessária para investigar e comunicar incidentes.

**Entrega esperada:** Matriz ponderada preenchida, lista do que fica em consulta quente e em retenção longa e as regras de filtragem, em até uma página.

**Critérios de avaliação:**

- A proposta permite reconstruir a linha do tempo de um incidente com dados de saúde.
- A redução de custo vem da separação por camada e da filtragem, e não do descarte de fontes inteiras.
- O acesso ao armazenamento frio é testado.

??? success "Resolução de referência"

    | Critério | Peso | A — Só alertas e 30 dias | B — Quente e frio, com filtragem | C — Tudo no SIEM por um ano |
    |:---|:---|:---|:---|:---|
    | Capacidade de investigar e reconstruir a linha do tempo | 3 | 1 | 3 | 3 |
    | Custo dentro do orçamento | 3 | 3 | 2 | 1 |
    | Cobertura de detecção | 2 | 1 | 3 | 3 |
    | Esforço de implantação | 1 | 3 | 2 | 3 |
    | **Total ponderado** | | **17** | **23** | **21** |

    - **Pesos:** investigar incidentes com dados de saúde é requisito e o orçamento é a restrição declarada (peso 3); a cobertura de detecção pesa 2; o esforço pesa 1, porque é feito uma vez.
    - **Recomendação: B**, com os elementos abaixo.
    - **Não descartar evidência:** logs de atividade, Audit Logs e entradas do IdP são necessários para investigar e comunicar incidentes; alertas sozinhos não reconstroem a linha do tempo. A Resolução CD/ANPD nº 15/2024 dá ao controlador três dias úteis para comunicar à ANPD um incidente que possa acarretar risco ou dano relevante (art. 6º) — dados sensíveis, como os de saúde, são um dos critérios (art. 5º) — e exige manter o registro do incidente por no mínimo cinco anos (art. 10). Sem logs, não há como saber a tempo o que foi afetado.
    - **Separar quente e frio:** no SIEM, 90 dias de logs de identidade, achados e eventos de plano de controle; em armazenamento imutável e barato, retenção longa de tudo, consultável sob demanda.
    - **Filtrar na coleta:** descartar ruídos de baixo valor (por exemplo, leituras rotineiras de monitoração), não fontes inteiras.
    - **Data Access seletivo:** no Google Cloud, os logs Data Access do BigQuery já vêm habilitados; nos demais serviços do projeto de pesquisa (por exemplo, Cloud Storage), habilitar apenas onde for preciso rastrear leituras — os dados de pesquisa são anonimizados (Aula 05), e os logs de prontuário, no Azure, continuam integrais.
    - **Revisar** o custo trimestralmente com o mapa de cobertura, para que cortes não abram lacunas sem decisão explícita.
    - **Sensibilidade:** a margem sobre C é de 2 pontos e depende do peso do orçamento: com o custo em peso 2, B fica com 21 e C com 20; em peso 1, as duas empatam em 19. B se sustenta enquanto o orçamento for uma restrição real.
    - **Trade-off aceito e risco residual:** investigações que passem de 90 dias exigem consultar o armazenamento frio, mais lento; a filtragem na coleta pode descartar um evento que depois faria falta. O residual é tratado com a lista de filtros revisada junto com o mapa de cobertura e com o teste periódico de consulta ao armazenamento frio.
    - **O que mudaria a decisão:** um SIEM com retenção longa barata por camadas tornaria C viável; um requisito contratual de detecção sobre dados antigos levaria a manter mais tempo em consulta imediata.

    **Erros comuns:**

    - Guardar só alertas e descobrir na investigação que falta o evento original.
    - Usar o prazo de comunicação à ANPD como prazo de retenção de logs.
    - Filtrar na coleta sem registrar o que é descartado.

## Pontos-chave

- Fontes mínimas incluem identidade, conectividade e DNS, não só nuvens.
- Esquema comum (OCSF) permite escrever regras uma vez.
- Identidade é a chave de correlação entre ambientes.
- Quente para investigar, frio imutável para reter.
- Fonte silenciosa é alerta; logs ficam fora do alcance de quem é investigado.

## Referências

### Fundamentação principal

- OCSF Project. *Understanding the Open Cybersecurity Schema Framework*. <https://github.com/ocsf/ocsf-docs/blob/main/overview/understanding-ocsf.md>. *(Lido em 2026-10-23.)*
- AWS. *What is Amazon Security Lake?* *(Lido.)*
- AWS. *Creating a trail for an organization*. *(Lido.)*
- Google Cloud. *Cloud Audit Logs overview*. *(Lido.)*
- Microsoft. *What is Microsoft Defender for Cloud?* *(Lido.)*
- MITRE. *ATT&CK v20* — T1078.004, T1136.003, T1021, T1530 e TA0112 conferidas em 2026-10-23 a 2026-10-29; T1098.001 conferida em 2026-11-04 (Módulo 9 — Aula 06).
- ANPD. *Resolução CD/ANPD nº 15/2024* — arts. 5º, 6º e 10. *(Conferida em 2026-10-28.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AU-2, AU-5, AU-8, AU-6(3), AU-9, AU-9(2), AU-11 e SI-4 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 8.

### Leitura complementar

- NIST. *SP 800-61 Rev. 3*. 2025.
- NIST. *SP 800-92*. 2006.
- AWS. *AWS Security Hub now generally available*. 2025.
- Google Cloud. *Security Command Center overview*.

### Aplicação prática

- Escreva três regras de correlação entre ambientes para sua organização (real ou fictícia), com fontes, campos comuns, janela de tempo e runbook, e mapeie-as para técnicas do ATT&CK.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
