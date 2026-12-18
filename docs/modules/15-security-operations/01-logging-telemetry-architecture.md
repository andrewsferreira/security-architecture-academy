---
id: M15-L01
title: "Aula 01 — Arquitetura de logging e telemetria"
public_title: "Módulo 15 — Aula 01 — Arquitetura de logging e telemetria"
description: Logging como arquitetura — política de registro guiada por ameaças, fontes prioritárias, conteúdo e qualidade do evento, tempo, retenção por risco, integridade, telemetria além dos logs, saúde das fontes, dados pessoais nos registros e um modelo de maturidade para medir o progresso.
domain: security-operations
tier: professional
status: published
prerequisites: [M11-L04, M05-L03]
objectives:
  - Escrever uma política de registro guiada pelas ameaças, com fontes prioritárias, conteúdo mínimo e retenção por risco.
  - Especificar tempo, integridade e acesso aos registros como requisitos de arquitetura.
  - Combinar logs com telemetria de endpoint, rede, DNS e plano de controle da nuvem.
  - Monitorar a saúde das fontes e medir a maturidade do registro.
minutes: 75
sources: [ASD-EVENT-LOGGING-2024, OMB-M-26-14, CISA-LOTL-2024, NIST-SP800-53, CIS-CONTROLS-V8-1, ANPD-RES-15-2024]
further_reading: [NIST-SP800-92-R1-IPD, NIST-SP800-92, MITRE-ATTACK]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 01 — Arquitetura de logging e telemetria { #arquitetura-de-logging-e-telemetria }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M15-L01</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O pipeline que leva logs de vários ambientes ao SOC foi tratado no [Módulo 11 — Aula 04](../11-hybrid-multicloud/04-logs-siem-soc.md). Esta aula trata da decisão que vem antes: **o que registrar, com que conteúdo, por quanto tempo e com que garantias**. O guia conjunto de 2024 das agências da Austrália, dos EUA e de parceiros resume os quatro fatores — política de registro aprovada pela organização, coleta central e correlação, armazenamento seguro com integridade e estratégia de detecção para as ameaças relevantes. A aula transforma esses fatores em requisitos: fontes prioritárias, conteúdo mínimo do evento, tempo em UTC sincronizado, retenção por risco, integridade contra o próprio atacante, telemetria de endpoint, rede e nuvem, monitoração das fontes que silenciam e cuidado com os dados pessoais que os registros carregam.

**Pré-requisitos:** [Logs, observabilidade, SIEM e SOC multiambiente](../11-hybrid-multicloud/04-logs-siem-soc.md) e [Tráfego North-South e East-West](../05-network-security/03-north-south-east-west.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escrever uma política de registro guiada pelas ameaças, com fontes prioritárias, conteúdo mínimo e retenção por risco.
- Especificar tempo, integridade e acesso aos registros como requisitos de arquitetura.
- Combinar logs com telemetria de endpoint, rede, DNS e plano de controle da nuvem.
- Monitorar a saúde das fontes e medir a maturidade do registro.

## Conceito

### Logs e telemetria

| Tipo | O que mostra | Exemplo |
|:---|:---|:---|
| **Log de evento** | Algo que um sistema registrou ter acontecido | Entrada no controlador de domínio, criação de processo, chamada à API da nuvem |
| **Telemetria de endpoint** | Atividade contínua coletada por um agente | Árvore de processos, conexões, alterações de registro, coletadas pelo EDR |
| **Telemetria de rede** | Quem conversou com quem, e às vezes o quê | Fluxos, DNS, metadados de TLS, captura em sensores |
| **Plano de controle da nuvem** | Quem mudou o quê na conta ou assinatura | Trilhas de auditoria dos provedores (Módulos 9 e 10) |

Cada tipo cobre o ponto cego do outro: o atacante que apaga o log local não apaga o fluxo de rede já coletado; o atacante que usa ferramentas nativas não dispara antivírus, mas aparece na linha de comando registrada.

### Política guiada por ameaças

O guia conjunto recomenda uma política que diga quais eventos são registrados, com que facilidades, como são monitorados, por quanto tempo são retidos, quando as prioridades são reavaliadas e quais responsabilidades ficam com os provedores de serviço. A política nasce do modelo de ameaças ([Módulo 4](../04-threat-modeling/index.md)): para cada técnica que importa, que evento a revela e em que fonte ele nasce. O guia insiste em **qualidade acima de volume** — por exemplo, registrar a execução do PowerShell com *script block logging* e *module logging* no Windows e o uso de binários nativos como `curl` e `systemctl` no Linux.

### Fontes prioritárias

Para a rede corporativa, o guia prioriza sistemas críticos, serviços expostos à internet, servidores de identidade e de domínio, dispositivos de borda, estações administrativas e sistemas privilegiados, repositórios de dados, proxies, DNS e e-mail; para mobilidade, proxy, DNS, postura do dispositivo, entradas de usuário, VPN e eventos de MDM. Na nuvem, todas as operações do plano de controle — chamadas de API, mudanças administrativas e autenticação.

### Conteúdo mínimo do evento

Onde se aplica, o guia pede: carimbo de tempo com milissegundos, tipo de evento, identificador do dispositivo, identificador de sessão ou transação, IPs de origem e destino (IPv4 e IPv6), código de estado, tempo de resposta, usuário, comando executado e um identificador único do evento — de preferência em pares chave-valor.

## Fundamentos técnicos

### Da ameaça ao evento

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l01-logging-policy.mmd"
```

<figcaption>Figura 1 — O modelo de ameaças define as técnicas relevantes; cada técnica pede eventos com conteúdo mínimo; os eventos nascem em fontes de identidade, endpoint, borda, nuvem, aplicações e sensores de OT; a coleta preserva tempo e integridade até o repositório central; o SIEM ou XDR consome o que tem valor de detecção; a monitoração da saúde das fontes volta à política quando uma fonte silencia ou um campo some.</figcaption>
</figure>

### Tempo

- **Uma fonte de tempo confiável**, de preferência mais de uma, sincronizada e validada em todos os ambientes, inclusive na inicialização dos dispositivos.
- **UTC e ISO 8601** — por exemplo, `2024-07-25T20:54:59.649Z`.
- **Em OT, o tempo flui de TI para OT**, e não o contrário.

Sem tempo consistente, a linha do tempo de um incidente não fecha e a correlação entre ambientes falha.

### Retenção por risco

O guia alerta que os padrões de retenção dos produtos costumam ser insuficientes, que a retenção deve vir de avaliação de risco e de obrigações regulatórias e que algumas intrusões levam até 18 meses para serem descobertas. Como referência pública, o memorando M-26-14 do governo dos EUA, de maio de 2026 — que revogou o M-21-31 —, exige das agências federais logs pesquisáveis por pelo menos seis meses e recuperáveis por um ano. O valor de cada organização sai da avaliação de risco; o importante é separar o pesquisável do recuperável, como visto no Módulo 11.

### Integridade e acesso

O atacante que alcança privilégio administrativo apaga ou desliga os registros — no ATT&CK v20, subtécnicas da T1685 como T1685.005 (*Clear Windows Event Logs*), T1685.006 (*Clear Linux or Mac System Logs*) e T1685.002 (*Disable or Modify Cloud Log*); outros rastros, como histórico de comandos e arquivos, ficam na T1070 (*Indicator Removal*). Requisitos:

- **Transporte e armazenamento protegidos**, com verificação criptográfica; o guia recomenda TLS 1.3.
- **Armazenamento em rede separada ou segmentada**, fora de banda e, segundo o guia sobre *living off the land*, num local *write-once, read-many*.
- **Exclusão e alteração restritas** a quem tem necessidade justificada, com acesso auditado.
- **O SIEM endurecido e segmentado**, porque é alvo valioso.

### Saúde das fontes

O guia sobre *living off the land* recomenda verificar periodicamente se os logs continuam completos, encaminhados e gerando alertas depois de atualizações e mudanças de configuração. Na prática:

- **Alerta de silêncio:** uma fonte crítica que para de enviar por mais que o intervalo esperado abre um caso — o atacante que desliga o agente costuma ser visto assim.
- **Alerta de esquema:** um campo obrigatório que desaparece depois de uma atualização.
- **Inventário × fontes:** a lista de ativos críticos sem fonte ativa é um indicador do programa (Módulo 14 — Aula 07).

### Dados pessoais nos registros

Logs carregam usuários, IPs, nomes de arquivos e, em aplicações, às vezes dados de clientes. A política define o que **não** registrar (senhas, tokens, conteúdo de dados sensíveis), mascara o que for possível, restringe o acesso e alinha a retenção à finalidade. Os mesmos registros sustentam a avaliação de um incidente com dados pessoais e o registro que a Resolução CD/ANPD nº 15/2024 exige manter por pelo menos cinco anos (art. 10).

### Medir a maturidade

O M-26-14 mede a maturidade do registro em cinco níveis (0 a 4) e cinco elementos — visibilidade do inventário, cobertura da coleta, operação da coleta, retenção e gestão dos logs. Mesmo fora do governo dos EUA, os cinco elementos servem como roteiro de avaliação.

## Exemplo empresarial

!!! example "Lumen Saúde — o incidente sem linha do tempo"

    Num incidente com acesso indevido a laudos, a Lumen descobriu que o controlador de domínio guardava eventos por três dias, que os servidores do prontuário não registravam linha de comando, que dois firewalls estavam com o relógio adiantado em sete minutos e que o log da aplicação registrava o CPF completo do paciente em cada consulta.

    O que a investigação mostrou:

    - **Volume não faltava:** o SIEM recebia 300 GB por dia. Dois terços eram de registros informativos de rede que nenhuma regra usava.
    - **O que faltou para responder:** quem entrou, de onde, que programa executou no servidor do prontuário e que laudos abriu. Nenhuma das quatro perguntas tinha resposta completa.
    - **Uma fonte muda:** um dos controladores de domínio tinha parado de enviar eventos 23 dias antes, sem alerta.
    - **Correções imediatas, já feitas:** o relógio dos dois firewalls foi acertado, e o CPF saiu do log da aplicação, trocado por um identificador interno.
    - **Em aberto:** o que registrar daqui em diante, e por onde começar, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| O que registrar | Padrão de cada produto | Política guiada pelas ameaças, com fontes prioritárias |
| Conteúdo | O que o produto oferece | Campos mínimos e eventos de qualidade (linha de comando, PowerShell) |
| Tempo | Relógio local de cada sistema | Fonte confiável, UTC e ISO 8601, validada |
| Retenção | Padrão do produto | Por risco e obrigação, pesquisável e recuperável |
| Integridade | Logs no próprio servidor | Repositório segmentado, WORM, exclusão restrita |
| Saúde | Descoberta no incidente | Alertas de silêncio e de esquema |
| Dados pessoais | Registrados por acaso | Minimização, mascaramento e acesso restrito |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo no registro e na telemetria | Referência |
|:---|:---|:---|
| Registro de eventos | Política que define os eventos registrados | SP 800-53: AU-2 (Event Logging); AU-12 (Audit Record Generation) |
| Conteúdo do registro | Campos mínimos por evento | SP 800-53: AU-3 (Content of Audit Records) |
| Carimbo de tempo | Tempo consistente e sincronizado | SP 800-53: AU-8 (Time Stamps) |
| Proteção dos registros | Integridade, armazenamento separado e acesso restrito | SP 800-53: AU-9 (Protection of Audit Information); AU-9(2) (Store on Separate Physical Systems or Components); AU-9(4) (Access by Subset of Privileged Users) |
| Retenção | Retenção por risco e obrigação | SP 800-53: AU-11 (Audit Record Retention) |
| Monitoramento | Telemetria de sistema e de rede | SP 800-53: SI-4 (System Monitoring); SI-4(4) (Inbound and Outbound Communications Traffic) |
| Gestão de logs | Coleta, centralização, sincronização e retenção | CIS v8.1: Controle 8 (Audit Log Management) |
| Guia de referência | Política, coleta, integridade e detecção | ASD's ACSC, CISA e parceiros — *Best Practices for Event Logging and Threat Detection* (2024) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** os eventos de identidade e de endpoint exigem configuração explícita — o padrão do Windows não registra a linha de comando.
- **Cloud:** o guia lembra que a responsabilidade pelo registro depende do modelo de serviço; o plano de controle deve ser registrado inclusive em regiões e serviços não usados, como recomenda o guia sobre *living off the land*.
- **OT:** dispositivos com pouca memória e processamento podem sofrer com registro excessivo; sensores de rede e captura fora de banda complementam, e IDS costuma ser mais adequado que IPS.

## Como especificar e implementar

- "A política de registro aprovada define, por técnica do modelo de ameaças, os eventos, as fontes, o conteúdo mínimo, a retenção e o dono de cada fonte."
- "Todos os sistemas usam fonte de tempo confiável e registram em UTC com ISO 8601; a sincronização é monitorada."
- "Os registros vão a repositório central em ambiente segmentado, com transporte cifrado, retenção imutável e exclusão restrita a papel justificado."
- "Fontes prioritárias têm alerta de silêncio e de mudança de esquema."
- "A política lista os dados que não podem ser registrados e as regras de mascaramento."

## Trade-offs, limitações e antipadrões

- **Trade-off:** mais conteúdo por evento aumenta o valor de investigação, o volume e a exposição de dados pessoais; a política decide campo a campo.
- **Limitação:** fontes de SaaS e de OT oferecem o que o fornecedor decidiu; o contrato e os sensores compensam parte.
- **Antipadrão — "registrar tudo, depois vemos",** que estoura o custo sem garantir os eventos certos.
- **Antipadrão — log apenas local** no servidor que o atacante vai controlar.
- **Antipadrão — relógios divergentes**, que inviabilizam a linha do tempo.

## Como validar

- Executar, em ambiente de teste, uma técnica do modelo de ameaças e conferir se o evento esperado chega com todos os campos.
- Desligar o agente de uma fonte prioritária e medir o tempo até o alerta de silêncio.
- Comparar o relógio de uma amostra de sistemas com a fonte de referência.
- Tentar apagar um registro no repositório com uma conta administrativa comum.
- Procurar CPFs, senhas e tokens numa amostra de logs de aplicação.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Política guiada por ameaças | Matriz técnica × evento × fonte aprovada |
| Conteúdo mínimo | Amostra de eventos com os campos exigidos |
| Tempo consistente | Desvio dentro da tolerância definida |
| Integridade | Tentativa de exclusão negada e registrada |
| Saúde das fontes | Alerta de silêncio no teste |
| Minimização | Amostra sem dados proibidos |

## Como apresentar e justificar

- **Para a diretoria:** "No último incidente, não conseguimos dizer o que aconteceu nem a quem comunicar. Não foi por falta de dados: pagamos por 300 GB por dia. A proposta diz que perguntas passaremos a responder no próximo, e quanto isso custa."
- **Para os times:** "Antes de mudar qualquer configuração, digam: se alguém entrar no seu sistema hoje, que registro mostraria isso?"

## Checklist de revisão arquitetural

- [ ] Política aprovada, ligada ao modelo de ameaças.
- [ ] Fontes prioritárias com dono e conteúdo mínimo.
- [ ] Tempo em UTC, fonte confiável e sincronização monitorada.
- [ ] Retenção por risco, pesquisável e recuperável.
- [ ] Repositório segmentado, imutável e com acesso restrito.
- [ ] Alertas de silêncio e de esquema.
- [ ] Dados pessoais minimizados e mascarados.

## Questões de compreensão

**1.** Por que a política de registro deve partir do modelo de ameaças?

??? success "Resposta comentada"

    Porque o objetivo é que as técnicas relevantes deixem rastro. Partindo das técnicas, a organização sabe que eventos e fontes são indispensáveis e evita tanto o volume inútil quanto a ausência do evento que revelaria o ataque.

**2.** O que o alerta de silêncio protege?

??? success "Resposta comentada"

    Protege contra a perda invisível de visibilidade — o agente desligado pelo atacante, a fonte quebrada por uma atualização. Sem ele, a lacuna só aparece quando o evento faz falta numa investigação.

**3.** Por que os logs também exigem cuidado com dados pessoais?

??? success "Resposta comentada"

    Porque registram usuários, IPs e às vezes dados de clientes; sem minimização e acesso restrito, o repositório de logs vira uma base de dados pessoais exposta. A política define o que não registrar, o que mascarar e quem acessa.

## Exercício de tomada de decisão

!!! question "Cenário: a política de registro da Lumen"

    Depois do incidente sem linha do tempo, a Lumen vai definir o que registrar nos próximos seis meses. Ampliar o SIEM pede só um aditivo de contrato; a política por ondas pede seis meses de três equipes e, nesse tempo, chega a três das doze fontes. Compare **A — política por ondas, uma parte das fontes por vez**, **B — o padrão de registro de cada produto, com mais capacidade no SIEM, retenção maior e relógio corrigido** e **C — registro detalhado em todos os sistemas, com linha de comando, já no primeiro mês** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escrever uma política de registro guiada pelas ameaças, com fontes prioritárias e conteúdo mínimo; especificar tempo e integridade como requisitos.

**Entrega esperada:** Matriz ponderada preenchida, três fontes indispensáveis, com o conteúdo mínimo e a técnica de ataque que justifica cada uma, e o requisito de tempo e de integridade, em até uma página.

**Critérios de avaliação:**

- Cada uma das três fontes responde a uma ameaça do cenário.
- A proposta teria permitido montar a linha do tempo que faltou.
- Os dados de saúde nos registros são minimizados.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Guiada pelas ameaças | B — Padrão e mais SIEM | C — Tudo detalhado |
    |:---|:---|:---|:---|:---|
    | Detecção e investigação das técnicas relevantes | 3 | 3 | 2 | 3 |
    | Sistemas cobertos em seis meses | 2 | 1 | 3 | 3 |
    | Volume e custo | 2 | 3 | 2 | 1 |
    | Minimização de dados pessoais | 2 | 3 | 2 | 1 |
    | Esforço de implantação | 1 | 1 | 3 | 1 |
    | **Total ponderado** | | **24** | **23** | **20** |

    - **Pesos:** a razão da mudança é investigar e detectar (peso 3); sistemas cobertos, volume e dados pessoais pesam 2, porque a Lumen trata dados de saúde e paga por volume; o esforço pesa 1, porque é feito uma vez.
    - **Recomendação: A.** É por um ponto. B chega às doze fontes no primeiro mês e corrige retenção e relógio, mas continua sem a linha de comando: não se saberia que programa executou no servidor do prontuário. C teria a linha de comando em toda parte, ao preço de guardar dados de saúde que ninguém pediu e de aumentar um volume em que dois terços já não servem a regra nenhuma. A responde melhor nas três fontes em que começa e deixa nove como estão: essa é a sua fraqueza.
    - **Entrega de referência:** controladores de domínio — entradas, mudanças de grupo e pedidos de ticket, pelo roubo de credenciais; servidores do prontuário — criação de processo com linha de comando, pela execução e pela coleta de laudos; plano de controle da nuvem — trilha de auditoria, pela mudança de permissão e pelo desligamento de logs. Requisitos — UTC, com duas fontes de tempo internas, e repositório em conta separada, com retenção imutável. O log da aplicação usa identificador interno, e não o CPF.
    - **O dado a favor da outra opção:** B melhora retenção e relógio já no primeiro mês, e as duas coisas são aproveitadas por A. Sem mudar o conteúdo, porém, a pergunta "que programa executou no servidor do prontuário?" continua sem resposta. Se as três equipes não puderem ser liberadas, B é a primeira onda de A.
    - **Trade-off aceito e risco residual:** sistemas fora das fontes prioritárias continuam com registro padrão durante as primeiras ondas. O residual é tratado com a telemetria de rede e de EDR cobrindo esses sistemas e com o indicador de ativos críticos sem fonte ativa.
    - **O que mudaria a decisão:** se o próximo incidente vier de um sistema fora das três primeiras fontes, os sistemas cobertos passam a pesar 3, e B vence por 26 a 25; uma obrigação regulatória com lista fechada de eventos anteciparia as fontes exigidas; armazenamento muito barato reduziria o peso do volume, mas não o da minimização.

    **Erros comuns:**

    - Ligar tudo e descobrir na investigação que faltam campos e relógio confiável.
    - Aumentar a capacidade do SIEM sem mudar o que se registra.
    - Não perceber quando uma fonte para de enviar.

## Pontos-chave

- A política de registro parte das técnicas que importam.
- Fontes prioritárias, conteúdo mínimo e eventos de qualidade.
- Tempo em UTC, sincronizado e validado.
- Retenção por risco; integridade fora do alcance do atacante.
- Alerta de silêncio; dados pessoais minimizados.

## Referências

### Fundamentação principal

- ASD's ACSC, CISA e parceiros. *Best Practices for Event Logging and Threat Detection*. Agosto de 2024. *(Texto integral lido em 2026-11-04.)*
- OMB. *M-26-14 — Ensuring Effective and Efficient Agency Logging and Network Visibility to Defend Against Evolving Cyber Threats*. 22/05/2026. *(Lido em 2026-11-04; obrigatório apenas para agências federais dos EUA.)*
- CISA, NSA, FBI e parceiros. *Identifying and Mitigating Living Off the Land Techniques*. Fevereiro de 2024. *(Lido em 2026-11-04.)*
- ANPD. *Resolução CD/ANPD nº 15/2024* — art. 10.
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AU-2, AU-3, AU-8, AU-9, AU-9(2), AU-9(4), AU-11, AU-12, SI-4 e SI-4(4) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 8.

### Leitura complementar

- NIST. *SP 800-92 Rev. 1 — Cybersecurity Log Management Planning Guide* (rascunho, outubro de 2023) e *SP 800-92* (2006).
- MITRE. *ATT&CK* v20 — T1685 (*Disable or Modify Tools*) e subtécnicas .002, .005 e .006; T1070 (*Indicator Removal*).

### Aplicação prática

- Escolha cinco técnicas do modelo de ameaças de uma organização que você conhece e preencha a matriz técnica × evento × fonte × campos × retenção; marque o que hoje não existe.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
