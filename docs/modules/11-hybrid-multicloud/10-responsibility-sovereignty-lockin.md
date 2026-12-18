---
id: M11-L10
title: "Aula 10 — Responsabilidade compartilhada, soberania, latência e vendor lock-in"
public_title: "Módulo 11 — Aula 10 — Responsabilidade compartilhada, soberania, latência e vendor lock-in"
description: As decisões de onde colocar workloads e dados quando há várias nuvens e um datacenter — responsabilidades que mudam por provedor e por serviço, residência e transferência internacional de dados pessoais sob a LGPD e a Resolução CD/ANPD nº 19/2024, controle de chaves e acesso do provedor, requisitos de latência e o custo de saída de cada escolha.
domain: hybrid-multicloud
tier: architect
status: published
prerequisites: [M11-L04, M11-L05, M11-L07, M11-L08, M11-L09, M09-L01]
objectives:
  - Montar a matriz de responsabilidades de um ambiente com vários provedores e identificar o que nunca muda de lado.
  - Distinguir residência de dados, transferência internacional, controle de chaves e acesso do provedor, e o que cada um exige.
  - Tratar latência como requisito de colocação, inclusive para serviços de chaves e para a recuperação.
  - Medir o custo de saída de uma escolha e registrá-lo, com plano de saída, em ADR.
