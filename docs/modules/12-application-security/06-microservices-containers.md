---
id: M12-L06
title: "Aula 06 — Segurança de microsserviços e containers"
public_title: "Módulo 12 — Aula 06 — Segurança de microsserviços e containers"
description: Como proteger aplicações em microsserviços e containers por camada — imagem, registry, orquestrador, container em execução e host, segundo o NIST SP 800-190 —, com Pod Security Standards do Kubernetes, separação de workloads por sensibilidade, segredos injetados em tempo de execução e identidade por serviço.
domain: application-security
tier: professional
status: published
prerequisites: [M12-L05, M08-L02]
objectives:
  - Aplicar as contramedidas do NIST SP 800-190 por camada da pilha de containers.
  - Definir requisitos de imagem, registry e admissão que o pipeline e o cluster consigam impor.
  - Usar os perfis dos Pod Security Standards para limitar o que um container pode fazer.
  - Separar workloads por sensibilidade no orquestrador.
minutes: 75
sources: [NIST-SP800-190, K8S-POD-SECURITY-STANDARDS, K8S-SECURITY-OVERVIEW, NIST-SP800-204, NIST-SP800-53, CIS-CONTROLS-V8-1, CIS-BENCHMARKS]
further_reading: [NIST-SP800-204A, NIST-SP800-207A]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 06 — Segurança de microsserviços e containers { #seguranca-de-microsservicos-e-containers }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M12-L06</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Microsserviços multiplicam as fronteiras: cada serviço tem imagem, identidade, segredos, dados e permissões próprios. Containers acrescentam uma pilha com riscos específicos, que o **NIST SP 800-190** organiza em camadas — **imagem, registry, orquestrador, container e sistema operacional do host** — com contramedidas para cada uma. No Kubernetes, os **Pod Security Standards** definem três perfis (Privileged, Baseline e Restricted) que limitam o que um pod pode fazer, impostos pelo controlador de admissão nativo. O arquiteto transforma essas contramedidas em requisitos que o pipeline e o cluster impõem sozinhos — e decide como separar workloads de sensibilidades diferentes.

**Pré-requisitos:** [API Gateway, service mesh e mTLS](05-gateway-mesh-mtls.md) e [Hardening e baselines](../08-onprem-legacy/02-hardening-baselines.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Aplicar as contramedidas do NIST SP 800-190 por camada da pilha de containers.
- Definir requisitos de imagem, registry e admissão que o pipeline e o cluster consigam impor.
- Usar os perfis dos Pod Security Standards para limitar o que um container pode fazer.
- Separar workloads por sensibilidade no orquestrador.

## Conceito

### Microsserviços: o que muda para a segurança

- **Mais identidades:** cada serviço precisa de identidade própria (Aula 05), e não de uma conta de serviço compartilhada.
- **Mais segredos e mais permissões:** cada serviço com acesso só aos dados e às APIs de que precisa.
- **Dados por serviço:** bancos separados limitam o raio de impacto; um banco compartilhado por todos devolve o monólito em forma de risco.
- **Mais caminhos de chamada:** autorização entre serviços e de negócio (Aulas 03 e 05).

### A pilha de containers no SP 800-190

| Camada | Riscos típicos | Contramedidas (SP 800-190, Sec. 4, salvo indicação) |
|:---|:---|:---|
| **Imagem** | Vulnerabilidades, configuração insegura, segredos embutidos, origem desconhecida | Ferramentas de vulnerabilidade que acompanham a imagem do build à execução, com "portões de qualidade" por política em cada estágio; validação de configuração e bloqueio de imagens não conformes; camadas base de fontes confiáveis, mínimas e atualizadas; nenhuma ferramenta de shell remoto, como SSH, no container; segredos fora da imagem, injetados em tempo de execução; imagens assinadas e assinatura verificada antes da execução |
| **Registry** | Acesso sem autenticação, imagens desatualizadas, tags mutáveis | Canais cifrados; remoção automática de imagens vulneráveis ou antigas; tags imutáveis e específicas de versão, em vez de `latest`; autenticação, escrita restrita aos repositórios de cada time, auditoria das escritas e envio só depois das verificações |
| **Orquestrador** | Acesso administrativo amplo, workloads de sensibilidades diferentes no mesmo host | Modelo de menor privilégio por host, container e imagem; contas administrativas de cluster restritas, com autenticação forte e SSO; isolamento por sensibilidade — cada kernel de host executando containers de um único nível, com *pools* separados ou clusters distintos |
| **Container** | Runtime vulnerável, configuração permissiva, containers não autorizados | Runtime monitorado e corrigido; implantação só em runtimes mantidos; configuração do runtime conforme um padrão (como o CIS Docker Benchmark) verificada continuamente, controle de acesso mandatório (SELinux ou AppArmor) e, no mínimo, o perfil seccomp padrão (Sec. 4.4.3); sistema de arquivos raiz somente leitura (Sec. 4.4.4); ambientes separados e criação de containers ligada a uma identidade individual e registrada (Sec. 4.4.5); configuração restritiva — no curso, com os Pod Security Standards (abaixo), mapeamento nosso |
| **Host** | Superfície de ataque do sistema operacional, kernel compartilhado | Sistemas operacionais específicos para containers, mínimos; sistema de arquivos somente leitura (Executive Summary; Sec. 4.5.1); sem gerenciador de pacotes, como esses sistemas costumam vir (Sec. 2.2); não misturar workloads em containers e fora deles no mesmo host (Sec. 4.5.2); kernel e runtime atualizados, com hosts operados de forma imutável (Sec. 4.5.3); containers sem montar diretórios sensíveis do host (Sec. 4.5.5) |

### Pod Security Standards

O Kubernetes define três perfis:

- **Privileged:** sem restrições, com as permissões mais amplas — inclui escalações de privilégio conhecidas.
- **Baseline:** minimamente restritivo — bloqueia escalações de privilégio conhecidas, permitindo a configuração padrão de um pod.
- **Restricted:** fortemente restritivo, alinhado às práticas atuais de endurecimento de pods.

Os perfis são impostos pelo controlador de admissão nativo (*Pod Security Admission*), configurado por rótulos de namespace. O perfil Restricted deve ser o padrão para workloads de aplicação; exceções vão para namespaces próprios, com justificativa. As regras de cada perfil devem ser lidas na documentação da versão do Kubernetes em uso.

## Fundamentos técnicos

### Do pipeline ao cluster: cadeia de portões

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l06-container-gates.mmd"
```

<figcaption>Figura 1 — A imagem é construída a partir de base aprovada e verificada no pipeline (vulnerabilidades, configuração, segredos); é assinada e enviada a um registry com tags imutáveis; no cluster, a admissão verifica assinatura, origem e perfil de segurança do pod antes de executar; em execução, o runtime é monitorado e os segredos chegam por injeção; workloads de sensibilidade alta rodam em nós separados.</figcaption>
</figure>

| Portão | O que impõe | Onde |
|:---|:---|:---|
| Build | Base aprovada; sem vulnerabilidade crítica explorável; sem segredos; configuração conforme | Pipeline (Aula 07) |
| Registry | Envio só depois das verificações; tags imutáveis; escrita por time | Registry |
| Admissão | Assinatura válida de emissor confiável; registry permitido; perfil de segurança do pod; recursos limitados | Controlador de admissão do cluster |
| Execução | Detecção de comportamento anômalo; correções do runtime e do host | Agente de runtime, plataforma |

Um portão só no fim deixa tudo para depois; um portão só no começo não impede que alguém implante uma imagem montada fora do pipeline. A **admissão** é o ponto que garante que só o que passou pelos outros portões executa.

### Segredos e identidade

- Segredos **nunca** na imagem nem em variáveis de ambiente versionadas; injetados pelo orquestrador ou por um gerenciador de segredos, entregues só aos containers que precisam (SP 800-190, Sec. 4.1.4).
- Para APIs de nuvem, a identidade do workload — contas de serviço federadas com o provedor — substitui chaves (Módulo 6 — Aula 07).
- Cada serviço com conta de serviço própria no orquestrador e permissões mínimas no RBAC do cluster; a maioria dos serviços não precisa falar com a API do Kubernetes.

### Separação por sensibilidade

O SP 800-190 recomenda que cada kernel de host execute containers de um único nível de sensibilidade. As opções, em ordem crescente de isolamento: namespaces com políticas no mesmo cluster; *pools* de nós dedicados, com restrições de agendamento; clusters separados. A escolha depende do que um escape de container alcançaria e das exigências de escopo — num ambiente PCI, por exemplo, o que compartilha nós com o ambiente de dados de cartão tende a entrar no escopo.

## Exemplo empresarial

!!! example "Lumen Saúde — imagens de laudos em container"

    A Lumen levou o serviço de processamento de laudos para containers. A primeira versão usava uma imagem base genérica com mais de 200 pacotes, rodava como root e lia a senha do banco de uma variável de ambiente definida no manifesto versionado.

    O novo desenho:

    - **Imagem:** base mínima mantida pela plataforma, reconstruída semanalmente; verificação no pipeline bloqueia vulnerabilidade crítica explorável e segredos.
    - **Registry:** tags imutáveis por versão; envio só pelo pipeline; escrita restrita ao time de laudos.
    - **Admissão:** só imagens assinadas pelo pipeline da Lumen e do registry interno; namespace com perfil Restricted.
    - **Segredos:** senha do banco substituída por identidade de workload com o banco gerenciado; o que resta de segredo vem do gerenciador de segredos, montado só no pod de laudos.
    - **Separação:** o serviço de laudos roda num *pool* de nós dedicado aos workloads com dados de saúde.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Imagem base | Genérica, grande, raramente atualizada | Mínima, aprovada, reconstruída com frequência |
| Segredos | Na imagem ou em manifesto versionado | Injetados em execução ou substituídos por identidade de workload |
| Tags | `latest` mutável | Tags imutáveis por versão |
| Execução | Qualquer imagem, como root, com privilégios | Admissão verifica assinatura, origem e perfil Restricted |
| Separação | Tudo no mesmo cluster e nós | Nós ou clusters separados por sensibilidade |
| Acesso ao cluster | Administradores com credenciais locais | SSO, autenticação forte e menor privilégio |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo em containers e microsserviços | Referência |
|:---|:---|:---|
| Funcionalidade mínima | Imagens mínimas, sem shell remoto nem pacotes desnecessários | SP 800-53: CM-7 (Least Functionality) |
| Configuração de referência | Perfis de segurança de pods e baselines de host | SP 800-53: CM-2 (Baseline Configuration); CM-6 (Configuration Settings) |
| Componentes assinados | Execução só de imagens com assinatura verificada | SP 800-53: CM-14 (Signed Components) |
| Isolamento de processos | Separação por namespace, nós ou clusters conforme a sensibilidade | SP 800-53: SC-39 (Process Isolation) |
| Varredura de vulnerabilidades | Imagens e runtime verificados do build à execução | SP 800-53: RA-5 (Vulnerability Monitoring and Scanning) |
| Sem autenticadores embutidos | Segredos fora das imagens e manifestos | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Configuração segura e aplicação | Benchmarks de configuração e desenvolvimento seguro | CIS v8.1: Controles 4 (Secure Configuration of Enterprise Assets and Software) e 16 (Application Software Security); CIS Benchmarks |
| Pilha de containers | Contramedidas por camada | NIST SP 800-190; Kubernetes Pod Security Standards |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a organização opera o plano de controle do cluster e os hosts — o SP 800-190 se aplica integralmente.
- **Cloud:** em clusters gerenciados, o provedor opera o plano de controle; imagem, registry, admissão, RBAC e configuração dos pods continuam com a organização (Módulo 9 — Aula 01).
- **Híbrido:** a mesma política de admissão e o mesmo registry confiável em todos os clusters evitam que um cluster "mais fácil" vire o caminho preferido.

## Como especificar e implementar

- "Imagens partem de bases aprovadas e mínimas, são verificadas no pipeline e assinadas; o cluster só admite imagens assinadas de registries permitidos."
- "Registries usam tags imutáveis por versão, autenticação e escrita restrita ao time dono; imagens vulneráveis ou antigas são removidas automaticamente."
- "Namespaces de aplicação usam o perfil Restricted dos Pod Security Standards; exceções têm namespace próprio e justificativa."
- "Segredos são injetados em execução ou substituídos por identidade de workload; nenhum segredo em imagem ou manifesto versionado."
- "Workloads de sensibilidades diferentes não compartilham nós; o critério de separação é registrado em ADR."

## Trade-offs, limitações e antipadrões

- **Trade-off:** clusters separados por sensibilidade isolam melhor, mas multiplicam a operação; *pools* de nós são o meio-termo mais comum.
- **Limitação:** a verificação de vulnerabilidades encontra o que é conhecido; comportamento anômalo em execução precisa de detecção de runtime.
- **Antipadrão — `latest` em produção**, que impede saber o que está rodando.
- **Antipadrão — exceção de pod privilegiado "temporária"** no namespace de aplicação.
- **Antipadrão — conta de serviço com acesso amplo à API do cluster** em todos os pods.

## Como validar

- Tentar implantar uma imagem não assinada e uma de registry não permitido: devem ser rejeitadas.
- Tentar criar um pod privilegiado ou como root num namespace Restricted: deve ser rejeitado.
- Procurar segredos em imagens e manifestos do repositório.
- Conferir em que nós rodam os workloads de sensibilidade alta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Só imagens assinadas e de registry permitido executam | Tentativas de implantação rejeitadas pela admissão, com registro |
| Perfil Restricted aplicado | Pod privilegiado rejeitado no namespace de aplicação |
| Nenhum segredo em imagem ou manifesto | Varredura do repositório e das imagens sem achados |
| Separação por sensibilidade | Workloads de dados sensíveis só nos nós ou cluster dedicados |
| Tags imutáveis | Tentativa de sobrescrever uma tag publicada negada |

## Como apresentar e justificar

- **Para a diretoria:** "Um container só roda se veio do nosso processo de construção, com assinatura e verificação. E os sistemas com dados de saúde ficam em máquinas separadas."
- **Para os desenvolvedores:** "Usem a imagem base da plataforma e peçam segredos ao gerenciador; o cluster recusa o resto, então é melhor descobrir no pipeline."

## Checklist de revisão arquitetural

- [ ] Bases aprovadas, mínimas e reconstruídas com frequência.
- [ ] Verificação no pipeline e assinatura das imagens.
- [ ] Admissão com assinatura, registry permitido e perfil Restricted.
- [ ] Tags imutáveis e escrita restrita no registry.
- [ ] Segredos injetados ou substituídos por identidade de workload.
- [ ] Separação por sensibilidade registrada em ADR.

## Questões de compreensão

**1.** Por que a verificação de assinatura precisa acontecer na admissão, e não só no pipeline?

??? success "Resposta comentada"

    Porque o pipeline só controla o que passa por ele; sem verificação na admissão, uma imagem construída fora do pipeline, ou alterada depois, pode ser implantada diretamente no cluster.

**2.** O que o SP 800-190 recomenda sobre workloads de sensibilidades diferentes?

??? success "Resposta comentada"

    Isolá-los por sensibilidade, de modo que cada kernel de host execute containers de um único nível — por *pools* de nós separados ou clusters distintos —, com automação dessa separação.

**3.** Qual a diferença entre os perfis Baseline e Restricted?

??? success "Resposta comentada"

    O Baseline é minimamente restritivo e bloqueia escalações de privilégio conhecidas; o Restricted é fortemente restritivo, alinhado às práticas atuais de endurecimento de pods.

## Exercício de tomada de decisão

!!! question "Cenário: serviços do ambiente de cartão no cluster compartilhado da Aurora"

    A Aurora quer levar o serviço de tokenização de cartões, que está no escopo PCI DSS, para containers. Hoje há um cluster, com os 35 serviços da API de lojistas, ainda sem perfil Restricted nem políticas de rede. A avaliação anual de PCI DSS considera no escopo o que pode afetar a segurança do ambiente de dados de cartão. A plataforma tem quatro pessoas e **20 pessoas-semana** livres neste semestre. O cluster atual está com as atualizações atrasadas, e pô-lo em dia toma 8 dessas semanas. Compare:

    - **A — namespace próprio para a tokenização no cluster atual, com perfil Restricted e políticas de rede nos 36 serviços.** Toma 8 pessoas-semana.
    - **B — pool de nós dedicado à tokenização no cluster atual, com restrições de agendamento e admissão específica.** Toma 12 pessoas-semana.
    - **C — cluster separado, só para a tokenização, com a operação do plano de controle contratada do provedor.** Toma 18 pessoas-semana e acrescenta um ciclo de atualização por mês.

    Use uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Separar workloads por sensibilidade no orquestrador; aplicar as contramedidas do NIST SP 800-190 ao isolamento.

**Entrega esperada:** Matriz ponderada preenchida, a lista do que continua compartilhado em cada alternativa (nós, plano de controle, RBAC e admissão) e as medidas contra divergência de configuração, em até uma página.

**Critérios de avaliação:**

- A análise do escopo PCI DSS considera o plano de controle, e não só os nós.
- A recomendação diz como a equipe de quatro pessoas opera o resultado.
- A redução de escopo é tratada como algo que o avaliador confirma.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Namespace no cluster atual | B — Pool de nós dedicado | C — Cluster separado |
    |:---|:---|:---|:---|:---|
    | Contenção de um escape a partir dos 35 serviços | 3 | 1 | 2 | 3 |
    | Escopo PCI DSS a demonstrar | 3 | 1 | 2 | 3 |
    | Atualizações em dia com quatro pessoas | 2 | 3 | 3 | 1 |
    | Proteção dos 35 serviços da API | 1 | 3 | 2 | 1 |
    | **Total ponderado** | | **15** | **20** | **21** |

    - **Conta de capacidade:** com as 8 pessoas-semana das atualizações, A toma 16 das 20, e B, exatamente as 20. C tomaria 26: se for escolhida, o cluster dos 35 serviços continua atrasado até o semestre seguinte.
    - **Pesos:** um escape que alcance os cartões e o escopo da avaliação são os riscos maiores (peso 3); atualização atrasada é uma falha que já existe (peso 2); os 35 serviços não guardam dado de cartão (peso 1).
    - **Recomendação: C,** por um ponto. Em A, um escape em qualquer dos 35 serviços chega ao nó da tokenização. B separa os nós, mas o plano de controle, o RBAC do cluster e a admissão continuam comuns, e um administrador do cluster alcança o ambiente de cartão. C tira os dois caminhos e cobra por isso: deixa 35 serviços atrasados e cria mais um ciclo de manutenção.
    - **A nota que decide:** a do escopo em B. Ela é 2 porque o plano de controle comum precisa ser demonstrado ao avaliador. Se ele aceitar a segmentação por *pool*, com evidência, a nota sobe para 3, B chega a 23 e vence. Por isso a conversa com o avaliador vem **antes** da obra. Uma resposta que recomende B com essa condição vale o mesmo.
    - **Entrega de referência:** o que continua compartilhado — no namespace, nós, plano de controle, RBAC e admissão; no pool dedicado, plano de controle, RBAC e admissão; no cluster separado, só o que vier da rede, da conta e das pessoas que administram os dois. Contra divergência — a mesma política de admissão e a mesma baseline, versionadas e auditadas a cada trimestre.
    - **O dado a favor da outra opção:** B cabe inteira nas 20 pessoas-semana e termina o semestre com um cluster só, e em dia. C termina com um cluster novo em dia e o maior atrasado. Se a equipe não conseguir pôr o antigo em dia no primeiro trimestre seguinte, o ganho de C se perde por outro lado.
    - **Trade-off aceito e risco residual:** os 35 serviços passam seis meses sem perfil Restricted e com atualizações atrasadas. O residual é tratado com as 2 pessoas-semana que sobram, gastas nas correções já exploradas e nos serviços expostos à internet, e com data para o restante.
    - **O que mudaria a decisão:** o aceite do avaliador leva a B; um incidente vindo do cluster atrasado também, porque a proteção dos 35 passaria a pesar mais; um serviço de tokenização do provedor, fora do cluster, faria a questão desaparecer.

    **Erros comuns:**

    - Supor que um namespace isola contra escape de container.
    - Esquecer que um administrador do cluster alcança todos os workloads.
    - Criar a separação sem baseline comum e deixar as configurações divergirem.

## Pontos-chave

- Microsserviços multiplicam identidades, segredos e caminhos: cada serviço com o mínimo.
- O SP 800-190 organiza contramedidas por camada: imagem, registry, orquestrador, container e host.
- Imagem assinada, registry com tags imutáveis e admissão que verifica tudo antes de executar.
- Perfil Restricted como padrão; exceções em namespace próprio.
- Separação por sensibilidade: namespaces, nós ou clusters, conforme o que um escape alcançaria.

## Referências

### Fundamentação principal

- NIST. *SP 800-190 — Application Container Security Guide*. Setembro de 2017. *(Texto lido em 2026-11-04, Sec. 4.1 a 4.5 e Executive Summary, no PDF oficial e em cópia dele.)*
- Kubernetes. *Pod Security Standards*. Documentação v1.37, modificada em 16/10/2026. *(Lida em 2026-11-04: descrição dos três perfis; as tabelas de regras foram lidas na fonte da página no repositório oficial `kubernetes/website` — o Baseline proíbe pods privilegiados; o Restricted inclui tudo do Baseline e exige execução como usuário não root.)*
- Kubernetes. *Cloud Native Security and Kubernetes*. <https://kubernetes.io/docs/concepts/security/cloud-native-security/>. *(Lida por inteiro em 2026-12-17, na fonte da documentação oficial.)*
- Kubernetes. *Security* — índice de segurança da documentação. <https://kubernetes.io/docs/concepts/security/>.
- NIST. *SP 800-204 — Security Strategies for Microservices-based Application Systems*. *(Página oficial conferida.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CM-7, CM-2, CM-6, CM-14, SC-39, RA-5 e IA-5(7) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 4 e 16; *CIS Benchmarks*.

### Leitura complementar

- NIST. *SP 800-204A — Building Secure Microservices-based Applications Using Service-Mesh Architecture*.
- NIST. *SP 800-207A — A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments*.

### Aplicação prática

- Para um serviço em container que você conhece, preencha a tabela de portões: o que o build verifica, o que o registry impõe, o que a admissão confere e onde o workload roda.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
