---
id: M13-L06
title: "Aula 06 — Governança de dados distribuídos, privacidade, retenção e LGPD"
public_title: "Módulo 13 — Aula 06 — Governança de dados distribuídos, privacidade, retenção e LGPD"
description: Como sustentar privacidade e retenção quando os dados estão espalhados por dezenas de sistemas, nuvens e times — obrigações da LGPD que viram requisitos de arquitetura, governança federada com políticas globais e donos locais, catálogo e linhagem, atendimento a direitos dos titulares, retenção e eliminação propagadas, e evidência para o encarregado e a ANPD.
domain: data-security
tier: architect
status: published
prerequisites: [M13-L01, M13-L05, M03-L04]
objectives:
  - Traduzir obrigações da LGPD em requisitos de arquitetura verificáveis.
  - Projetar governança federada de dados com políticas globais e donos locais.
  - Usar catálogo e linhagem para responder onde um dado pessoal está e para onde foi.
  - Propagar retenção, eliminação e direitos dos titulares por sistemas distribuídos.
minutes: 75
sources: [LGPD-L13709, ANPD-RES-15-2024, ANPD-RES-19-2024, NIST-SP800-53, CIS-CONTROLS-V8-1, NIST-SP800-188]
further_reading: [ISO-27001-2022, NIST-SP800-88-R2]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 06 — Governança de dados distribuídos, privacidade, retenção e LGPD { #governanca-de-dados-distribuidos-privacidade-retencao-e-lgpd }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">75 min · ID técnico: M13-L06</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Numa arquitetura distribuída, o mesmo dado pessoal existe no sistema de origem, em réplicas, num data lake, em caches, em logs, em backups e em terceiros. A LGPD exige que a organização saiba por que trata cada dado, guarde só o necessário, registre as operações, atenda aos direitos dos titulares, proteja desde a concepção e elimine quando o tratamento termina. Nada disso funciona com uma política central e sistemas que a desconhecem. A resposta arquitetural é a **governança federada**: políticas globais — classificação, retenção, acesso, transferência — escritas uma vez e aplicadas por mecanismos em cada plataforma, com **donos locais** de cada produto de dados, **catálogo** e **linhagem** que mostram onde o dado está e para onde foi, e **eventos** que propagam eliminação e atendimento de direitos.

**Pré-requisitos:** [Classificação e ciclo de vida de dados](01-data-classification-lifecycle.md), [Data Loss Prevention e segurança de bancos de dados](05-dlp-database-security.md) e [ISO/IEC 27001/27002, LGPD e PCI DSS](../03-governance-risk/04-iso-lgpd-pci.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Traduzir obrigações da LGPD em requisitos de arquitetura verificáveis.
- Projetar governança federada de dados com políticas globais e donos locais.
- Usar catálogo e linhagem para responder onde um dado pessoal está e para onde foi.
- Propagar retenção, eliminação e direitos dos titulares por sistemas distribuídos.

## Conceito

### Da obrigação ao requisito

| Obrigação da LGPD | Requisito de arquitetura | Evidência |
|:---|:---|:---|
| Necessidade: tratamento limitado ao mínimo necessário para as finalidades (art. 6º, III) | Cada conjunto de dados pessoais tem finalidade registrada; campos sem finalidade não são coletados | Catálogo com finalidade por conjunto e por campo |
| Hipóteses de tratamento (arts. 7º e 11, este para dados sensíveis) | Base legal registrada por finalidade; dados sensíveis com hipótese do art. 11 | Registro das operações |
| Registro das operações de tratamento (art. 37) | Catálogo e linhagem como fonte do registro | Registro gerado a partir do catálogo |
| Relatório de impacto, quando determinado (art. 38) | Arquitetura e fluxos documentados por tratamento de risco | RIPD com diagrama de fluxo e controles |
| Término do tratamento e eliminação, com conservação autorizada (arts. 15 e 16) | Retenção executável por conjunto, propagada a réplicas, derivados e backups | Registros de eliminação |
| Segurança e proteção desde a concepção (art. 46, caput e § 2º) | Requisitos de segurança e privacidade em todo projeto (Módulo 12 — Aula 02) | Requisitos e ADRs |
| Sistemas estruturados para atender aos requisitos de segurança e aos princípios (art. 49) | Plataformas de dados com políticas globais aplicadas por mecanismo | Testes das políticas |
| Confirmação e acesso (art. 19): em formato simplificado, de imediato; ou declaração clara e completa, em até **15 dias** do requerimento | Consulta por titular em todos os sistemas, com relatório de origem, critérios e finalidade | Data do pedido e da resposta, por pedido |
| Correção, eliminação, anonimização ou bloqueio: informar **de imediato** os agentes com quem houve uso compartilhado, para que façam o mesmo, salvo impossibilidade ou esforço desproporcional (art. 18, § 6º) | Linhagem inclui parceiros; o pedido chega a eles como evento | Aviso enviado e confirmação de cada parceiro |
| Comunicação de incidentes (art. 48; Resolução CD/ANPD nº 15/2024) | Capacidade de dizer, dentro dos três dias úteis do art. 6º da resolução, quais dados e titulares foram afetados | Consulta de exposição por catálogo e linhagem |
| Transferência internacional (Resolução CD/ANPD nº 19/2024) | Localização dos dados e dos destinos conhecida e controlada (Módulo 11 — Aula 10) | Catálogo com regiões e destinatários |

### Governança federada

Em arquiteturas com muitos times de dados — data mesh é um nome comum —, a governança que funciona é **federada**:

- **Políticas globais** decididas por um fórum com segurança, privacidade, jurídico e plataforma: classificação, retenção por categoria, regras de acesso, regiões permitidas, requisitos de qualidade e de registro.
- **Políticas como mecanismo:** cada plataforma (data lake, bancos, mensageria, SaaS) aplica a política por configuração verificável — rótulos que restringem acesso, retenção configurada no armazenamento, regiões impostas por guardrail (Módulos 9 e 10).
- **Donos locais** de cada produto de dados respondem por finalidade, qualidade, acesso e retenção do que publicam.
- **Catálogo** com o que cada produto contém, sua classificação, finalidade, base legal, dono e retenção.
- **Linhagem** que mostra de onde cada conjunto veio e para onde foi copiado ou derivado.

### Direitos dos titulares

O titular pode, entre outros direitos do art. 18, pedir acesso, correção e eliminação de dados tratados com base no consentimento, e a informação sobre com quem os dados foram compartilhados. Num sistema distribuído, a pergunta "onde estão os dados desta pessoa?" só tem resposta rápida com **identificador de titular consistente**, **catálogo** e **linhagem**. Sem eles, cada pedido vira uma busca manual em dezenas de sistemas — e o prazo estoura.

**Que prazo?** Depende do pedido. Para confirmação e acesso, o art. 19 fixa até 15 dias para a declaração completa. Para **eliminação**, a lei não traz número de dias: o prazo é o que a organização assume e consegue provar, sujeito ao que a ANPD regulamentar. Declare os dois separados, e confirme com o encarregado.

## Fundamentos técnicos

### Eliminação e retenção propagadas

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l06-federated-governance.mmd"
```

<figcaption>Figura 1 — O fórum de governança define políticas globais; cada plataforma aplica as políticas por mecanismo; produtos de dados publicam no catálogo finalidade, base legal, classificação, retenção e dono; a linhagem liga origem, réplicas e derivados; um pedido de eliminação ou o fim da retenção vira um evento que cada sistema consome e confirma, com o resultado registrado como evidência.</figcaption>
</figure>

Padrões:

- **Evento de eliminação:** o sistema de origem publica "eliminar dados do titular X" ou "expirou o conjunto Y"; cada consumidor registrado na linhagem processa e **confirma**. O orquestrador acompanha quem não confirmou.
- **Backups:** a eliminação no backup costuma acontecer pela expiração da cópia; o registro documenta a janela em que o dado ainda existe em backup e a regra que impede restaurá-lo sem nova eliminação.
- **Derivados e analíticos:** conjuntos agregados ou desidentificados que deixam de ser dados pessoais (avaliação de reidentificação — Aula 03 e NIST SP 800-188) podem ficar; os pseudonimizados seguem a regra dos pessoais.
- **Retenção legal:** quando há obrigação de conservar (art. 16, I) ou processo judicial, a retenção é estendida por registro explícito, com prazo, e o dado sai dos usos que não dependem dessa obrigação.
- **Logs:** dados pessoais em logs têm retenção própria e, quando possível, são minimizados na coleta.

### Evidência para o encarregado

O registro das operações (art. 37) e o relatório de impacto (art. 38) envelhecem se forem documentos à parte. Gerados a partir do catálogo e da linhagem, refletem o que de fato existe. A comunicação de incidentes (Resolução CD/ANPD nº 15/2024) exige responder rapidamente que dados e titulares foram afetados — o catálogo e a linhagem são a forma de responder com base em fatos, e não em estimativas.

## Exemplo empresarial

!!! example "Lumen Saúde — o pedido de eliminação que levou 60 dias"

    Uma paciente pediu a eliminação de dados tratados com base em consentimento para um programa de acompanhamento. O atendimento levou 60 dias: os dados estavam em 14 sistemas, entre prontuário, portal, CRM, data lake, ferramenta de marketing, backups e uma planilha de um parceiro. Dois sistemas só foram descobertos no meio do processo.

    O que a investigação mostrou:

    - **Onde o tempo foi gasto:** 41 dos 60 dias foram para descobrir em que sistemas a paciente estava. Cada um a identificava de um jeito: CPF, e-mail, número de carteirinha.
    - **Ninguém avisou o parceiro:** a planilha só foi lembrada na última semana, e a lei manda informar de imediato os agentes com quem houve uso compartilhado (art. 18, § 6º).
    - **Separação por base legal, já decidida:** o prontuário segue a retenção definida pela obrigação legal aplicável; o programa de acompanhamento, baseado em consentimento, é eliminado; o registro mostra a distinção.
    - **Parceiros, já decidido:** contrato com obrigação de eliminar e confirmar.
    - **Em aberto:** como atender aos próximos pedidos de forma completa é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Política | Documento central | Políticas globais aplicadas por mecanismo em cada plataforma |
| Responsabilidade | Área de privacidade | Donos locais por produto de dados, com fórum de governança |
| Localização dos dados | Questionários anuais | Catálogo e linhagem mantidos com as integrações |
| Direitos dos titulares | Busca manual em cada sistema | Identificador comum, evento e confirmação por sistema |
| Retenção | Por sistema, quando lembrada | Por categoria, propagada a réplicas, derivados e backups |
| Registro e RIPD | Documentos à parte | Gerados a partir do catálogo e da linhagem |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam — e obrigações legais, que não são voluntárias:

| Controle ou padrão | Objetivo na governança de dados distribuídos | Referência |
|:---|:---|:---|
| Inventário de dados pessoais | Catálogo de dados pessoais por sistema e produto | SP 800-53: PM-5(1) (Inventory of Personally Identifiable Information) |
| Finalidade e autoridade | Finalidade e base de cada tratamento registradas | SP 800-53: PT-2 (Authority to Process Personally Identifiable Information); PT-3 (Personally Identifiable Information Processing Purposes) |
| Categorias específicas | Tratamento diferenciado de dados sensíveis | SP 800-53: PT-7 (Specific Categories of Personally Identifiable Information) |
| Avaliação de impacto | Relatório de impacto apoiado em fluxos e controles reais | SP 800-53: RA-8 (Privacy Impact Assessments) |
| Retenção | Retenção executável e propagada | SP 800-53: SI-12 (Information Management and Retention) |
| Localização | Onde cada dado pessoal reside | SP 800-53: CM-12 (Information Location) |
| Proteção de dados | Gestão, inventário, fluxos, retenção e eliminação | CIS v8.1: Controle 3 (Data Protection) |
| Obrigações legais | Princípios, hipóteses, registro, RIPD, segurança, incidentes e transferências | LGPD: arts. 6º, 7º, 11, 15, 16, 18, 19, 37, 38, 46, 48 e 49; Resoluções CD/ANPD nº 15/2024 e nº 19/2024 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** sistemas antigos sem identificador comum exigem uma camada de correspondência; comece pelo catálogo.
- **Cloud:** catálogos e serviços de linhagem nativos ajudam nas plataformas de dados; a política de regiões é imposta por guardrail.
- **Híbrido, SaaS e terceiros:** os pontos cegos mais comuns; contratos com obrigação de eliminar e confirmar e registro na linhagem.

## Como especificar e implementar

- "Todo produto de dados com dados pessoais tem, no catálogo, finalidade, base legal, classificação, retenção, região e dono."
- "Integrações registram linhagem; uma integração sem registro não entra em produção."
- "Políticas globais de classificação, retenção, acesso e regiões são aplicadas por mecanismo em cada plataforma e testadas."
- "Pedidos de titulares e fins de retenção viram eventos que cada sistema registrado na linhagem processa e confirma."
- "O registro das operações e o relatório de impacto são gerados a partir do catálogo e da linhagem."

## Trade-offs, limitações e antipadrões

- **Trade-off:** governança federada dá escala e responsabilidade local, ao custo de um fórum ativo e de mecanismos em cada plataforma.
- **Limitação:** linhagem declarada envelhece; automática não cobre tudo — os dois juntos, com revisão nas mudanças de integração.
- **Antipadrão — política central sem mecanismo nas plataformas.**
- **Antipadrão — "eliminar" só no sistema de origem**, deixando réplicas, derivados e parceiros.
- **Antipadrão — registro das operações escrito uma vez por ano**, sem ligação com os sistemas.

## Como validar

- Para um titular de teste, pedir a localização dos dados e comparar com uma busca independente.
- Executar uma eliminação de teste e conferir as confirmações de todos os sistemas da linhagem.
- Amostrar produtos de dados no catálogo e conferir finalidade, base legal, retenção e dono.
- Conferir se uma integração nova sem linhagem é barrada.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Catálogo completo para dados pessoais | Amostra com finalidade, base legal, classificação, retenção, região e dono |
| Localização em prazo definido | Consulta de titular de teste respondida no prazo e conferida |
| Eliminação propagada | Confirmações de todos os sistemas da linhagem num pedido de teste |
| Políticas aplicadas por mecanismo | Testes de retenção e de região nas plataformas |
| Evidência gerada | Registro das operações extraído do catálogo |

## Como apresentar e justificar

- **Para a diretoria:** "Hoje, um pedido de paciente leva dois meses e ainda assim não temos certeza de que está completo. Dois terços desse tempo foram para descobrir onde os dados estavam. O que resolver isso também nos diz, num incidente, quem foi afetado."
- **Para os donos de dados:** "Vocês decidem finalidade, acesso e retenção do que publicam. Precisamos que cada sistema consiga responder: esta pessoa está aqui?"

## Checklist de revisão arquitetural

- [ ] Obrigações da LGPD traduzidas em requisitos verificáveis.
- [ ] Fórum de governança com políticas globais aplicadas por mecanismo.
- [ ] Donos locais por produto de dados.
- [ ] Catálogo e linhagem mantidos com as integrações.
- [ ] Eventos de eliminação e direitos com confirmação por sistema.
- [ ] Registro e RIPD gerados a partir do catálogo.

## Questões de compreensão

**1.** Por que a eliminação precisa considerar a base legal de cada tratamento?

??? success "Resposta comentada"

    Porque o mesmo titular pode ter dados tratados por finalidades e bases diferentes: o pedido de eliminação de dados tratados com consentimento não alcança, por exemplo, dados cuja conservação decorre de obrigação legal (art. 16, I). O registro precisa mostrar a distinção.

**2.** O que a linhagem acrescenta ao catálogo?

??? success "Resposta comentada"

    O catálogo diz o que existe em cada produto de dados, até o atributo; a linhagem diz de onde veio e para onde foi — réplicas, derivados e terceiros. Linhagem entre **sistemas** mostra por onde o dado pode ter passado; só o mapeamento de **atributos** mostra se um campo chegou lá. Sem ela, a eliminação e a resposta a incidentes param no sistema de origem.

**3.** Como tratar dados de um titular que existem em backups depois da eliminação?

??? success "Resposta comentada"

    Documentar a janela de expiração do backup, impedir o uso dos dados nesse período e, numa restauração, reaplicar as eliminações registradas antes de devolver o sistema à operação.

## Exercício de tomada de decisão

!!! question "Cenário: atender aos pedidos de titulares na Lumen"

    A Lumen recebe cerca de 80 pedidos de titulares por mês, com tendência de alta, e os dados de pacientes estão em 14 sistemas. O último pedido de eliminação levou 60 dias. Um trecho da linhagem já levantada: o **portal** envia o cadastro ao **CRM**, que alimenta a **ferramenta de marketing**, que gera uma **planilha mensal para o parceiro**; o **prontuário** envia consultas ao **data lake**, que gera um **arquivo para pesquisa, sem dono registrado**. Três dos 14 sistemas já serão trocados nos próximos dois anos. Compare **A — automatizar os pedidos entre os 14 sistemas, a partir de um catálogo do que cada um guarda**, **B — central de atendimento com chamados para os donos de cada sistema, que pode começar neste mês** e **C — consolidar os dados de pacientes num único sistema mestre e desligar as cópias** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Propagar retenção, eliminação e direitos dos titulares por sistemas distribuídos; usar catálogo e linhagem para localizar dados pessoais.

**Entrega esperada:** Matriz ponderada preenchida, a resposta, pela linhagem, a "onde está o e-mail de uma paciente que se cadastrou pelo portal?", com o que o trecho não permite afirmar, o fluxo de um pedido de eliminação pelos 14 sistemas e a evidência entregue ao encarregado, em até uma página.

**Critérios de avaliação:**

- O fluxo termina com a confirmação de cada sistema, e não com o envio do pedido, e avisa os parceiros.
- Os prazos legais de acesso, nas duas modalidades da lei, e o prazo assumido para eliminação aparecem separados.
- A resposta sobre o e-mail separa o que a linhagem mostra do que ela não mostra.
- A conservação exigida por lei é tratada antes de eliminar.
- A proposta diz como um sistema novo entra na linhagem.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Catálogo, linhagem e eventos | B — Chamados manuais | C — Sistema mestre único |
    |:---|:---|:---|:---|:---|
    | Completude do atendimento | 3 | 2 | 1 | 3 |
    | Prazo de resposta nos próximos 12 meses | 2 | 3 | 1 | 2 |
    | Esforço e prazo de implantação | 2 | 2 | 3 | 1 |
    | Evidência para o encarregado e a ANPD | 1 | 3 | 1 | 2 |
    | **Total ponderado** | | **19** | **12** | **17** |

    - **Pesos:** a completude é o que a obrigação exige e o que falhou (peso 3); prazo e esforço pesam 2; evidência pesa 1, porque também decorre dos outros.
    - **Recomendação: A.** A diferença para C é de dois pontos. C é mais completa: com um sistema só, não há cópia para esquecer, enquanto em A um dos 14 pode não confirmar. Mas ela exige reestruturar 14 sistemas, inclusive de terceiros, e até lá os pedidos continuam a levar 60 dias. B não escala nem garante completude: foi o processo que levou 60 dias.
    - **Onde está o e-mail:** a linhagem do cenário liga **sistemas**, e não campos. Só o ponto de partida é fato: a paciente informou o e-mail no portal. O resto são lugares **onde procurar**, do mais ao menos provável:

        | Lugar | O que o cenário mostra | Hipótese | Evidência que confirma ou descarta |
        |:---|:---|:---|:---|
        | Portal | A paciente se cadastrou nele | — | Registro dela |
        | CRM | Recebe o cadastro do portal | O e-mail vem junto | Mapeamento de campos da integração; esquema |
        | Ferramenta de marketing | Recebe dados do CRM | Provável, porque costuma enviar mensagens | Campos sincronizados |
        | Planilha do parceiro | Sai do marketing, todo mês | Pode trazer o e-mail, um hash dele ou só totais | Modelo do arquivo e uma amostra; confirmação do parceiro |
        | Data lake e arquivo de pesquisa | Recebem dados do prontuário, e não do portal | O prontuário pode ter o e-mail por outro caminho | Esquema; e um dono para o arquivo, que hoje não tem |
        | Backups | O trecho não fala deles | Têm o e-mail os backups de sistemas que o têm, feitos depois do cadastro | Escopo, data e retenção de cada um |

        A resposta honesta hoje é "está no portal, e provavelmente no CRM e no marketing; os outros dependem da verificação". O arquivo de pesquisa, sem dono, é a primeira lacuna a fechar.
    - **Entrega de referência:** o pedido vira evento com o identificador comum do titular; o encarregado separa o que a lei manda conservar; cada um dos 14 sistemas elimina ou justifica, e confirma; backups expiram pela retenção, com bloqueio de restauração do registro eliminado; o parceiro é avisado de imediato (art. 18, § 6º) e confirma por contrato. Prazos — **três**, e não um: confirmação ou acesso em formato simplificado, **de imediato** (art. 19, I); declaração clara e completa, em até 15 dias do requerimento (art. 19, II); eliminação, 15 dias por decisão da Lumen, porque a lei não fixa número. Evidência — a lista de confirmações, com data, sistema e base legal do que foi mantido.
    - **O dado a favor da outra opção:** esse dado favorece C: parte da consolidação está paga. A não a atrapalha: o catálogo e a linhagem dizem o que pode ser desligado primeiro. Se os sistemas a trocar chegarem a oito, a nota de C em esforço sobe para 2, as duas empatam em 19, e C passa a ser a direção, com A como transição curta.
    - **Trade-off aceito e risco residual:** a completude depende de a linhagem estar atualizada; um sistema novo sem registro escaparia. O residual é tratado com a regra de que integrações sem linhagem não entram em produção, descoberta automatizada (Aula 01) conciliada ao catálogo e revisão trimestral das confirmações pendentes.
    - **O que mudaria a decisão:** um programa de modernização que já fosse consolidar os sistemas tornaria C a direção de longo prazo, com A como transição; um volume muito baixo de pedidos e poucos sistemas tornaria B aceitável, com prazo e checklist.

    **Erros comuns:**

    - Concluir que um campo está num sistema só porque a linhagem liga os dois.
    - Resumir o art. 19 a "15 dias" e esquecer a resposta simplificada, que é imediata.
    - Medir pedidos respondidos, e não dados efetivamente eliminados.
    - Esquecer cópias, backups e sistemas de terceiros.
    - Propor a consolidação dos 14 sistemas como resposta ao prazo atual.

## Pontos-chave

- Obrigações da LGPD viram requisitos de arquitetura com evidência.
- Governança federada: políticas globais, mecanismos por plataforma e donos locais.
- Catálogo e linhagem respondem onde está o dado e para onde foi.
- Eliminação e direitos propagados por eventos, com confirmação.
- Registro e RIPD gerados do que existe, não escritos à parte.

## Referências

### Fundamentação principal

- Brasil. *Lei nº 13.709/2018 (LGPD)*. *(Arts. 5º, 6º, 12, 15, 16, 37, 38, 46 e 49 conferidos em 2026-11-04 na norma atualizada da Câmara dos Deputados; arts. 11 e 48 conferidos no Planalto em 2026-10-28; arts. 18 e 19 lidos no Planalto em 2026-12-17; do art. 7º, só o caput e os incisos I e II foram reconferidos na mesma data, na norma atualizada da Câmara.)*
- ANPD. *Resolução CD/ANPD nº 15/2024* — Regulamento de Comunicação de Incidente de Segurança. *(Texto lido em cópia oficial em 2026-10-28.)*
- ANPD. *Resolução CD/ANPD nº 19/2024* — transferência internacional. *(Lida em reprodução.)*
- NIST. *SP 800-188*. *(Anúncio oficial lido em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PM-5(1), PT-2, PT-3, PT-7, RA-8, SI-12 e CM-12 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3.

### Leitura complementar

- ISO/IEC. *27001:2022*.
- NIST. *SP 800-88 Rev. 2 — Guidelines for Media Sanitization*.

### Aplicação prática

- Para um tipo de dado pessoal que você conhece, liste todos os sistemas onde ele existe, a base legal em cada um, a retenção e como a eliminação chegaria até lá — e marque onde a linhagem não existe.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
