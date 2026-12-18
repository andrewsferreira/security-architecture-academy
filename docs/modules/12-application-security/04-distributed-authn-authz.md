---
id: M12-L04
title: "Aula 04 — Autenticação e autorização distribuídas"
public_title: "Módulo 12 — Aula 04 — Autenticação e autorização distribuídas"
description: Como autenticar e autorizar em arquiteturas com muitos serviços — tokens de acesso JWT e sua validação (RFC 9068), restrição de audiência, tokens restritos ao remetente com mTLS (RFC 8705) e DPoP (RFC 9449), propagação de identidade entre serviços e troca de tokens (RFC 8693), e decisão de autorização centralizada com imposição distribuída.
domain: application-security
tier: professional
status: published
prerequisites: [M06-L04, M06-L02, M12-L03]
objectives:
  - Validar tokens de acesso JWT conforme o perfil da RFC 9068.
  - Restringir tokens a uma audiência e ao remetente legítimo com mTLS ou DPoP.
  - Propagar a identidade do usuário entre serviços sem reaproveitar tokens amplos.
  - Separar a decisão de autorização da sua imposição em arquiteturas distribuídas.
minutes: 75
sources: [RFC-9700, RFC-9068, RFC-8705, RFC-9449, RFC-8693, OIDC-CORE-1, NIST-SP800-162, NIST-SP800-53, CIS-CONTROLS-V8-1, RFC-8725, RFC-7662]
further_reading: [NIST-SP800-63-4, NIST-SP800-207]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 04 — Autenticação e autorização distribuídas { #autenticacao-e-autorizacao-distribuidas }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M12-L04</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Com uma aplicação monolítica, a sessão do usuário vive num lugar só. Com dezenas de serviços, cada um precisa saber **quem** está chamando, **em nome de quem** e **com que direitos** — sem pedir a senha de novo e sem aceitar qualquer token que apareça. As peças são padronizadas pelo IETF: tokens de acesso com validação estrita (RFC 9068), **audiência** restrita e tokens **restritos ao remetente** (mTLS, RFC 8705; DPoP, RFC 9449), como recomenda a RFC 9700, e **troca de tokens** (RFC 8693) para que cada salto receba só o que precisa. A autorização segue o modelo do Módulo 7: **decisão centralizada, imposição distribuída**. Esta aula parte de OAuth 2.0 e OpenID Connect, vistos no Módulo 6 — Aula 04.

**Pré-requisitos:** [Federação: SAML 2.0, OAuth 2.0 e OpenID Connect](../06-iam/04-federation-saml-oauth-oidc.md), [Modelos de autorização](../06-iam/02-authorization-models.md) e [Arquitetura de API Security](03-api-security-architecture.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Validar tokens de acesso JWT conforme o perfil da RFC 9068.
- Restringir tokens a uma audiência e ao remetente legítimo com mTLS ou DPoP.
- Propagar a identidade do usuário entre serviços sem reaproveitar tokens amplos.
- Separar a decisão de autorização da sua imposição em arquiteturas distribuídas.

## Conceito

### Token de acesso: o que o serviço precisa conferir

O perfil da **RFC 9068** padroniza tokens de acesso em formato JWT. O token **deve** ser assinado — nunca com `alg` igual a `none` — e trazer `iss`, `exp`, `aud`, `sub`, `client_id`, `iat` e `jti`, com o cabeçalho `typ` identificando-o como token de acesso: `at+jwt`, a forma recomendada, ou `application/at+jwt`, equivalente. O servidor de recursos **deve**:

- conferir o `typ`, aceitar `at+jwt` e `application/at+jwt` e rejeitar outros valores — o que impede usar um *ID token* do OpenID Connect como token de acesso;
- conferir que o emissor esperado é exatamente o `iss`;
- rejeitar o token se `aud` não incluir o próprio identificador do servidor de recursos;
- validar a assinatura com as chaves do servidor de autorização, aceitando só os algoritmos **de uma lista configurada** para aquele emissor — nunca o que o token declara — e cada chave com um único algoritmo (RFC 8725). Rejeitar `none` é obrigatório, mas não basta;
- conferir a expiração, com pequena tolerância de relógio;
- responder com o erro `invalid_token` quando qualquer verificação falhar.

Tokens **opacos**, validados por introspecção no servidor de autorização, são a alternativa: a revogação aparece na consulta seguinte, em troca de uma chamada a mais. Se o serviço guarda a resposta em cache, um token revogado ainda vale até o cache expirar (RFC 7662, Sec. 4); operações críticas consultam sem cache. A escolha é de arquitetura — e as duas formas convivem.

### Portador ou restrito ao remetente

Um token **portador** (*bearer*) vale para quem o apresentar: se vazar, quem o tiver o usa. A RFC 9700 (*Best Current Practice* de segurança do OAuth 2.0) recomenda tokens **restritos ao remetente** e restrição de **audiência**. Dois mecanismos padronizados:

| Mecanismo | Como vincula | Onde se aplica bem | Limitações |
|:---|:---|:---|:---|
| **mTLS** (RFC 8705) | O token carrega no `cnf` o hash do certificado do cliente (`x5t#S256`); o servidor de recursos confere que o certificado da conexão TLS é o mesmo | Serviço a serviço, parceiros com certificado | Exige mTLS ponta a ponta; antes do TLS 1.3, o certificado do cliente trafega em claro no handshake |
| **DPoP** (RFC 9449) | O cliente assina, a cada requisição, uma prova com a sua chave privada (método, URI, horário, identificador único e hash do token); o token carrega no `cnf` a impressão digital da chave (`jkt`) | Clientes que não conseguem mTLS, como aplicações em navegador e móveis | Não protege contra código malicioso rodando no próprio cliente (XSS), que pode usar a chave enquanto o cliente estiver ativo; não cobre o corpo da requisição |

Nenhum dos dois é autenticação do usuário nem decisão de autorização: são formas de impedir que um token roubado seja usado por outro.

### Decisão centralizada, imposição distribuída

O modelo PDP/PEP do Módulo 7 — Aula 02 vale para aplicações: um **ponto de decisão** (serviço ou biblioteca de política) avalia regras sobre atributos do chamador, do recurso e do contexto — o ABAC da SP 800-162 —, e cada serviço é um **ponto de imposição** que pergunta e obedece. A regra de negócio de quem pode estornar o quê fica escrita uma vez; quem a impõe é o serviço que tem o objeto em mãos (Aula 03).

## Fundamentos técnicos

### Propagação entre serviços

Quando o serviço A, chamado pelo usuário, precisa chamar o serviço B, há três desenhos:

| Desenho | Como funciona | Risco |
|:---|:---|:---|
| **Repassar o token do usuário** | A envia a B o mesmo token que recebeu | O token precisa ter audiência para A e B; um B comprometido pode usá-lo contra A e contra qualquer outro serviço da audiência |
| **Credencial do serviço** | A chama B com a própria identidade (credenciais de cliente) | B perde quem é o usuário; a autorização por usuário passa a depender de A |
| **Troca de token** (RFC 8693) | A apresenta o token do usuário ao servidor de autorização e recebe um novo, com audiência só para B e escopo reduzido | Um salto a mais; exige autenticação do cliente na troca |

A **RFC 8693** transforma o servidor de autorização em um serviço de emissão de tokens: o cliente envia o `subject_token` (em nome de quem) e, opcionalmente, o `actor_token` (quem vai usar), e indica o destino em `resource` ou `audience`. A RFC distingue **personificação** — o ator recebe os direitos do sujeito e fica indistinguível dele — de **delegação** — o ator mantém identidade própria, registrada no *claim* `act`. Para auditoria, delegação é preferível: o log mostra que o serviço A agiu em nome do usuário. A RFC também alerta que a troca sem autenticação do cliente deixaria qualquer portador de um token vazado obtê-lo de novo para outros destinos.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l04-token-exchange.mmd"
```

<figcaption>Figura 1 — O aplicativo obtém um token restrito ao remetente com audiência para o serviço de pedidos; o serviço de pedidos troca esse token, autenticado com a própria identidade, por outro com audiência só para o serviço de estornos e escopo reduzido, registrando a delegação; cada serviço consulta a política central e impõe a decisão.</figcaption>
</figure>

### Sessões, vida útil e revogação

- **Tokens de acesso curtos** (minutos) limitam a janela de uso de um token vazado; *refresh tokens* de clientes públicos **devem** ser restritos ao remetente ou rotacionados (RFC 9700).
- **Revogação** de tokens JWT só vale quando o serviço consulta algo — lista de revogação, introspecção ou vida útil curta. Para operações críticas, a introspecção a cada chamada, sem cache, pode compensar a latência.
- **Reautenticação** para operações sensíveis (estorno, mudança de dados bancários), com o servidor de autorização registrando o momento e o método no token.

### Erros que a arquitetura evita

- Aceitar qualquer `iss` de uma lista longa sem amarrar emissor a chaves.
- Usar o *ID token* do OpenID Connect para chamar APIs.
- Um token com `aud` "todas as APIs da empresa".
- Escopos que descrevem telas, e não operações (`tela_financeiro` em vez de `estorno:criar`).

## Exemplo empresarial

!!! example "Aurora Pagamentos — estorno em nome do lojista"

    O portal do lojista chamava o serviço de pedidos com um token de audiência ampla, que o serviço de pedidos repassava ao serviço de estornos. Um teste de invasão mostrou que o token, capturado num log de depuração do serviço de pedidos, permitia chamar diretamente qualquer API da Aurora durante uma hora.

    O que a investigação mostrou:

    - **Portal:** o token valia uma hora e servia para qualquer API. Já decidido: token de acesso de 5 minutos, restrito ao remetente com DPoP e com audiência só para o serviço de pedidos.
    - **Estornos:** o serviço aceitava qualquer token válido da Aurora e registrava só o lojista. Não havia como saber por qual serviço o pedido tinha chegado.
    - **Logs:** o token inteiro aparecia em 14 serviços. Já decidido: tokens nunca são registrados; o log guarda `jti`, `sub` e `client_id`.
    - **Em aberto:** com que credencial o serviço de pedidos chama o de estornos, agora que o token do portal só serve para pedidos, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Validação | Assinatura e, às vezes, expiração | `typ`, `iss`, `aud`, assinatura com algoritmo permitido, expiração — RFC 9068 e RFC 8725 |
| Tipo de token | Portador de audiência ampla | Restrito ao remetente (mTLS ou DPoP) e audiência específica |
| Propagação | Repassar o token do usuário | Troca de token com escopo reduzido e delegação registrada |
| Vida útil | Horas | Minutos, com *refresh* restrito ou rotacionado |
| Autorização | Regra em cada serviço | Política central, imposição no serviço |
| Logs | Token completo no log de depuração | Identificadores do token, nunca o token |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na autenticação e autorização distribuídas | Referência |
|:---|:---|:---|
| Identificação de serviços | Serviços autenticados por identidade própria nas trocas de token | SP 800-53: IA-9 (Service Identification and Authentication) |
| Autenticidade da sessão | Tokens vinculados ao remetente e à audiência | SP 800-53: SC-23 (Session Authenticity) |
| Reautenticação | Reautenticação para operações sensíveis | SP 800-53: IA-11 (Re-authentication) |
| Gestão de autenticadores | Chaves de assinatura, certificados de cliente e vida útil de tokens gerenciados | SP 800-53: IA-5 (Authenticator Management) |
| Imposição de acesso e atributos | Decisão por atributos e imposição em cada serviço | SP 800-53: AC-3 (Access Enforcement); AC-16 (Security and Privacy Attributes) |
| Gestão de acessos | Escopos e papéis mínimos, revisados | CIS v8.1: Controle 6 (Access Control Management) |
| Padrões de token | Perfil JWT, restrição ao remetente e troca de tokens | IETF: RFC 9068, RFC 8705, RFC 9449, RFC 8693; RFC 9700 (BCP) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** serviços internos costumam aceitar tokens sem conferir audiência; a correção começa pela validação da RFC 9068.
- **Cloud:** provedores de identidade gerenciados emitem tokens e, em vários casos, suportam troca de tokens; confira os mecanismos de restrição ao remetente suportados antes de projetar.
- **Híbrido:** um servidor de autorização único para serviços do datacenter e da nuvem evita duas políticas de token; a identidade de workload entre ambientes vem do Módulo 11 — Aula 09.

## Como especificar e implementar

- "Todo servidor de recursos valida tokens conforme a RFC 9068: `typ`, emissor exato, audiência própria, assinatura com algoritmo da lista do emissor e expiração."
- "Tokens de acesso têm audiência específica e vida útil de minutos; clientes que suportam usam tokens restritos ao remetente (mTLS ou DPoP)."
- "Serviços que chamam outros em nome do usuário usam troca de token com escopo reduzido e delegação registrada; o token do usuário não é repassado."
- "Decisões de autorização de negócio vêm de política central; cada serviço impõe a decisão e nega por padrão se a política não responder."
- "Tokens não são registrados em logs; registra-se o identificador do token, o sujeito, o cliente e o ator."

## Trade-offs, limitações e antipadrões

- **Trade-off:** troca de token e introspecção acrescentam chamadas e latência; o ganho é o raio de impacto menor de um token vazado.
- **Limitação:** DPoP não protege contra XSS no próprio cliente; a defesa contra XSS continua necessária.
- **Antipadrão — token "mestre" de audiência ampla** circulando entre serviços.
- **Antipadrão — validar só a assinatura**, aceitando *ID token* ou token de outra audiência.
- **Antipadrão — regra de autorização copiada em cada serviço**, que diverge com o tempo.

## Como validar

- Enviar a cada serviço um token de outra audiência, um *ID token*, um token com `alg` igual a `none`, um token assinado com algoritmo fora da lista e um token expirado: todos devem ser rejeitados com `invalid_token`.
- Enviar um token válido com `typ` `at+jwt` e outro com `application/at+jwt`: os dois devem ser aceitos.
- Reutilizar um token DPoP sem a prova, ou com prova de outra chave: deve falhar.
- Conferir nos logs de uma cadeia de chamadas se o ator e o sujeito aparecem em cada salto.
- Derrubar a política central em ambiente de teste e confirmar que os serviços negam.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Validação RFC 9068 em todos os servidores de recursos | Bateria de tokens inválidos rejeitada em cada serviço |
| Tokens restritos ao remetente onde suportado | Reuso sem prova ou com outro certificado negado |
| Propagação com troca de token | Tokens de cada salto com audiência única e `act` registrado |
| Negação por padrão | Teste com a política indisponível resultando em negação |
| Nenhum token em log | Varredura de logs sem tokens completos |

## Como apresentar e justificar

- **Para a diretoria:** "Antes, uma credencial vazada de um sistema abria todos os outros por uma hora. Já encurtamos a credencial do portal. Falta decidir a que os sistemas usam entre si, e a escolha define o que um vazamento alcança."
- **Para os desenvolvedores:** "Validem o token com a biblioteca comum — ela já confere audiência e tipo. E digam, em cada chamada a outro serviço, em nome de quem ela é feita."

## Checklist de revisão arquitetural

- [ ] Validação de tokens conforme a RFC 9068 em todos os serviços.
- [ ] Audiência específica e vida útil curta.
- [ ] Restrição ao remetente (mTLS ou DPoP) onde o cliente suporta.
- [ ] Troca de token com delegação registrada entre serviços.
- [ ] Política central com imposição no serviço e negação por padrão.
- [ ] Reautenticação para operações sensíveis e tokens fora dos logs.

## Questões de compreensão

**1.** Por que conferir o `typ` do token de acesso?

??? success "Resposta comentada"

    Para que o serviço rejeite tokens que não são de acesso — como um *ID token* do OpenID Connect assinado pelo mesmo emissor —, que de outra forma passariam na validação de assinatura e emissor.

**2.** Qual a diferença entre personificação e delegação na RFC 8693?

??? success "Resposta comentada"

    Na personificação, o ator recebe os direitos do sujeito e fica indistinguível dele; na delegação, o ator mantém identidade própria, registrada no *claim* `act`, e age como agente do sujeito — o que preserva a rastreabilidade.

**3.** O que o DPoP não resolve?

??? success "Resposta comentada"

    Código malicioso executando no próprio cliente, que pode gerar provas com a chave enquanto o cliente está ativo; a integridade do corpo da requisição; e a decisão de autorização — DPoP prova a posse da chave, não o direito de acessar.

## Exercício de tomada de decisão

!!! question "Cenário: chamada entre pedidos e estornos na Aurora"

    O serviço de pedidos da Aurora precisa criar estornos em nome do lojista no serviço de estornos. Hoje repassa o token do portal, de audiência ampla. A política de auditoria exige saber qual lojista pediu cada estorno e por qual serviço ele chegou. O servidor de autorização já opera a 80% da capacidade, e cada estorno passaria a fazer mais um pedido a ele. Compare **A — credencial própria do serviço de pedidos, com o lojista informado num cabeçalho**, **B — o token do usuário, agora com validade de cinco minutos e audiência restrita a pedidos e estornos, com o serviço chamador registrado pela conexão mTLS** e **C — um token novo a cada chamada, pedido ao servidor de autorização e preso ao serviço que o recebe** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

    As três foram especificadas assim:

    | Propriedade | A | B | C |
    |:---|:---|:---|:---|
    | Onde a credencial é aceita | Só em estornos | Em pedidos e em estornos | Só em estornos |
    | Uma cópia funciona em outro processo? | Sim, até a troca do segredo | Sim, por até cinco minutos | Não: exige o certificado de pedidos |
    | O que ela permite pedir | Estorno de qualquer lojista | O que o lojista do token pode fazer nos dois serviços | Só criar estorno, do lojista do token |
    | De onde vem o lojista | Do cabeçalho, escrito por pedidos | Do token do servidor de autorização | Do token do servidor de autorização |
    | De onde vem o serviço chamador | Da credencial | Do registro da conexão, à parte | Do próprio token |
    | Pedidos ao servidor de autorização por estorno | Nenhum | Nenhum | Um a mais |

**Objetivos avaliados:** Propagar a identidade do usuário entre serviços sem reaproveitar tokens amplos; restringir tokens a uma audiência e ao remetente.

**Entrega esperada:** Matriz ponderada preenchida, o que sustenta cada propriedade da opção escolhida (campo do token, configuração ou registro, inclusive **como se prova que quem apresenta a credencial é quem a recebeu**) e o que o serviço de estornos valida, em até uma página.

**Critérios de avaliação:**

- A auditoria consegue responder qual lojista pediu o estorno e por qual serviço.
- A proposta diz onde mais a credencial da chamada é aceita e o que acontece quando outro processo apresenta uma cópia dela, com o teste que prova.
- Está escrito em que prova o serviço de destino se apoia para saber quem é o lojista.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Credencial do serviço e cabeçalho | B — Repassar o token | C — Troca de token com delegação |
    |:---|:---|:---|:---|:---|
    | Raio de impacto de uma credencial vazada | 3 | 1 | 2 | 3 |
    | Rastreabilidade de usuário e serviço | 3 | 1 | 2 | 3 |
    | Disponibilidade, latência e complexidade | 2 | 3 | 3 | 1 |
    | Autorização por usuário no destino | 2 | 1 | 3 | 3 |
    | **Total ponderado** | | **14** | **24** | **26** |

    - **Pesos:** um token vazado em log já foi o incidente real (peso 3); a auditoria exige lojista e serviço (peso 3); a autorização por lojista no serviço de estornos pesa 2; disponibilidade, latência e complexidade pesam 2, porque o servidor de autorização já opera perto do limite.
    - **Recomendação: C.** A diferença é de dois pontos. B é mais simples, não depende de mais uma chamada e expira em cinco minutos. Mas o token capturado em pedidos ainda cria estornos direto nesse tempo, e quem chamou só aparece no registro da conexão, separado do token. A prova o serviço, e não o lojista, que é o que a auditoria pede primeiro: o cabeçalho é uma afirmação do serviço de pedidos, e a credencial dele, se vazar, cria estornos para qualquer lojista.
    - **Entrega de referência:** token — audiência só do serviço de estornos, escopo `estorno:criar`, vida de minutos, `sub` com o lojista, `act` com o serviço de pedidos e `cnf` com o hash do certificado dele, porque a chamada é por mTLS. O serviço de estornos valida tipo, assinatura com algoritmo permitido, emissor, audiência, validade e escopo, confere que o certificado da conexão é o do `cnf`, e consulta a política: transação do próprio lojista, dentro do limite diário.
    - **O dado a favor da outra opção:** é a maior fraqueza de C: se o servidor de autorização parar, o estorno para. A troca só entra em produção depois de um teste de carga e de ampliar a capacidade. Se a ampliação não couber no prazo, B é a transição.
    - **Trade-off aceito e risco residual:** o serviço de pedidos pode pedir tokens em nome de qualquer lojista cujo token receba; um serviço de pedidos comprometido continua podendo criar estornos para os lojistas ativos no momento. O residual é limitado pelo escopo único, pela vida curta do token, pelo limite diário na política e pelo alerta de volume de estornos fora do padrão.
    - **O que mudaria a decisão:** se a auditoria aceitar o registro da conexão, ligado ao do token, como prova de quem chamou, a nota de B em rastreabilidade sobe para 3, e B vence por 27 a 26; se o servidor de autorização não suportasse troca de token, B seria a transição, com prazo; se a operação fosse em lote, sem usuário presente, A com credencial do serviço e política específica para o lote seria o desenho correto.

    **Erros comuns:**

    - Enviar o usuário num cabeçalho e tratá-lo como identidade comprovada.
    - Supor que todo token trocado já vem com audiência, delegação e posse: na RFC 8693, `audience`, `scope` e `actor_token` são opcionais, e a prova de posse vem de outra norma, a RFC 8705. Se não forem pedidos e testados, C não tem as notas da matriz.
    - Reduzir só a validade do token e manter a audiência ampla.
    - Supor que a audiência impede o uso de um token roubado: ela limita **onde**, e não **quem**.
    - Esquecer que um serviço intermediário comprometido ainda age pelos usuários ativos.

## Pontos-chave

- Valide tokens como a RFC 9068 pede: tipo, emissor, audiência, assinatura e expiração.
- Prefira tokens restritos ao remetente e de audiência específica, como recomenda a RFC 9700.
- Entre serviços, troque o token em vez de repassá-lo; registre a delegação.
- Decisão de autorização centralizada, imposição em cada serviço, negação por padrão.
- Tokens curtos, reautenticação para o que é sensível, nenhum token em log.

## Referências

### Fundamentação principal

- IETF. *RFC 9700 — Best Current Practice for OAuth 2.0 Security*. Janeiro de 2025. *(Lida; reconferida em 2026-10-29.)*
- IETF. *RFC 9068 — JSON Web Token (JWT) Profile for OAuth 2.0 Access Tokens*. Outubro de 2021. *(Lida em 2026-11-04: Sec. 2.1, 2.2 e 4.)*
- IETF. *RFC 8705 — OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens*. Fevereiro de 2020. *(Lida em 2026-11-04: Sec. 2, 3 e 8.)*
- IETF. *RFC 9449 — OAuth 2.0 Demonstrating Proof of Possession (DPoP)*. Setembro de 2023. *(Lida em 2026-11-04: Sec. 2, 4.2, 6, 7 e 11.)*
- IETF. *RFC 8693 — OAuth 2.0 Token Exchange*. Janeiro de 2020. *(Lida em 2026-11-04: Sec. 1.1, 2.1, 4.1 e 5.)*
- OpenID Foundation. *OpenID Connect Core 1.0*. *(Lido.)*
- NIST. *SP 800-162 — Guide to Attribute Based Access Control (ABAC)*. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — IA-9, SC-23, IA-11, IA-5, AC-3 e AC-16 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 6.
- IETF. *RFC 8725 — JSON Web Token Best Current Practices*. *(Sec. 3.1, 3.2 e 3.11 lidas em 2026-12-16.)*
- IETF. *RFC 7662 — OAuth 2.0 Token Introspection*. *(Sec. 4 lida em 2026-12-16.)*

### Leitura complementar

- NIST. *SP 800-63-4 — Digital Identity Guidelines*.
- NIST. *SP 800-207 — Zero Trust Architecture*.

### Aplicação prática

- Desenhe a cadeia de chamadas de uma operação do seu contexto que atravessa três serviços e indique, em cada salto, a audiência, o escopo, o mecanismo de restrição ao remetente e o que fica no log.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
