---
id: M11-L11
title: "Aula 11 — Três modelos de referência híbridos: As-Is e To-Be"
public_title: "Módulo 11 — Aula 11 — Três modelos de referência híbridos: As-Is e To-Be"
description: Aula de integração do módulo — três modelos de referência para ambientes híbridos (datacenter estendido para uma nuvem, nuvem primária com borda distribuída e multicloud regulado), cada um com As-Is, riscos ligados aos princípios do curso, To-Be, plano em ondas e riscos residuais, e um método para reconhecer qual modelo descreve uma organização real.
domain: hybrid-multicloud
tier: architect
status: published
prerequisites: [M11-L10, M09-L07, M10-L06, M04-L07]
objectives:
  - Reconhecer qual modelo de referência híbrido descreve uma organização e quais riscos ele costuma concentrar.
  - Construir As-Is e To-Be ligando cada problema a um princípio e a um controle do módulo.
  - Ordenar a transição em ondas com critérios de saída testáveis e riscos residuais declarados.
  - Justificar a primeira onda com uma matriz ponderada e um filtro de requisitos obrigatórios.
minutes: 120
sources: [AWS-SRA, AZURE-LANDING-ZONE, GCP-ENTERPRISE-FOUNDATIONS, AWS-SITE-TO-SITE-VPN, AZURE-ER-ENCRYPTION, AZURE-ARC-OVERVIEW, GCP-VPC-SC, OCSF-UNDERSTANDING, PCI-SSC-SCOPING-2017, PCI-SSC-SCOPING-MODERN-2024, PCI-SAQ-D-SP-401, MITRE-ATTACK, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [PCI-DSS-401, AWS-MIGRATION-7RS, MS-DEFENDER-FOR-CLOUD, NIST-SP800-207]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 11 — Três modelos de referência híbridos: As-Is e To-Be { #tres-modelos-de-referencia-hibridos-as-is-e-to-be }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">120 min · ID técnico: M11-L11</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Organizações reais raramente começam do zero: chegam ao híbrido por acúmulo — um portal migrado aqui, um projeto de pesquisa ali, uma aquisição com outra nuvem. Para começar a avaliação, esta trilha usa três modelos de referência, que cobrem situações híbridas comuns. No **Modelo A**, o datacenter continua no centro e uma nuvem serve de extensão. No **Modelo B**, uma nuvem passa a ser a principal e o datacenter e as unidades remotas viram borda. No **Modelo C**, dados regulados se espalham por várias nuvens e pelo datacenter, e o maior problema é o escopo. Esta aula percorre os três com as organizações fictícias do curso — Meridiana, Lumen e Aurora —, sempre com As-Is, riscos ligados a princípios, To-Be, ondas com critério de saída e riscos residuais. É o fechamento do Nível 3: cada decisão remete a uma aula dos Módulos 9 a 11.

**Pré-requisitos:** [Responsabilidade, soberania, latência e lock-in](10-responsibility-sovereignty-lockin.md), [AWS SRA e integração com on-premises](../09-aws/07-sra-onprem-integration.md), [Equivalências entre nuvens](../10-azure-gcp/06-cloud-equivalences.md) e [Revisão de arquitetura e validação](../04-threat-modeling/07-architecture-review-validation.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Reconhecer qual modelo de referência híbrido descreve uma organização e quais riscos ele costuma concentrar.
- Construir As-Is e To-Be ligando cada problema a um princípio e a um controle do módulo.
- Ordenar a transição em ondas com critérios de saída testáveis e riscos residuais declarados.
- Justificar a primeira onda com uma matriz ponderada e um filtro de requisitos obrigatórios.

## Conceito

### O que é um modelo de referência, nesta aula

Um modelo de referência, aqui, é um **padrão recorrente de organização** — a forma como datacenter, nuvens e unidades se relacionam — com os riscos que esse padrão costuma concentrar e a arquitetura-alvo que costuma resolvê-los. Ele não substitui as arquiteturas de referência dos provedores (AWS SRA, Azure Landing Zones, enterprise foundations blueprint do Google Cloud): ele as **combina** em um ambiente que tem mais de um provedor e um datacenter. Os três modelos abaixo são uma classificação desta trilha, útil para começar uma avaliação; uma organização real pode estar entre dois deles.

| Modelo | Centro de gravidade | Sinal típico | Risco que costuma dominar |
|:---|:---|:---|:---|
| **A — Datacenter estendido** | Datacenter | Um ou dois workloads migrados para uma nuvem, ligados aos sistemas centrais | A conexão híbrida e as integrações viram atalho para o datacenter |
| **B — Nuvem primária com borda distribuída** | Uma nuvem | Unidades remotas e datacenter consumindo serviços que já estão na nuvem | Borda heterogênea e privilégio concentrado na nuvem principal |
| **C — Multicloud regulado** | Dados regulados em vários lugares | Mesmo dado de cartão ou de saúde em mais de um provedor | Escopo regulatório amplo e visão fragmentada para o SOC |

### Como ler cada modelo

Para cada modelo, a aula segue o roteiro de avaliação do [modelo de Security Architecture Assessment](../../artifacts/security-architecture-assessment.md): contexto; As-Is com diagrama; problemas ligados a um princípio e à aula que o trata; To-Be com diagrama; ondas com critério de saída; riscos residuais e decisões pedidas. Os princípios são os mesmos usados no Módulo 9 — Aula 07: isolamento, rastreabilidade, identidade forte, segurança em todas as camadas, automação, proteção de dados e preparação para eventos.

Cada As-Is mostra a organização no **ponto de partida**, antes das melhorias parciais que os exemplos das aulas anteriores já descrevem — a conta AWS única da Meridiana, por exemplo, é anterior às contas separadas do Módulo 9.

## Fundamentos técnicos

### Modelo A — Meridiana: datacenter estendido para a AWS

**Contexto.** A Meridiana Distribuidora (do [Caso A](../../case-studies/case-a-meridiana/index.md)) mantém ERP e WMS no datacenter e migrou o portal B2B para uma conta AWS. O portal precisa dos pedidos e do estoque do ERP; a equipe de infraestrutura é pequena; o datacenter seguirá por anos.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l11-a-as-is.mmd"
```

<figcaption>Figura 1 — Modelo A, As-Is: ERP e WMS no datacenter; portal B2B em conta AWS única; banco do portal sincronizado com o ERP por porta de banco aberta na VPN; VPN de túnel único com rotas para toda a rede; usuários IAM com chaves; logs locais; DNS por arquivos de hosts.</figcaption>
</figure>

| Problema | Risco | Princípio | Onde o módulo trata |
|:---|:---|:---|:---|
| Porta do banco aberta pela VPN | Um portal comprometido alcança o banco e, pela VPN, o ERP | Segurança em todas as camadas | Aula 09 (integração por API com mTLS) |
| VPN de túnel único com rotas para toda a rede | Indisponibilidade e movimento lateral nos dois sentidos | Isolamento | Aula 01 |
| Conta AWS única | Sem separação entre produção, logs e segurança | Isolamento | Módulo 9 — Aula 02 |
| Usuários IAM com chaves | Credencial vazada com acesso direto | Identidade forte | Aula 03; Módulo 9 — Aula 03 |
| Logs locais, fora do SIEM | Ataque invisível ao SOC | Rastreabilidade | Aula 04 |
| DNS por arquivos de hosts | Tráfego pelo caminho público sem que ninguém perceba | Automação | Aula 02 |

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l11-a-to-be.mmd"
```

<figcaption>Figura 2 — Modelo A, To-Be: organização AWS mínima com contas de segurança, rede e workload; portal atrás de WAF com banco privado; integração por API em endpoint privado com mTLS; duas VPNs no Transit Gateway com rotas mínimas e inspeção; Resolver endpoints; IAM Identity Center federado; logs e achados no SIEM do datacenter.</figcaption>
</figure>

| Onda | Entregas | Critério de saída |
|:---|:---|:---|
| 1 | Organização mínima (Security Tooling, Log Archive, Network, portal-prod), trilha da organização, Identity Center federado | Nenhum acesso humano por usuário IAM; trilha protegida testada |
| 2 | Duas VPNs no Transit Gateway, rotas mínimas, inspeção; Resolver endpoints | Teste de segmentação a partir do datacenter e do portal; matriz de resolução aprovada |
| 3 | API de integração com mTLS em endpoint privado; porta do banco fechada | Nenhum fluxo de banco pela conexão; chamadas registradas com a identidade do serviço |

**Residual declarado:** o portal continua dependendo do ERP no datacenter para pedidos; uma queda da conexão híbrida degrada o portal. Decisão pedida: aceitar a degradação (consulta em cache com aviso ao cliente) ou investir em conexão dedicada.

### Modelo B — Lumen: nuvem primária com borda distribuída

**Contexto.** A Lumen Saúde tem 20 clínicas com servidores locais e equipamentos de imagem, um datacenter com AD e o arquivo de laudos, o portal do paciente e o prontuário no Azure, um projeto de pesquisa no Google Cloud e, na AWS, um workload específico — o portal de laudos para hospitais parceiros (Módulo 9). A nuvem principal é o Azure; as clínicas são a borda. O portal na AWS tem landing zone própria (Módulo 9 — Aula 02) e não aparece nas figuras.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l11-b-as-is.mmd"
```

<figcaption>Figura 3 — Modelo B, As-Is: clínicas ligadas ao datacenter por VPNs de internet; Azure em assinatura única com 23 Owners; projeto do Google Cloud fora da organização; acesso das clínicas ao Azure passando pelo datacenter; servidores das clínicas com baselines diferentes e chave SSH compartilhada.</figcaption>
</figure>

| Problema | Risco | Princípio | Onde o módulo trata |
|:---|:---|:---|:---|
| Assinatura única com 23 Owners | Uma conta comprometida controla portal e prontuário | Isolamento; identidade forte | Módulo 10 — Aulas 01 e 02 |
| Projeto do Google Cloud fora da organização | Dados de pesquisa sem governança, criados com conta pessoal | Rastreabilidade | Aula 07; Módulo 10 — Aula 04 |
| Clínicas acessando o Azure pelo datacenter | Datacenter como ponto único de falha da operação clínica | Preparação para eventos | Aula 01; Aula 08 |
| Servidores de clínica heterogêneos, chave SSH compartilhada | Uma chave dá acesso a todas as clínicas; baselines desconhecidas | Automação; identidade forte | Aula 05; Aula 06 |
| Equipamentos de imagem na rede comum | Equipamento sem agente alcançável por qualquer estação | Segurança em todas as camadas | Aula 07; Módulo 5 — Aula 06 |

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l11-b-to-be.mmd"
```

<figcaption>Figura 4 — Modelo B, To-Be: clínicas por SD-WAN direto ao hub de conectividade do Azure; datacenter por ExpressRoute com IPsec; equipamentos em segmento com NAC; servidores das clínicas com Azure Arc e baseline; landing zone com Corp (prontuário) e Online (portal); Entra ID com acesso condicional e PIM; pesquisa em pasta própria da organização Google Cloud com VPC Service Controls; postura das duas nuvens no Defender for Cloud e no SIEM.</figcaption>
</figure>

| Onda | Entregas | Critério de saída |
|:---|:---|:---|
| 1 | Landing zone, PIM e acesso condicional; Owners só na plataforma | Nenhuma atribuição permanente de Owner fora da plataforma; contas de emergência testadas |
| 2 | Azure Arc e baseline nos servidores das clínicas; fim da chave SSH compartilhada | Todos os servidores com a mesma iniciativa de política; nenhuma chave compartilhada |
| 3 | SD-WAN das clínicas ao hub; segmento dos equipamentos com NAC; ExpressRoute com IPsec do datacenter | Clínica opera com o datacenter indisponível; equipamentos inalcançáveis a partir de estações |
| 4 | Projeto de pesquisa na organização Google Cloud, pasta própria, perímetro de serviço | Projeto na organização; tentativa de cópia para fora do perímetro bloqueada |

**Residual declarado:** a operação clínica passa a depender do Azure e do Entra ID; uma indisponibilidade regional afeta todas as clínicas. Decisão pedida: estratégia de recuperação do prontuário (Aula 08) e procedimento de contingência local nas clínicas.

### Modelo C — Aurora: multicloud regulado

**Contexto.** A Aurora Pagamentos processa dados de cartão no datacenter (autorizador legado) e na AWS (processamento novo) e usa o Azure para Microsoft 365 e aplicações internas. O piloto de analytics no Google Cloud (Aula 03) não recebe dados de cartão e não aparece nas figuras; se está ou não no escopo é uma análise à parte, feita [mais abaixo](#piloto-google-cloud). O PCI DSS se aplica às entidades que armazenam, processam ou transmitem dados de portadores de cartão e às que podem afetar a segurança do ambiente de dados de cartão — e o suplemento do PCI SSC sobre escopo e segmentação explica a consequência: segmentar não é um requisito do padrão, mas, sem segmentação adequada, a rede inteira entra no escopo da avaliação. Pelo mesmo suplemento, os serviços de diretório e de autenticação que atendem o ambiente de cartão estão no escopo e não podem servir de caminho entre ele e os sistemas de fora.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l11-c-as-is.mmd"
```

<figcaption>Figura 5 — Modelo C, As-Is: ambiente de dados de cartão no datacenter e na AWS; Azure ligado ao datacenter; cada ambiente com seu time, ferramentas e logs; SOC só com eventos do datacenter; chaves com padrões diferentes; parceiro por SFTP com credencial fixa; escopo PCI na prática abrangendo as três redes.</figcaption>
</figure>

| Problema | Risco | Princípio | Onde o módulo trata |
|:---|:---|:---|:---|
| Sem segmentação demonstrável entre os três ambientes | Escopo de avaliação abrangendo tudo; movimento lateral até o CDE | Isolamento | Aula 01; Módulo 9 — Aula 04 |
| SOC só com eventos do datacenter | Sequência IdP → nuvem → datacenter invisível | Rastreabilidade | Aula 04 |
| Padrões de chave diferentes por ambiente | Ninguém sabe o que vence nem quem decifra | Proteção de dados | Aula 05 |
| Ferramentas de postura por time, sem processo comum | Achados sem dono | Automação | Aula 06 |
| Parceiro por SFTP com credencial fixa | Credencial vazada dá acesso a arquivos de conciliação | Identidade forte | Módulo 9 — Aula 03 |

Cenário de ataque que o As-Is não interrompe (ATT&CK v20): credencial de nuvem obtida por phishing (Initial Access — T1078.004) → acesso por serviço remoto exposto (T1133) → movimento para o datacenter pela conexão híbrida (Lateral Movement — T1021) → coleta de arquivos em armazenamento de nuvem (Collection — T1530). Nenhum passo gera alerta no SOC, porque nem o IdP nem a AWS enviam eventos a ele.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l11-c-to-be.mmd"
```

<figcaption>Figura 6 — Modelo C, To-Be: escopo PCI concentrado na OU PCI da AWS e em zona isolada do datacenter, ligadas por IPsec com rotas mínimas; Azure fora do escopo, com segmentação demonstrável; Entra ID como IdP único, no escopo como sistema que afeta a segurança do CDE; SOC único com esquema comum; política de criptografia única com inventário central; parceiro com papel entre contas e credencial temporária.</figcaption>
</figure>

| Onda | Entregas | Critério de saída |
|:---|:---|:---|
| 1 | Zona isolada do autorizador; OU PCI; conexão cifrada com rotas mínimas; Azure separado do CDE | Teste de intrusão da segmentação, a partir do Azure e da rede corporativa, sem alcance ao CDE |
| 2 | SOC único: IdP, AWS, Azure e datacenter normalizados em esquema comum; alerta de silêncio | O cenário de ataque acima gera um caso único dentro do tempo-alvo |
| 3 | Política de criptografia única, inventário central, automação de certificados | Nenhum certificado sem dono ou sem renovação automática; algoritmos dentro da política |
| 4 | Parceiro por papel entre contas; SFTP desativado | Nenhuma credencial fixa de parceiro; acesso registrado por sessão |

**Residual declarado:** o autorizador legado continua no datacenter, sem suporte do fabricante, dentro do escopo; o residual é tratado com a zona isolada e os compensatórios do Módulo 8 — Aula 05. O Entra ID, que autentica os administradores do CDE, pode afetar a segurança do ambiente de dados de cartão e entra no escopo da avaliação — a alternativa, uma identidade separada para o CDE, foi descartada para manter um ciclo de vida único, e a escolha fica registrada em ADR. Decisões pedidas: prazo de substituição do autorizador e aceite do Entra ID no escopo.

#### O piloto no Google Cloud está fora do escopo? { #piloto-google-cloud }

**Não ter dados de cartão não basta.** Pelo suplemento do PCI SSC, um sistema só fica fora do escopo se cumprir **todas** as condições: não armazenar, processar nem transmitir dados de cartão; não estar no mesmo segmento de rede de sistemas que o façam; não conseguir se conectar ao CDE; e não conseguir alcançá-lo nem afetar a sua segurança por meio de outro sistema. A pergunta, então, é o que o piloto **compartilha** com o CDE:

| Ponto de contato | O que pode trazer o piloto para o escopo | O que precisa ser verdade para ficar fora | Teste |
|:---|:---|:---|:---|
| Origem dos dados | Extração feita direto do CDE, ou número de cartão em campo livre | Dados saem de um sistema fora do CDE, já sem número de cartão, por envio iniciado do lado da Aurora | Busca por números de cartão nos conjuntos de dados, antes da carga e por amostragem |
| Rede | VPN ou rota até o datacenter ou até a OU PCI | Nenhuma conexão privada com o CDE nem com redes ligadas a ele | Tentativa de conexão a partir do piloto, negada |
| Identidade | O Entra ID está no escopo; uma conta que administre o piloto e o CDE liga os dois | Administradores do CDE com contas e grupos separados; o piloto não administra nada no Entra ID | Revisão de papéis e de grupos; a conta de um analista não abre recurso do CDE |
| Pipeline e infraestrutura como código | O mesmo executor ou a mesma credencial publica nos dois | Repositório, executor e identidade próprios | A identidade do pipeline do piloto tem acesso negado na OU PCI |
| SOC e registros | O coletor do piloto grava na plataforma que protege o CDE | Envio em um só sentido, sem credencial que leia ou altere registros do CDE | Tentativa de leitura e de exclusão, negada |
| Chaves e segredos | Mesmo cofre ou mesma chave | Chaves próprias no Google Cloud | Inventário de chaves (Aula 05) |

**Tentar conectar e receber uma negação não encerra a análise.** Os testes da tabela são verificações funcionais. Três verificações parecidas respondem a perguntas diferentes:

| Verificação | Pergunta | Quem e quando | O que sustenta |
|:---|:---|:---|:---|
| Teste de conectividade | Esta origem alcança este destino, nesta porta? | Time de rede, a cada mudança | Que a regra foi aplicada naquele caminho |
| Validação funcional do controle | O controle nega, registra e alerta como desenhado? | Dono do controle, na entrega e por amostragem | Que o controle opera como configurado |
| **Teste de intrusão da segmentação** | Quem tenta **contornar** os controles chega ao CDE ou afeta a sua segurança? | Profissional qualificado e independente, nos prazos abaixo | Que o isolamento do CDE é efetivo — condição para excluir do escopo |

Quando a segmentação é usada para isolar o CDE, o **requisito 11.4.5** do PCI DSS v4.0.1 pede testes de intrusão dos controles de segmentação:

- **Periodicidade:** ao menos a cada 12 meses **e** após qualquer mudança nos controles ou métodos de segmentação.
- **Cobertura:** todos os controles e métodos de segmentação em uso, segundo a metodologia de teste definida pela organização.
- **Efetividade:** confirmar que os controles operam, são efetivos e isolam o CDE de **todos** os sistemas fora do escopo — e, onde houver, que o isolamento entre sistemas com níveis de segurança diferentes funciona.
- **Quem testa:** recurso interno qualificado ou terceiro qualificado, com **independência organizacional**: quem testa não administra o que é testado. Não precisa ser QSA nem ASV.

O **requisito 11.4.6** vale só para quem é avaliado como **prestador de serviço** e reduz o prazo para seis meses, também com novo teste após mudanças. O cenário não diz em que papel a Aurora é avaliada. Ela atende lojistas, o que é um indício, não uma classificação: o papel se confirma com as bandeiras e os adquirentes. Enquanto não houver resposta, a pergunta fica registrada como pendência, e planejar a cada seis meses é uma escolha conservadora, não uma obrigação demonstrada.

Para o piloto, o teste parte de um ambiente do Google Cloud tratado como **já comprometido** e tenta chegar ao CDE, ou afetar a sua segurança, pela rede, por identidades do Entra ID, pelo pipeline e pelo console da nuvem, dentro do que cada provedor autoriza testar. Uma varredura de portas a partir de um único ponto não basta. O resultado entra na documentação de escopo, que registra também a justificativa do que ficou fora e é confirmada pela própria organização ao menos a cada 12 meses e após mudança significativa (requisito 12.5.2) — a cada seis meses, se prestadora de serviço (12.5.2.1).

**Conclusão com o que se sabe:** o piloto é **candidato a ficar fora do escopo**, não está fora por definição. O cenário não descreve conexão de rede com o CDE, mas o Entra ID é comum aos dois, e a origem dos dados ainda precisa ser demonstrada. Até que os seis pontos tenham evidência e o teste de intrusão confirme o isolamento, a Aurora o trata como **conectado**. Com a evidência, o arquiteto propõe a exclusão; quem define e confirma o escopo é a Aurora, e o avaliador verifica. Qualquer conexão nova, ou a mudança na origem dos dados, reabre a análise. O mesmo raciocínio vale para o Azure, que a Figura 6 mostra fora do escopo **com segmentação demonstrável**.

### Comparação entre os modelos

| Aspecto | Modelo A | Modelo B | Modelo C |
|:---|:---|:---|:---|
| Primeira onda típica | Fundação da nuvem e identidade | Landing zone e privilégio | Segmentação e escopo |
| Conectividade | Datacenter ↔ uma nuvem | Unidades ↔ nuvem principal; datacenter como mais uma unidade | Cifrada e mínima entre os ambientes do escopo |
| Identidade | Federar a nuvem ao IdP do datacenter | IdP da nuvem principal para tudo | IdP único, no escopo regulatório como sistema que afeta a segurança do ambiente regulado — ou identidade separada para esse ambiente |
| SOC | Trazer a nuvem para o SIEM existente | SIEM junto da nuvem principal | Esquema comum obrigatório |
| Maior armadilha | Integração por porta de banco | Borda esquecida | Escopo que cresce por omissão |

## Exemplo empresarial

!!! example "Cooperativa Buriti — qual modelo?"

    A Cooperativa Buriti Alimentos (da avaliação intermediária do Nível 2) tem ERP e etiquetagem no datacenter da sede, três unidades fabris com sistemas locais de produção e um centro de distribuição, o portal do cooperado, a ser lançado em nuvem pública, e um contrato com um MSSP.

    A arquiteta classificou a Buriti como **Modelo A em transição para B**: hoje, o datacenter é o centro e o portal será a primeira extensão; as unidades industriais, porém, já são borda com sistemas próprios, e o plano de três anos da diretoria leva os sistemas corporativos para a nuvem. A classificação mudou a primeira onda: além da fundação da nuvem e da federação de identidade (Modelo A), a arquiteta incluiu o inventário das unidades industriais e a segmentação dos sistemas de produção (Modelo B), porque são os ativos que o portal migrado passará a alcançar pela conexão híbrida.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Ponto de partida | "Vamos para a nuvem" sem diagnóstico | Classificar o modelo e construir As-Is com evidência |
| To-Be | Lista de produtos | Arquitetura-alvo ligada a princípios e às referências dos provedores |
| Transição | Big bang ou projetos soltos | Ondas com critério de saída testável |
| Riscos | Implícitos | Residuais declarados, com decisão pedida à governança |
| Escopo regulatório | Cresce por omissão | Definido por segmentação demonstrável |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, que estruturam a avaliação e a transição:

| Controle ou padrão | Objetivo na avaliação e na transição | Referência |
|:---|:---|:---|
| Arquitetura de segurança e corporativa | As-Is e To-Be documentados, comparados às referências dos provedores | SP 800-53: PL-8 (Security and Privacy Architectures); PM-7 (Enterprise Architecture) |
| Planos de segurança | Plano por sistema atualizado a cada onda | SP 800-53: PL-2 (System Security and Privacy Plans) |
| Avaliação de riscos | Problemas do As-Is ligados a cenários de risco | SP 800-53: RA-3 (Risk Assessment) |
| Avaliação de controles | Critérios de saída de cada onda verificados por teste | SP 800-53: CA-2 (Control Assessments) |
| Plano de ação | Ondas com entregas, responsáveis e prazos; residuais acompanhados | SP 800-53: CA-5 (Plan of Action and Milestones) |
| Separação de fluxos | Escopo regulatório definido por segmentação demonstrável | SP 800-53: AC-4(21) (Physical or Logical Separation of Information Flows); SC-7 (Boundary Protection) |
| Infraestrutura de rede | Rede híbrida documentada e gerida | CIS v8.1: Controle 12 (Network Infrastructure Management) |
| Referências dos provedores | Fundação de cada nuvem | AWS SRA; Azure Landing Zones; enterprise foundations blueprint |
| Escopo de cartão | Entidades e componentes que podem afetar o ambiente de dados de cartão | PCI DSS v4.0.1 (obrigatório quando exigido por bandeiras e adquirentes) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** os três modelos começam pelo datacenter; nenhum o trata como legado a ignorar — ele continua com AD, sistemas centrais ou o ambiente regulado.
- **Cloud:** cada To-Be usa a fundação de referência do provedor principal; desvios ficam em ADR (Módulo 9 — Aula 07).
- **Híbrido e multicloud:** os modelos são pontos de partida; organizações reais misturam características e mudam de modelo ao longo do tempo, como no exemplo da Buriti.

## Como especificar e implementar

- "Toda avaliação de arquitetura híbrida classifica a organização em um modelo de referência e justifica a classificação."
- "Cada problema do As-Is aponta para um princípio, um cenário de risco e a aula ou o padrão interno que o trata."
- "O To-Be é comparado às arquiteturas de referência dos provedores usados; desvios são registrados em ADR."
- "A transição é feita em ondas, cada uma com critério de saída testável; a próxima onda só começa quando o critério da anterior for cumprido ou formalmente aceito."
- "Todo To-Be declara riscos residuais e as decisões pedidas à governança."

## Trade-offs, limitações e antipadrões

- **Trade-off:** classificar em um modelo acelera o diagnóstico e pode esconder características que não cabem nele — registre o que não se encaixa.
- **Limitação:** os modelos desta aula são uma classificação da trilha, não um padrão publicado.
- **Limitação:** escopo regulatório (PCI DSS, setor de saúde) depende do avaliador e do padrão; a arquitetura reduz e demonstra, mas não decide sozinha.
- **Antipadrão — To-Be desenhado antes do As-Is.**
- **Antipadrão — onda sem critério de saída**, encerrada por data.
- **Antipadrão — residual omitido** para a apresentação ficar melhor.

## Como validar

- Para cada problema do As-Is, conferir a evidência (teste, configuração, entrevista) que o sustenta.
- Para cada onda, executar o critério de saída e registrar o resultado.
- Executar o cenário de ataque do modelo depois de cada onda e contar os passos interrompidos ou detectados.
- Apresentar os residuais e as decisões pedidas à governança e registrar a resposta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Classificação no modelo justificada | Registro da classificação com as características que a sustentam e as que não se encaixam |
| Todo problema do As-Is tem evidência e princípio | Tabela de problemas com a evidência e o método |
| Toda onda tem critério de saída testado | Resultado do teste por onda |
| O cenário de ataque tem mais passos interrompidos a cada onda | Contagem antes e depois de cada onda |
| Exclusão do escopo PCI demonstrada, quando houver ambiente de cartão (Modelo C) | Relatório do teste de intrusão da segmentação, dentro do prazo e posterior à última mudança, feito por profissional qualificado e independente; documento de escopo com a justificativa do que ficou fora |
| Residuais aceitos formalmente | Ata ou registro da decisão da governança |

## Como apresentar e justificar

- **Para a diretoria:** "Somos um caso de multicloud regulado. O que mais nos custa hoje é o escopo; a primeira onda o reduz, e cada onda seguinte tem um teste que prova o resultado."
- **Para o avaliador:** "Aqui estão a segmentação, o teste de intrusão que a verificou a partir de cada ambiente e o que ficou dentro do escopo."
- **Para os times:** "Cada onda tem um critério de saída; vocês sabem o que precisa estar verdadeiro para seguirmos."

## Checklist de revisão arquitetural

- [ ] Modelo de referência identificado e justificado.
- [ ] As-Is com evidência, ligado a princípios.
- [ ] To-Be comparado às referências dos provedores, com desvios em ADR.
- [ ] Ondas com critério de saída testável.
- [ ] Cenário de ataque reavaliado a cada onda.
- [ ] Residuais e decisões pedidas apresentados à governança.

## Questões de compreensão

**1.** Qual é o risco dominante do Modelo A, e por quê?

??? success "Resposta comentada"

    A conexão híbrida e as integrações virarem atalho para o datacenter. No Modelo A, o datacenter guarda os sistemas centrais e a nuvem é extensão; uma integração mal desenhada — como a porta de banco da Meridiana — leva um comprometimento da nuvem direto ao centro.

**2.** Por que, no Modelo C, a primeira onda costuma ser a segmentação?

??? success "Resposta comentada"

    Porque o PCI DSS se aplica também ao que pode afetar a segurança do ambiente de dados de cartão; sem segmentação demonstrável, é difícil excluir os demais ambientes do escopo, e todo controle precisa cobrir tudo. Reduzir o escopo diminui o risco e o esforço de todas as ondas seguintes.

**3.** O que distingue um critério de saída de uma data de entrega?

??? success "Resposta comentada"

    O critério de saída é uma condição verificável por teste — "nenhum acesso humano por usuário IAM", "o cenário gera um caso único" —; a data só diz quando a onda deveria terminar. Encerrar ondas por data acumula lacunas nas seguintes.

**4.** Por que declarar riscos residuais no To-Be?

??? success "Resposta comentada"

    Porque nenhuma arquitetura-alvo elimina todos os riscos, e quem decide aceitar o que sobra é a governança, não o arquiteto. Declarar o residual e a decisão pedida transforma a apresentação em uma escolha registrada.

## Exercício de tomada de decisão

!!! question "Cenário: a primeira onda da Aurora"

    A Aurora (Modelo C) tem orçamento para uma onda neste semestre. As candidatas são **A — SOC único com esquema comum** (onda 2 do plano), **B — segmentação e redução do escopo PCI** (onda 1) e **C — política de criptografia e inventário central** (onda 3). Requisito obrigatório: a avaliação anual de PCI DSS acontece em oito meses e não pode ter o escopo ampliado de novo. Aplique o requisito como filtro, compare as opções com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Ordenar a transição em ondas; justificar a primeira com matriz ponderada e requisitos obrigatórios.

**Entrega esperada:** Aplicação do filtro, matriz ponderada preenchida, recomendação e a medida provisória para o que fica de fora, em até uma página.

**Critérios de avaliação:**

- A escolha se liga ao cenário de ataque crítico e à avaliação em oito meses.
- A dependência entre as ondas é considerada.
- O que a primeira onda não cobre tem tratamento provisório registrado.

??? success "Resolução de referência"

    **Filtro:** nenhuma das três opções é, sozinha, incompatível com a avaliação em oito meses; mas só B atua diretamente sobre o escopo, o que pesa no critério de conformidade abaixo.

    | Critério | Peso | A — SOC único | B — Segmentação e escopo | C — Criptografia e inventário |
    |:---|:---|:---|:---|:---|
    | Redução de risco do cenário crítico | 3 | 2 | 3 | 1 |
    | Redução do escopo e do esforço de conformidade | 2 | 1 | 3 | 1 |
    | Pré-requisito para as demais ondas | 2 | 3 | 2 | 2 |
    | Prazo para concluir no semestre | 1 | 2 | 1 | 3 |
    | **Total ponderado** | | **16** | **20** | **12** |

    - **Pesos:** o cenário de ataque sem nenhuma interrupção é o maior risco (peso 3); conformidade e dependência entre ondas pesam 2; prazo pesa 1, porque as três cabem no semestre com esforços diferentes.
    - **Recomendação: B.** A segmentação interrompe o movimento lateral até o CDE, que é um passo do cenário, e reduz o escopo da avaliação em oito meses; o SOC único detecta, mas não interrompe — por isso A tem nota 2 em redução de risco. O resultado se mantém com "pré-requisito para as demais ondas" em peso 3 (A com 19, B com 22).
    - **Trade-off aceito e risco residual:** por mais um semestre, o SOC continua sem eventos do IdP e da AWS; o cenário pode ser interrompido na segmentação, mas não será detectado antes. O residual é tratado com alertas mínimos dos serviços nativos encaminhados por e-mail ao SOC até a onda 2 — solução provisória, registrada como tal.
    - **O que mudaria a decisão:** um incidente recente sem detecção, ou uma exigência contratual de monitoração integrada, inverteria a ordem a favor de A; se o avaliador aceitasse a segmentação já existente, a urgência de B diminuiria.

    **Erros comuns:**

    - Confundir detectar um ataque com interrompê-lo.
    - Escolher a onda mais fácil de concluir em vez da que reduz mais risco.
    - Omitir que o SOC continua sem visão da AWS e do IdP por mais um semestre.

## Pontos-chave

- Os três modelos de referência do curso cobrem situações híbridas comuns: datacenter estendido, nuvem primária com borda ou multicloud regulado.
- Cada modelo concentra riscos diferentes — integração, borda ou escopo — e começa por uma onda diferente.
- As-Is com evidência, problemas ligados a princípios, To-Be comparado às referências dos provedores.
- Ondas com critério de saída testável, cenário de ataque reavaliado a cada onda.
- Um ambiente sem dados de cartão só fica fora do escopo PCI quando se demonstra que não se conecta ao CDE nem afeta a sua segurança — com teste de intrusão da segmentação, e não só com testes de conectividade.
- Residuais declarados e decisões pedidas à governança fecham a avaliação.

<!-- next-steps:start -->

!!! tip "Próximos passos"

    Você concluiu a última aula do **Módulo 11** — [voltar ao módulo](index.md).

    Atividades integradoras:

    - [Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud](../../assessments/level-3-integrative.md)

    Em seguida: [Módulo 12 — Application Security Architecture](../../modules/12-application-security/index.md).

<!-- next-steps:end -->

## Referências

### Fundamentação principal

- AWS. *AWS Security Reference Architecture*. *(Lido em 2026-10-23.)*
- Microsoft. *What is an Azure landing zone?* *(Lido.)*
- Google Cloud. *Enterprise foundations blueprint*. *(Lido.)*
- AWS. *What is AWS Site-to-Site VPN?* *(Lido.)*
- Microsoft. *About encryption for Azure ExpressRoute*. *(Lido.)*
- Microsoft. *Azure Arc overview*. *(Lido.)*
- Google Cloud. *Overview of VPC Service Controls*. *(Lido.)*
- OCSF Project. *Understanding the Open Cybersecurity Schema Framework*. *(Lido.)*
- PCI SSC. *Information Supplement: Guidance for PCI DSS Scoping and Network Segmentation*, v1.1. Maio de 2017. <https://listings.pcisecuritystandards.org/documents/Guidance-PCI-DSS-Scoping-and-Segmentation_v1_1.pdf>. *(Trechos conferidos em 2026-12-16: Sec. 1.1, p. 4; Sec. 2, p. 6; Sec. 3, p. 12; Sec. 4.1, p. 15. É orientação, anterior à v4.0: não substitui o padrão nem a leitura do avaliador.)*
- PCI SSC. *Information Supplement: PCI DSS Scoping and Segmentation Guidance for Modern Network Architectures*. Setembro de 2024. <https://docs-prv.pcisecuritystandards.org/Guidance%20Document/PCI%20DSS%20General/PCI-DSS-Scoping-and-Segmentation-Guidance-for-Modern-Network-Architectures.pdf>. *(Trechos conferidos em 2026-12-16: Sec. 2, p. 4; Sec. 3.1 e 3.2, p. 7 a 9; Sec. 5.1, p. 17; Sec. 7.1, p. 24; Sec. 8, p. 27 e 28. É orientação: não substitui o padrão.)*
- PCI SSC. *PCI DSS v4.0.1 Self-Assessment Questionnaire D for Service Providers*, r2. Janeiro de 2025. <https://docs-prv.pcisecuritystandards.org/SAQ%20(Assessment)/SAQ/PCI-DSS-v4-0-1-SAQ-D-Service-Provider-r2.pdf>. *(Requisitos 11.4.5, p. 104; 11.4.6, p. 105; 12.5.2, p. 117 e 118; 12.5.2.1, p. 119, conferidos em 2026-12-16. O questionário reproduz os requisitos; usá-lo como fonte não classifica a Aurora como prestadora de serviço.)*
- MITRE. *ATT&CK v20* — T1078.004, T1133, T1021 e T1530. *(Conferidas.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PL-8, PM-7, PL-2, RA-3, CA-2, CA-5, AC-4(21) e SC-7 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 12.

### Leitura complementar

- PCI SSC. *PCI DSS v4.0.1* — aplicabilidade conferida na página oficial do padrão em 2026-10-28. O texto integral do padrão exige aceite de licença e **não foi consultado**; os requisitos citados nesta aula foram conferidos no SAQ D da mesma versão.
- AWS. *About the migration strategies (7 Rs)*.
- Microsoft. *What is Microsoft Defender for Cloud?*
- NIST. *SP 800-207 — Zero Trust Architecture*.

### Aplicação prática

- Classifique uma organização real ou fictícia em um dos três modelos, construa o As-Is com evidências, o To-Be comparado às referências dos provedores e um plano de três ondas com critérios de saída e residuais. O [modelo de Security Architecture Assessment](../../artifacts/security-architecture-assessment.md) serve de roteiro.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
