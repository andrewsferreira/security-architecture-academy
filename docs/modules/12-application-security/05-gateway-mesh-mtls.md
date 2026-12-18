---
id: M12-L05
title: "Aula 05 — API Gateway, service mesh e mTLS"
public_title: "Módulo 12 — Aula 05 — API Gateway, service mesh e mTLS"
description: Como gateways de API e service mesh dividem a proteção do tráfego norte-sul e leste-oeste — funções de cada um, mTLS entre serviços com identidades de curta duração, autorização serviço a serviço, egress controlado e as recomendações do NIST SP 800-204A, com os custos operacionais de cada escolha.
domain: application-security
tier: professional
status: published
prerequisites: [M12-L03, M12-L04, M07-L05]
objectives:
  - Distinguir as funções de um gateway de API e de um service mesh.
  - Projetar mTLS entre serviços com identidades emitidas e rotacionadas automaticamente.
  - Definir autorização serviço a serviço e controle de saída na malha.
  - Avaliar quando uma service mesh compensa o custo operacional.
minutes: 60
sources: [NIST-SP800-204A, NIST-SP800-204, SPIFFE-CONCEPTS, ISTIO-SECURITY-BP, RFC-8705, NIST-SP800-207A, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-190, RFC-9846]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 05 — API Gateway, service mesh e mTLS { #api-gateway-service-mesh-e-mtls }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M12-L05</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O **gateway de API** protege a entrada: quem chega de fora, com que token, em que volume e para quais endpoints publicados — o tráfego **norte-sul**. A **service mesh** protege o caminho entre serviços — o tráfego **leste-oeste** —, com proxies que estabelecem **mTLS**, verificam a identidade do serviço chamador e aplicam políticas de quem pode chamar quem, sem que cada time implemente isso no código. O NIST SP 800-204A traz recomendações para essa arquitetura: proxies só falando entre si por mTLS, saída para fora da malha negada por padrão e mediada por proxies de egress, certificados enraizados na PKI da empresa e com a menor vida útil que a infraestrutura aguente. A mesh resolve problemas reais e cobra em operação; a decisão de adotá-la é de arquitetura.

**Pré-requisitos:** [Arquitetura de API Security](03-api-security-architecture.md), [Autenticação e autorização distribuídas](04-distributed-authn-authz.md) e [Segmentação e proteção de workloads](../07-zero-trust/05-workload-protection.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Distinguir as funções de um gateway de API e de um service mesh.
- Projetar mTLS entre serviços com identidades emitidas e rotacionadas automaticamente.
- Definir autorização serviço a serviço e controle de saída na malha.
- Avaliar quando uma service mesh compensa o custo operacional.

## Conceito

### Gateway e mesh: tráfegos diferentes

| Aspecto | Gateway de API | Service mesh |
|:---|:---|:---|
| Tráfego | Norte-sul: clientes externos e parceiros | Leste-oeste: serviço a serviço |
| Identidade verificada | Do usuário e do cliente (tokens OAuth, Aula 04) | Do serviço (certificado de workload) |
| Funções típicas | Autenticação, cotas, validação de contrato, publicação de endpoints, monetização | mTLS, autorização entre serviços, retentativas, telemetria, controle de saída |
| Onde roda | Na borda da aplicação | Em proxies ao lado de cada serviço (ou por nó), configurados por um plano de controle |

Os dois se complementam: o gateway decide quem entra; a mesh, com identidade e autorização por serviço, limita o que um serviço comprometido alcança lá dentro.

### mTLS e identidade de serviço

No **TLS mútuo**, os dois lados apresentam certificados. Numa mesh, o plano de controle emite a cada serviço um certificado de identidade — por exemplo, um X.509-SVID com um ID SPIFFE (Módulo 11 — Aula 09) — e os proxies estabelecem o mTLS sem mudança no código. A identidade comprovada passa a ser a base das políticas, no lugar do endereço IP, que muda a cada reprogramação de container.

### O que o SP 800-204A recomenda

O NIST SP 800-204A (maio de 2020) organiza recomendações de implantação (*SM-DR*) para microsserviços com service mesh. Algumas centrais para o arquiteto:

| Recomendação | Conteúdo |
|:---|:---|
| SM-DR2 (Sec. 4.1) | O conjunto de serviços que um proxy pode alcançar deve ser limitado — por namespace, serviço ou identidade |
| SM-DR6 (Sec. 4.1) | Os proxies só devem se comunicar entre si por sessões mTLS |
| SM-DR8 (Sec. 4.3) | O acesso a recursos fora da malha deve vir desabilitado por padrão |
| SM-DR10 (Sec. 4.3) | O acesso a recursos externos deve ser mediado por proxies de egress |
| SM-DR12 (Sec. 4.4) | O certificado de assinatura do plano de controle deve ser enraizado na PKI existente da empresa |
| SM-DR13 (Sec. 4.4) | A vida útil do certificado de identidade do serviço deve ser tão curta quanto a infraestrutura permitir |
| SM-DR16 (Sec. 4.4) | O serviço deve ser autenticado (atestado) antes de receber um certificado de identidade |
| SM-DR21 (Sec. 4.5) | Proxies devem registrar falhas de validação, parâmetros inesperados e falhas, e detectar reuso de tokens |

## Fundamentos técnicos

### A arquitetura combinada

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l05-gateway-mesh.mmd"
```

<figcaption>Figura 1 — O gateway de API recebe o tráfego externo e o entrega à malha; dentro dela, proxies ao lado de cada serviço estabelecem mTLS com certificados curtos emitidos pelo plano de controle, que tem a CA subordinada à PKI da empresa; políticas definem quem chama quem; a saída para fora da malha passa por um proxy de egress; a telemetria dos proxies vai ao SIEM.</figcaption>
</figure>

### Autorização serviço a serviço

A política da mesh responde a "o serviço A pode chamar a rota X do serviço B?". Ela não substitui a autorização de negócio do serviço (Aula 03), mas reduz o alcance de um serviço comprometido:

- **Negar por padrão** entre serviços; permitir por identidade de origem, destino e, quando útil, método e rota.
- **Separar ambientes e criticidade** em domínios de confiança ou namespaces diferentes, com políticas explícitas para o que cruza.
- **Registrar negações**, que indicam erro de configuração ou movimento lateral.

### Transição para mTLS estrito

Ativar mTLS numa aplicação em produção raramente acontece de uma vez. Muitas implementações oferecem um modo de transição que aceita conexões com e sem mTLS. O desenho precisa de **data e critério** para sair dele: enquanto aceitar texto claro, qualquer processo na rede consegue chamar o serviço sem identidade. A telemetria dos proxies mostra quais clientes ainda não usam mTLS.

### Quando não adotar uma mesh

Uma service mesh acrescenta plano de controle, proxies, atualização de versões e uma camada a mais para depurar. Ela compensa quando há muitos serviços, vários times e necessidade de mTLS e política uniformes. Com poucos serviços, mTLS em bibliotecas e políticas de rede do orquestrador podem bastar — com o custo de cada time implementar e manter o mTLS.

### O gateway continua necessário

Mesmo com mesh, a entrada externa precisa do gateway: tokens de usuário, cotas por cliente, contrato publicado e inventário (Aula 03). Muitas meshes oferecem um gateway de entrada; a decisão é se ele cumpre as funções de gateway de API exigidas ou se é preciso um produto dedicado.

## Exemplo empresarial

!!! example "Aurora Pagamentos — tudo liberado dentro do namespace"

    No cluster da API de lojistas, as regras de rede liberam tudo dentro do namespace de produção. Um container comprometido de um serviço de relatórios conseguiria chamar o serviço de estornos diretamente.

    O que a investigação mostrou:

    - **Mapa de chamadas:** quatro semanas de tráfego mostraram 61 ligações em uso, contando quem chama e quem é chamado, das 1.190 possíveis entre 35 serviços (35 × 34). Relatórios só precisa do serviço de consultas; só o serviço de pedidos chama estornos.
    - **Rótulos:** qualquer um dos doze times pode criar um container com o rótulo de outro serviço.
    - **Saída:** 35 serviços alcançavam a internet, e só quatro precisavam.
    - **Já decidido:** o gateway de API continua na entrada, com tokens DPoP e cotas por lojista (Aula 04); a PKI corporativa pode emitir uma CA intermediária para o cluster.
    - **Em aberto:** como impor esse mapa e provar quem chama é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Confiança interna | Tudo dentro do namespace ou da VLAN | Identidade de serviço comprovada por mTLS |
| Certificados | Validade de anos, copiados entre servidores | Vida útil curta, emitidos após atestação, CA ligada à PKI da empresa |
| Autorização entre serviços | Nenhuma | Negar por padrão; permitir por identidade, rota e método |
| Saída | Livre para a internet | Negada por padrão; mediada por proxy de egress |
| Entrada | Balanceador | Gateway de API com tokens, cotas e contrato |
| Telemetria | Logs de cada aplicação | Telemetria uniforme dos proxies no SIEM |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo em gateway e mesh | Referência |
|:---|:---|:---|
| Autenticação bidirecional | mTLS entre todos os serviços | SP 800-53: IA-3(1) (Cryptographic Bidirectional Authentication) |
| Identificação de serviços | Identidade de workload emitida após atestação | SP 800-53: IA-9 (Service Identification and Authentication) |
| Confidencialidade em trânsito | Canal cifrado em cada salto | SP 800-53: SC-8(1) (Cryptographic Protection) |
| Controle de fluxos | Políticas serviço a serviço e egress negado por padrão | SP 800-53: AC-4 (Information Flow Enforcement); SC-7(5) (Deny by Default — Allow by Exception) |
| Gestão de chaves e certificados | CA da mesh subordinada à PKI da empresa, rotação automática | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Registro | Telemetria de negações e falhas de validação | SP 800-53: AU-12 (Audit Record Generation) |
| Infraestrutura de rede e acessos | Segmentação e gestão de acessos entre serviços | CIS v8.1: Controles 12 (Network Infrastructure Management) e 6 (Access Control Management) |
| Service mesh | Recomendações de implantação | NIST SP 800-204A (SM-DR2, 6, 8, 10, 12, 13, 16 e 21) |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** meshes rodam em clusters próprios; a integração da CA com a PKI corporativa costuma ser o trabalho maior.
- **Cloud:** provedores oferecem meshes gerenciadas e gateways nativos; confira onde fica a CA e quem controla as chaves.
- **Híbrido:** uma malha que atravessa datacenter e nuvem precisa de domínio de confiança comum ou federação entre domínios, e da conectividade privada do Módulo 11.

## Como especificar e implementar

- "Tráfego externo entra por gateway de API com autenticação, cotas e contrato publicado; não há serviço exposto diretamente."
- "Serviços se comunicam por mTLS com identidades de workload de vida útil curta, emitidas após atestação por uma CA subordinada à PKI da empresa."
- "A política entre serviços nega por padrão e permite por identidade, rota e método; negações são registradas."
- "Saída para fora da malha é negada por padrão e passa por proxy de egress com lista de destinos."
- "O modo de transição do mTLS tem data de término e critério de saída."

## Trade-offs, limitações e antipadrões

- **Trade-off:** a mesh padroniza mTLS e política, mas acrescenta componentes críticos; uma falha no plano de controle ou na emissão de certificados pode parar a comunicação.
- **Limitação:** a mesh autoriza serviço a serviço; a autorização de negócio por usuário e objeto continua no serviço.
- **Antipadrão — mTLS permissivo para sempre.**
- **Antipadrão — mesh com política "tudo permite tudo"**, que cifra o tráfego mas não reduz o alcance.
- **Antipadrão — CA da mesh autoassinada e isolada**, sem ligação com a PKI nem com o inventário de certificados (Módulo 11 — Aula 05).

## Como validar

- Chamar um serviço a partir de um pod sem proxy ou sem certificado: deve falhar.
- Chamar uma rota não permitida a partir de um serviço com identidade válida: deve ser negada e registrada.
- Tentar uma saída para destino fora da lista a partir de um serviço da malha: deve ser bloqueada.
- Conferir a vida útil e a cadeia dos certificados emitidos.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhuma chamada sem mTLS | Teste a partir de origem sem certificado falhando; modo estrito ativo |
| Política entre serviços aplicada | Chamada a rota não permitida negada, com registro no SIEM |
| Egress controlado | Saída para destino fora da lista bloqueada |
| Certificados curtos e ligados à PKI | Vida útil e cadeia conferidas em amostra de serviços |
| Entrada só pelo gateway | Varredura sem serviços expostos fora do gateway |

## Como apresentar e justificar

- **Para a diretoria:** "Hoje, se um sistema interno for invadido, ele consegue falar com todos os outros, embora precise de poucos. A proposta diz como limitar isso e quem opera a solução."
- **Para os desenvolvedores:** "Confiram o mapa: de quem o seu serviço precisa? O que não estiver na lista vai parar de funcionar."

## Checklist de revisão arquitetural

- [ ] Gateway de API para todo tráfego externo.
- [ ] mTLS estrito entre serviços, com data para sair do modo de transição.
- [ ] Certificados curtos, emitidos após atestação, CA ligada à PKI da empresa.
- [ ] Política serviço a serviço com negação por padrão.
- [ ] Egress negado por padrão e mediado por proxy.
- [ ] Telemetria dos proxies no SIEM.

## Questões de compreensão

**1.** Por que a mesh não substitui o gateway de API?

??? success "Resposta comentada"

    Porque protege outro tráfego e outra identidade: a mesh verifica serviços entre si; o gateway verifica usuários e clientes externos, aplica cotas por cliente, valida o contrato e publica só os endpoints inventariados.

**2.** Qual o risco de deixar o mTLS em modo de transição?

??? success "Resposta comentada"

    O serviço continua aceitando conexões sem identidade; qualquer processo que alcance a rede pode chamá-lo, e a política baseada em identidade deixa de valer para essas chamadas.

**3.** Por que o SP 800-204A pede certificados de vida curta e atestação antes da emissão?

??? success "Resposta comentada"

    Vida curta reduz a janela de uso de um certificado comprometido e diminui a dependência de revogação; a atestação condiciona a emissão da identidade a provas sobre a instância e a plataforma, de modo que uma instância que não as apresente não a recebe.

## Exercício de tomada de decisão

!!! question "Cenário: proteger o tráfego interno da API de lojistas"

    A Aurora tem 35 serviços no cluster da API de lojistas, mantidos por doze times, e quer impedir que um serviço comprometido alcance os demais. A equipe de plataforma tem quatro pessoas, e a mesh tomaria duas delas por seis meses. Nove dos doze times usam a mesma linguagem, com uma biblioteca de mTLS que a plataforma já mantém. Compare **A — mTLS implementado em bibliotecas em cada serviço, com certificados da PKI**, **B — service mesh, operada pela equipe de plataforma** e **C — políticas de rede do orquestrador, por namespace e rótulos, que a equipe já sabe operar** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

    As três foram especificadas assim:

    | Mecanismo | A | B | C |
    |:---|:---|:---|:---|
    | **Autenticação** de quem chama | mTLS pela biblioteca; três times ainda a escrevem | mTLS pela malha, em modo estrito no fim da transição | Nenhuma |
    | **Autorização** pela identidade de quem chama | Cada serviço mantém a sua lista | Regra central, que nega por padrão e libera as 61 ligações do mapa | Nenhuma |
    | **Restrição de tráfego** na rede | Não muda | Não muda | Por namespace e rótulo, com as mesmas 61 ligações |

**Objetivos avaliados:** Projetar mTLS entre serviços com identidades emitidas e rotacionadas automaticamente; avaliar quando uma service mesh compensa o custo operacional.

**Entrega esperada:** Matriz ponderada preenchida, os controles que tratam a falha do componente escolhido e o número de serviços ou a condição em que a recomendação mudaria, em até uma página.

**Critérios de avaliação:**

- A análise separa limitar o alcance por rede de comprovar quem chama.
- O custo considera os doze times e a equipe de plataforma de quatro pessoas.
- A falha na emissão de certificados tem alarme e teste de recuperação.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — mTLS em bibliotecas | B — Service mesh | C — Só políticas de rede |
    |:---|:---|:---|:---|:---|
    | Redução do movimento lateral | 3 | 2 | 3 | 2 |
    | Identidade comprovada entre serviços | 3 | 3 | 3 | 1 |
    | Esforço para os doze times | 2 | 2 | 3 | 3 |
    | Custo operacional para a plataforma | 2 | 2 | 1 | 3 |
    | **Total ponderado** | | **23** | **26** | **21** |

    - **Pesos:** reduzir o movimento lateral e comprovar identidade são o objetivo (peso 3); o esforço dos times e o custo da plataforma pesam 2.
    - **Recomendação: B.** A mesh, com o modo estrito e a regra central que o cenário descreve, entrega mTLS e política uniformes sem que doze times implementem a mesma coisa. Ela perde em custo para as outras duas. A prova quem chama, com uma biblioteca que já existe, mas não traz política central, e três times teriam de escrever a sua. C limita o alcance por rede, mas não comprova quem chama: um container comprometido com o rótulo certo passa.
    - **Entrega de referência:** controles — certificados de horas emitidos por CA intermediária, alarme de expiração e de falha de emissão e teste de recuperação do plano de controle; a entrada em modo estrito vem depois de um período de transição, com a lista de quem ainda chega sem mTLS; as 61 ligações viram regras por identidade, com negação por padrão; e as políticas de rede entram como reforço, para o tráfego que contorne o proxy. Condição — menos de dez serviços, ou plataforma sem capacidade de operar a malha.
    - **O dado a favor da outra opção:** a biblioteca pronta favorece A: nove times teriam mTLS em semanas, sem componente novo. As duas pessoas da plataforma são metade da equipe. Por isso B começa por pedidos e estornos, e a biblioteca segue em uso até cada serviço entrar na malha.
    - **Trade-off aceito e risco residual:** a plataforma, com quatro pessoas, passa a operar um componente crítico; uma falha na emissão de certificados pode parar a comunicação. O residual é tratado com mesh gerenciada ou suporte contratado, alarme de expiração e de falha de emissão, e teste de recuperação do plano de controle.
    - **O que mudaria a decisão:** se a biblioteca também aplicasse o mapa de chamadas, a nota de A em movimento lateral subiria para 3, e as duas empatariam em 26; se, além disso, os doze times usassem a mesma linguagem, A venceria por 28 a 26. Com menos de dez serviços, C acompanhada de mTLS só nas rotas críticas seria mais proporcional. Se a plataforma não puder ceder as duas pessoas, o caminho é A, com C.

    **Erros comuns:**

    - Supor que instalar a malha já traz política: há produtos que, sem configuração, aceitam tráfego sem mTLS e liberam todas as chamadas. O modo estrito e a regra que nega por padrão são trabalho de B, e sem eles as notas dela caem.
    - Adotar a mesh por padrão de mercado, sem olhar quem a opera.
    - Tratar o rótulo do container como identidade.
    - Deixar o mTLS em modo permissivo e considerar o tráfego protegido.

## Pontos-chave

- Gateway protege o norte-sul com identidade de usuário; mesh protege o leste-oeste com identidade de serviço.
- mTLS estrito, certificados curtos, atestação e CA ligada à PKI da empresa.
- Política entre serviços com negação por padrão; egress mediado.
- O modo de transição do mTLS precisa de data para acabar.
- A mesh tem custo operacional real; adote quando o número de serviços e times justificar.

## Referências

### Fundamentação principal

- NIST. *SP 800-204A — Building Secure Microservices-based Applications Using Service-Mesh Architecture*. Maio de 2020. *(PDF lido em 2026-11-04: Sec. 4.1 a 4.5.)*
- NIST. *SP 800-204 — Security Strategies for Microservices-based Application Systems*. *(Página oficial conferida.)*
- SPIFFE. *Concepts*. *(Lido; reconferido em 2026-10-29.)*
- Istio. *Security best practices*: modo permissivo por padrão, mTLS autentica e não autoriza, políticas de rede como reforço. <https://istio.io/latest/docs/ops/best-practices/security/> *(Parcialmente verificada: trechos citados, em 2026-12-17. É exemplo de um produto; a aula não o recomenda.)*
- IETF. *RFC 8705 — OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens*. *(Lida em 2026-11-04.)*
- NIST. *SP 800-207A — A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments*. *(PDF lido em 2026-10-29.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — IA-3(1), IA-9, SC-8(1), AC-4, SC-7(5), SC-12 e AU-12 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 6 e 12.

### Leitura complementar

- NIST. *SP 800-190 — Application Container Security Guide*.
- IETF. *RFC 9846 — TLS 1.3*. 2026.

### Aplicação prática

- Liste os serviços de uma aplicação que você conhece e escreva a política mínima entre eles: quem chama quem, em quais rotas, e quais destinos externos cada um precisa.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
