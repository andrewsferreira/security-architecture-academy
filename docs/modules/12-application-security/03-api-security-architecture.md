---
id: M12-L03
title: "Aula 03 — Arquitetura de API Security"
public_title: "Módulo 12 — Aula 03 — Arquitetura de API Security"
description: Como proteger APIs por arquitetura — os riscos do OWASP API Security Top 10 2023, o que cabe à borda, ao gateway e ao serviço, autorização em nível de objeto, de propriedade e de função, consumo de recursos e fluxos de negócio sensíveis, inventário e ciclo de vida de APIs, e consumo seguro de APIs de terceiros.
domain: application-security
tier: professional
status: published
prerequisites: [M12-L02, M06-L02, M05-L02]
objectives:
  - Relacionar os riscos do OWASP API Security Top 10 2023 a camadas e controles da arquitetura.
  - Decidir o que a borda, o gateway e o serviço devem impor.
  - Projetar autorização em nível de objeto, de propriedade e de função.
  - Manter inventário e ciclo de vida das APIs, inclusive versões antigas e APIs de terceiros.
minutes: 75
sources: [OWASP-API-TOP10-2023, OWASP-ASVS-5, NIST-SP800-204, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [RFC-9700, NIST-SP800-162]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 03 — Arquitetura de API Security { #arquitetura-de-api-security }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M12-L03</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    APIs expõem diretamente objetos e operações de negócio, e as falhas mais frequentes não são técnicas de rede: são de **autorização** — um usuário autenticado que lê o objeto de outro, altera um campo que não devia ou chama uma função administrativa. O **OWASP API Security Top 10 2023** organiza esses riscos. A arquitetura distribui as defesas em camadas: a **borda** filtra e absorve volume, o **gateway** autentica, limita e valida contratos, e o **serviço** decide a autorização que depende do dado — porque só ele sabe a quem o objeto pertence. Inventário e ciclo de vida fecham o desenho: uma API esquecida é uma API sem dono.

**Pré-requisitos:** [OWASP ASVS como especificação de requisitos](02-owasp-asvs-requirements.md), [Modelos de autorização](../06-iam/02-authorization-models.md) e [Perímetro e inspeção](../05-network-security/02-perimeter-inspection.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Relacionar os riscos do OWASP API Security Top 10 2023 a camadas e controles da arquitetura.
- Decidir o que a borda, o gateway e o serviço devem impor.
- Projetar autorização em nível de objeto, de propriedade e de função.
- Manter inventário e ciclo de vida das APIs, inclusive versões antigas e APIs de terceiros.

## Conceito

### OWASP API Security Top 10 — 2023

| ID | Risco | Em uma frase |
|:---|:---|:---|
| API1:2023 | Broken Object Level Authorization | O chamador acessa um objeto que não é dele trocando o identificador |
| API2:2023 | Broken Authentication | Mecanismos de autenticação falhos permitem assumir identidades |
| API3:2023 | Broken Object Property Level Authorization | O chamador lê ou altera propriedades do objeto que não deveria (exposição excessiva, *mass assignment*) |
| API4:2023 | Unrestricted Resource Consumption | Sem limites, chamadas esgotam recursos ou geram custo |
| API5:2023 | Broken Function Level Authorization | O chamador executa funções de outro papel, como as administrativas |
| API6:2023 | Unrestricted Access to Sensitive Business Flows | Um fluxo legítimo é abusado em escala — compra automatizada, criação massiva de contas |
| API7:2023 | Server Side Request Forgery | A API busca uma URL fornecida pelo chamador e alcança destinos internos |
| API8:2023 | Security Misconfiguration | Configurações inseguras em qualquer camada |
| API9:2023 | Improper Inventory Management | Versões antigas, ambientes e endpoints sem inventário nem dono |
| API10:2023 | Unsafe Consumption of APIs | Dados de APIs de terceiros tratados como confiáveis |

Três dos dez riscos são de autorização (API1, API3 e API5). Para o API1, a OWASP recomenda um mecanismo de autorização baseado nas políticas e na hierarquia de usuários, usado para verificar se o usuário pode executar a ação solicitada **no registro**, identificadores aleatórios e imprevisíveis como reforço, e testes que avaliem a autorização — sem liberar mudanças que façam esses testes falharem.

### Onde cada defesa mora

| Camada | Impõe | Não consegue impor |
|:---|:---|:---|
| **Borda** (CDN, WAF, proteção contra DDoS) | Volume, filtros genéricos, bloqueio por reputação, TLS | Regras que dependem de quem é o chamador e de quem é o objeto |
| **Gateway de API** | Autenticação e validação de token (Aula 04), cotas e limites por cliente, validação do contrato (esquema), roteamento só para endpoints publicados, registro | Autorização em nível de objeto, que depende do dono do dado |
| **Serviço** | Autorização de objeto, de propriedade e de função; regras de negócio; validação semântica | Absorver volume de ataque |

O ponto central da arquitetura: **o gateway não substitui a autorização do serviço**. Ele sabe que o token é válido e que o lojista 42 está chamando; só o serviço sabe se a transação 9001 pertence ao lojista 42.

**Identificar o lojista não é autorizar o objeto.** Em `GET /lojistas/42/transacoes/9001`, com o token do lojista 42, o caminho e o token coincidem, e a transação ainda pode ser do lojista 77. A OWASP avisa que comparar o identificador da sessão com o do parâmetro resolve só uma parte pequena dos casos. A autorização fecha de uma destas formas:

- **A seleção já traz o dono:** o serviço busca o objeto pelo identificador **e** pelo lojista do token, na mesma consulta. Sem linha, a resposta é a mesma de objeto inexistente.
- **A relação é conferida:** o serviço lê o dono do objeto, ou a relação que dá acesso, e decide antes de responder ou alterar.

## Fundamentos técnicos

### A arquitetura de referência

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l03-api-layers.mmd"
```

<figcaption>Figura 1 — Camadas de defesa de uma API: borda com WAF e proteção de volume; gateway com validação de token, cotas, validação de esquema e só os endpoints do inventário; serviço com autorização de objeto, propriedade e função apoiada por uma política central; chamadas de saída por egress controlado; inventário e registro alimentando o SIEM.</figcaption>
</figure>

### Autorização em três níveis

- **Função (API5):** o papel do chamador permite a operação? Decidida por política, de preferência fora do código de cada endpoint, com negação por padrão para rotas administrativas.
- **Objeto (API1):** o objeto pertence ao chamador, ou o chamador tem relação que lhe dê acesso? A decisão precisa do dado — dono, tenant, compartilhamento — e acontece no serviço, em toda leitura e escrita, inclusive em listagens e buscas.
- **Propriedade (API3):** quais campos o chamador pode ler e quais pode alterar? A resposta é montada a partir de uma lista explícita do que cada papel pode ver; a entrada aceita só os campos que o papel pode alterar — nunca o objeto inteiro vindo do cliente.

Uma **política central** (por exemplo, um serviço ou biblioteca de decisão, no modelo PDP/PEP do Módulo 7) evita que cada time reimplemente a regra; o serviço continua sendo o ponto de imposição, porque é ele que tem o objeto em mãos.

### Consumo de recursos e fluxos sensíveis

- **API4:** limites por cliente e por operação no gateway (taxa, tamanho de requisição, paginação máxima), tempo máximo de execução e limites de custo nos serviços que chamam provedores pagos.
- **API6:** fluxos como cadastro, compra, emissão de cupom ou estorno precisam de controles de negócio além do limite técnico — detecção de automação, verificação adicional em padrões suspeitos, limites por conta e por instrumento de pagamento. O ponto de partida é listar os fluxos que, abusados em escala, causam dano.

### Saídas, terceiros e SSRF

- **API7:** quando a API busca URLs fornecidas pelo chamador (*webhooks*, importação), as chamadas saem por um **egress controlado**, com lista de destinos permitidos e bloqueio de endereços internos e de metadados de nuvem.
- **API10:** respostas de APIs de terceiros são entrada não confiável: validação de esquema, limites de tamanho e de tempo, TLS verificado e tratamento de redirecionamentos.

### Inventário e ciclo de vida (API9)

- Toda API publicada tem **contrato** (por exemplo, OpenAPI), **dono**, **classificação** dos dados e **ambiente**.
- O gateway só roteia o que está no inventário; endpoints não publicados não são alcançáveis.
- Versões antigas têm data de **desativação**; ambientes de teste não usam dados de produção nem ficam expostos sem controle.
- Descoberta contínua compara o tráfego observado com o inventário para achar APIs que ninguém registrou.

## Exemplo empresarial

!!! example "Aurora Pagamentos — acesso cruzado entre lojistas"

    Um lojista da Aurora descobriu que, trocando o identificador de uma transação na chamada `GET /transacoes/{id}`, via transações de outros lojistas. O gateway validava o token e aplicava cotas; o serviço confiava que "quem passou pelo gateway está autorizado".

    O que a investigação mostrou:

    - **Alcance:** 40 endpoints recebem identificador de objeto; em 26 deles, o lojista não aparece na requisição.
    - **Dado demais:** as respostas traziam o número completo do cartão e campos aninhados de outros lojistas. Já decidido: modelos de resposta por papel.
    - **Inventário:** havia uma versão `v1` da mesma API, ainda publicada e sem dono; foi desativada em 30 dias, com aviso aos lojistas.
    - **Registro:** nenhum acesso indevido tinha gerado alerta. Já decidido: cada acesso negado vai ao SIEM com o lojista, o objeto e a rota.
    - **Em aberto:** em que camada impor a verificação de propriedade, e como provar que ela funciona, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Autorização | "Passou pelo gateway, está autorizado" | Função, objeto e propriedade decididos no serviço, com política central |
| Respostas | Objeto inteiro serializado | Modelos de resposta por papel |
| Entrada | Objeto do cliente aplicado ao banco | Lista de campos alteráveis por papel |
| Limites | Só proteção de volume na borda | Cotas por cliente e controles de fluxo de negócio |
| Inventário | Documentação desatualizada | Contrato, dono e classificação; gateway só roteia o inventariado |
| Terceiros | Resposta tratada como confiável | Validação de esquema, limites e egress controlado |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na arquitetura de APIs | Referência |
|:---|:---|:---|
| Imposição de acesso | Autorização de função, objeto e propriedade em toda chamada | SP 800-53: AC-3 (Access Enforcement) |
| Menor privilégio | Papéis e escopos mínimos por cliente da API | SP 800-53: AC-6 (Least Privilege) |
| Validação de entrada | Contrato e validação semântica no gateway e no serviço | SP 800-53: SI-10 (Information Input Validation) |
| Proteção contra negação de serviço | Cotas, limites de tamanho e de tempo | SP 800-53: SC-5 (Denial-of-service Protection) |
| Inventário de componentes | APIs, versões e ambientes inventariados com dono | SP 800-53: CM-8 (System Component Inventory) |
| Controle de fluxos | Egress controlado para chamadas de saída | SP 800-53: AC-4 (Information Flow Enforcement) |
| Registro | Acessos e negações registrados com identidade e objeto | SP 800-53: AU-12 (Audit Record Generation) |
| Segurança de aplicação e inventário | Desenvolvimento seguro e inventário de software | CIS v8.1: Controles 2 (Inventory and Control of Software Assets) e 16 (Application Software Security) |
| Riscos de API | Riscos de referência para modelagem e testes | OWASP API Security Top 10 2023 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o gateway costuma ser um produto ou proxy na DMZ; o desafio é o inventário de APIs internas antigas.
- **Cloud:** gateways gerenciados integram autenticação, cotas e registro; a autorização de objeto continua no serviço.
- **Híbrido:** APIs que expõem sistemas do datacenter atrás de um gateway na nuvem precisam de caminho privado e identidade entre ambientes (Módulo 11 — Aula 09).

## Como especificar e implementar

- "Toda API publicada tem contrato, dono, classificação e data de desativação para versões antigas; o gateway só roteia endpoints inventariados."
- "A autorização de objeto e de propriedade é verificada no serviço em toda leitura e escrita, com política comum e testes automatizados de acesso cruzado."
- "Respostas usam modelos por papel; entradas aceitam só os campos alteráveis pelo papel."
- "Cotas e limites são definidos por cliente e por operação; fluxos de negócio sensíveis têm controles específicos contra abuso."
- "Chamadas de saída para URLs externas passam por egress controlado com lista de destinos."

## Trade-offs, limitações e antipadrões

- **Trade-off:** centralizar a política de autorização reduz erros, mas cria dependência; o serviço precisa decidir com segurança se a política não responder (negar por padrão).
- **Limitação:** o WAF não detecta API1 de forma confiável — a requisição maliciosa é sintaticamente idêntica à legítima.
- **Antipadrão — autorização só no gateway.**
- **Antipadrão — identificadores aleatórios como única proteção** contra acesso cruzado: a imprevisibilidade é reforço, não autorização; sequenciais, sem verificação por objeto, nem isso.
- **Antipadrão — versão antiga "ainda usada por um cliente"**, sem dono nem prazo.

## Como validar

- Executar testes de acesso cruzado com duas identidades em todos os endpoints com identificador de objeto.
- Tentar alterar campos protegidos enviando-os no corpo da requisição.
- Chamar funções administrativas com um token de usuário comum.
- Comparar o tráfego observado no gateway com o inventário.
- Tentar fazer a API buscar endereços internos e de metadados de nuvem.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Acesso cruzado negado | Teste automatizado com duas identidades em todos os endpoints com identificador de objeto |
| Campos protegidos não alteráveis | Tentativa de alteração rejeitada ou ignorada, com registro |
| Funções administrativas restritas | Chamada com papel comum negada |
| Inventário completo | Nenhum endpoint com tráfego fora do inventário; versões antigas com data de desativação |
| Egress controlado | Tentativa de alcançar endereço interno ou de metadados bloqueada |

## Como apresentar e justificar

- **Para a diretoria:** "O problema não era o firewall: um lojista conseguia ver dados de outro porque o sistema não perguntava de quem era a transação. A proposta diz onde essa pergunta passa a ser feita, e como vamos saber se alguém esquecer."
- **Para os desenvolvedores:** "Saber quem está chamando não é saber de quem é o objeto. Em cada endpoint de vocês, digam quem tem essa segunda informação."

## Checklist de revisão arquitetural

- [ ] Autorização de função, objeto e propriedade no serviço.
- [ ] Política comum e testes de acesso cruzado no pipeline.
- [ ] Modelos de resposta e de entrada por papel.
- [ ] Cotas por cliente e controles para fluxos sensíveis.
- [ ] Inventário com contrato, dono e desativação de versões antigas.
- [ ] Egress controlado e validação de respostas de terceiros.

## Questões de compreensão

**1.** Por que o gateway não consegue impor a autorização em nível de objeto?

??? success "Resposta comentada"

    Porque ela depende do dado: quem é o dono do objeto, a que tenant pertence, com quem foi compartilhado. O gateway conhece o chamador e a rota, mas não o objeto; só o serviço que o carrega pode decidir.

**2.** Qual a diferença entre API1 e API3?

??? success "Resposta comentada"

    API1 é o acesso a um objeto que não pertence ao chamador; API3 é o acesso indevido a propriedades de um objeto que o chamador pode acessar — ler campos que não deveria ou alterar campos protegidos.

**3.** Por que uma versão antiga de API é um risco mesmo sem vulnerabilidade conhecida?

??? success "Resposta comentada"

    Porque fica fora do ciclo de correções e de testes, muitas vezes sem dono e com controles mais antigos; uma correção aplicada à versão atual não chega a ela (API9).

## Exercício de tomada de decisão

!!! question "Cenário: onde impor a autorização de objeto na Aurora"

    Depois do incidente de acesso cruzado, a Aurora discute onde impor a autorização de objeto nos 40 endpoints da API de lojistas, mantidos por doze times. Em 26 deles, como `GET /transacoes/{id}`, a requisição não traz o lojista; nos outros 14, como `GET /lojistas/{lojista}/repasses/{id}`, traz o lojista e o objeto. No gateway, a regra simples, que só compara o lojista, ficaria pronta em duas semanas, e a consulta ao dono do objeto, em dois meses; nos serviços, a estimativa é de três meses. Compare **A — detecção de varredura de identificadores no WAF, que já está contratado**, **B — verificação no gateway, que compara o lojista do token com o da requisição e pergunta ao serviço de quem é o objeto, num só ponto para os doze times** e **C — verificação em cada serviço, com uma biblioteca comum aos doze times** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Decidir o que a borda, o gateway e o serviço devem impor; projetar a autorização em nível de objeto.

**Entrega esperada:** Matriz ponderada preenchida, a divisão de responsabilidades entre WAF, gateway e serviço e a descrição de um teste de acesso cruzado, em até uma página.

**Critérios de avaliação:**

- A análise trata os endpoints que recebem só o identificador do recurso, sem o lojista.
- A proposta mostra como cada controle descobre a quem o objeto pertence, inclusive em listagens e em chamadas entre serviços.
- O teste usa dois lojistas e falha quando um lê ou altera o recurso do outro, inclusive com um caminho em que o lojista informado está certo.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Regras de WAF | B — Regras no gateway | C — Serviço com biblioteca e testes |
    |:---|:---|:---|:---|:---|
    | Eficácia contra acesso cruzado | 3 | 1 | 2 | 3 |
    | Cobertura de endpoints sem o lojista na URL | 2 | 1 | 2 | 3 |
    | Esforço de implantação | 1 | 3 | 2 | 1 |
    | Manutenção com doze times | 2 | 2 | 3 | 2 |
    | **Total ponderado** | | **12** | **18** | **20** |

    - **Pesos:** impedir o acesso cruzado é o objetivo (peso 3); muitos endpoints recebem só o identificador da transação, sem o lojista na URL, e o que funciona com doze times importa (peso 2); o esforço pesa 1.
    - **Recomendação: C.** A diferença é de dois pontos. B, com a consulta ao dono, cobre também os 26 endpoints sem o lojista e fica num só lugar, o que C não tem. O que B não alcança são as listagens e buscas, em que a resposta mistura objetos, e as chamadas entre serviços, que não passam pelo gateway — e foi confiar em quem "passou pelo gateway" que causou o incidente. A detecta varredura em massa, mas uma única troca de identificador passa como requisição legítima.
    - **Entrega de referência:** divisão — o WAF limita volume e filtra padrões genéricos; o gateway valida o token, aplica cotas e o contrato; o serviço decide se o objeto pertence ao lojista do token. Teste — criar um objeto para o lojista 1 e pedi-lo com o token do lojista 2 nos 40 endpoints, de duas formas: com o lojista 1 no caminho e com o **lojista 2** no caminho e o identificador do objeto do lojista 1. As duas são negadas, sem revelar o conteúdo, na leitura, na alteração, nas listagens e na chamada entre serviços, inclusive quando o objeto não tem dado de portador; se uma passar, a liberação é bloqueada.
    - **O dado a favor da outra opção:** o prazo pesa a favor de B. A regra simples entra **já**, mas é contenção **parcial** dos 14 endpoints em que o lojista aparece: ela barra quem troca o lojista, e não quem mantém o seu e troca só o identificador do objeto. Por isso, até a verificação de propriedade existir e passar no teste de acesso cruzado, os 40 endpoints ficam restritos: nenhum libera a leitura ou a alteração de um objeto cujo vínculo com o lojista do token não possa ser demonstrado na mesma consulta. O pedido é negado sem revelar o conteúdo, ou vai para conferência manual, com autorização explícita. Ter ou não dado de portador não muda isso: as transações, os valores e os clientes de outro lojista também são dele. Só saem sem essa conferência os dados comprovadamente públicos, e as operações que movem dinheiro ficam suspensas ou com conferência manual. Os de estorno são os primeiros a receber a verificação. B também vence em manutenção: doze times precisam acertar a mesma coisa em C, e o teste obrigatório no pipeline é o que paga essa diferença.
    - **Trade-off aceito e risco residual:** a verificação depende de cada serviço usar a biblioteca; um endpoint novo que a esqueça volta a falhar. O residual é tratado pelo teste de acesso cruzado obrigatório no pipeline, que roda contra todos os endpoints do contrato publicado.
    - **O que mudaria a decisão:** numa API sem listagens, e em que nenhum serviço chamasse outro, B, com a consulta ao dono, empataria em eficácia e venceria. Recursos aninhados sob o lojista (`/lojistas/{id}/...`) **não** mudam a decisão: só ajudam se o serviço selecionar o objeto pelo identificador e pelo lojista juntos, e isso já é C. A continua útil como detecção complementar.

    **Erros comuns:**

    - Supor que token válido significa permissão sobre o objeto.
    - Comparar o lojista do token com o do caminho e dar o objeto por autorizado.
    - Trocar identificadores sequenciais por aleatórios e dar o problema por resolvido.
    - Contar com a detecção de varredura para barrar uma única requisição trocada.

### Atividade complementar: inventário e ciclo de vida

Cerca de 20 minutos, além da duração indicada da aula. A previsão não foi medida com estudantes.

Seis meses depois do incidente, a Aurora comparou o inventário de APIs com 30 dias de tráfego de entrada e de saída. Foi a única fonte usada:

| # | API | Direção | O que se observou |
|:---|:---|:---|:---|
| 1 | Lojistas, versão 2 | Publicada | Substituída pela versão 3 há cinco meses; ainda recebe 4% das chamadas, de nove lojistas; não recebeu a última correção; sem data de desativação |
| 2 | Lojistas, versão 3 | Publicada | Tráfego igual ao contrato; dono e classificação registrados |
| 3 | `/relatorios/exportar` | Publicada | Chega pelo balanceador, sem passar pelo gateway; fora do contrato; sem dono; devolve transações em lote |
| 4 | Homologação da versão 3 | Publicada | Aberta à internet, com cópia de dados de produção |
| 5 | Consulta antifraude | Consumida, de um parceiro | Recebe CPF e valor da venda, sem aprovação registrada; a resposta libera a venda sem validação; o cliente segue redirecionamentos e espera sem limite de tempo; o parceiro encerra esta versão em 90 dias |

**O que entregar:** para cada API, dono, dados, decisão (manter, corrigir, desativar ou substituir), prazo e prova. Para a API 5, acrescente os requisitos de consumo, o comportamento quando ela falha e o plano para o fim da versão. Diga também que outras fontes a Aurora precisa cruzar para achar o que 30 dias de tráfego não mostram. Até uma página.

**Como avaliar:**

- O inventário cobre as APIs consumidas, e não só as publicadas, e vem de mais de uma fonte.
- A exposição que já aconteceu é investigada, e não só encerrada.
- Nenhuma versão fica sem data de desativação ou motivo para continuar.
- A resposta do parceiro é tratada como entrada não confiável, e a falha dele não libera a venda.
- Cada decisão tem uma prova que outra pessoa consegue repetir.

??? success "Resolução comentada"

    | # | Dono e dados | Decisão e prazo | Prova |
    |:---|:---|:---|:---|
    | 1 | Time da API de lojistas; transações, Confidencial | Corrigir agora, porque ainda está exposta; avisar os nove lojistas; desativar em 60 dias | Tráfego zero e rota removida do gateway |
    | 2 | Time da API de lojistas; transações, Confidencial | Manter | Comparação mensal entre tráfego e contrato |
    | 3 | A definir em 2 dias; até lá, plataforma. Transações em lote, Confidencial | Fechar o caminho direto no mesmo dia; publicar pelo gateway com contrato e autorização de objeto, ou desativar | Chamada direta recusada; teste de acesso cruzado |
    | 4 | Time da API de lojistas; cópia da produção, tratada como Confidencial | Registrar a configuração e tirar da internet no mesmo dia; **abrir incidente**; preservada a evidência, trocar os dados por sintéticos em até 15 dias | Acesso externo recusado; incidente com período, dados e acessos avaliados; amostra sem dados reais |
    | 5 | Time de risco; CPF, dado pessoal, e valor da venda | Corrigir o consumo em 30 dias; substituir a versão em 60, com 30 de folga | Testes descritos abaixo |

    **Descoberta:** tráfego só mostra o que foi chamado. Uma API esquecida e silenciosa fica fora. Cruze ao menos:

    | Fonte | O que revela |
    |:---|:---|
    | Rotas do gateway, dos balanceadores e da CDN | O que está publicado, mesmo sem chamada, e o que contorna o gateway |
    | DNS e certificados emitidos | Nomes de ambientes que ninguém declarou |
    | Repositórios e especificações OpenAPI | O que foi escrito e nunca registrado |
    | Contas de nuvem, inclusive as de fornecedores | Serviços fora do cluster |
    | Saída pelo egress | APIs de terceiros consumidas |

    O que aparece em uma fonte e não no inventário vira tarefa com dono. A comparação é mensal, e não de uma vez só.

    **API 5 — requisitos de consumo:**

    - **Fluxo aprovado:** finalidade, base legal e contrato registrados com o encarregado; enviar o CPF só se o parceiro provar que precisa dele.
    - **Canal:** TLS com certificado verificado, por egress controlado; redirecionamento só para destinos da lista.
    - **Resposta:** esquema e faixa de valores validados, com limite de tamanho e de tempo.

    **Quando o parceiro falha:** a venda segue uma regra local mais restritiva, por exemplo com limite de valor e revisão manual acima dele. Aprovar por padrão transformaria a queda do parceiro em brecha.

    **Prova:** simular uma resposta fora do esquema, uma resposta lenta e um redirecionamento para endereço interno. Nos três casos, a chamada é recusada, a regra local decide e o evento chega ao SIEM.

    **A exposição passada não some com o fechamento:**

    - **API 4:** havia cópia de dados reais aberta à internet. Isso já é incidente, com ou sem sinal de acesso. Levante desde quando ficou aberta, que cópias passaram por ali e quem acessou. Sem registros do período, o resultado é **inconclusivo**, e não "sem acesso".
    - **API 3:** qualquer lojista pôde receber transações em lote de outro. Consulte os registros e abra o incidente se houver dado pessoal ao alcance de quem não devia.
    - **Nos dois casos:** o encarregado avalia a comunicação (Módulo 14 — Aula 06 e Módulo 15 — Aula 04). Se houver dado de cartão, entra também o plano de resposta exigido pelo PCI DSS.

    **Enganos frequentes:**

    - Inventariar só o que passa pelo gateway, ou só o que teve tráfego.
    - Fechar a homologação e não perguntar há quanto tempo estava aberta.
    - Desativar a versão antiga sem olhar quem ainda a usa, ou mantê-la sem correção "porque vai acabar".
    - Confiar na resposta do parceiro porque há contrato com ele.

## Pontos-chave

- Três dos dez riscos do Top 10 de APIs são de autorização.
- A borda filtra volume; o gateway autentica, limita e valida contrato; o serviço autoriza o objeto.
- Autorização de objeto em toda leitura e escrita, com política comum e teste de acesso cruzado.
- Modelos de resposta e de entrada por papel contra exposição excessiva e *mass assignment*.
- Inventário com dono e desativação de versões; egress controlado para chamadas de saída.

## Referências

### Fundamentação principal

- OWASP. *API Security Top 10 — 2023*. *(Sumário e API1:2023 lidos em 2026-11-04; API9:2023 e API10:2023 lidos em 2026-12-16.)*
- OWASP. *Application Security Verification Standard 5.0.0*. *(Site oficial conferido.)*
- NIST. *SP 800-204 — Security Strategies for Microservices-based Application Systems*. *(Página oficial conferida.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AC-3, AC-6, SI-10, SC-5, CM-8, AC-4 e AU-12 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 2 e 16.

### Leitura complementar

- IETF. *RFC 9700 — Best Current Practice for OAuth 2.0 Security*.
- NIST. *SP 800-162 — Guide to Attribute Based Access Control (ABAC)*.

### Aplicação prática

- Escolha uma API que você conhece e preencha, para cada risco do Top 10 2023, a camada que o trata e o teste que comprova o controle.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
