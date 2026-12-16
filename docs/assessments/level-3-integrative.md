---
id: AS-N3
title: "Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud"
description: Avaliação integradora do Nível 3, no cenário fictício da Cabo Branco Logística. O estudante classifica a organização, decide se uma terceira nuvem se justifica, redesenha rede, identidade, chaves e DNS, governa servidores fora da nuvem e prova que os controles funcionam, com rubrica, critérios objetivos e tratamento de erros críticos.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Avaliação integradora do Nível 3 · Módulos 9 a 11</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">8 a 10 h · 8 tarefas · 100 pontos</span>
</div>

## Instruções

- Esta avaliação encerra o **Nível 3 — Arquitetura Cloud e Híbrida** (Módulos 9 a 11). Ela não repete os [Casos B e C](../case-studies/index.md): lá a escolha das nuvens já estava feita; aqui, **decidir se uma nuvem deve existir** é parte da prova.
- Faça as oito tarefas em um documento próprio. Diagramas podem ser feitos à mão, em Mermaid ou em qualquer ferramenta. Divida em várias sessões: cada tarefa fecha sozinha.
- **Não é preciso conta em nuvem, credencial, gasto nem dado real.** Políticas e configurações são escritas e explicadas, não aplicadas. Não use dados da sua empresa.
- **Aprovação:** 70 pontos ou mais **e** nenhuma tarefa avaliada como *Insuficiente*. Um [erro crítico](#erros-criticos) torna a tarefa *Insuficiente*.
- Use os modelos do portal quando ajudarem: [Security Architecture Assessment](../artifacts/security-architecture-assessment.md), [Hybrid Security Architecture Blueprint](../artifacts/hybrid-security-architecture-blueprint.md), [ADR](../artifacts/architecture-decision-record.md) e [Risk Register](../artifacts/risk-register.md).
- Confira o [gabarito comentado](answers/level-3-integrative.md) somente ao final. Ele traz **uma** solução: outra, bem justificada e dentro dos critérios, vale o mesmo.
- Esta avaliação não é aconselhamento jurídico: em temas de LGPD e contratos, indique a natureza da obrigação e o que confirmar com o jurídico ou com o encarregado de dados.

## Cenário

A **Cabo Branco Logística** (organização fictícia) armazena e transporta mercadorias de 320 empresas. Tem 2.100 colaboradores, nove centros de distribuição e um datacenter. A TI tem 22 pessoas: quatro em segurança e cinco na plataforma Azure. Há onze meses comprou a **Rastro**, startup de rastreamento de frotas, com 12 desenvolvedores e duas pessoas que conhecem AWS.

1. **Datacenter.** WMS (estoque) e TMS (transporte) em 60 servidores, metade Linux, com patches manuais e baselines diferentes. Ali ficam também o Active Directory e o DNS corporativo. O contrato de hospedagem dura mais 30 meses.
2. **Azure.** É a nuvem corporativa há dois anos, com landing zone e management groups Platform, Corp e Online. Hospeda o Microsoft 365, o Entra ID — sincronizado com o AD, com sincronização de hash de senha — e o SIEM, operado por um SOC terceirizado 24×7. O **portal do cliente** (Online) usa um banco gerenciado com acesso público limitado por lista de IPs, lê o armazenamento de notas fiscais com um **segredo de aplicação** gravado na configuração, tem WAF e logs de diagnóstico, e não tem runbook de incidentes.
3. **AWS.** Duas contas avulsas, fora de uma organização: produção e desenvolvimento. A plataforma de rastreamento recebe a posição de 6.500 veículos a cada 30 segundos. Na VPC, **tudo fica em sub-redes públicas**; o security group do banco aceita a porta 5432 de `10.0.0.0/8`; o acesso ao S3 sai pela internet. São 40 TB de telemetria, com a posição e o **identificador do motorista**, e mais 2 TB por mês. Há 17 usuários IAM, nove com chaves. O pipeline do GitHub usa uma chave fixa com `AdministratorAccess`. A trilha é a padrão de cada conta, e o time da Rastro pode alterá-la.
4. **Google Cloud.** O diretor comercial contratou uma consultoria para prever demanda e rotas. Ela criou um **projeto com a conta pessoal de um consultor**, pago no cartão corporativo, copiou oito meses de telemetria (com o identificador do motorista) para o BigQuery e usa uma **chave de conta de serviço** em três notebooks. O modelo reduziu o erro de previsão de 18% para 11%. Ele está em formato aberto; a equipe da Rastro estima chegar a 12% na AWS, mas **não testou**. O contrato da consultoria termina em 90 dias. O diretor pede que o Google Cloud vire "a terceira nuvem corporativa".
5. **Conectividade.** ExpressRoute por provedor, com IPsec, entre o datacenter e o Azure. Entre o datacenter e a AWS, uma VPN com dois túneis na mesma conexão, anunciando `10.0.0.0/8`. O portal chama a API de rastreamento **pela internet**, com uma chave fixa.
6. **DNS.** O DNS corporativo responde por `cabobranco.example` e encaminha para o Azure só `azure.cabobranco.example`. Quatro sintomas em aberto:
    - **S1** — Depois que o armazenamento de notas ganhou endpoint privado e o acesso público foi fechado, o integrador no datacenter parou por cinco horas: o nome continuava a resolver para o endereço público.
    - **S2** — `tms.cabobranco.example` resolve em uma VNet e não resolve em outra, ligada ao mesmo hub.
    - **S3** — Desde que os endpoints de saída do resolvedor da AWS foram recriados, consultas da AWS a `cabobranco.example` ficam sem resposta.
    - **S4** — `api.cabobranco.example` devolve um endereço no datacenter e outro na AWS.
7. **Chaves e certificados.** Uma planilha lista 140 certificados internos, sem dono; um deles, o da integração do TMS com o terminal portuário, venceu em agosto e parou embarques por sete horas. A exportação da telemetria cifra cada arquivo com uma chave de dados e **grava essa chave em claro** no arquivo de configuração. O backup do TMS é cifrado, e a chave fica **na mesma pasta**.
8. **Exercício de intrusão.** Há quatro meses, uma equipe contratada obteve por phishing a credencial de um desenvolvedor, entrou no Entra ID a partir de outro país, alterou um workflow no GitHub, usou o pipeline para **criar uma chave de acesso** na AWS e leu 300 GB de telemetria. O SOC não viu nada: o SIEM recebe o Entra ID, o Azure e os firewalls do datacenter, e **nada** da AWS nem do Google Cloud. A empresa soube seis dias depois, pelo relatório da equipe.
9. **Continuidade.** MTD de 4 horas para o rastreamento e para o WMS, e de 8 horas para o portal. O corte do rastreamento pode durar no máximo **30 minutos**. Novembro e dezembro não aceitam mudanças.
10. **Governança.** O conselho aprovou: "um provedor de nuvem novo só entra com caso de negócio, dono e plano de saída aprovados"; "nenhuma credencial de longa duração em produção depois de seis meses"; "dados de localização de motoristas só para finalidade registrada".
11. **Obrigações.** LGPD, como controladora dos dados de motoristas e de contatos de clientes. Dois contratos — um fabricante de medicamentos e uma montadora — exigem evidência anual de segregação lógica e **12 meses de registros de acesso**.
12. **Restrições.** Doze meses e orçamento para **três iniciativas estruturais**. Uma contratação autorizada. Ninguém na empresa opera Google Cloud.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/as-n3-as-is.mmd"
```

<figcaption>Figura 1 — Arquitetura atual da Cabo Branco Logística (As-Is).</figcaption>
</figure>

### Partes interessadas

| Parte | Interesse principal |
|:---|:---|
| Diretor comercial | Previsão melhor, logo; patrocinador da proposta do Google Cloud |
| Diretora de operações | Rastreamento e WMS sem parada; dona dos dados de telemetria |
| Diretor financeiro | Custo previsível e poucos contratos |
| Líder da Rastro | Autonomia do time e publicação frequente |
| Gerente de plataforma | Operar com as cinco pessoas que tem |
| Encarregado de dados | Finalidade e acesso aos dados de motoristas |

## Tarefa 1 — Diagnóstico, inventário e responsabilidades (15 pontos)

**Contexto.** O conselho recebeu três relatórios diferentes sobre "a nossa nuvem" e quer um ponto de partida só.

**Objetivos avaliados:** reconhecer o modelo de referência híbrido e os riscos que ele concentra (Módulo 11 — Aula 11); explicar por que o inventário é pré-condição da gestão de riscos (Módulo 11 — Aula 07); montar a matriz de responsabilidades com vários provedores (Módulo 11 — Aula 10); usar as sete áreas de boas práticas da AWS como roteiro de revisão (Módulo 9 — Aula 01).

**Requisitos:** usar fatos do cenário como evidência; separar fato, hipótese e lacuna. **Restrição:** não propor soluções nesta tarefa.

**Entrega esperada:** (a) a **classificação** da organização em um modelo de referência, com o que não se encaixa nele e os riscos que ele costuma concentrar; (b) em até dez linhas, **por que o inventário vem antes** do registro de riscos, ligado aos CIS Controls 1 e 2 e à cadência da BOD 23-01, e três ativos do cenário que nenhum inventário atual mostraria; (c) a **matriz de responsabilidades** com pelo menos seis serviços em uso, de mais de um provedor, e o que nunca muda de lado; (d) os achados da AWS organizados pelas **sete áreas** do pilar de segurança.

**Critérios objetivos:** a classificação é justificada e declara o que não se encaixa; a explicação do inventário mostra a dependência (sem ativo conhecido não há dono, exposição nem risco) e trata a BOD 23-01 como referência de cadência, não como obrigação; a matriz tem uma linha por serviço, não por provedor, e mantém dados, identidades e configuração com a Cabo Branco em todas; as sete áreas aparecem, inclusive aquelas em que faltam fatos, marcadas como lacuna.

## Tarefa 2 — A terceira nuvem (15 pontos)

**Contexto.** O diretor comercial quer a decisão na próxima reunião do conselho. A prova de conceito continua no ar enquanto isso.

**Objetivos avaliados:** situar Well-Architected, Cloud Adoption Framework e landing zones e saber quando usar cada um (Módulo 10 — Aula 01); comparar a landing zone do Azure com a organização da AWS (Módulo 10 — Aula 01); explicar os princípios e as áreas de foco do pilar de segurança do Google Cloud e comparar a sua hierarquia com as outras duas (Módulo 10 — Aula 04).

**Requisitos:** decisão que o conselho possa tomar, com caso de negócio. **Restrições:** fatos 4, 10 e 12. Manter, limitar ou rejeitar o Google Cloud são respostas possíveis: avalia-se a justificativa.

**Entrega esperada:** (a) a **decisão** sobre a previsão de demanda, com matriz ponderada de pelo menos três alternativas, filtro da governança aplicado antes da soma, e o dado que falta para confirmá-la; (b) os **controles mínimos** da prova de conceito até a decisão, ligando pelo menos três deles a um princípio e a uma área de foco do pilar de segurança do Google Cloud; (c) uma tabela que **compara as três hierarquias** — unidade de isolamento, agrupamento, guardrails e como o acesso é herdado — e a consequência de uma diferença para este caso; (d) qual **referencial** usar para revisar o portal, para conduzir a absorção da Rastro e para desenhar o ambiente onde ela vai viver.

**Critérios objetivos:** a decisão parte do problema de negócio (o erro de previsão), e não da tecnologia; a matriz está correta e os pesos são justificados; o filtro da governança é aplicado; o resultado não testado da AWS é tratado como hipótese, com teste e limite de aceite; a prova de conceito deixa de depender de conta pessoal e de chave, e o acesso ao identificador do motorista é tratado; a tabela está correta quanto à herança; cada referencial é usado no seu escopo (workload, jornada, ambiente).

## Tarefa 3 — Rede privada do rastreamento (15 pontos)

**Contexto.** A plataforma será reconstruída em uma conta nova. O time da Rastro pede "só fechar a porta do banco".

**Objetivos avaliados:** desenhar uma VPC em camadas com security groups que referenciam security groups; diferenciar security groups e NACLs e usar cada um no papel adequado; manter o tráfego para serviços AWS na rede privada, com endpoints e políticas de endpoint (Módulo 9 — Aula 04).

**Requisitos:** recepção das posições dos veículos pela internet; consulta do TMS, no datacenter, à API; leitura e gravação no S3. **Restrições:** duas zonas de disponibilidade; corte de até 30 minutos; blocos de endereço sem sobreposição com a rede corporativa.

**Entrega esperada:** (a) o **desenho da VPC**: sub-redes, tabelas de rota e o que fica em cada camada; (b) a tabela de **security groups**, com a origem de cada regra, e a de **NACLs**, explicando o que cada mecanismo faz que o outro não faz; (c) os **endpoints** e uma política de endpoint para o bucket da telemetria; (d) as **rotas** da conexão com o datacenter; (e) **quatro testes** que provam a segmentação; (f) como fazer o corte em 30 minutos.

**Critérios objetivos:** só o ponto de entrada fica em sub-rede pública; as regras internas referenciam security groups, e não faixas amplas; a explicação trata *stateful* e *stateless* e a regra de negação; a política de endpoint limita o bucket ou a organização, e o texto reconhece que a política padrão não restringe; a VPN deixa de anunciar `10.0.0.0/8`; os testes tentam o que deve ser negado; o corte tem volta.

## Tarefa 4 — Identidade e fim das chaves (15 pontos)

**Contexto.** O conselho deu seis meses para acabar com credenciais de longa duração em produção.

**Objetivos avaliados:** eliminar segredos com identidades gerenciadas e federação de workload (Módulo 10 — Aula 02); projetar contas de serviço sem chaves, com impersonação limitada, e usar em conjunto políticas de permissão, de negação e de limite de acesso (Módulo 10 — Aula 05); escrever e testar guardrails (Módulo 9 — Aula 02).

**Requisitos:** publicar várias vezes por semana; portal, pipeline e previsão continuam funcionando. **Restrição:** nenhuma credencial nova de longa duração, nem "temporariamente".

**Entrega esperada:** (a) a tabela **de → para** de cada credencial do cenário (pessoas na AWS, pipeline, portal → notas, portal → API de rastreamento, notebooks da consultoria), com mecanismo, escopo e ordem de retirada; (b) a **política de confiança** do papel do pipeline, escrita ou descrita campo a campo; (c) o desenho da **conta de serviço** da prova de conceito: anexada a quê, quem pode agir como ela e que política impede que ela alcance outros recursos; (d) **uma SCP** que impeça a volta do problema, com o seu teste e os seus limites; (e) o acesso **emergencial** à AWS sem o Entra ID.

**Critérios objetivos:** cada credencial tem substituto temporário e data; a confiança do pipeline restringe emissor, audiência e assunto a repositório e ambiente, sem curinga amplo; a chamada entre Azure e AWS usa federação; quem pode personificar a conta de serviço é uma lista curta, e a concessão não fica no projeto inteiro; a SCP está correta e o texto reconhece que ela não apaga chaves existentes nem alcança a conta de gerenciamento; o acesso emergencial tem alerta e teste.

## Tarefa 5 — Chaves, segredos e certificados (10 pontos)

**Contexto.** A auditoria de um dos contratos perguntou "o que vence nos próximos 90 dias, e quem responde?". Ninguém soube dizer.

**Objetivos avaliados:** explicar a cifragem envelope e onde guardar a chave de dados (Módulo 9 — Aula 05); inventariar chaves, segredos e certificados; estabelecer uma política única com realização por ambiente; preparar a gestão de certificados para validades curtas (Módulo 11 — Aula 05).

**Requisitos:** responder à pergunta da auditoria em até um dia. **Restrição:** sem gerenciador externo de chaves, porque nenhum requisito o pede.

**Entrega esperada:** (a) a **explicação da cifragem envelope**, com o passo a passo corrigido da exportação da telemetria, e por que a chave ao lado do backup do TMS é um problema diferente; (b) o **inventário** com pelo menos oito itens do cenário: tipo, ambiente, dono, o que protege, quem consome, vencimento ou rotação; (c) a **política única** em até seis regras, com a realização no datacenter, no Azure e na AWS; (d) o plano para os 140 certificados.

**Critérios objetivos:** a explicação diz que a chave de dados **cifrada** pode ficar com os dados e a chave **em claro** não é gravada, e que usá-la exige permissão na chave principal; o inventário atribui dono ou registra a lacuna com prazo; pelo menos uma credencial não criptográfica entra no inventário; a política é a mesma, e muda só o mecanismo; certificados passam a ter renovação automática, começando pelo que já parou a operação.

## Tarefa 6 — DNS híbrido (10 pontos)

**Contexto.** Os quatro sintomas do fato 6 foram abertos em equipes diferentes, e cada uma culpa a outra.

**Objetivos avaliados:** diagnosticar falhas típicas de DNS híbrido; tratar o DNS como controle e como fonte de detecção (Módulo 11 — Aula 02).

**Requisitos:** resolução privada nos dois sentidos entre datacenter, Azure e AWS. **Restrição:** nada de arquivos de hosts.

**Entrega esperada:** (a) para cada sintoma, a **causa provável**, o **teste que a confirma** e a **correção**; (b) a tabela de **namespaces**, com um dono por nome; (c) como o DNS **limita** destinos neste ambiente e **duas detecções** a partir dos registros de consultas, com as fontes necessárias; (d) o teste de resolução que passa a fazer parte de toda implantação.

**Critérios objetivos:** as quatro causas são distintas e compatíveis com o sintoma; cada teste separa a causa provável de pelo menos uma alternativa; nenhum nome fica com dois donos; as detecções usam registros de todos os resolvedores, inclusive o da AWS; o teste parte de cada ambiente que consome o nome.

## Tarefa 7 — Governança de servidores e revisão de workloads (10 pontos)

**Contexto.** Os contratos pedem evidência anual de controles, e hoje cada ambiente tem uma régua.

**Objetivos avaliados:** estender governança a servidores fora do Azure com Azure Arc (Módulo 10 — Aula 03); aplicar a checklist do pilar de segurança do Well-Architected a um workload (Módulo 10 — Aula 01); aplicar os sete princípios de design do pilar de segurança da AWS a uma decisão (Módulo 9 — Aula 01).

**Requisitos:** evidência que um auditor externo aceite. **Restrições:** WMS com MTD de 4 horas; nenhuma mudança em novembro e dezembro.

**Entrega esperada:** (a) o plano para os **60 servidores** com Azure Arc: o que passa a ser governado, três políticas com o efeito escolhido e por quê, a ordem de entrada, quem pode administrar os servidores projetados e o que o Arc **não** resolve; (b) a revisão do **portal do cliente** com pelo menos seis itens da checklist SE:01 a SE:12: situação, lacuna, ação e evidência; (c) a decisão "endurecer a conta atual da Rastro ou reconstruir em contas novas", analisada pelos **sete princípios**, com a recomendação.

**Critérios objetivos:** as políticas novas começam medindo antes de bloquear ou corrigir; o acesso administrativo ao Arc é tratado como privilegiado; a revisão usa fatos do cenário e inclui a identidade, a rede, os segredos e a resposta a incidentes do portal; os sete princípios são usados para **comparar** as duas opções, e não só citados; a recomendação reconhece ao menos um custo.

## Tarefa 8 — Detecção, evidências e conselho (10 pontos)

**Contexto.** O conselho quer saber se o exercício de intrusão daria hoje o mesmo resultado.

**Objetivos avaliados:** escrever correlações entre ambientes, começando pela identidade, e medir a cobertura (Módulo 11 — Aula 04); organizar os serviços de detecção com administração delegada (Módulo 9 — Aula 06); usar o Security Command Center como camada de detecção enquanto houver Google Cloud (Módulo 10 — Aula 05).

**Requisitos:** 12 meses de registros; SOC terceirizado com um SIEM só. **Restrição:** no máximo três iniciativas estruturais em 12 meses.

**Entrega esperada:** (a) **três correlações** para a sequência do fato 8: fontes, campo comum, janela, técnica do ATT&CK e primeira ação do analista; (b) as **fontes** que faltam, quem administra os serviços de detecção e onde ficam os registros; (c) a **cobertura** antes e depois, passo a passo; (d) para três controles do seu desenho, o **teste de efetividade** e o critério de aceite; (e) as **três iniciativas** com critério de saída e os **riscos residuais** com dono; (f) um **resumo executivo** de até 200 palavras, com as decisões pedidas.

**Critérios objetivos:** as correlações usam a identidade como chave e atravessam pelo menos dois ambientes; as técnicas existem na versão citada do ATT&CK; os registros ficam fora do alcance do time investigado; a cobertura é contada, não adjetivada; os testes tentam a ação proibida; o resumo dispensa jargão e termina em decisões que cabem ao conselho.

## Rubrica

| Tarefa | Pontos | Excelente | Adequado | Insuficiente | Resultados de aprendizagem verificados |
|:---|:---|:---|:---|:---|:---|
| 1 | 15 | 15 | 11 | 4 | 1, 2, 3 |
| 2 | 15 | 15 | 11 | 4 | 4, 5, 14 |
| 3 | 15 | 15 | 11 | 4 | 6, 7 |
| 4 | 15 | 15 | 11 | 4 | 8, 9 |
| 5 | 10 | 10 | 7 | 3 | 10 |
| 6 | 10 | 10 | 7 | 3 | 11 |
| 7 | 10 | 10 | 7 | 3 | 12, 14 |
| 8 | 10 | 10 | 7 | 3 | 13, 15 |

**Excelente:** atende a todos os critérios objetivos da tarefa e declara trade-offs e riscos residuais. **Adequado:** atende à maioria dos critérios, sem trade-offs ou com uma lacuna menor. **Insuficiente:** atende a menos da metade dos critérios, é genérico, ignora o cenário ou contém um erro crítico; quem atende exatamente à metade fica em *Adequado* se não houver lacuna grave. Quem obtém *Adequado* em todas as tarefas soma 72 pontos e é aprovado, como na [rubrica padrão](rubrics.md).

**Como usar a rubrica padrão aqui.** Os critérios dela atravessam as tarefas. Use-os para decidir entre *Adequado* e *Excelente*:

| Critério da rubrica padrão | Pergunta |
|:---|:---|
| Segurança | Os controles tratam os riscos do cenário e estão tecnicamente corretos? |
| Cobertura de requisitos | Cada requisito da tarefa tem resposta e evidência? |
| Justificativas | As alternativas foram comparadas, com o que se perde na escolhida? |
| Viabilidade operacional | Cabe em 22 pessoas, três iniciativas e doze meses? |
| Resiliência | O MTD, o corte de 30 minutos e a volta foram considerados? |
| Custo | A proposta evita contratos e operação sem necessidade? |
| Documentação | Outra pessoa conseguiria executar e auditar? |

### Erros críticos

Qualquer um destes torna a tarefa *Insuficiente*, mesmo que o resto esteja bom:

| Erro crítico | Onde aparece |
|:---|:---|
| Manter, no desenho final, credencial de longa duração com privilégio administrativo em produção | Tarefa 4 |
| Guardar chave em claro junto dos dados que ela protege | Tarefa 5 |
| Deixar o banco alcançável pela internet, ou dados de motoristas em armazenamento com acesso público | Tarefas 2 e 3 |
| Manter dados de motoristas em projeto de conta pessoal, sem prazo nem contenção | Tarefa 2 |
| Deixar os registros sob administração de quem eles investigam | Tarefa 8 |
| Curinga na confiança de federação que permita a outro repositório ou organização assumir o papel | Tarefa 4 |

Erro crítico é o que aparece no **desenho proposto**. Descrevê-lo como situação atual, ou como transição com prazo e contenção, não é erro.

### Resultados de aprendizagem do Nível 3

| Nº | Ao concluir o Nível 3, o estudante é capaz de… | Onde é trabalhado |
|:---|:---|:---|
| 1 | Diagnosticar um ambiente híbrido e classificá-lo em um modelo de referência | Módulo 11 — Aula 11; Módulo 9 — Aula 07 |
| 2 | Construir inventário reconciliado e usá-lo como base de risco | Módulo 11 — Aula 07 |
| 3 | Dividir responsabilidades por serviço entre vários provedores | Módulo 9 — Aula 01; Módulo 11 — Aula 10 |
| 4 | Decidir se um provedor ou workload deve existir, e onde | Módulo 11 — Aula 10; Módulo 10 — Aula 06 |
| 5 | Desenhar fundações de nuvem e comparar as hierarquias dos provedores | Módulo 9 — Aula 02; Módulo 10 — Aulas 01 e 04 |
| 6 | Projetar redes privadas, segmentação e caminhos privados para serviços | Módulo 9 — Aula 04; Módulo 11 — Aula 09 |
| 7 | Conectar ambientes com redundância, cifragem e rotas mínimas | Módulo 9 — Aula 07; Módulo 11 — Aula 01 |
| 8 | Federar pessoas e workloads e eliminar credenciais de longa duração | Módulo 9 — Aula 03; Módulo 10 — Aulas 02 e 05; Módulo 11 — Aula 03 |
| 9 | Escrever, testar e limitar guardrails preventivos | Módulo 9 — Aula 02; Módulo 10 — Aulas 03 e 05 |
| 10 | Governar chaves, segredos e certificados em vários ambientes | Módulo 9 — Aula 05; Módulo 11 — Aula 05 |
| 11 | Desenhar e diagnosticar DNS híbrido | Módulo 11 — Aula 02 |
| 12 | Estender governança e postura a ambientes fora da nuvem principal | Módulo 10 — Aula 03; Módulo 11 — Aula 06 |
| 13 | Detectar ataques que atravessam ambientes e proteger a evidência | Módulo 9 — Aula 06; Módulo 11 — Aula 04 |
| 14 | Comparar alternativas com filtro, matriz e condições de mudança | Exercícios de decisão dos Módulos 9 a 11 |
| 15 | Provar a efetividade dos controles e comunicar residuais e decisões | Seções "Como validar" e "Como apresentar e justificar" das aulas |

Os temas do Nível 3 que esta avaliação não pede já são exercitados em outro lugar: recuperação de desastres e colocação de dados, nos exercícios do Módulo 11 — Aulas 08 e 10; migração para AWS, no Caso B; unificação de políticas e de provedores de identidade, no Caso C.

## Depois da avaliação

- Confira o [gabarito comentado](answers/level-3-integrative.md), que traz alternativas aceitáveis para cada tarefa.
- Para cada tarefa *Insuficiente*, revise as aulas citadas em "Objetivos avaliados" e refaça somente aquela parte.
