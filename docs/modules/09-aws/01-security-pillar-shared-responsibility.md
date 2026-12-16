---
id: M09-L01
title: "Aula 01 — Security Pillar do Well-Architected e responsabilidade compartilhada"
public_title: "Módulo 9 — Aula 01 — Security Pillar do Well-Architected e responsabilidade compartilhada"
description: O modelo de responsabilidade compartilhada da AWS — segurança da nuvem e segurança na nuvem, controles herdados, compartilhados e específicos do cliente — e o pilar de segurança do Well-Architected Framework, com seus sete princípios de design e sete áreas de boas práticas, como ponto de partida para qualquer arquitetura na AWS.
domain: cloud-security
tier: fundamental
status: published
prerequisites: [M00-L06, M02-L03, M03-L03]
objectives:
  - Explicar a divisão entre segurança da nuvem e segurança na nuvem e como ela muda conforme o tipo de serviço.
  - Classificar controles em herdados, compartilhados e específicos do cliente.
  - Aplicar os sete princípios de design do pilar de segurança a uma decisão de arquitetura.
  - Usar as sete áreas de boas práticas do pilar como roteiro de revisão de um workload.
minutes: 60
sources: [AWS-SHARED-RESPONSIBILITY, AWS-WA-SECURITY-DESIGN, AWS-SECURITY-PILLAR, AWS-RDS-ENGINE-UPGRADES, NIST-SP800-145, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [CSA-GUIDANCE-V5, AWS-SRA, AWS-TRAINING-SECURITY]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 01 — Security Pillar do Well-Architected e responsabilidade compartilhada { #security-pillar-do-well-architected-e-responsabilidade-compartilhada }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--fundamental">Fundamental</span>
<span class="saa-meta">60 min · ID técnico: M09-L01</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A primeira pergunta de qualquer arquitetura na AWS não é "qual serviço usar", e sim "quem responde por quê". O modelo de responsabilidade compartilhada separa o que a AWS protege — a infraestrutura que executa os serviços — do que continua com o cliente: dados, identidades, configuração e, conforme o serviço, sistema operacional e rede. O pilar de segurança do Well-Architected Framework organiza a parte do cliente em sete princípios de design e sete áreas de boas práticas. Juntos, os dois formam o vocabulário comum para conversar com a AWS, com auditores e com os times de produto.

**Pré-requisitos:** [Cloud computing: modelos de serviço e de implantação](../00-foundations/06-cloud-computing-models.md), [Visões conceitual, lógica e física](../02-security-architecture/03-conceptual-logical-physical.md) e [Seleção e tailoring de controles](../03-governance-risk/03-control-selection-tailoring.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Explicar a divisão entre segurança da nuvem e segurança na nuvem e como ela muda conforme o tipo de serviço.
- Classificar controles em herdados, compartilhados e específicos do cliente.
- Aplicar os sete princípios de design do pilar de segurança a uma decisão de arquitetura.
- Usar as sete áreas de boas práticas do pilar como roteiro de revisão de um workload.

## Conceito

### Segurança *da* nuvem e segurança *na* nuvem

A AWS descreve a divisão em duas expressões:

- **Segurança da nuvem** — responsabilidade da AWS: proteger a infraestrutura que executa todos os serviços oferecidos, isto é, hardware, software, rede e instalações.
- **Segurança na nuvem** — responsabilidade do cliente, **determinada pelos serviços que ele escolhe**, por como os integra ao seu ambiente e pelas leis e regulações aplicáveis.

A consequência prática é que a fronteira **se move** conforme o serviço. Em uma instância **Amazon EC2**, o cliente gerencia o sistema operacional convidado (incluindo patches), as aplicações instaladas e a configuração do security group. Em serviços **abstraídos**, como Amazon S3 e DynamoDB, a AWS opera a infraestrutura, o sistema operacional e a plataforma, e o cliente gerencia os dados — incluindo opções de cifragem, classificação e permissões de IAM.

!!! note "O que nunca muda de lado"

    Em qualquer modelo de serviço, **dados, identidades e permissões, e a configuração dos serviços** continuam sendo do cliente. É nessa parte que ficam problemas como buckets expostos, credenciais vazadas, permissões excessivas e trilhas de auditoria desligadas — e nenhum deles é resolvido pelo provedor.

### Três tipos de controle

A mesma página da AWS classifica os controles em três grupos, úteis para o mapeamento de conformidade (Módulo 3 — Aula 04):

| Tipo | Definição | Exemplos |
|:---|:---|:---|
| **Herdados** | O cliente herda integralmente da AWS | Controles físicos e ambientais do datacenter |
| **Compartilhados** | A AWS atende à camada de infraestrutura; o cliente implementa os seus na própria camada | Gestão de patches (AWS na infraestrutura, cliente no sistema convidado e nas aplicações); gestão de configuração; conscientização e treinamento de cada lado |
| **Específicos do cliente** | Só o cliente responde, conforme o que implanta | Proteção de serviços e comunicações e segurança por zonas — por exemplo, rotear ou zonear dados em ambientes de segurança específicos |

Na prática de auditoria, "herdado" exige evidência: os relatórios de terceiros da AWS (disponíveis no AWS Artifact) cobrem a parte da AWS; a parte do cliente é demonstrada por ele.

### O pilar de segurança do Well-Architected

O **AWS Well-Architected Framework** organiza boas práticas em pilares; o de **segurança** descreve como proteger dados, sistemas e ativos aproveitando os recursos da nuvem. A página de princípios de design lista **sete princípios**:

1. **Implementar uma base de identidade forte** — privilégio mínimo, separação de funções com autorização adequada, gestão centralizada de identidades e eliminação de credenciais estáticas de longa duração.
2. **Manter rastreabilidade** — monitorar, alertar e auditar ações e mudanças em tempo real, integrando logs e métricas a sistemas que investigam e agem automaticamente.
3. **Aplicar segurança em todas as camadas** — defesa em profundidade com múltiplos controles: borda, VPC, balanceamento, instâncias, sistema operacional, aplicação e código.
4. **Automatizar boas práticas de segurança** — mecanismos definidos e gerenciados como código, versionados.
5. **Proteger dados em trânsito e em repouso** — classificar e usar cifragem, tokenização e controle de acesso conforme a sensibilidade.
6. **Manter pessoas longe dos dados** — reduzir o acesso e a manipulação direta de dados por pessoas.
7. **Preparar-se para eventos de segurança** — política e processos de gestão de incidentes, com simulações e automação de detecção, investigação e recuperação.

O whitepaper do pilar (versão de 06/11/2024 consultada) organiza as práticas em **sete áreas**: *security foundations*, *identity and access management*, *detection*, *infrastructure protection*, *data protection*, *incident response* e *application security*. As aulas seguintes deste módulo percorrem essas áreas com os serviços correspondentes.

## Fundamentos técnicos

### A fronteira por tipo de serviço

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l01-shared-responsibility.mmd"
```

<figcaption>Figura 1 — A fronteira de responsabilidade em três tipos de serviço. Contorno azul: responsabilidade do cliente; contorno cinza: operado pela AWS. Dados, identidades e configuração permanecem com o cliente em todos os casos.</figcaption>
</figure>

Três consequências para o arquiteto:

- **Escolher o serviço é escolher responsabilidades.** Migrar um banco de dados de EC2 para um serviço gerenciado transfere à AWS o patch do sistema operacional e a aplicação das versões secundárias do banco, na janela de manutenção — e mantém com o cliente a decisão sobre versões principais, os parâmetros, a configuração do backup, a cifragem e o acesso.
- **O que a AWS opera precisa de configuração do cliente.** Um bucket S3 tem plataforma operada pela AWS, mas bloqueio de acesso público, versionamento, logs e políticas são escolhas do cliente.
- **O contrato não é o controle.** "A AWS cuida da segurança" é uma leitura errada que aparece em análises de risco; a matriz de responsabilidade por serviço evita esse erro.

### Do modelo para a matriz de responsabilidades

Para cada workload, uma **matriz de responsabilidades** registra, por controle, quem implementa, quem opera e onde está a evidência. Ela se conecta diretamente ao catálogo de controles (Módulo 3 — Aula 07):

| Controle | Workload em EC2 | Workload em banco gerenciado | Evidência do cliente |
|:---|:---|:---|:---|
| Patch do sistema operacional | Cliente | AWS | Relatório de conformidade de patches (EC2) |
| Patch do software do banco | Cliente | Versões secundárias: AWS, na janela de manutenção (automáticas se o cliente habilitar a opção; em falhas críticas, mesmo sem ela). Versões principais: cliente decide e inicia | Janela de manutenção, opção de atualização automática e plano de atualização de versão principal |
| Cifragem em repouso | Cliente | Cliente habilita, AWS executa | Configuração e chave KMS |
| Backup e restauração | Cliente | Cliente configura, AWS executa | Política de backup e teste de restauração |
| Acesso de rede | Cliente | Cliente | Security groups e rotas |
| Identidades e permissões | Cliente | Cliente | Políticas IAM revisadas |
| Segurança física | AWS (herdado) | AWS (herdado) | Relatórios de terceiros da AWS |

### Os princípios como critérios de decisão

Os princípios de design viram critérios de revisão quando formulados como perguntas verificáveis:

| Princípio | Pergunta de revisão |
|:---|:---|
| Identidade forte | Existe alguma credencial de longa duração? Quem tem acesso administrativo e como é concedido? |
| Rastreabilidade | As ações em todas as contas são registradas em local que os administradores do workload não alteram? |
| Todas as camadas | Se o security group falhar, o que mais impede o acesso ao banco? |
| Automação | Os controles estão em código versionado, com revisão? |
| Dados em trânsito e em repouso | A classificação do dado determina a cifragem e a chave? |
| Pessoas longe dos dados | Quantas pessoas leem o dado em produção, e por quê? |
| Preparação para eventos | Existe runbook testado para credencial vazada e para bucket exposto? |

## Exemplo empresarial

!!! example "Aurora Pagamentos — a matriz que destravou a auditoria"

    A Aurora Pagamentos começou a migrar workloads de pagamento para a AWS. Na primeira reunião com o avaliador PCI DSS, o time respondeu "a AWS é certificada" a perguntas sobre patch, cifragem e segregação de rede — e recebeu uma lista de não conformidades.

    A arquiteta de segurança montou a matriz de responsabilidades por serviço: para cada requisito aplicável, indicou se o controle era herdado (com o relatório da AWS como evidência), compartilhado (com a parte da Aurora descrita) ou específico da Aurora. O resultado mostrou que 80% das lacunas estavam em controles específicos ou compartilhados que a Aurora assumia como "da AWS": segregação de rede do ambiente de dados de cartão, gestão de chaves, trilha de auditoria protegida e revisão de acessos. A matriz passou a ser artefato obrigatório em cada novo workload, e as aulas seguintes do módulo mostram como a Aurora fechou cada lacuna.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Responsabilidade | "O provedor cuida da segurança" | Matriz por serviço e por controle, com evidência |
| Escolha de serviço | Por familiaridade (tudo em VMs) | Considerando quanto da responsabilidade cada serviço transfere |
| Revisão de arquitetura | Lista genérica de controles | Sete áreas do pilar de segurança, com perguntas verificáveis |
| Conformidade | Certificado do provedor como resposta | Herdado com relatório; compartilhado e específico com evidência própria |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias para a relação com o provedor de nuvem, além do próprio framework da AWS:

| Controle ou padrão | Objetivo na responsabilidade compartilhada | Referência |
|:---|:---|:---|
| Serviços de sistemas externos | Exigir do provedor os controles definidos e documentar a supervisão, os papéis e as responsabilidades de cada lado | SP 800-53: SA-9 (External System Services) |
| Funções, portas e protocolos do serviço | Saber o que o serviço expõe e exige, para configurar a parte do cliente | SP 800-53: SA-9(2) (Identification of Functions, Ports, Protocols, and Services) |
| Parâmetros de configuração | A configuração dos serviços — a parte que nunca muda de lado — definida e monitorada | SP 800-53: CM-6 (Configuration Settings) |
| Monitoração contínua | Acompanhar a eficácia dos controles do cliente e as evidências do provedor | SP 800-53: CA-7 (Continuous Monitoring) |
| Gestão de provedores | Inventário de provedores, classificação e avaliação | CIS v8.1: Controle 15 (Service Provider Management) |
| Boas práticas do provedor | Sete princípios de design e sete áreas de boas práticas | AWS Well-Architected Framework, pilar de segurança |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** toda a pilha é do cliente; o modelo serve como contraste e ajuda a explicar por que a migração muda o perfil de risco.
- **Cloud:** o modelo vale para AWS, Azure e Google Cloud com nomes diferentes; a ideia de que a responsabilidade varia com o tipo de serviço é a mesma da definição de modelos de serviço do NIST (SP 800-145). O Módulo 10 compara os provedores.
- **Híbrido:** a matriz precisa cobrir as **conexões** — VPN, Direct Connect, DNS e identidade federada são responsabilidade do cliente dos dois lados (Módulo 11).

## Como especificar e implementar

- "Todo workload na AWS tem matriz de responsabilidades por serviço, revisada na revisão de arquitetura, indicando controles herdados, compartilhados e específicos e a evidência de cada um."
- "A revisão de arquitetura usa as sete áreas do pilar de segurança do Well-Architected como roteiro mínimo."
- "Preferem-se serviços gerenciados quando transferem controles operacionais sem perda de requisitos; a decisão é registrada em ADR."
- "Evidências de controles herdados são obtidas dos relatórios de terceiros do provedor e arquivadas com data."

## Trade-offs, limitações e antipadrões

- **Trade-off:** serviços mais abstraídos transferem operação, mas reduzem controle sobre versão, janela e configuração fina — o que pode conflitar com requisitos específicos.
- **Limitação:** a página do modelo é genérica; a responsabilidade exata de cada serviço está na documentação de segurança de cada um.
- **Antipadrão — "a AWS é certificada, então estamos conformes".**
- **Antipadrão — tratar o Well-Architected como checklist de conformidade.** O framework é um conjunto de boas práticas, não uma obrigação legal nem um padrão auditável.
- **Antipadrão — matriz feita uma vez.** Cada novo serviço adotado muda a matriz.

## Como validar

- Escolher três controles da matriz e pedir a evidência de cada um; controles "compartilhados" sem a parte do cliente descrita são lacunas.
- Revisar um workload com as perguntas da tabela de princípios e registrar as respostas com evidência.
- Conferir se a matriz cobre todos os serviços efetivamente usados (comparando com o inventário de recursos).

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Todo serviço em uso tem linha na matriz de responsabilidades | Matriz comparada ao inventário de recursos da conta |
| Todo controle compartilhado descreve a parte do cliente | Matriz revisada, sem célula "AWS" para a parte do cliente |
| Evidência dos controles herdados arquivada e dentro da validade | Relatórios de terceiros do provedor, com data |
| Revisão de arquitetura cobriu as sete áreas do pilar | Registro da revisão com respostas e evidências por área |

## Como apresentar e justificar

- **Para a diretoria:** "A AWS protege o prédio e as máquinas. Quem pode acessar os dados, como estão cifrados e se alguém consegue apagar a trilha de auditoria continua sendo nossa responsabilidade."
- **Para o auditor:** "Para cada requisito, mostramos se o controle é herdado, compartilhado ou nosso, e onde está a evidência."
- **Para o time de produto:** "Escolher o banco gerenciado tira de vocês o patch do sistema e as versões secundárias do banco; continuam com vocês o acesso, a cifragem, a retenção e o teste do backup e a troca de versão principal."

## Checklist de revisão arquitetural

- [ ] Matriz de responsabilidades por serviço e por controle.
- [ ] Evidências de controles herdados arquivadas com data.
- [ ] Parte do cliente descrita em cada controle compartilhado.
- [ ] Revisão pelas sete áreas do pilar de segurança.
- [ ] Decisão sobre serviços gerenciados registrada em ADR.

## Questões de compreensão

**1.** Por que a fronteira de responsabilidade "se move" entre EC2 e S3?

??? success "Resposta comentada"

    Porque a responsabilidade do cliente é determinada pelos serviços escolhidos. Em EC2, o cliente gerencia o sistema operacional convidado, as aplicações e os security groups; em S3, a AWS opera infraestrutura, sistema operacional e plataforma, e o cliente gerencia dados, cifragem, classificação e permissões.

**2.** Dê um exemplo de controle compartilhado e explique a parte de cada lado.

??? success "Resposta comentada"

    Gestão de patches: a AWS corrige a infraestrutura; o cliente corrige o sistema operacional convidado e as aplicações. O mesmo vale para gestão de configuração e para treinamento.

**3.** Qual princípio de design é violado por uma chave de acesso fixa em um pipeline?

??? success "Resposta comentada"

    "Implementar uma base de identidade forte", que pede eliminar credenciais estáticas de longa duração. Também prejudica a rastreabilidade, porque a chave pode ser usada fora do pipeline sem distinção.

**4.** O Well-Architected é uma obrigação de conformidade?

??? success "Resposta comentada"

    Não. É um conjunto de boas práticas do provedor. Pode orientar revisões e ser adotado como padrão interno, mas não substitui requisitos legais ou normativos como LGPD ou PCI DSS.

## Exercício de tomada de decisão

!!! question "Cenário: onde rodar o banco do portal da Meridiana"

    A Meridiana vai levar o portal B2B para a AWS. O time de infraestrutura propõe instalar o PostgreSQL em EC2 "para ter controle total"; o time de produto propõe um banco gerenciado; um terceiro grupo sugere manter o banco no datacenter e levar só o portal, consultando o banco pela VPN. O time de segurança tem duas pessoas e já está atrasado em patches no datacenter. O portal guarda dados cadastrais de clientes e pedidos. Monte a matriz de responsabilidades (patch, backup, cifragem, rede, acesso), compare as três opções com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Explicar como a divisão de responsabilidade muda conforme o tipo de serviço; usar essa divisão em uma decisão de arquitetura.

**Entrega esperada:** Matriz de responsabilidades das três opções, matriz ponderada preenchida e recomendação com o risco residual, em até uma página.

**Critérios de avaliação:**

- A matriz de responsabilidades distingue o que muda de lado (sistema operacional, versões secundárias, execução do backup) do que continua com a Meridiana (cifragem, rede, acesso, teste de restauração).
- A recomendação considera a equipe de duas pessoas e o atraso em patches, e não só recursos técnicos.
- O risco residual reconhece que uma configuração errada ainda expõe os dados no serviço gerenciado.

??? success "Resolução de referência"

    | Controle | PostgreSQL em EC2 | Banco gerenciado |
    |:---|:---|:---|
    | Patch do SO e do banco | Meridiana | AWS no SO e nas versões secundárias do banco, na janela configurada pela Meridiana; versões principais decididas e iniciadas pela Meridiana |
    | Backup e restauração | Meridiana implementa e opera | Meridiana configura retenção e testa restauração |
    | Cifragem em repouso | Meridiana configura disco e chave | Meridiana habilita com chave KMS própria |
    | Rede | Security groups e sub-rede — Meridiana | Igual |
    | Acesso | Contas do banco e IAM — Meridiana | Igual |

    Na terceira opção, banco no datacenter, tudo o que está na coluna do PostgreSQL em EC2 continua com a Meridiana, e o portal passa a depender da VPN.

    | Critério | Peso | A — PostgreSQL em EC2 | B — Banco gerenciado | C — Banco no datacenter, portal na AWS |
    |:---|:---|:---|:---|:---|
    | Risco operacional de patch e backup com duas pessoas | 3 | 1 | 3 | 1 |
    | Disponibilidade e latência do portal | 2 | 3 | 3 | 1 |
    | Superfície a proteger pela Meridiana | 2 | 2 | 3 | 2 |
    | Controle sobre versão e configuração fina | 1 | 3 | 2 | 3 |
    | **Total ponderado** | | **16** | **23** | **12** |

    - **Pesos:** o atraso em patches mostra que a operação é o risco real (peso 3). Disponibilidade e superfície pesam 2; o controle fino pesa 1, porque nenhum requisito concreto o exige.
    - **Recomendação: B, banco gerenciado.** Com equipe pequena e atraso em patches, transferir patch e execução de backup reduz risco operacional real; os controles que permanecem (cifragem, rede, acesso, teste de restauração) são os mesmos nas opções A e B. "Controle total" só é argumento se houver requisito concreto que o serviço gerenciado não atende — registrar a decisão em ADR com esse critério.
    - **Sensibilidade:** acrescentar um critério de evidência para auditoria (backups automáticos e logs do serviço; peso 2; nota 2 para A e 3 para B) aumenta a vantagem de B sobre A de 7 para 9 pontos e não muda a escolha. Os controles de dados que continuam com a Meridiana — cifragem, rede e acesso — não entram como critério porque A e B empatam neles.
    - **Trade-off aceito e risco residual:** a Meridiana aceita a janela de manutenção e as versões oferecidas pelo serviço; continua responsável por configurar backup, cifragem, rede e acesso — uma configuração errada nessas partes expõe os dados do mesmo jeito.
    - **O que mudaria a decisão:** uma extensão ou versão do PostgreSQL exigida pelo portal e não suportada pelo serviço gerenciado favoreceria A, com automação de patches; uma exigência de manter os dados no datacenter tornaria C a única opção, com redundância da VPN.

    **Erros comuns:**

    - Escrever "AWS" em toda a coluna do serviço gerenciado, como se backup, cifragem e acesso deixassem de ser do cliente.
    - Aceitar "controle total" como argumento sem um requisito concreto que o serviço gerenciado não atenda.
    - Manter o banco no datacenter sem contar a VPN como nova dependência do portal.

## Pontos-chave

- A AWS responde pela segurança **da** nuvem; o cliente, pela segurança **na** nuvem.
- A fronteira muda com o serviço; dados, identidades e configuração ficam sempre com o cliente.
- Controles são herdados, compartilhados ou específicos — cada um com sua evidência.
- Os sete princípios do pilar de segurança viram perguntas de revisão verificáveis.
- As sete áreas do pilar organizam o restante deste módulo.

## Referências

### Fundamentação principal

- AWS. *Shared Responsibility Model*. <https://aws.amazon.com/compliance/shared-responsibility-model/>. *(Lido em 2026-10-23; reconferido em 2026-10-29.)*
- AWS. *Well-Architected Framework — Security pillar: design principles*. <https://docs.aws.amazon.com/wellarchitected/latest/framework/sec-design.html>. *(Lido.)*
- AWS. *Security Pillar — AWS Well-Architected Framework*. Versão de 06/11/2024. *(Áreas de boas práticas conferidas.)*
- AWS. *Upgrading a DB instance engine version* — Amazon RDS User Guide. <https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_UpgradeDBInstance.Upgrading.html>. *(Lido em 2026-11-04.)*
- NIST. *SP 800-145 — The NIST Definition of Cloud Computing*. 2011. *(Lido.)*
- NIST. *SP 800-53 Rev. 5*, Release 5.2.0 — controles SA-9, SA-9(2), CM-6 e CA-7, conferidos no catálogo OSCAL oficial — gratuito.
- CIS. *CIS Critical Security Controls v8.1* — Controle 15 — gratuito.

### Leitura complementar

- Cloud Security Alliance. *Security Guidance v5* — domínios de conceitos, governança e responsabilidade. *(Índice conferido; capítulos não lidos.)*
- AWS. *AWS Security Reference Architecture*.
- AWS. *Free digital training: Security* (Skill Builder).

### Aplicação prática

- Monte a matriz de responsabilidades de um workload real ou fictício com pelo menos dez controles e indique a evidência de cada um.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
