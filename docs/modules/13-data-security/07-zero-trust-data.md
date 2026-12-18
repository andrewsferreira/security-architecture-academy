---
id: M13-L07
title: "Aula 07 — Zero Trust aplicado a dados"
public_title: "Módulo 13 — Aula 07 — Zero Trust aplicado a dados"
description: Como aplicar os princípios de Zero Trust ao próprio dado — decisão de acesso por sessão no recurso, com atributos da classificação, da identidade, do dispositivo e do contexto; perímetros de dados nas nuvens; cifragem ligada à política de identidade; acesso sob demanda; e monitoração do uso — integrando as aulas anteriores do módulo.
domain: data-security
tier: architect
status: published
prerequisites: [M13-L02, M13-L04, M13-L06, M07-L01, M07-L04]
objectives:
  - Aplicar os princípios do NIST SP 800-207 ao acesso a dados.
  - Projetar decisões de acesso a dados por atributos da classificação, da identidade, do dispositivo e do contexto.
  - Usar perímetros de dados e chaves como camadas de decisão, verificando quando são de fato independentes.
  - Medir a evolução com o pilar de dados do modelo de maturidade da CISA.
minutes: 60
sources: [NIST-SP800-207, CISA-ZTMM-2, AWS-DATA-PERIMETER, GCP-VPC-SC, GCP-VPC-SC-PRODUCTS, GCP-WORKSTATIONS, NIST-SP800-162, AWS-KMS, NIST-SP800-53, CIS-CONTROLS-V8-1, AWS-S3-SSE-KMS, GCP-STORAGE-CMEK, GCP-BQ-CMEK, GCP-BQ-COLUMN-ENCRYPTION, AZURE-STORAGE-CMK, AWS-KMS-CONSISTENCY, AWS-S3-BUCKET-KEY, AWS-RDS-ENCRYPTION, GCP-KMS-CONSISTENCY]
further_reading: [NIST-SP1800-35, NIST-SP800-207A]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 07 — Zero Trust aplicado a dados { #zero-trust-aplicado-a-dados }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">60 min · ID técnico: M13-L07</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O Módulo 7 aplicou Zero Trust a usuários, dispositivos, redes e workloads. Esta aula leva os mesmos princípios ao destino final de quase todo ataque: o **dado**. Em vez de "quem está na rede pode ler o banco", cada acesso a um recurso de dados é decidido **por sessão**, com **política dinâmica** que combina a classificação do dado (Aula 01), a identidade e o papel de quem pede, a postura do dispositivo e o contexto. Camadas independentes reforçam a decisão — **perímetros de dados** que restringem quem, de onde e para onde, e **chaves** que, quando a decifração depende de quem pede, impedem a leitura sem a identidade certa (Aulas 02 e 04). A monitoração do uso fecha o ciclo e alimenta a política. O pilar de dados do modelo de maturidade da CISA ajuda a medir a evolução.

**Pré-requisitos:** [Criptografia at rest, in transit e in use](02-encryption-rest-transit-use.md), [KMS, HSM e rotação de chaves](04-kms-hsm-key-rotation.md), [Governança de dados distribuídos](06-distributed-data-governance-lgpd.md), [Fundamentos de Zero Trust](../07-zero-trust/01-zero-trust-fundamentals.md) e [Verificação contínua](../07-zero-trust/04-continuous-verification.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Aplicar os princípios do NIST SP 800-207 ao acesso a dados.
- Projetar decisões de acesso a dados por atributos da classificação, da identidade, do dispositivo e do contexto.
- Usar perímetros de dados e chaves como camadas de decisão, verificando quando são de fato independentes.
- Medir a evolução com o pilar de dados do modelo de maturidade da CISA.

## Conceito

### Os princípios aplicados ao dado

O NIST SP 800-207 lista sete princípios (Sec. 2.1). Aplicados a dados:

| Princípio (paráfrase) | No acesso a dados |
|:---|:---|
| Todas as fontes de dados e serviços são recursos | Bancos, buckets, tabelas, tópicos e APIs de dados são recursos com política própria |
| Toda comunicação é protegida, independentemente da rede | Canal cifrado mesmo dentro da rede (Aula 02) |
| Acesso concedido por sessão | Sessões curtas para dados Restritos; nada de credenciais permanentes de leitura |
| Acesso decidido por política dinâmica | Atributos da classificação, da identidade, do dispositivo e do contexto |
| Integridade e postura dos ativos monitoradas | Dispositivo sem postura não acessa dado Restrito |
| Autenticação e autorização dinâmicas e aplicadas antes do acesso | Decisão no momento do acesso, reavaliada quando o contexto muda |
| Coleta de informações para melhorar a postura | Uso dos dados monitorado e usado para ajustar políticas |

### Decisão por atributos

O acesso a dados é o caso clássico de ABAC (NIST SP 800-162, Módulo 6 — Aula 02): a regra "pesquisadores do projeto X leem dados desidentificados do projeto X, a partir de dispositivos gerenciados, em sessões de até quatro horas" combina atributos do sujeito (papel, projeto), do objeto (classificação, projeto, nível de identificação) e do ambiente (dispositivo, horário, local). A **classificação** da Aula 01 vira atributo do objeto — por isso ela precisa estar no dado, como rótulo, e não só num documento.

### Camadas independentes

Uma única decisão pode falhar. Zero Trust para dados combina decisões independentes:

- **Política de acesso** no recurso (IAM, RBAC, permissões de banco).
- **Perímetro de dados:** a AWS descreve o perímetro de dados como permitir o acesso só se a **identidade** for confiável, o **recurso** for confiável e a **rede** for a esperada; no Google Cloud, os perímetros do VPC Service Controls barram a cópia de dados, pelos serviços protegidos, para recursos de fora do perímetro (Módulo 10 — Aula 05). Eles **não** controlam o resultado que uma pessoa autorizada recebe: ver abaixo.
- **Chave:** só é uma camada sobre o leitor quando a decifração é autorizada **com a identidade dele**. Depende do serviço e da camada de cifragem.

### Quem decifra?

"Chave gerenciada pela organização" não responde a essa pergunta. Há dois modelos:

| Modelo | Quem precisa de permissão na chave | Exemplos | O que a chave barra |
|:---|:---|:---|:---|
| **O serviço decifra em nome do leitor** | A identidade do serviço | Cloud Storage e BigQuery com CMEK; Azure Storage com chave gerenciada pelo cliente | Nada, para quem tem permissão no recurso. Serve para cortar o acesso de **todos**, auditar o uso e separar a guarda da chave |
| **A permissão do leitor é conferida na chave** | O próprio leitor | Amazon S3 com SSE-KMS, que exige `kms:Decrypt` de quem baixa; cifragem de colunas no BigQuery com chaves no Cloud KMS; cifragem no campo pela aplicação | A leitura por quem só tem permissão no armazenamento ou na tabela |

Duas camadas só são independentes se um erro em uma não abre a outra. Confira três pontos: **quem decifra**; **quem administra** as duas políticas, porque o mesmo administrador com poder sobre o dado e a chave desfaz a separação; e o **teste** com uma identidade que tem permissão no recurso e não na chave. Se ela lê o dado, a chave não é uma camada para esse leitor.

**O corte pela chave não é instantâneo.** Desativar uma chave leva de segundos a horas para valer, conforme o serviço. No BigQuery, a perda de acesso à chave vale em até uma hora. No S3 com *Bucket Key*, os pedidos que reaproveitam a chave guardada no serviço não conferem a política do KMS. Meça o tempo em cada serviço e, num incidente, retire também a permissão no recurso. A desativação também derruba quem trabalha: no Amazon RDS, uma instância com réplica de leitura que perde a chave só volta restaurada de backup.

### O que o perímetro não controla

Quem tem acesso recebe o resultado da consulta, e o resultado é dado. O perímetro decide de onde se pergunta e para onde o serviço copia; não decide o que a pessoa faz com a resposta:

| Canal | O perímetro barra? | O que falta |
|:---|:---|:---|
| Exportar a tabela para um bucket, ou copiá-la para um projeto, de fora | Sim, sem regra de saída que o permita | Testar |
| Salvar o resultado do BigQuery no Google Drive | Sim | Testar |
| Consultar de fora, por uma **regra de entrada**, e salvar o resultado num arquivo local | **Não.** O Google documenta que o console permite | Não criar regra de entrada para o dado Restrito: o acesso parte só de um ambiente controlado, dentro do perímetro |
| Ler as linhas por API ou biblioteca, numa máquina admitida | **Não:** essa leitura é o próprio acesso concedido | A máquina não tem saída: sem internet, sem download, sem área de transferência para fora |
| Copiar da tela, à mão | Não | Nenhum serviço impede; reduz-se e assume-se o residual |

Um requisito de "não exportar" precisa dizer de qual desses canais fala, e cada canal precisa de um teste negativo.

### Medir a evolução

O modelo de maturidade de Zero Trust da CISA (versão 2.0, abril de 2023) organiza a jornada em cinco pilares — entre eles, **Dados** — e três capacidades transversais (visibilidade e análise, automação e orquestração, governança), com quatro estágios: tradicional, inicial, avançado e ótimo. O pilar de dados tem cinco funções próprias. A tabela resume os dois primeiros estágios, que é onde a maioria começa; os outros dois estão na Tabela 6 do documento da CISA:

| Função | Tradicional | Inicial |
|:---|:---|:---|
| Inventário | Manual, de parte dos dados | Começa a ser automatizado e cobre a maior parte |
| Categorização | Limitada e caso a caso | Rótulos definidos, aplicados à mão |
| Disponibilidade | Repositórios locais, com algum backup externo | Parte em repositórios redundantes |
| Acesso | Controles estáticos | Começa a automatizar o privilégio mínimo |
| Cifragem | Pouca, com chaves geridas à mão | Todo o trânsito e, onde viável, o repouso; a gestão de chaves vira política |

## Fundamentos técnicos

### O fluxo de decisão

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l07-zt-data.mmd"
```

<figcaption>Figura 1 — O pedido de acesso a dados chega ao ponto de imposição junto do recurso; o motor de política avalia atributos da identidade, da postura do dispositivo, do contexto e do rótulo de classificação do dado; a sessão concedida é curta; o perímetro de dados é outra decisão, e a chave também é quando a decifração depende da identidade de quem pede; o uso é registrado e analisado, e a análise realimenta a política.</figcaption>
</figure>

### Padrões por classificação

| Classificação | Decisão de acesso | Camadas independentes | Monitoração |
|:---|:---|:---|:---|
| Interno | Identidade corporativa e papel | Rede esperada | Registro padrão |
| Confidencial | Papel e necessidade; dispositivo gerenciado | Perímetro de dados. A chave da organização permite corte e auditoria | Registro de acesso |
| Restrito | Acesso nominal sob demanda, sessão curta, dispositivo com postura, reautenticação | Perímetro de dados; cifragem no campo ou na coluna, com a chave liberada só à identidade do workload ou do grupo | Registro de cada acesso, análise de volume e de padrão, alertas |

### Acesso sob demanda a dados

Para dados Restritos, o acesso humano permanente é a exceção. O padrão é **pedir, aprovar e receber por tempo limitado** — o mesmo modelo do acesso privilegiado (Módulo 6 — Aula 06), aplicado ao dado: a aprovação concede o papel por algumas horas, e a sessão termina sozinha.

### Uso como sinal

O SP 800-207 pede que a organização colete informações sobre ativos, rede e comunicação para melhorar a postura. Para dados: volume lido por identidade, consultas fora do padrão, downloads em massa, acessos fora do horário habitual. Esses sinais alimentam alertas (Aula 05) e a própria política — por exemplo, exigindo reautenticação quando o volume foge do padrão.

## Exemplo empresarial

!!! example "Lumen Saúde — pesquisadores e dados genéticos"

    O projeto de pesquisa da Lumen no Google Cloud começou só com dados anonimizados ([Módulo 10 — Aula 05](../10-azure-gcp/05-gcp-iam-orgpolicy-scc.md)) e passou a receber também dados clínicos pseudonimizados. O desenho de acesso não mudou: os pesquisadores tinham um papel de leitura em todo o projeto, acessível de qualquer dispositivo, por tempo indeterminado, e dados genéticos desidentificados e dados clínicos pseudonimizados estavam no mesmo dataset.

    O que já foi decidido:

    - **Separação** por nível de identificação: dados desidentificados num dataset, pseudonimizados em outro, cada um com rótulo de classificação.
    - **Dados desidentificados:** acesso por papel só depois de uma **avaliação documentada do risco de reidentificação** (Aula 03), assinada pelo encarregado, com data e revisão anual. Dado genético identifica a pessoa e os parentes: até a avaliação sair, o dataset continua no nível Restrito (Aula 01), com o mesmo acesso dos pseudonimizados.
    - **Parceiro acadêmico:** recebe só resultados agregados; os pseudonimizados não saem do ambiente, como previa o Módulo 10 para esse caso.
    - **Uso:** registros de acesso a dados no SIEM, com alerta para exportações e para leituras de volume anormal.
    - **Maturidade:** posicionamento no pilar de dados do modelo da CISA, com o próximo estágio definido como meta do ano.

    A investigação mostrou ainda que a chave gerenciada pela Lumen no dataset permite cortar e auditar, mas o BigQuery decifra para quem tem papel de leitura: ela não barra um pesquisador. **Em aberto:** como dar acesso aos dados pseudonimizados é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Decisão | Quem está na rede acessa | Decisão por sessão no recurso, por atributos |
| Classificação | Documento | Rótulo no dado, usado como atributo da política |
| Acesso humano a dados Restritos | Permanente | Sob demanda, aprovado, com sessão curta |
| Camadas | Uma permissão | Política do recurso, perímetro de dados e, para o dado Restrito, cifragem cuja chave depende de quem lê |
| Dispositivo | Irrelevante | Postura exigida para dados Confidenciais e Restritos |
| Monitoração | Registro desligado | Uso analisado e realimentando a política |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo em Zero Trust para dados | Referência |
|:---|:---|:---|
| Imposição de acesso | Decisão por atributos no recurso de dados | SP 800-53: AC-3 (Access Enforcement); AC-16 (Security and Privacy Attributes) |
| Decisões de acesso | Decisão separada da imposição, registrada | SP 800-53: AC-24 (Access Control Decisions) |
| Contas e sessões | Acesso sob demanda e sessões curtas | SP 800-53: AC-2(6) (Dynamic Privilege Management); AC-12 (Session Termination) |
| Prevenção de exfiltração | Perímetros de dados e regras de saída | SP 800-53: SC-7(10) (Prevent Exfiltration) |
| Proteção em repouso | Cifragem com chave sob política de identidade | SP 800-53: SC-28(1) (Cryptographic Protection) |
| Monitoração | Uso de dados analisado | SP 800-53: SI-4 (System Monitoring); AU-6 (Audit Record Review, Analysis, and Reporting) |
| Proteção de dados e acesso | Segmentação por sensibilidade, registro de acesso e gestão de acessos | CIS v8.1: Controles 3 (Data Protection) e 6 (Access Control Management) |
| Arquitetura e maturidade | Princípios e pilar de dados | NIST SP 800-207; CISA Zero Trust Maturity Model 2.0 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a decisão por atributos costuma depender de gateways ou proxies na frente dos dados; bancos legados exigem compensações.
- **Cloud:** IAM com condições, rótulos e perímetros de dados nativos tornam o desenho mais direto.
- **Híbrido e multicloud:** a política lógica é escrita uma vez e realizada em cada ambiente (Módulo 10 — Aula 06), com a classificação como atributo comum.

## Como especificar e implementar

- "Acesso a recursos de dados é decidido por sessão, por política que combina classificação do dado, identidade, postura do dispositivo e contexto."
- "A classificação é aplicada como rótulo no recurso de dados e usada como atributo da política."
- "Acesso humano a dados Restritos é sob demanda, aprovado e com sessão de duração limitada."
- "Dados Confidenciais e Restritos têm ao menos duas camadas de decisão com independência testada: política do recurso, perímetro de dados ou cifragem cuja chave é conferida com a identidade do leitor."
- "Dados Restritos são consultados só de ambiente controlado, dentro do perímetro e sem saída própria; resultados saem por pedido aprovado, e cada canal de saída tem um teste negativo."
- "O uso de dados Restritos é registrado e analisado; desvios geram alertas e podem exigir reautenticação."

## Trade-offs, limitações e antipadrões

- **Trade-off:** decisões por atributos e sessões curtas aumentam a fricção; o rigor precisa seguir a classificação.
- **Limitação:** a decisão só é tão boa quanto os atributos — rótulos errados ou desatualizados produzem decisões erradas.
- **Antipadrão — "Zero Trust" na rede e acesso amplo e permanente aos dados.**
- **Antipadrão — uma única camada de permissão** protegendo dados Restritos.
- **Antipadrão — contar a chave gerenciada como segunda camada** sem verificar quem decifra.
- **Antipadrão — tratar o perímetro como controle do resultado da consulta**, quando uma regra de entrada permite consultar de um computador comum.
- **Antipadrão — registro de uso sem análise**, que só serve depois do incidente.

## Como validar

- Tentar acessar dados Restritos a partir de dispositivo não gerenciado com uma identidade autorizada: deve ser negado.
- Conferir que o acesso humano a dados Restritos expira sozinho.
- Com uma identidade que tem permissão no recurso e **não** tem na chave, tentar ler o dado Restrito: deve falhar. Retirar a permissão da identidade **do serviço** não prova isso, porque corta o acesso de todos.
- Listar quem administra o recurso e quem administra a chave: ninguém deve aparecer nas duas listas.
- Tentar copiar dados para fora do perímetro de dados.
- Com um leitor autorizado, tentar salvar o resultado de uma consulta em arquivo local, pelo console e por uma biblioteca, a partir do ambiente de análise e de um computador comum: nenhuma tentativa pode funcionar.
- Simular uma leitura de volume anormal e conferir o alerta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Postura exigida | Acesso de dispositivo não gerenciado negado, com registro |
| Sessões curtas | Acesso sob demanda expirando no prazo definido |
| Camadas independentes | Leitor com permissão no recurso e sem permissão na chave recebe negação ou só texto cifrado; administradores distintos |
| Perímetro de dados | Cópia para fora do perímetro bloqueada |
| Resultado de consulta | Consulta recusada fora do ambiente controlado; nele, download e envio negados, com registro |
| Uso analisado | Leitura anormal de teste gerando alerta |

## Como apresentar e justificar

- **Para a diretoria:** "Os dados clínicos da pesquisa eram acessíveis de qualquer computador, para sempre, por todos os pesquisadores. O comitê de ética exige que eles não saiam do ambiente. A proposta diz quem entra, por quanto tempo, o que impede a cópia e o que nenhum controle impede."
- **Para os pesquisadores:** "Os desidentificados terão acesso direto quando a avaliação de reidentificação for aprovada. Para os pseudonimizados, digam de que ferramentas a análise de vocês depende: isso pesa na escolha."

## Checklist de revisão arquitetural

- [ ] Decisão por sessão no recurso de dados.
- [ ] Classificação como rótulo e atributo da política.
- [ ] Acesso humano sob demanda a dados Restritos.
- [ ] Duas ou mais camadas de decisão, com a independência testada.
- [ ] Postura do dispositivo exigida conforme a classificação.
- [ ] Uso monitorado e realimentando a política; maturidade medida.

## Questões de compreensão

**1.** Quando a chave é uma camada independente da permissão do armazenamento?

??? success "Resposta comentada"

    Quando a decifração exige permissão de quem lê, como no S3 com SSE-KMS ou na cifragem no campo, e as duas políticas têm administradores diferentes. Quando o serviço decifra com a própria identidade, como no Cloud Storage e no BigQuery com CMEK, quem tem permissão no recurso lê o dado sem nenhuma permissão na chave.

**2.** Por que a classificação precisa estar no dado, como rótulo?

??? success "Resposta comentada"

    Porque a decisão por atributos precisa ler a classificação no momento do acesso; uma classificação que só existe num documento não pode ser usada pela política.

**3.** O que significa "acesso concedido por sessão" para dados Restritos?

??? success "Resposta comentada"

    Que o direito de acesso não é permanente: é concedido para uma sessão ou por tempo limitado, depois de avaliar identidade, dispositivo e contexto, e termina sozinho.

## Exercício de tomada de decisão

!!! question "Cenário: acesso aos dados pseudonimizados da pesquisa da Lumen"

    Vinte pesquisadores da Lumen e do parceiro acadêmico precisam analisar dados clínicos pseudonimizados no Google Cloud. O comitê de ética exige que os dados pseudonimizados não sejam exportados do ambiente — só resultados agregados, revisados pelo coordenador — e que cada acesso seja atribuível. Para o que nenhum serviço controla, como copiar um valor da tela, o comitê aceita um termo de responsabilidade assinado por pesquisador. Compare:

    - **A — estação de trabalho na nuvem, com decisão por atributos em cada acesso.** O pesquisador usa as ferramentas dele, instaladas de um repositório interno.
    - **B — enclave de análise com ferramentas fixas, com acesso remoto por sessão gravada.** Ferramenta nova depende de pedido à equipe da plataforma.
    - **C — VPN para a rede da pesquisa e papel de leitura permanente no dataset,** a partir do computador do pesquisador.

    Em A e em B, o projeto da pesquisa fica num perímetro de serviço **sem regra de entrada** para o BigQuery: só se consulta de dentro do ambiente. O ambiente não tem internet, e download e área de transferência para fora estão desligados. Um agregado só sai por pedido, aprovado pelo coordenador antes da liberação. As colunas de maior risco ficam cifradas, com chave restrita ao pipeline. **Tudo isso está no desenho; nada foi testado.**

    Use uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Projetar decisões de acesso a dados por atributos; usar o perímetro de dados e as chaves como camadas e verificar se são independentes.

**Entrega esperada:** O filtro aplicado e a sua justificativa, a matriz ponderada preenchida, os atributos exigidos em cada acesso, com o motivo de cada um, e o que cada camada barra sozinha, em até uma página.

**Critérios de avaliação:**

- A proibição de exportar é usada como filtro, antes da soma, e a resposta diz que teste prova que cada opção o cumpre.
- A proposta diz quem decifra e prova a independência das camadas com um teste.
- A cópia manual por quem tem acesso legítimo aparece como risco residual.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    **Filtro:** a exigência de que os dados pseudonimizados não sejam exportados elimina C, que deixa o resultado de qualquer consulta no computador do pesquisador — a linha fica na tabela só para comparação. A e B passam **sob condição**: o desenho fecha os canais de saída, mas só o teste abaixo prova. Se um canal ficar aberto numa delas, ela sai da comparação até ser corrigida, qualquer que seja a soma.

    | Critério | Peso | A — Atributos e estação na nuvem | B — Enclave com ferramentas fixas | C — VPN e papel permanente |
    |:---|:---|:---|:---|:---|
    | Menos canais de saída a fechar e testar | 3 | 2 | 3 | 1 |
    | Atribuição de cada acesso | 2 | 3 | 3 | 1 |
    | Produtividade da pesquisa | 2 | 3 | 1 | 3 |
    | Esforço de implantação | 1 | 1 | 1 | 3 |
    | **Total ponderado** | | **19** | **18** | **14** |

    - **Pesos:** impedir a saída é a exigência do comitê (peso 3); atribuição e produtividade pesam 2; o esforço pesa 1. A e B têm a mesma nota em esforço porque as duas pedem construir e testar o ambiente.
    - **Recomendação: A, se passar no teste.** É por um ponto. B tem menos canais a fechar, porque ninguém instala nada, mas tira as ferramentas de análise dos pesquisadores e tende a gerar pedidos de exceção. Em A, cada ferramenta e cada biblioteca é um canal a mais para testar.
    - **Teste do filtro, com um leitor autorizado:** consultar de um computador comum; salvar um resultado em arquivo local, pelo console e por biblioteca, dentro do ambiente; exportar a tabela para um bucket e copiá-la para um projeto de fora; enviar um arquivo a um endereço da internet; colar um resultado fora da janela; liberar um agregado sem a aprovação. **Todas falham e ficam registradas;** só o agregado aprovado sai. A mesma lista vale para B: sessão gravada mostra o que aconteceu, e não impede.
    - **Entrega de referência:** atributos — grupo do projeto, dispositivo gerenciado, aprovação do coordenador e sessão de quatro horas. O que cada camada barra sozinha: o perímetro, a consulta de fora e a cópia para outro projeto, mesmo com credencial válida; o ambiente sem saída, o arquivo com o resultado; a cifragem das colunas, a leitura delas por quem está fora do pipeline, mesmo com papel no dataset; a decisão por atributos, o acesso fora do contexto esperado. A chave gerenciada do dataset, sozinha, não barraria, porque o BigQuery decifra para quem tem o papel.
    - **E se o acesso fosse do notebook do pesquisador, por regra de entrada?** A não passaria no filtro. O perímetro continuaria a barrar a cópia para outro projeto, mas o console deixa salvar o resultado num arquivo local. O termo não cobre esse caso: ele trata da cópia manual, que nenhum serviço controla, e não de um botão de exportar.
    - **Trade-off aceito e risco residual:** quem tem acesso legítimo ainda pode copiar valores da tela ou anotar dados. O comitê conhece e aceita esse residual, tratado com o termo de responsabilidade, com a revisão de cada agregado — que procura também grupos pequenos demais — e com a monitoração do volume lido.
    - **O que mudaria a decisão:** se um canal de A não puder ser fechado sem tirar as ferramentas, B vence, depois de passar no mesmo teste; se o comitê deixasse de aceitar o termo e exigisse que um **mecanismo** impedisse também a cópia da tela, nenhuma opção com acesso interativo passaria: a Lumen executaria as análises e devolveria só agregados; se só dados desidentificados fossem usados, o acesso por papel com o perímetro bastaria.

    **Erros comuns:**

    - Tratar a VPN como controle de acesso ao dado.
    - Conceder papel permanente e chamar de Zero Trust porque há MFA.
    - Prometer que o perímetro impede toda forma de vazamento, ou que controla o resultado de uma consulta.
    - Dar o filtro por cumprido porque o desenho diz que a saída está fechada, ou porque a sessão é gravada.
    - Contar a chave gerenciada do dataset como barreira contra quem já tem papel de leitura nele.

## Pontos-chave

- Zero Trust chega ao dado: decisão por sessão, no recurso, por atributos.
- A classificação é atributo da política — precisa estar no dado.
- O perímetro barra a cópia feita pelos serviços, e não o resultado que o leitor autorizado recebe.
- Camadas: política do recurso, perímetro de dados e chave. A chave só conta contra o leitor quando a decifração depende da identidade dele.
- Acesso humano a dados Restritos sob demanda e com sessão curta.
- O uso monitorado realimenta a política; o pilar de dados da CISA mede a evolução.

<!-- next-steps:start -->

!!! tip "Próximos passos"

    Você concluiu a última aula do **Módulo 13** — [voltar ao módulo](index.md).

    Em seguida: [Módulo 14 — Vulnerability & Exposure Management Architecture](../../modules/14-vulnerability-management/index.md).

<!-- next-steps:end -->

## Referências

### Fundamentação principal

- NIST. *SP 800-207 — Zero Trust Architecture*. Agosto de 2020. *(PDF lido; Sec. 2.1 reconferida em 2026-10-29.)*
- CISA. *Zero Trust Maturity Model 2.0*. Abril de 2023. <https://www.cisa.gov/zero-trust-maturity-model>. *(Página e PDF oficiais lidos em 2026-12-17: pilares, capacidades transversais, estágios e Tabela 6, p. 26 a 28.)*
- AWS. *Building a Data Perimeter on AWS*. *(Introdução lida.)*
- Google Cloud. *Overview of VPC Service Controls* e *Ingress and egress rules*. *(Lidos; regras de saída reconferidas em 2026-11-04.)* *Supported products and limitations*, linha do BigQuery: com regra de entrada, o usuário consulta e salva o resultado em arquivo local pelo console. <https://docs.cloud.google.com/vpc-service-controls/docs/supported-products> *(Parcialmente verificada: só a linha do BigQuery, em 2026-12-17. Nenhum serviço foi testado.)*
- Google Cloud. *Cloud Workstations — Set up security best practices*: perímetro e bloqueio de internet pública. <https://docs.cloud.google.com/workstations/docs/set-up-security-best-practices> *(Consultada em 2026-12-17. A página não trata de área de transferência nem de download: esses controles do cenário precisam de outro mecanismo e de teste.)*
- NIST. *SP 800-162 — Guide to Attribute Based Access Control (ABAC)*. *(Lido.)*
- AWS. *AWS KMS Developer Guide* — key policies. *(Lido.)*
- AWS. *Using server-side encryption with AWS KMS keys (SSE-KMS)*. *(Lido em 2026-12-16: `kms:Decrypt` de quem baixa o objeto.)* *Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys* e *Encrypting Amazon RDS resources*. *(Lidos em 2026-12-17.)*
- Google Cloud. *Customer-managed encryption keys* (Cloud Storage e BigQuery), *Column-level encryption with Cloud KMS keys* e *Cloud KMS resource consistency*. *(Lidos em 2026-12-16 e 2026-12-17: quem decifra em cada modelo e tempo de propagação.)*
- Microsoft. *Customer-managed keys for Azure Storage encryption*. *(Lido em 2026-12-16: a permissão na chave é da identidade gerenciada da conta.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AC-3, AC-16, AC-24, AC-2(6), AC-12, SC-7(10), SC-28(1), SI-4 e AU-6 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 3 e 6.

### Leitura complementar

- NIST. *SP 1800-35 — Implementing a Zero Trust Architecture*.
- NIST. *SP 800-207A*.

### Aplicação prática

- Para um conjunto de dados Restrito que você conhece, escreva a política de acesso em forma de atributos (sujeito, objeto, ambiente) e liste as camadas independentes que o protegem hoje e as que faltam.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