minutes: 75
sources: [AWS-SHARED-RESPONSIBILITY, AZURE-SHARED-RESPONSIBILITY, GCP-SHARED-FATE, LGPD-L13709, ANPD-RES-19-2024, ANPD-RES-32-2026, AWS-KMS-XKS, GCP-CLOUD-EKM, AWS-SECURITY-LAKE, AWS-MIGRATION-7RS, NIST-SP800-53, CIS-CONTROLS-V8-1, GCP-KAJ]
further_reading: [NIST-SP800-145, CSA-GUIDANCE-V5, AWS-DR-WHITEPAPER]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 10 — Responsabilidade compartilhada, soberania, latência e vendor lock-in { #responsabilidade-compartilhada-soberania-latencia-e-vendor-lock-in }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">75 min · ID técnico: M11-L10</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    As aulas anteriores trataram de **como** proteger cada camada de um ambiente híbrido. Esta trata de **onde**: em qual provedor, em qual região ou no datacenter cada workload e cada conjunto de dados deve ficar. Quatro forças puxam a decisão em direções diferentes. A **responsabilidade compartilhada** muda de provedor para provedor e de serviço para serviço, mas dados, identidades e configuração nunca saem do lado do cliente. A **soberania** junta perguntas que costumam ser confundidas — onde os dados ficam, se há transferência internacional, quem controla as chaves e quem do provedor pode acessar. A **latência** limita o que pode ficar longe dos usuários e das dependências. E o **custo de saída** — o *vendor lock-in* — é o preço de mudar de ideia depois. A aula organiza essas forças em uma sequência de decisão e termina com o registro em ADR, com plano de saída.

**Pré-requisitos:** [Logs e SOC multiambiente](04-logs-siem-soc.md), [Segredos, certificados e chaves](05-secrets-certs-keys.md), [Inventário corporativo](07-asset-inventory.md), [Backup e DR](08-backup-dr.md), [Comunicação entre workloads](09-workload-communication.md) e [Security Pillar e responsabilidade compartilhada](../09-aws/01-security-pillar-shared-responsibility.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Montar a matriz de responsabilidades de um ambiente com vários provedores e identificar o que nunca muda de lado.
- Distinguir residência de dados, transferência internacional, controle de chaves e acesso do provedor, e o que cada um exige.
- Tratar latência como requisito de colocação, inclusive para serviços de chaves e para a recuperação.
- Medir o custo de saída de uma escolha e registrá-lo, com plano de saída, em ADR.

## Conceito

### Responsabilidade compartilhada com vários provedores

Os três provedores descrevem o mesmo princípio com palavras próprias:

| Provedor | O que a documentação diz que fica sempre com o cliente |
|:---|:---|
| AWS | A AWS protege a infraestrutura; a parte do cliente depende dos serviços escolhidos — em serviços abstraídos, ainda são do cliente os dados, a cifragem, a classificação e as permissões (Módulo 9 — Aula 01) |
| Microsoft | Em todos os tipos de implantação, dados e identidades são do cliente; na matriz da Microsoft, **dados, configurações e identidades** ficam com o cliente em on-premises, IaaS, PaaS e SaaS |
| Google Cloud | O cliente continua responsável por suas **políticas de acesso e seus dados**, e precisa identificar e configurar os controles exigidos por suas obrigações; o Google chama de *shared fate* a forma de colaboração com que pretende ajudar — blueprints com recomendações habilitadas por padrão, ferramentas de governança e um programa com seguradoras |

Com vários provedores, a responsabilidade do cliente não se divide: **soma-se**. Cada provedor, cada serviço e cada contrato desloca a fronteira em um ponto diferente, e a matriz de responsabilidades precisa de uma linha por serviço usado — não por provedor. Na matriz da Microsoft, por exemplo, os controles de rede são compartilhados em PaaS e passam a ser da Microsoft em SaaS; o sistema operacional sai do cliente já em PaaS. O que nunca muda de lado — dados, identidades, configuração — é justamente o que as Aulas 03, 05 e 06 deste módulo tratam como transversal.

### Soberania: quatro perguntas diferentes

"Soberania de dados" costuma ser usado para quatro perguntas que têm respostas e mecanismos diferentes:

| Pergunta | Exemplo de requisito | Mecanismos |
|:---|:---|:---|
| **Residência** — onde os dados ficam armazenados e são processados? | "Dados de pacientes armazenados no Brasil" | Escolha de região; restrições de localização (Organization Policy, Azure Policy, SCP); regiões de consolidação de logs, como no Security Lake |
| **Transferência internacional** — os dados são transmitidos, compartilhados ou disponibilizados a um agente no exterior? | "Uso de um serviço de análise operado por empresa estrangeira" | Mecanismos da LGPD e do regulamento da ANPD (abaixo) |
| **Controle de chaves** — quem guarda a chave, quem autoriza o uso e quem consegue negar? | "Chave que o provedor não possa usar sozinho" | Gerenciador externo (AWS KMS XKS, Cloud EKM), com o custo de disponibilidade da Aula 05. A chave gerenciada pelo cliente no KMS do provedor dá política, registro e corte, mas **não atende** a esse requisito |
| **Acesso do provedor** — quem do provedor pode acessar, e com que registro? | "Todo acesso administrativo do provedor justificado e registrado" | Recursos como Key Access Justifications no Cloud EKM, com o motivo informado a cada pedido de chave; controles soberanos e cargas restritas oferecidos por cada provedor, a avaliar contrato a contrato |

Responder "sim" a uma delas não responde às outras. Dados armazenados em São Paulo podem ser disponibilizados a uma equipe de suporte no exterior; uma chave externa não muda onde os dados ficam.

### Controle de chaves: quatro dimensões

"Temos o controle da chave" pode querer dizer quatro coisas. Peça cada uma pelo nome:

| Dimensão | Chave do cliente no KMS do provedor | Gerenciador externo |
|:---|:---|:---|
| **Custódia** — onde está o material da chave? | No serviço do provedor | No sistema do cliente ou de um parceiro dele. No XKS e no Cloud EKM, há também uma chave do provedor: nenhum dos dois lados decifra sozinho |
| **Autorização de uso** — quem decide quem usa? | O cliente, na política da chave, que o serviço do provedor aplica | O cliente, nos dois lugares: na política do provedor e no gerenciador |
| **Negar sem depender do provedor** | Não: quem executa a negação é o sistema do provedor | Sim, para **novos** pedidos à chave externa |
| **Acesso ao que já foi decifrado** | Não controla | **Também não controla** |

A última linha é a que mais se esquece. Para processar um dado, o serviço precisa dele em claro, ou de uma chave de dados em claro:

- **No XKS:** o KMS entrega a chave de dados em claro ao serviço da AWS, e alguns serviços a guardam por um tempo. Ela funciona até o recurso ser desativado ou a guarda expirar.
- **No Key Access Justifications:** o recurso, que depende do Assured Workloads, governa só a passagem do dado em repouso para o dado em uso.

Portanto, um gerenciador externo **não garante, sozinho, controle exclusivo sobre os dados**. Para o dado em uso, as perguntas são outras: quem opera o serviço, que acesso administrativo existe e se a aplicação pode cifrar antes de enviar.

### Transferência internacional de dados pessoais

A LGPD trata da transferência internacional em capítulo próprio, e a ANPD regulamentou o tema pela **Resolução CD/ANPD nº 19/2024**, que aprova o Regulamento de Transferência Internacional de Dados e o conteúdo das **cláusulas-padrão contratuais**. Pontos do texto relevantes para o arquiteto:

- **O que é transferência:** a operação pela qual um agente transmite, compartilha ou disponibiliza acesso a dados pessoais a outro agente; é internacional quando o destino é país estrangeiro ou organismo internacional (Anexo I, art. 3º, III e IV). A coleta feita diretamente por agente situado no exterior não é transferência internacional (art. 6º).
- **Mecanismos:** decisão de adequação do país de destino ou garantias oferecidas pelo controlador — cláusulas contratuais específicas, **cláusulas-padrão contratuais** ou normas corporativas globais (Anexo I, art. 1º, I e II; art. 9º, II). O Regulamento não exclui os demais mecanismos do art. 33 da LGPD (Anexo I, art. 1º, parágrafo único), e o mecanismo não basta sozinho: a transferência também precisa de finalidade legítima e de hipótese legal dos arts. 7º ou 11 da LGPD (Anexo I, art. 9º) — o art. 11 é o que vale para dados de saúde.
- **Adequação já reconhecida:** pela **Resolução CD/ANPD nº 32/2026**, a ANPD reconheceu a União Europeia como organismo internacional com grau de proteção adequado, o que alcança os Estados-membros, Islândia, Liechtenstein e Noruega e as instituições da União (art. 1º). Ficam fora as transferências feitas só para segurança pública, defesa nacional, segurança do Estado ou investigação e repressão de crimes (art. 2º), e a decisão é reavaliada em até quatro anos (art. 4º). Para um destino coberto, a adequação é o mecanismo; para os demais — os Estados Unidos, por exemplo —, continuam necessárias as garantias do controlador. Em qualquer caso, a finalidade legítima e a hipótese legal continuam exigidas.
- **Prazo:** quem usava cláusulas contratuais tinha até 12 meses da publicação para incorporar as cláusulas-padrão aprovadas (Resolução, art. 2º, parágrafo único).
- **Transparência:** o controlador entrega ao titular, se solicitado, o texto das cláusulas, em até 15 dias, e publica em sua página na internet documento em português com as informações da transferência (Anexo I, art. 17).

O regulamento **não trata de computação em nuvem**. Se armazenar dados em uma região de nuvem fora do Brasil, ou permitir acesso de suporte do provedor a partir do exterior, caracteriza transferência internacional depende de quem são os agentes e de como o acesso é disponibilizado — é uma análise jurídica, caso a caso, que o arquiteto precisa **pedir e registrar**, não presumir.

!!! warning "Sobre a fonte"

    O texto integral da Resolução foi lido na página oficial da ANPD, que registra a publicação no Diário Oficial da União em 23/08/2024 e uma retificação de 18/08/2025, e adverte não substituir a publicação no DOU. Para decisões, confira o texto no DOU e peça a análise do encarregado e da área jurídica.

### Latência como requisito de colocação

Latência não é só experiência do usuário: ela decide onde uma dependência pode ficar. Três situações recorrentes:

- **Caminho síncrono de negócio:** uma autorização de pagamento ou uma consulta clínica em tempo real não pode atravessar continentes a cada chamada.
- **Serviços de chaves:** a AWS recomenda latência de ida e volta de até 35 ms entre o KMS e o gerenciador externo de chaves; um gerenciador externo distante, ou alcançado por um caminho instável, vira gargalo e ponto de falha (Aula 05).
- **Recuperação:** a região de recuperação e o cofre de backups precisam estar perto o bastante para cumprir o RTO, e longe o bastante para não compartilhar o mesmo desastre (Aula 08).

### Vendor lock-in: o custo de saída

Toda escolha cria dependência; a pergunta de arquitetura é **quanto custaria sair** e se esse custo foi aceito conscientemente. O custo de saída tem cinco dimensões — uma organização desta trilha, não de uma norma:

| Dimensão | Pergunta | Exemplo de alto custo |
|:---|:---|:---|
| Dados | Como exportar, em que formato e em quanto tempo? | Petabytes em formato proprietário, com tarifa de saída de dados |
| Serviços e APIs | Quanto do código depende de serviços sem equivalente? | Lógica de negócio escrita em funções e filas específicas de um provedor |
| Identidade e políticas | As políticas de acesso e os guardrails podem ser reescritos em outro lugar? | Centenas de políticas sem requisito lógico documentado (Módulo 10 — Aula 06) |
| Operação | Pessoas, ferramentas e runbooks dependem do provedor? | SOC que só opera o console de um provedor |
| Contrato | Prazos, multas, devolução e eliminação de dados ao fim do contrato | Contrato sem cláusula de devolução de dados |

O vocabulário dos 7 Rs da AWS (Módulo 8 — Aula 07) ajuda a descrever o caminho de saída de cada componente: um *rehost* sai com pouco esforço; um *refactor* para serviços nativos sai com muito. Evitar todo lock-in também tem custo — usar só o mínimo comum entre provedores abre mão de controles fortes de cada um (Módulo 10 — Aula 06). O objetivo não é zero dependência, e sim **dependência escolhida, medida e com plano de saída**.

## Fundamentos técnicos

### A sequência de decisão

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l10-placement.mmd"
```

<figcaption>Figura 1 — Decisão de colocação de um workload ou conjunto de dados: classificação e requisitos; transferência internacional com mecanismo válido; chave fora do provedor, aceitando o custo de disponibilidade e sem supor controle sobre o dado já decifrado; latência que exige proximidade; custo de saída; registro em ADR com plano de saída e data de revisão.</figcaption>
</figure>

A ordem da figura é deliberada: requisitos legais e contratuais e controle de chaves funcionam como **filtros** — eliminam opções antes de qualquer comparação ponderada (a lógica das matrizes deste curso). Latência e custo de saída entram depois, como critérios — salvo quando a latência é um limite que a operação não tolera ultrapassar, como no exercício da Aurora ao final da aula: aí ela também funciona como filtro.

### A matriz de colocação

Para cada workload ou conjunto de dados, uma linha:

| Campo | Conteúdo |
|:---|:---|
| Classificação e titulares | Dados pessoais? Sensíveis? De quem e de onde? |
| Requisitos de residência | Lei, regulamento setorial, contrato — com a fonte de cada um |
| Transferência internacional | Há? Qual mecanismo? Quem analisou e quando? |
| Chaves | Custódia (provedor, cliente ou externa), quem autoriza o uso, quem consegue negar e o que fica em claro |
| Acesso do provedor | O que o contrato e os recursos do provedor permitem controlar e registrar |
| Latência | Usuários e dependências síncronas; meta |
| Recuperação | Região ou ambiente de recuperação e distância |
| Custo de saída | Nas cinco dimensões, com estimativa de prazo |
| Decisão | Ambiente escolhido, ADR, data de revisão |

### O plano de saída

Um plano de saída mínimo, revisado a cada renovação de contrato ou mudança relevante:

1. **Inventário** do que depende do provedor (Aula 07), por dimensão de custo de saída.
2. **Exportação de dados** testada em amostra — formato, tempo e custo medidos.
3. **Requisitos lógicos** das políticas e dos guardrails, para reescrevê-los em outro ambiente (Módulo 10 — Aula 06).
4. **Cláusulas contratuais** de devolução e eliminação de dados, prazos e assistência na transição.
5. **Gatilhos** de execução: aumento de preço acima de um limite, mudança regulatória, falha grave de serviço, aquisição do fornecedor.

## Exemplo empresarial

!!! example "Lumen Saúde — triagem por IA com fornecedor estrangeiro"

    A Lumen quer usar um serviço de triagem de exames por IA oferecido por uma empresa sediada no exterior. O serviço roda em uma região de nuvem nos EUA e recebe imagens e dados clínicos identificados. A diretoria clínica pede a implantação em dois meses.

    A arquiteta aplicou a sequência de decisão:

    - **Classificação:** dados de saúde, sensíveis pela LGPD, de pacientes no Brasil.
    - **Transferência internacional:** sim — os dados seriam disponibilizados a um agente no exterior. O encarregado e o jurídico confirmaram que seria preciso cláusulas-padrão da ANPD no contrato e o documento público exigido pelo art. 17 do regulamento; o fornecedor não aceitou as cláusulas-padrão no prazo do projeto.
    - **Alternativa:** o fornecedor oferecia uma versão implantável do modelo, executada na assinatura Azure da Lumen em região no Brasil, com chave gerenciada pela Lumen e sem envio de dados ao fornecedor; atualizações do modelo chegam como pacotes, sem acesso do fornecedor aos dados.
    - **Latência:** a triagem não é síncrona com o atendimento — não restringiu a escolha.
    - **Custo de saída:** o modelo depende de um serviço de inferência específico do Azure; a exportação dos resultados é em formato aberto. Registrado como dependência aceita.
    - **Efeito no plano anterior:** a triagem deixa de ir para o Google Cloud, como previa a hierarquia do Módulo 10 — Aula 04, porque o modelo implantável é entregue para o Azure; o Google Cloud fica só com a pesquisa.
    - **Decisão:** versão implantável na região brasileira, em ADR com revisão anual e gatilho de revisão se o fornecedor passar a aceitar as cláusulas-padrão.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Responsabilidade | "O provedor cuida da segurança" | Matriz por serviço, somando os provedores; dados, identidades e configuração sempre do cliente |
| Soberania | Uma pergunta só: "os dados ficam no Brasil?" | Quatro perguntas — residência, transferência, chaves, acesso do provedor — com mecanismo para cada uma |
| Transferência internacional | Descoberta depois da contratação | Analisada pelo encarregado e pelo jurídico antes da escolha, com mecanismo registrado |
| Latência | Percebida em produção | Requisito de colocação, inclusive para chaves e recuperação |
| Lock-in | Ignorado ou combatido a qualquer custo | Medido nas cinco dimensões, aceito em ADR, com plano de saída |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, ao lado das obrigações legais brasileiras, que não são voluntárias:

| Controle ou padrão | Objetivo na colocação de workloads e dados | Referência |
|:---|:---|:---|
| Serviços de sistemas externos | Responsabilidades e controles de cada provedor definidos, documentados e supervisionados | SP 800-53: SA-9 (External System Services) |
| Localização de processamento e armazenamento | Restringir a localização de dados e serviços conforme os requisitos | SP 800-53: SA-9(5) (Processing, Storage, and Service Location) |
| Relação de confiança com provedores | Acordos, papéis e expectativas registrados e mantidos | SP 800-53: SA-9(3) (Establish and Maintain Trust Relationship with Providers) |
| Aquisição e avaliação de fornecedores | Requisitos de segurança, devolução de dados e saída nos contratos; avaliação periódica | SP 800-53: SA-4 (Acquisition Process); SR-6 (Supplier Assessments and Reviews) |
| Arquitetura de segurança | Decisão de colocação e plano de saída registrados em ADR | SP 800-53: PL-8 (Security and Privacy Architectures) |
| Gestão de chaves | Quem administra e onde ficam as chaves, por conjunto de dados | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Gestão de provedores | Inventário, classificação e avaliação de provedores | CIS v8.1: Controle 15 (Service Provider Management) |
| Transferência internacional de dados pessoais | Mecanismo válido e transparência ao titular | LGPD; Resolução CD/ANPD nº 19/2024 (obrigatórias) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o datacenter também tem custo de saída (hardware, contratos de manutenção, pessoas) e também tem "provedores" — colocation, operadoras, suporte terceirizado — cujo acesso precisa de controle.
- **Cloud:** cada serviço gerenciado desloca a fronteira de responsabilidade; o mesmo provedor pode ter responsabilidades diferentes em dois serviços usados pelo mesmo workload.
- **Híbrido e multicloud:** a soma das responsabilidades, a soma dos contratos e a soma dos custos de saída precisam caber na capacidade da organização de governá-las.

## Como especificar e implementar

- "Todo workload e conjunto de dados tem linha na matriz de colocação, com classificação, requisitos de residência, transferência internacional, chaves, latência, recuperação e custo de saída."
- "Transferências internacionais de dados pessoais são analisadas pelo encarregado e pelo jurídico antes da contratação, com o mecanismo registrado e o documento de transparência publicado quando exigido."
- "A matriz de responsabilidades tem uma linha por serviço usado, em cada provedor; dados, identidades e configuração são sempre atribuídos à organização."
- "Restrições de localização são aplicadas por política em cada provedor, conforme os requisitos de residência."
- "Toda contratação de provedor relevante tem plano de saída com exportação de dados testada e cláusulas de devolução e eliminação."
- "A decisão de colocação é registrada em ADR, com data de revisão e gatilhos de saída."

## Trade-offs, limitações e antipadrões

- **Trade-off:** serviços nativos aumentam a profundidade de segurança e o custo de saída; abstrações portáveis reduzem o custo de saída e abrem mão de recursos de cada provedor.
- **Trade-off:** chaves externas dão à organização a custódia e o poder de negar novos usos, e transferem a disponibilidade para ela (Aula 05).
- **Limitação:** nenhuma opção de chave controla o dado que o serviço já decifrou.
- **Limitação:** o regulamento da ANPD não trata de nuvem; a caracterização de transferência em cenários de nuvem depende de análise jurídica.
- **Limitação:** recursos de "nuvem soberana" e de controle de acesso do provedor variam por provedor, região e contrato — descreva a capacidade exigida, não o nome comercial.
- **Antipadrão — "os dados estão no Brasil, então não há transferência"** sem perguntar quem os acessa.
- **Antipadrão — exigir chave externa para tudo** sem requisito.
- **Antipadrão — plano de saída que nunca exportou um byte.**
- **Antipadrão — mínimo denominador comum** entre provedores como política de segurança.

## Como validar

- Escolher três workloads e conferir se a matriz de colocação e a matriz de responsabilidades têm todas as linhas e fontes.
- Conferir as restrições de localização tentando criar um recurso em região não permitida em cada provedor.
- Para cada transferência internacional registrada, conferir o mecanismo, a data da análise e o documento de transparência.
- Executar a exportação de dados de amostra prevista no plano de saída e medir prazo e custo.
- Medir a latência real entre os componentes síncronos e entre o serviço de chaves e o gerenciador externo, quando houver.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Todo workload crítico tem linha completa na matriz de colocação | Matriz com as fontes de cada requisito |
| Restrições de localização bloqueiam regiões não permitidas | Tentativas negadas em cada provedor |
| Toda transferência internacional tem mecanismo e análise registrados | Registro com mecanismo, responsável pela análise e data |
| Exportação de dados de amostra executada no prazo previsto | Relatório do teste com prazo, volume e custo |
| Latência medida dentro da meta nos caminhos síncronos | Medições registradas por caminho |

## Como apresentar e justificar

- **Para a diretoria:** "Escolher um provedor é também escolher quanto custa sair dele. Para cada contrato relevante, sabemos esse custo e temos um plano."
- **Para o encarregado e o jurídico:** "Antes de escolher a região ou o fornecedor, trazemos a pergunta: há transferência internacional? Com o mecanismo de vocês, desenhamos o resto."
- **Para os times:** "Vocês podem usar os serviços nativos; registramos a dependência e mantemos os requisitos lógicos para não ficarmos presos a ela."

## Checklist de revisão arquitetural

- [ ] Matriz de responsabilidades por serviço, em todos os provedores.
- [ ] Quatro perguntas de soberania respondidas, com mecanismo para cada uma.
- [ ] Transferência internacional analisada e registrada antes da contratação.
- [ ] Latência tratada como requisito de colocação.
- [ ] Custo de saída medido nas cinco dimensões e plano de saída testado.
- [ ] Decisão registrada em ADR, com gatilhos e data de revisão.

## Questões de compreensão

**1.** O que nunca muda de lado na responsabilidade compartilhada, segundo os três provedores?

??? success "Resposta comentada"

    Dados, identidades e configuração (incluindo políticas de acesso). A AWS diz que a parte do cliente depende dos serviços, mas que dados, cifragem, classificação e permissões continuam com ele mesmo em serviços abstraídos; a matriz da Microsoft atribui dados, configurações e identidades ao cliente em todos os modelos; o Google diz que o cliente continua responsável por suas políticas de acesso e seus dados.

**2.** Dados armazenados em uma região de nuvem no Brasil eliminam a necessidade de avaliar transferência internacional?

??? success "Resposta comentada"

    Não. Transferência, no regulamento da ANPD, inclui disponibilizar acesso a dados pessoais a agente no exterior; o local de armazenamento não responde quem acessa. Suporte do provedor ou do fornecedor a partir do exterior precisa de análise. O regulamento não trata especificamente de nuvem, e a caracterização depende de análise jurídica.

**3.** Por que controle de chaves e residência são perguntas diferentes?

??? success "Resposta comentada"

    Residência diz onde os dados ficam; controle de chaves diz quem guarda a chave, quem autoriza o uso e quem consegue negá-lo. Uma chave externa não muda a localização dos dados, e dados no Brasil podem estar cifrados com chave que o provedor usa sozinho.

**4.** O que torna um plano de saída verificável?

??? success "Resposta comentada"

    Ter exportação de dados testada em amostra, com formato, prazo e custo medidos; requisitos lógicos das políticas para reescrevê-las em outro ambiente; cláusulas contratuais de devolução e eliminação; e gatilhos definidos para sua execução.

## Exercício de tomada de decisão

!!! question "Cenário: modelo antifraude da Aurora"

    A Aurora vai adotar um modelo antifraude de um fornecedor estrangeiro, consultado a cada autorização de pagamento. O fornecedor oferece **A — o serviço em SaaS, hospedado nos EUA**, com cláusulas-padrão da ANPD já aceitas e o documento de transparência que a Aurora publicaria, ou **B — uma versão implantável, executada na conta AWS da Aurora em São Paulo**, com chaves da Aurora e atualizações do modelo entregues como pacotes. O time interno propõe **C — desenvolver um modelo próprio no datacenter**. A autorização exige resposta dentro de poucas dezenas de milissegundos; os dados são pessoais e financeiros de titulares no Brasil; o prazo é de quatro meses. O jurídico confirmou que A caracteriza transferência internacional e que as cláusulas-padrão aceitas pelo fornecedor atendem ao regulamento. Compare as opções com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Tratar latência como requisito de colocação; distinguir transferência internacional, controle de chaves e dependência do fornecedor.

**Entrega esperada:** Filtro de requisitos, matriz ponderada preenchida e recomendação com plano de saída e risco residual, em até uma página.

**Critérios de avaliação:**

- A latência no caminho de autorização é tratada como filtro.
- A análise separa a licitude da transferência de dados da viabilidade técnica.
- O custo de saída e a dependência das atualizações estão declarados.

??? success "Resolução de referência"

    **Filtro:** a resposta em poucas dezenas de milissegundos a cada autorização é requisito obrigatório. A, com uma chamada entre continentes por autorização, não o cumpre e sai antes da soma — o mecanismo de transferência confirmado pelo jurídico não muda isso. A linha de A fica na tabela só para comparação, como na Aula 08.

    | Critério | Peso | A — SaaS nos EUA | B — Versão implantável em São Paulo | C — Modelo próprio no datacenter |
    |:---|:---|:---|:---|:---|
    | Latência no caminho de autorização | 3 | 1 | 3 | 3 |
    | Capacidade de detecção | 2 | 3 | 3 | 1 |
    | Conformidade e transparência da operação de dados | 2 | 2 | 3 | 3 |
    | Custo de saída e dependência | 2 | 1 | 2 | 3 |
    | Prazo e capacidade de operação | 2 | 3 | 2 | 1 |
    | Controle de chaves e de acesso aos dados | 1 | 1 | 3 | 3 |
    | **Total ponderado** | | **22** | **32** | **28** |

    - **Pesos:** a consulta acontece em cada autorização, e uma resposta lenta recusa transações legítimas (peso 3); detecção, conformidade, custo de saída e prazo pesam 2; o controle de chaves pesa 1, porque nenhum requisito exige controle exclusivo e as três opções permitem chaves gerenciadas por alguém responsável.
    - **Recomendação: B.** A foi eliminada pelo filtro de latência; C cumpre a latência, mas um modelo próprio em quatro meses dificilmente alcança a capacidade de detecção de um modelo treinado com dados de mercado. B evita a transferência internacional na operação cotidiana — o que simplifica a transparência —, mantém as chaves com a Aurora e cumpre a latência.
    - **Trade-off aceito e risco residual:** em B, a Aurora passa a operar e atualizar o modelo, e depende dos pacotes do fornecedor para manter a detecção; um atraso nas atualizações degrada a detecção sem alarme evidente. O residual é tratado com métrica de desempenho do modelo acompanhada mensalmente e cláusula contratual de prazo para as atualizações. Se os pacotes trouxerem telemetria para o fornecedor, a análise de transferência precisa ser refeita.
    - **O que mudaria a decisão:** uma consulta assíncrona, fora do caminho de autorização, tiraria a latência do filtro e devolveria A à comparação; a recusa do fornecedor em entregar atualizações frequentes para a versão implantável reduziria a capacidade de detecção de B; um prazo de um ano tornaria C mais competitiva.

    **Erros comuns:**

    - Concluir que cláusulas-padrão aceitas resolvem também a latência.
    - Supor que a versão implantável elimina toda transferência, sem verificar a telemetria.
    - Superestimar o que um modelo próprio alcança em quatro meses.

## Pontos-chave

- Dados, identidades e configuração nunca mudam de lado; com vários provedores, as responsabilidades se somam.
- Chave externa separa a custódia e permite negar novos usos; não controla o dado já decifrado.
- Soberania são quatro perguntas: residência, transferência internacional, controle de chaves e acesso do provedor.
- A transferência internacional de dados pessoais segue a LGPD e a Resolução CD/ANPD nº 19/2024; em nuvem, a caracterização exige análise jurídica.
- Latência decide onde dependências síncronas, chaves e recuperação podem ficar.
- Lock-in não se elimina: mede-se, aceita-se em ADR e se mantém um plano de saída testado.

## Referências

### Fundamentação principal

- AWS. *Shared Responsibility Model*. *(Lido em 2026-10-23.)*
- Microsoft. *Shared responsibility in the cloud* — Azure security fundamentals. Atualizado em 24/08/2026. *(Lido em 2026-11-04.)*
- Google Cloud. *Shared responsibilities and shared fate on Google Cloud*. Atualizado em 28/10/2026. *(Lido em 2026-11-04.)*
- Brasil. *Lei nº 13.709/2018 — Lei Geral de Proteção de Dados Pessoais*. *(Texto oficial conferido em 2026-10-28.)*
- ANPD. *Resolução CD/ANPD nº 19, de 23 de agosto de 2024* — Regulamento de Transferência Internacional de Dados e cláusulas-padrão contratuais. <https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024> *(Texto integral lido em 2026-11-04 na página oficial da ANPD, que não substitui a publicação no DOU: Resolução, art. 2º; Anexo I, arts. 1º, 3º, 6º, 9º e 17.)*
- ANPD. *Resolução CD/ANPD nº 32, de 26 de janeiro de 2026* — reconhecimento da União Europeia como organismo internacional com grau de proteção adequado. *(Arts. 1º a 6º conferidos em 2026-12-16 na versão em inglês publicada pela ANPD; reconhecimento conferido também na página de transferência internacional da ANPD. O texto no DOU não foi lido.)*
- AWS. *External key stores — AWS KMS*. *(Relido em 2026-12-17: cifragem dupla, chave de dados em claro entregue ao serviço e guarda temporária.)*
- Google Cloud. *Cloud External Key Manager* e *Overview of Key Access Justifications*. *(Lidos em 2026-12-17. A verificação foi documental: nenhum serviço foi testado.)*
- AWS. *What is Amazon Security Lake?* — regiões de consolidação para requisitos de residência. *(Lido.)*
- AWS. *About the migration strategies (7 Rs)*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SA-9, SA-9(3), SA-9(5), SA-4, SR-6, PL-8 e SC-12 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 15.

### Leitura complementar

- NIST. *SP 800-145 — The NIST Definition of Cloud Computing*.
- Cloud Security Alliance. *Security Guidance v5*.
- AWS. *Disaster Recovery of Workloads on AWS*.

### Aplicação prática

- Monte a matriz de colocação de três workloads de uma organização real ou fictícia, com as quatro perguntas de soberania respondidas, o custo de saída nas cinco dimensões e o plano de saída de um deles.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — Controle de chaves em quatro dimensões; a chave do cliente no KMS não atende a "o provedor não usa sozinho", e a externa não controla o dado já decifrado |
| Última atualização | 2026-12-17 |
