---
id: M12-L08
title: "Aula 08 — SAST, DAST, SCA, secrets scanning e SBOM na arquitetura"
public_title: "Módulo 12 — Aula 08 — SAST, DAST, SCA, secrets scanning e SBOM na arquitetura"
description: Onde cada técnica de verificação de aplicações entra no ciclo — análise estática, dinâmica, de composição, de segredos, de IaC e de imagens —, o que cada uma encontra e não encontra, como consolidar e priorizar os achados, e como gerar e usar SBOMs conforme os elementos mínimos publicados pela CISA e parceiras em 2026.
domain: application-security
tier: professional
status: published
prerequisites: [M12-L01, M12-L07]
objectives:
  - Posicionar SAST, SCA, secrets scanning, análise de IaC e de imagens e DAST no ciclo de desenvolvimento.
  - Explicar o que cada técnica encontra e o que não encontra.
  - Definir critérios de bloqueio e de triagem que reduzam ruído sem esconder risco.
  - Gerar, guardar e usar SBOMs como inventário de componentes.
minutes: 60
sources: [NIST-SP800-218, NIST-SP800-204D, CISA-SBOM-2026, GITHUB-PUSH-PROTECTION, NIST-SP800-190, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [OWASP-ASVS-5, SLSA-1-2]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 08 — SAST, DAST, SCA, secrets scanning e SBOM na arquitetura { #sast-dast-sca-secrets-scanning-e-sbom-na-arquitetura }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M12-L08</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Nenhuma ferramenta de verificação encontra tudo. A **análise estática** (SAST) lê o código e encontra padrões inseguros antes da execução; a **análise de composição** (SCA) encontra componentes de terceiros com vulnerabilidades e licenças; o **secrets scanning** encontra credenciais no código; a análise de **IaC** e de **imagens** encontra configurações inseguras; a **análise dinâmica** (DAST) testa a aplicação em execução. Falhas de lógica e de autorização escapam a quase todas — por isso os testes de autorização da Aula 03 e a revisão por risco da Aula 01. O arquiteto decide onde cada técnica roda, o que bloqueia e como os achados viram um único fluxo de tratamento. O **SBOM** é o inventário de componentes que torna possível responder, numa nova vulnerabilidade, "onde usamos isso?".

**Pré-requisitos:** [Secure SDLC e DevSecOps](01-secure-sdlc-devsecops.md) e [CI/CD, IaC e software supply chain](07-cicd-iac-supply-chain.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Posicionar SAST, SCA, secrets scanning, análise de IaC e de imagens e DAST no ciclo de desenvolvimento.
- Explicar o que cada técnica encontra e o que não encontra.
- Definir critérios de bloqueio e de triagem que reduzam ruído sem esconder risco.
- Gerar, guardar e usar SBOMs como inventário de componentes.

## Conceito

### Técnicas e seus limites

| Técnica | Encontra | Não encontra | Onde roda melhor |
|:---|:---|:---|:---|
| **SAST** | Padrões inseguros no código — injeção, uso inseguro de criptografia, fluxos de dados contaminados | Falhas que dependem de configuração ou do ambiente; boa parte das falhas de lógica e de autorização | IDE, pull request, build |
| **SCA** | Componentes de terceiros com vulnerabilidades conhecidas e licenças | Vulnerabilidades desconhecidas; se o código vulnerável é de fato alcançável, salvo análise de alcançabilidade | Pull request, build, continuamente |
| **Secrets scanning** | Credenciais no código e no histórico | Segredos fora dos padrões reconhecidos | Antes do push, pull request, histórico |
| **IaC e imagens** | Configurações inseguras em templates e imagens; pacotes vulneráveis nas imagens | O efeito do plano real de mudança (Aula 07) | Pull request, build, registry |
| **DAST** | Falhas observáveis na aplicação em execução — cabeçalhos, injeções refletidas, configuração do servidor | O que não está exposto ao teste; regras de negócio | Homologação, continuamente em produção com cuidado |

O SSDF pede as duas formas de verificação: **revisar ou analisar o código legível** (PW.7) e **testar o executável** (PW.8). Uma não substitui a outra.

### Segredos: prevenir é melhor que encontrar

Um segredo que chega ao repositório já precisa ser **revogado**, porque pode ter sido copiado. O NIST SP 800-204D coloca a ausência de segredos entre as verificações dos commits seguros (*Secure Code Commits*, Sec. 5.1.4). Plataformas oferecem bloqueio antes do push: no GitHub, a *push protection* bloqueia envios que contêm segredos reconhecidos antes que cheguem ao repositório; no nível do repositório, depende do GitHub Secret Protection e vem desabilitada; quem tem permissão de escrita pode contornar o bloqueio informando o motivo, e cada contorno gera alerta e registro de auditoria — o que permite revisar e restringir quem contorna.

### SBOM

Um **SBOM** (*Software Bill of Materials*) é a lista dos componentes de um software e das relações entre eles. Em julho de 2026, a CISA, a NSA, o FBI e 15 agências de outros países publicaram em conjunto a versão 2.1 dos **elementos mínimos**, que substitui a lista da NTIA de 2021. São 17 campos, em dois grupos:

| Metadados do SBOM | Dados de cada componente |
|:---|:---|
| Autor do SBOM | Produtor |
| Assinatura do autor (novo) | Nome |
| Nome do formato de dados (novo) | Versão |
| Versão do formato de dados (novo) | Identificadores, como CPE e PURL |
| Contexto de geração (novo) | Licença (nova) |
| Data e hora | Valor do hash (novo) |
| Nome da ferramenta (novo) | Algoritmo do hash (novo) |
| Versão da ferramenta (nova) | Relação de dependência |
| Versão do SBOM (nova) | |

O documento também define seis práticas. Três mudam o desenho do processo:

- **Cobertura:** todos os componentes, inclusive as dependências transitivas, sem profundidade mínima. Quem recebe o SBOM deve poder concluir que não é afetado quando o componente vulnerável não está na lista. Isso só vale se o SBOM for do **mesmo artefato e versão** em uso, com dependências transitivas, identificadores que permitam a busca e as lacunas marcadas como desconhecidas. Um SBOM incompleto não prova ausência.
- **Informação ausente:** o autor diz se não conhece o dado ou se decidiu não informá-lo. Campo vazio não serve.
- **Frequência:** cada versão ou atualização tem o seu SBOM; erro corrigido gera SBOM revisado.

**Mínimo não quer dizer obrigatório.** O próprio texto diz que os elementos mínimos não criam exigências novas. Separe quatro níveis antes de pôr o SBOM num contrato ou num portão:

| Nível | O que é | Exemplos |
|:---|:---|:---|
| **Obrigatório** | Só o que uma lei, um regulador ou um contrato exigir. O documento não obriga ninguém | Cláusula com o fornecedor (Aula 02) |
| **Mínimo esperado** | A linha de base comum: os 17 campos e as seis práticas, escritos como "deveria" | Hash de cada componente; dependências transitivas; dizer o que é desconhecido |
| **Recomendado dentro do campo** | Como preencher bem o que já é mínimo | Nomes sem siglas; todos os identificadores que existirem; algoritmo de hash aprovado por autoridade, como o NIST |
| **Fora do mínimo** | O que o texto deixa para outro lugar | Elementos extras para IA e SaaS; informação de vulnerabilidade, como o VEX; guarda e gestão dos dados |

Um requisito interno pode exigir todos os 17 campos, mas a obrigação vem da organização, e não da CISA. SPDX e CycloneDX são os dois formatos mais usados, segundo o documento.

Dois limites importam: o SP 800-204D lembra que SBOMs **sozinhos** não servem para gestão de vulnerabilidades — eles dizem o que existe, não o que está vulnerável e explorável; e um SBOM só é útil se for gerado para **cada artefato**, guardado junto com a proveniência e consultável quando surge uma vulnerabilidade nova.

## Fundamentos técnicos

### Onde cada verificação entra

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l08-verification-points.mmd"
```

<figcaption>Figura 1 — Verificações por ponto do ciclo: segredos antes do push; SAST, SCA e análise de IaC no pull request; análise de imagem, geração do SBOM e proveniência no build; DAST e testes de autorização em homologação; monitoração contínua de componentes em produção, a partir dos SBOMs; todos os achados convergem para um fluxo único de triagem e tratamento.</figcaption>
</figure>

### Critérios que reduzem ruído sem esconder risco

O maior problema dessas ferramentas não é falta de achados: é excesso. O critério (Aula 01) separa o que bloqueia do que vira tarefa:

| Achado | Tratamento sugerido |
|:---|:---|
| Segredo detectado | Bloqueia; revogação obrigatória se chegou ao repositório |
| Vulnerabilidade crítica em componente alcançável ou em lista de exploração conhecida | Bloqueia a liberação |
| SAST de severidade alta em **código novo** | Bloqueia o pull request |
| SAST em código legado | Vira dívida com prazo, sem bloquear cada mudança |
| Configuração insegura de IaC que viola a baseline | Bloqueia |
| Demais achados | Tarefa com prazo por severidade, no fluxo único |

Três práticas reduzem o ruído: **deduplicar** o mesmo achado vindo de várias ferramentas; **contextualizar** com alcançabilidade e exposição; e **medir** falsos positivos por regra, desligando ou ajustando as que só geram ruído. A priorização com contexto de exploração e de negócio é tema do Módulo 14 — Aula 05.

### SBOM no fluxo

1. **Gerar no build**, a partir do artefato final (inclusive a imagem), não só do manifesto de dependências.
2. **Guardar com a proveniência** e o identificador do artefato.
3. **Consultar** quando uma vulnerabilidade nova surge: quais artefatos em produção contêm o componente afetado.
4. **Pedir aos fornecedores** SBOMs do software adquirido, como parte do contrato (Aula 02).

## Exemplo empresarial

!!! example "Lumen Saúde — 40 mil achados e nenhuma correção"

    A Lumen ligou SAST, SCA e DAST em todos os repositórios de uma vez. Em dois meses, o painel acumulou 40 mil achados; os times pararam de olhar.

    O que a investigação mostrou:

    - **Repetição:** o mesmo componente vulnerável aparecia em até três ferramentas. Já decidido: um fluxo único, com todos os achados num backlog, deduplicados e com dono por serviço.
    - **Idade:** 70% dos achados de SAST estavam em código sem alteração havia mais de um ano.
    - **Segredos:** onze credenciais válidas estavam no histórico dos repositórios.
    - **SBOM, já decidido:** gerado a cada build de imagem e guardado com a proveniência; numa vulnerabilidade amplamente explorada, o time respondeu em uma hora quais serviços usavam o componente.
    - **Em aberto:** o que o pipeline bloqueia, o que vira tarefa e o que fazer com o legado é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Escolha de ferramentas | Uma ferramenta "de segurança" | Técnicas complementares, cada uma no ponto certo |
| Bloqueio | Tudo de severidade alta, ou nada | Critério por classe de achado, com código novo e legado tratados de forma diferente |
| Segredos | Encontrados no repositório | Bloqueados antes do push; contornos revisados |
| Achados | Um painel por ferramenta | Fluxo único, deduplicado, com dono e prazo |
| SBOM | Gerado para atender a um pedido | Gerado a cada build, guardado com a proveniência e consultado |
| Lógica e autorização | "Os scanners cobrem" | Testes de autorização e revisão por risco |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo nas verificações de aplicação | Referência |
|:---|:---|:---|
| Análise estática | Código verificado antes da execução | SP 800-53: SA-11(1) (Static Code Analysis) |
| Análise dinâmica | Aplicação testada em execução | SP 800-53: SA-11(8) (Dynamic Code Analysis) |
| Análise automatizada de vulnerabilidades | Componentes e imagens verificados de forma automatizada | SP 800-53: SA-15(7) (Automated Vulnerability Analysis); RA-5 (Vulnerability Monitoring and Scanning) |
| Sem autenticadores embutidos | Segredos fora do código | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Inventário de componentes | SBOM por artefato | SP 800-53: CM-8 (System Component Inventory) |
| Correção de falhas | Achados tratados com prazo | SP 800-53: SI-2 (Flaw Remediation) |
| Software, vulnerabilidades e aplicação | Inventário de software, gestão contínua de vulnerabilidades e desenvolvimento seguro | CIS v8.1: Controles 2 (Inventory and Control of Software Assets), 7 (Continuous Vulnerability Management) e 16 (Application Software Security) |
| SBOM | Elementos mínimos | CISA e parceiras, *2026 Minimum Elements for a SBOM* |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a dificuldade costuma ser o legado sem pipeline; comece por SCA e segredos no repositório e DAST no ambiente de homologação.
- **Cloud:** a análise de IaC e de imagens ganha peso; os achados de postura da nuvem (Módulo 11 — Aula 06) devem convergir para o mesmo fluxo.
- **Software de terceiros:** SBOM e relatório de verificação no contrato; DAST na aceitação.

## Como especificar e implementar

- "Segredos são bloqueados antes do push; contornos são revisados e segredos expostos são revogados."
- "SAST, SCA e análise de IaC rodam em todo pull request; o critério bloqueia segredos, vulnerabilidade crítica alcançável, SAST alto em código novo e violação da baseline."
- "Cada build gera o SBOM do artefato final, guardado com a proveniência."
- "Todos os achados convergem para um fluxo único, deduplicado, com dono, prazo por severidade e medição de falsos positivos por regra."
- "Aplicações expostas passam por DAST e por testes de autorização antes da produção."

## Trade-offs, limitações e antipadrões

- **Trade-off:** mais ferramentas cobrem mais classes de falha, mas multiplicam o ruído; sem deduplicação e critério, a cobertura vira abandono.
- **Limitação:** nenhuma das técnicas encontra de forma confiável falhas de autorização e de lógica de negócio.
- **Antipadrão — ligar tudo e bloquear tudo** no primeiro dia.
- **Antipadrão — SBOM gerado só do manifesto**, sem refletir o artefato que roda.
- **Antipadrão — contorno de bloqueio de segredo sem revisão.**

## Como validar

- Tentar enviar um segredo de teste: deve ser bloqueado antes do push.
- Introduzir num pull request uma dependência com vulnerabilidade crítica conhecida: deve bloquear.
- Para um componente qualquer, consultar quais artefatos em produção o contêm, a partir dos SBOMs.
- Amostrar contornos de bloqueio do último mês: todos revisados?
- Medir a taxa de falsos positivos das dez regras mais ruidosas.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Segredos bloqueados antes do push | Teste com segredo fictício bloqueado; contornos com alerta e revisão |
| Critério de bloqueio aplicado | Pull request de teste com dependência crítica bloqueado |
| SBOM por artefato | SBOM de cada artefato em produção, ligado à proveniência |
| Consulta de exposição | Resposta "onde usamos o componente X" em tempo definido |
| Fluxo único | Achados deduplicados, com dono e prazo, num backlog único |

## Como apresentar e justificar

- **Para a diretoria:** "As ferramentas encontravam milhares de problemas e ninguém corrigia. Já sabemos, em uma hora, onde um componente vulnerável está. Pedimos apoio a um critério escrito do que para uma entrega e do que não para."
- **Para os desenvolvedores:** "Se o pipeline bloquear, é porque o critério diz que é grave. O resto aparece como tarefa, sem parar sua entrega."

## Checklist de revisão arquitetural

- [ ] Técnicas complementares, cada uma no ponto certo do ciclo.
- [ ] Critério de bloqueio por classe de achado, com código novo e legado separados.
- [ ] Segredos bloqueados antes do push, com contornos revisados.
- [ ] SBOM por artefato, guardado com a proveniência.
- [ ] Fluxo único de achados, deduplicado, com dono e prazo.
- [ ] Testes de autorização e revisão por risco para o que as ferramentas não veem.

## Questões de compreensão

**1.** Por que um segredo encontrado no repositório precisa ser revogado, mesmo depois de removido do código?

??? success "Resposta comentada"

    Porque pode ter sido copiado de qualquer clone ou do histórico antes da remoção; apagar o arquivo não desfaz a exposição.

**2.** Por que o SP 800-204D diz que SBOMs sozinhos não servem para gestão de vulnerabilidades?

??? success "Resposta comentada"

    Porque um SBOM diz quais componentes existem, não se estão vulneráveis, se o código vulnerável é alcançável nem se há exploração; ele é o inventário que a gestão de vulnerabilidades usa, não a gestão em si.

**3.** Por que tratar SAST em código novo e em código legado de formas diferentes?

??? success "Resposta comentada"

    Para impedir que falhas novas entrem sem paralisar toda mudança por causa de dívida antiga; o legado vira meta de redução com prazo, e o código novo é bloqueado.

## Exercício de tomada de decisão

!!! question "Cenário: critério de bloqueio do pipeline da Lumen"

    Depois dos 40 mil achados, a Lumen precisa decidir o que o pipeline bloqueia nos 60 repositórios. Cada repositório publica uma vez por semana. Depois da deduplicação, uma semana típica traz 360 achados altos ou críticos: 250 em código legado, 80 em dependências cujo trecho vulnerável não é alcançável e 30 em código novo ou alcançáveis. Há dois analistas de segurança, com 20 horas por semana cada um para triagem; todo bloqueio passa por um analista, que descarta falso positivo ou decide a exceção, em 30 minutos. Acompanhar metas por serviço, sem bloqueio, tomaria 25 horas por semana dos dois. Nos últimos seis meses, um dos três incidentes da Lumen veio de um achado alto em código legado, que B não bloquearia. Compare **A — bloquear todo achado alto ou crítico, de qualquer ferramenta, com pedido de exceção**, **B — bloquear só o que é novo ou alcançável, e tratar o resto como tarefa com prazo** e **C — não bloquear nada e tratar os achados por metas trimestrais no painel** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Definir critérios de bloqueio e de triagem que reduzam ruído sem esconder risco; explicar o que cada técnica encontra.

**Entrega esperada:** Matriz ponderada preenchida, o destino de cada classe de achado na opção escolhida, com dono e prazo, e o que acontece com o código legado, em até uma página.

**Critérios de avaliação:**

- Cada classe de achado tem destino, dono e prazo.
- A proposta diz o que acontece com o código legado, e em que condição isso muda.
- A conta mostra quantas horas por semana cada opção pede aos dois analistas e compara com as 40 disponíveis.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Bloquear tudo alto | B — Critério por classe | C — Só painel |
    |:---|:---|:---|:---|:---|
    | Impedir falhas graves em produção, novas e antigas | 3 | 3 | 2 | 1 |
    | Continuidade das entregas | 2 | 1 | 2 | 3 |
    | Carga para dois analistas | 2 | 1 | 3 | 2 |
    | Adesão dos times ao processo | 1 | 1 | 2 | 3 |
    | **Total ponderado** | | **14** | **18** | **16** |

    - **Pesos:** impedir falhas graves é o objetivo (peso 3); continuidade das entregas e carga da segurança pesam 2; a adesão pesa 1, porque decorre dos outros.
    - **Recomendação: B.** A barra mais, inclusive o legado que causou um dos três incidentes, e C atrapalha menos as entregas. B perde nos dois e vence porque é a que menos pesa nos dois analistas e ainda barra o que é novo e alcançável. A gera pedidos de exceção que ninguém consegue avaliar, e a exceção vira carimbo. C depende de os times cumprirem metas, e foi sem metas que os 40 mil achados se acumularam.
    - **Entrega de referência:** bloqueiam — segredo, vulnerabilidade crítica alcançável ou com exploração conhecida, SAST alto em código novo e violação da baseline de IaC; viram tarefa com prazo, com o time do serviço como dono — os demais achados altos e médios; só informam — os baixos. Legado — dívida por serviço, com meta trimestral, que volta a bloquear quando surge exploração conhecida.
    - **Conta de capacidade:** em **A**, os 360 achados geram bloqueio ou exceção: 360 × 0,5 h = **180 h** por semana, para **40 h** disponíveis. Em **B**, só os 30 chegam aos analistas: **15 h**, com folga para revisar o critério. Em **C**, ninguém é bloqueado, e a triagem vira acompanhamento de metas: **25 h** por semana, que também cabem, mas sem garantia de que o achado grave seja visto a tempo.
    - **O dado a favor da outra opção:** A teria barrado esse caso, ao preço de 180 horas por semana que não existem. B o trata de outro modo: o legado volta a bloquear quando surge exploração conhecida, e a meta trimestral começa pelos serviços expostos. Se o próximo incidente vier do legado outra vez, o critério é revisto.
    - **Trade-off aceito e risco residual:** vulnerabilidades altas em código legado e achados não alcançáveis continuam em produção até a correção planejada. O residual é tratado com metas trimestrais de redução por serviço, reavaliação quando surgir exploração conhecida e revisão do critério a cada trimestre com os dados de falsos positivos.
    - **O que mudaria a decisão:** um serviço novo, sem legado, pode adotar A desde o início; uma exigência contratual de zero vulnerabilidades altas conhecidas funcionaria como filtro para o serviço afetado.

    **Erros comuns:**

    - Bloquear pela severidade da ferramenta, sem olhar se a falha é alcançável.
    - Mandar tudo ao painel e chamar isso de gestão.
    - Não dizer quando o critério é revisto nem o que faz um achado antigo subir de prioridade.

## Pontos-chave

- Cada técnica encontra uma classe de falha; nenhuma encontra lógica e autorização de forma confiável.
- Segredos: bloquear antes do push e revogar o que vazou.
- Critério por classe de achado, com código novo e legado tratados de forma diferente.
- Fluxo único, deduplicado e contextualizado, com dono e prazo.
- SBOM por artefato, com a proveniência — inventário, não gestão de vulnerabilidades.

<!-- next-steps:start -->

!!! tip "Próximos passos"

    Você concluiu a última aula do **Módulo 12** — [voltar ao módulo](index.md).

    Em seguida: [Módulo 13 — Data Security Architecture](../../modules/13-data-security/index.md).

<!-- next-steps:end -->

## Referências

### Fundamentação principal

- NIST. *SP 800-218 — SSDF Version 1.1*. *(PDF lido em 2026-11-04: PW.7, PW.8 e RV.1.)*
- NIST. *SP 800-204D*. *(PDF lido em 2026-11-04: Sec. 2.1 e 5.1.4.)*
- CISA, NSA, FBI e 15 agências parceiras (entre elas ASD’s ACSC, BSI, ANSSI e CERT-In). *2026 Minimum Elements for a Software Bill of Materials (SBOM)*. Versão 2.1, 29/07/2026. <https://www.cisa.gov/sites/default/files/2026-07/2026_cisa_sbom_minimum_elements_508c.pdf>. *(PDF conjunto lido em 2026-12-16 e 2026-12-17: p. 4, 7, 8, 12 a 14 e 19; texto completo conferido na publicação da coautora ASD’s ACSC.)*
- GitHub. *About push protection*. *(Lido em 2026-11-04.)*
- NIST. *SP 800-190 — Application Container Security Guide*. *(Sec. 4.1 lida em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SA-11(1), SA-11(8), SA-15(7), RA-5, IA-5(7), CM-8 e SI-2 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 2, 7 e 16.

### Leitura complementar

- OWASP. *Application Security Verification Standard 5.0*.
- OpenSSF. *SLSA specification v1.2*.

### Aplicação prática

- Liste as ferramentas de verificação de um time que você conhece, o ponto do ciclo em que cada uma roda e o critério de bloqueio atual; reescreva o critério por classe de achado.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
