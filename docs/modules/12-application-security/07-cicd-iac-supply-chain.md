---
id: M12-L07
title: "Aula 07 — CI/CD, IaC e software supply chain"
public_title: "Módulo 12 — Aula 07 — CI/CD, IaC e software supply chain"
description: Como proteger a cadeia que transforma código em produção — ameaças a fonte, dependências, build e distribuição; níveis da trilha de build do SLSA; recomendações do NIST SP 800-204D para pipelines CI/CD; identidade do pipeline sem segredos fixos; infraestrutura como código com política verificável; e GitOps como fonte única do que roda.
domain: application-security
tier: architect
status: published
prerequisites: [M12-L01, M12-L06, M06-L07]
objectives:
  - Identificar ameaças à cadeia de suprimentos de software em cada etapa, da fonte à produção.
  - Definir um nível alvo da trilha de build do SLSA e os controles que o sustentam.
  - Projetar um pipeline com separação de funções, identidade federada e proveniência assinada.
  - Tratar infraestrutura como código com análise e política antes da aplicação.
minutes: 75
sources: [NIST-SP800-204D, SLSA-1-2, NIST-SP800-218, GITHUB-ACTIONS-OIDC, AWS-IAM-OIDC-ROLE, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [CISA-SBOM-2026, NIST-SP800-190]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 07 — CI/CD, IaC e software supply chain { #cicd-iac-e-software-supply-chain }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">75 min · ID técnico: M12-L07</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O pipeline tem acesso a tudo o que importa: o código, os segredos de implantação e a produção. Comprometer o pipeline, uma dependência ou o repositório é uma forma de chegar à produção sem atacar a aplicação. A **cadeia de suprimentos de software** tem quatro pontos de ataque — fonte, dependências, build e distribuição — e referências complementares para cada um: o **SSDF** (práticas PS e PW.4), o **SLSA**, que define níveis de garantia para a proveniência do build (trilha de build) e, na versão 1.2, também para a criação das revisões do código (trilha de fonte), e o **NIST SP 800-204D**, que traduz essas ideias para pipelines CI/CD. A infraestrutura como código entra no mesmo fluxo, com análise e política antes de aplicar.

**Pré-requisitos:** [Secure SDLC e DevSecOps](01-secure-sdlc-devsecops.md), [Segurança de microsserviços e containers](06-microservices-containers.md) e [Workload Identity Federation](../06-iam/07-workload-identity-federation.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Identificar ameaças à cadeia de suprimentos de software em cada etapa, da fonte à produção.
- Definir um nível alvo da trilha de build do SLSA e os controles que o sustentam.
- Projetar um pipeline com separação de funções, identidade federada e proveniência assinada.
- Tratar infraestrutura como código com análise e política antes da aplicação.

## Conceito

### Onde a cadeia é atacada

| Etapa | Ameaça | Exemplo de controle |
|:---|:---|:---|
| **Fonte** | Commit malicioso, conta de desenvolvedor comprometida, mudança sem revisão | Revisão obrigatória sem autoaprovação; commits assinados; proteção de ramos |
| **Dependências** | Pacote malicioso, sequestro de nome, versão vulnerável | Dependências enumeradas e avaliadas por política, versões fixadas, repositório interno |
| **Build** | Build adulterado, segredos expostos a etapas definidas pelo usuário, estação do desenvolvedor como build | Plataforma de build hospedada e endurecida; proveniência assinada |
| **Distribuição** | Artefato trocado depois do build, implantação manual | Assinatura e verificação antes da execução (Aula 06); GitOps |

### SLSA: níveis da trilha de build

O **SLSA** (*Supply-chain Levels for Software Artifacts*) está na versão 1.2, que organiza os requisitos em duas trilhas: **Build**, sobre a confiabilidade da proveniência do artefato — quem o construiu, como e a partir de quê —, e **Source**, sobre a confiança em como cada revisão do código foi criada. Os níveis da trilha de build, conforme a especificação 1.2 — que indica o L3 para a maioria das versões de software, ressalvando que ele costuma exigir mudanças significativas nas plataformas de build:

| Nível | Requisitos | Protege contra |
|:---|:---|:---|
| **Build L0** | Nenhum | Nada — builds de desenvolvimento e teste |
| **Build L1 — Proveniência existe** | Processo de build consistente; a plataforma gera automaticamente a proveniência e a distribui aos consumidores | Erros de liberação, como build de um commit fora do repositório; não protege contra adulteração, pois a proveniência pode ser contornada ou forjada |
| **Build L2 — Plataforma hospedada** | L1, com build em plataforma hospedada que gera e **assina** a proveniência; consumidores validam a autenticidade | Adulteração depois do build |
| **Build L3 — Build endurecido** | L2, com plataforma endurecida: execuções concorrentes não se influenciam, nem no mesmo projeto, e os segredos de assinatura da proveniência ficam fora do alcance das etapas definidas pelo usuário | Adulteração durante o build por quem **usa** a plataforma: outro build, outro *tenant*, contribuidor ou dono do projeto, credencial comprometida. **Não** cobre o comprometimento da própria plataforma |

**A raiz de confiança fica fora do nível.** A página de níveis da SLSA diz que o L3 evita adulteração por *insiders*. A de verificação põe o limite: o L3 não cobre o comprometimento da plataforma de build em si, como por um administrador mal-intencionado dela. Quem verifica a proveniência escolhe em que plataformas confia e até que nível. Essa escolha pede uma avaliação própria: quem administra a plataforma, se mudanças nela exigem duas pessoas, se o acesso às máquinas de build é registrado e quem guarda a chave de assinatura.

### O que o SP 800-204D acrescenta

O NIST SP 800-204D (fevereiro de 2024) mapeia estratégias de segurança da cadeia para pipelines CI/CD às práticas do SSDF. Pontos centrais:

- Estações de desenvolvedores **não devem ser confiadas** como parte do build, por estarem expostas a comprometimento (Sec. 3.1.1).
- Atestações do build **devem** ser assinadas com chave protegida e guardadas em local à prova de adulteração, com controle de acesso robusto (Sec. 5.1.1).
- **Separação de funções:** quem tem permissão de aprovar *merge* não aprova o próprio (Sec. 5.1.2); execuções de CI disparadas por contribuições externas esperam aprovação.
- **Commits seguros** (*Secure Code Commits*): ausência de segredos no código e assinatura dos commits pelo desenvolvedor (Sec. 5.1.4).
- **Dependências**, inclusive transitivas, enumeradas, entendidas e avaliadas por política (Sec. 5.1.4).
- **GitOps:** os commits no Git continuam sendo a fonte única do que roda no cluster (Sec. 5.2.1).
- SBOMs identificam componentes, mas **sozinhos** não servem para gestão de vulnerabilidades (Sec. 2.1) — tema da Aula 08.

## Fundamentos técnicos

### O pipeline de referência

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l07-supply-chain.mmd"
```

<figcaption>Figura 1 — Desenvolvedores enviam commits assinados; a mudança é revisada por outra pessoa antes do merge; a plataforma de build hospedada e isolada baixa dependências de um repositório interno com política, executa as verificações, gera e assina a proveniência com chave fora do alcance das etapas do usuário e assina o artefato; o pipeline implanta com identidade federada de curta duração; o cluster só admite artefatos com assinatura e proveniência válidas; o repositório GitOps é a fonte do que roda.</figcaption>
</figure>

### Identidade do pipeline

O pipeline não guarda credenciais de longa duração da nuvem: obtém credenciais temporárias por **federação OIDC**, com papéis por ambiente e condições estritas na política de confiança (Módulo 9 — Aula 03). No GitHub Actions, o *claim* `sub` muda quando o job referencia um ambiente — `repo:ORG/REPO:environment:NOME`; sem ambiente, traz `repo:ORG/REPO:pull_request` em eventos de pull request e o ramo ou a tag nos demais — `repo:ORG/REPO:ref:refs/heads/RAMO`. Repositórios criados depois de 15 de julho de 2026 usam por padrão um formato imutável, com identificadores do dono e do repositório — `repo:ORG@ID-DO-DONO/REPO@ID-DO-REPO:ref:refs/heads/RAMO`; os anteriores mantêm o formato antigo, salvo adesão na organização ou no repositório. A política de confiança precisa usar o formato certo, e a regra de ramos do ambiente garante de onde a implantação parte.

### Infraestrutura como código

A IaC é código que altera a produção — às vezes com mais impacto que o código da aplicação. O mesmo fluxo vale para ela:

- **Revisão** com separação de funções, como em qualquer mudança.
- **Análise estática** dos templates contra a baseline (bucket público, porta administrativa aberta, cifragem ausente).
- **Política como código** avaliando o **plano** de mudança antes da aplicação — o que vai ser criado, alterado e destruído —, com bloqueio do que viola requisitos.
- **Aplicação só pelo pipeline**, com identidade própria; mudanças manuais na console viram desvio detectado e revertido.
- **Estado** da IaC tratado como dado sensível, porque pode conter segredos e o mapa da infraestrutura.

As políticas da nuvem (SCPs, Azure Policy, Organization Policy — Módulos 9 e 10) continuam sendo a última barreira: a análise da IaC encontra cedo; o guardrail da nuvem impede mesmo quando a análise falha.

## Exemplo empresarial

!!! example "Aurora Pagamentos — o runner que tinha tudo"

    A Aurora usava runners próprios de CI, permanentes, compartilhados por todos os repositórios, com uma chave de acesso de implantação na produção guardada como variável global. Um teste interno mostrou que um pull request de um repositório de ferramentas internas conseguia ler a variável.

    O que já foi decidido:

    - **Fonte:** proteção de ramos com revisão obrigatória por outra pessoa, commits assinados e aprovação para execuções de contribuições externas.
    - **Identidade:** chave de implantação revogada; federação OIDC com papel por ambiente, restrito ao ambiente `production` do repositório de cada serviço.
    - **Dependências:** repositório interno de pacotes com política de origem e versões fixadas.
    - **Implantação:** por GitOps, a partir do registry interno.

    O teste mostrou também um segundo problema, que a troca da chave não resolve: um processo deixado no runner por um repositório podia alterar o artefato que outro repositório construiria depois. **Em aberto:** que garantia exigir do próprio build, e em quanto tempo, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Revisão | Opcional ou autoaprovada | Obrigatória, por outra pessoa; contribuições externas aprovadas antes do CI |
| Build | Estação do desenvolvedor ou runner permanente compartilhado | Plataforma hospedada, isolada e efêmera |
| Proveniência | Inexistente | Gerada e assinada pela plataforma; verificada antes da implantação |
| Credenciais | Chave de longa duração no pipeline | Federação OIDC com papel por ambiente |
| Dependências | Baixadas da internet em cada build | Repositório interno com política e versões fixadas |
| IaC | Aplicada da estação do engenheiro | Revisada, analisada, avaliada por política e aplicada só pelo pipeline |
| Implantação | Manual ou por script | GitOps: o Git é a fonte do que roda |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na cadeia de suprimentos | Referência |
|:---|:---|:---|
| Controles e processos da cadeia | Ameaças da cadeia tratadas por etapa | SP 800-53: SR-3 (Supply Chain Controls and Processes) |
| Proveniência | Proveniência gerada, assinada e verificada | SP 800-53: SR-4 (Provenance) |
| Autenticidade de componentes | Dependências e artefatos verificados antes do uso | SP 800-53: SR-11 (Component Authenticity) |
| Gestão de configuração do desenvolvimento | Revisão, proteção de ramos e rastreabilidade de mudanças | SP 800-53: SA-10 (Developer Configuration Management); CM-3 (Configuration Change Control) |
| Integridade e autenticação de código | Artefatos assinados e verificados antes da execução | SP 800-53: SI-7 (Software, Firmware, and Information Integrity); SI-7(15) (Code Authentication); CM-14 (Signed Components) |
| Sem autenticadores embutidos | Pipeline sem credenciais de longa duração | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Inventário de software e aplicação | Dependências inventariadas; desenvolvimento seguro | CIS v8.1: Controles 2 (Inventory and Control of Software Assets) e 16 (Application Software Security) |
| Cadeia de suprimentos de software | Níveis de garantia e estratégias para CI/CD | SLSA 1.2; NIST SP 800-204D; NIST SP 800-218 (PS.1 a PS.3, PW.4) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** runners próprios precisam do mesmo isolamento e efemeridade que os hospedados; senão, tornam-se o ponto mais fraco da cadeia.
- **Cloud:** plataformas de CI hospedadas facilitam o Build L2; a identidade federada com o provedor de nuvem elimina chaves.
- **Híbrido:** um pipeline que implanta no datacenter e na nuvem precisa de identidade em cada destino — federação na nuvem, certificados ou Roles Anywhere no datacenter (Módulo 11 — Aula 09).

## Como especificar e implementar

- "Mudanças em ramos protegidos exigem revisão por pessoa diferente do autor; execuções de contribuições externas exigem aprovação."
- "Builds de produção rodam em plataforma hospedada, isolada e efêmera, que gera e assina a proveniência; o nível alvo da trilha de build do SLSA é definido por criticidade do serviço."
- "O pipeline obtém credenciais por federação, com papel por ambiente e política de confiança restrita ao repositório e ao ambiente."
- "Dependências vêm de repositório interno com política de origem, versões fixadas e avaliação de risco."
- "Infraestrutura como código é revisada, analisada, avaliada por política no plano de mudança e aplicada só pelo pipeline."
- "O ambiente de execução só admite artefatos com assinatura e proveniência válidas."

## Trade-offs, limitações e antipadrões

- **Trade-off:** isolamento e efemeridade dos runners aumentam o tempo de build e o custo; o nível alvo deve variar por criticidade.
- **Limitação:** proveniência prova **como** o artefato foi feito, não que o código esteja livre de falhas.
- **Antipadrão — runner permanente compartilhado** com segredos globais.
- **Antipadrão — política de confiança OIDC aberta** (`repo:organizacao/*`) para "funcionar".
- **Antipadrão — IaC aplicada da estação do engenheiro**, com o estado local.

## Como validar

- Tentar fazer merge de uma mudança aprovada só pelo próprio autor: deve ser bloqueado.
- A partir de um pull request de fork, tentar ler um segredo do pipeline: deve falhar.
- Implantar um artefato sem proveniência ou com proveniência de outro repositório: deve ser rejeitado.
- Aplicar uma mudança de IaC que cria recurso público: deve ser bloqueada no plano.
- Inventariar credenciais de longa duração usadas por pipelines.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Separação de funções na fonte | Merge autoaprovado bloqueado pela proteção de ramo |
| Segredos fora do alcance de contribuições externas | Teste a partir de fork sem acesso a segredos |
| Proveniência verificada antes da implantação | Artefato sem proveniência válida rejeitado pela admissão |
| IaC com política no plano | Mudança que viola a baseline bloqueada antes da aplicação |
| Nenhuma credencial fixa no pipeline | Inventário de credenciais de pipeline sem chaves de longa duração |

## Como apresentar e justificar

- **Para a diretoria:** "Hoje, quem controla o servidor de build controla a produção. A chave exposta já foi trocada. Falta decidir que prova cada versão precisa trazer de onde e como foi construída, e quanto pagamos por ela."
- **Para os desenvolvedores:** "Commits assinados e revisão por outra pessoa; o resto o pipeline faz. Ninguém precisa — nem pode — implantar da própria máquina."

## Checklist de revisão arquitetural

- [ ] Revisão obrigatória sem autoaprovação e commits assinados.
- [ ] Build hospedado, isolado e efêmero, com proveniência assinada.
- [ ] Nível alvo do SLSA definido por criticidade.
- [ ] Pipeline com identidade federada, sem chaves fixas.
- [ ] Dependências com política de origem e versões fixadas.
- [ ] IaC com análise, política no plano e aplicação só pelo pipeline.
- [ ] Admissão verificando assinatura e proveniência; GitOps.

## Questões de compreensão

**1.** O que separa o Build L2 do Build L1 no SLSA?

??? success "Resposta comentada"

    No L2, o build roda em plataforma hospedada que gera e assina a proveniência, e os consumidores validam a autenticidade dela — o que protege contra adulteração depois do build. No L1, a proveniência existe, mas pode estar sem assinatura e ser forjada.

**2.** Por que o SP 800-204D recomenda não confiar nas estações dos desenvolvedores como parte do build?

??? success "Resposta comentada"

    Porque estão expostas a comprometimento; um artefato construído numa estação não tem como provar que não foi alterado, e um atacante nela chegaria à produção.

**3.** Por que avaliar a política no plano de mudança da IaC, e não só no template?

??? success "Resposta comentada"

    Porque o plano mostra o efeito real — o que será criado, alterado ou destruído — considerando o estado atual e variáveis; um template aparentemente correto pode gerar uma mudança que viola a baseline.

## Exercício de tomada de decisão

!!! question "Cenário: nível alvo de build para os serviços de pagamento da Aurora"

    A Aurora tem 40 repositórios; três são de serviços de pagamento (estornos, liquidação e tokenização). Hoje os builds rodam em runners permanentes compartilhados, sem proveniência. A plataforma de CI hospedada que a Aurora já contrata gera e assina proveniência; runners isolados por execução têm custo maior. Há quatro pessoas-mês de plataforma neste semestre, e elas pagam **uma** destas frentes:

    - **A:** gerar proveniência nos runners atuais, em todos os repositórios.
    - **B:** levar todos os repositórios para a plataforma hospedada e verificar a proveniência na admissão.
    - **C:** dar runners efêmeros isolados, com a chave de assinatura fora do alcance das etapas do usuário, **só** aos três serviços de pagamento. Os outros 37 continuam como estão até o semestre seguinte.

    Os runners isolados acrescentam 9 minutos a cada build, e os três serviços publicam 20 vezes por semana. Compare **A — Build L1 nos 40 repositórios**, **B — Build L2 nos 40 repositórios** e **C — Build L3 só nos três de pagamento** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma, com o caminho no tempo.

**Objetivos avaliados:** Definir um nível alvo da trilha de build do SLSA e os controles que o sustentam; identificar ameaças ao build.

**Entrega esperada:** Matriz ponderada preenchida, a frente deste semestre com o nível alvo de cada grupo de repositórios no tempo e, para cada nível, a ameaça que ele passa a tratar, em até uma página.

**Critérios de avaliação:**

- A análise distingue proteger o artefato depois do build de proteger o próprio build.
- A proposta diz o que fica sem proteção neste semestre, e por quanto tempo.
- A solução da credencial exposta não é confundida com o nível do SLSA.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Build L1 em todos | B — Build L2 em todos | C — Build L3 nos três de pagamento |
    |:---|:---|:---|:---|:---|
    | Proteção dos serviços de pagamento durante o build | 3 | 1 | 1 | 3 |
    | Proteção do artefato de pagamento depois do build | 3 | 1 | 2 | 3 |
    | Alcance nos demais repositórios | 2 | 2 | 3 | 1 |
    | Prazo e custo | 1 | 3 | 2 | 1 |
    | **Total ponderado** | | **13** | **17** | **21** |

    - **Pesos:** o teste mostrou que um repositório altera o artefato de outro no runner compartilhado, e três serviços movimentam dinheiro (peso 3 para cada proteção); o alcance pesa 2, porque os outros 37 também publicam em produção; prazo e custo pesam 1.
    - **Recomendação: C,** para este semestre. B protege os 40 contra a troca do artefato depois do build, mas não impede o que o teste demonstrou: a adulteração **durante** o build. A é a mais rápida, e a proveniência feita no próprio runner pode ser forjada por quem o compromete.
    - **Entrega de referência:** neste semestre, L3 nos três de pagamento, com verificação na admissão; no seguinte, L2 nos outros 37. O L1 trata o erro de liberação; o L2, a troca do artefato depois do build, desde que a admissão verifique a proveniência; o L3, a adulteração durante o build, por outro projeto ou por quem contribui para o próprio. Nenhum nível trata o administrador da plataforma de build: a Aurora a aceita como raiz de confiança, depois de avaliar o contrato e os relatórios do fornecedor, e restringe a duas pessoas, com registro, a administração da sua conta nela. A credencial exposta foi resolvida à parte, por federação OIDC e papel por ambiente.
    - **O dado a favor da outra opção:** são 3 horas de espera por semana, divididas entre três times, e 37 repositórios sem proveniência por seis meses: em alcance, B ganha com folga. C só se sustenta porque tira os três serviços do runner compartilhado; os outros 37 continuam a poder alterar uns aos outros.
    - **Trade-off aceito e risco residual:** por seis meses, a admissão não tem como recusar uma imagem adulterada dos 37. O residual é tratado com runners recriados a cada semana, com a lista dos repositórios que publicam na internet como primeiros do semestre seguinte e com data para reavaliar. A proveniência não diz nada sobre falhas no código (Aula 08), e o L3 depende de a plataforma de build não ter sido comprometida.
    - **O que mudaria a decisão:** se o pior caso fosse a troca de artefato no registry, e não o build, B venceria; se os três serviços já não dividissem runner com ninguém, o ganho de C cairia; se a plataforma contratada não oferecesse isolamento entre execuções, C exigiria outra plataforma, e as quatro pessoas-mês não bastariam.

    **Erros comuns:**

    - Gerar proveniência e nunca verificá-la na admissão.
    - Escolher o nível pelo nome, sem dizer qual ameaça cada um trata.
    - Entender a proveniência como prova de que o código não tem falhas.
    - Dizer que o L3 protege contra qualquer *insider*, sem separar quem usa a plataforma de quem a administra.

## Pontos-chave

- A cadeia é atacada na fonte, nas dependências, no build e na distribuição.
- SLSA 1.2: trilhas de build e de fonte; na de build, L1 proveniência, L2 assinada e hospedada, L3 endurecida.
- SP 800-204D: sem estação de desenvolvedor no build, atestações assinadas, separação de funções, dependências avaliadas, GitOps.
- Pipeline com identidade federada e política de confiança no formato certo.
- IaC é código de produção: revisão, análise, política no plano e aplicação só pelo pipeline.

## Referências

### Fundamentação principal

- NIST. *SP 800-204D — Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines*. Fevereiro de 2024. *(PDF lido em 2026-11-04: Sec. 2.1, 3.1.1, 5.1.1, 5.1.2, 5.1.4 e 5.2.1.)*
- OpenSSF. *SLSA specification v1.2* — tracks e *Build track basics*. *(Lidos em 2026-11-04; níveis da trilha de build reconferidos na v1.2 em 2026-12-17: v1.2 como versão atual, trilhas Build e Source, níveis L0 a L3 da trilha de build e L3 indicado para a maioria das versões; *Verifying artifacts* e *Threats and mitigations*, ameaça E, consultadas na mesma data.)*
- NIST. *SP 800-218 — SSDF Version 1.1*. *(PDF lido em 2026-11-04: PS.1 a PS.3, PW.4.)*
- GitHub. *OpenID Connect reference — GitHub Actions*. *(Lido em 2026-11-04.)*
- AWS. *Create a role for OpenID Connect federation*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SR-3, SR-4, SR-11, SA-10, CM-3, SI-7, SI-7(15), CM-14 e IA-5(7) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 2 e 16.

### Leitura complementar

- CISA, NSA, FBI e agências parceiras. *2026 Minimum Elements for a Software Bill of Materials*.
- NIST. *SP 800-190 — Application Container Security Guide*.

### Aplicação prática

- Desenhe o caminho de uma mudança do commit à produção num serviço que você conhece e marque, em cada etapa, a ameaça, o controle atual e o que faltaria para o Build L2.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
