---
id: M12-L02
title: "Aula 02 — OWASP ASVS como especificação de requisitos"
public_title: "Módulo 12 — Aula 02 — OWASP ASVS como especificação de requisitos"
description: Como usar o OWASP ASVS 5.0 como base verificável de requisitos de segurança de aplicações — capítulos, níveis e identificadores versionados, construção de um perfil por tipo de aplicação, ligação com riscos e modelagem de ameaças, critérios de aceite e uso em contratos com fornecedores.
domain: application-security
tier: professional
status: published
prerequisites: [M12-L01, M04-L06]
objectives:
  - Explicar a estrutura do ASVS 5.0 e o formato versionado dos identificadores.
  - Construir um perfil de requisitos por tipo de aplicação, com nível escolhido por risco.
  - Ligar requisitos do ASVS a ameaças e a critérios de aceite verificáveis.
  - Usar o ASVS em contratos e na avaliação de software de terceiros.
minutes: 60
sources: [OWASP-ASVS-5, NIST-SP800-218, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [OWASP-API-TOP10-2023, OWASP-TM-PROJECT]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M12
---

# Aula 02 — OWASP ASVS como especificação de requisitos { #owasp-asvs-como-especificacao-de-requisitos }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 12 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M12-L02</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    "A aplicação deve ser segura" não é requisito: não diz o que construir nem como verificar. O **OWASP Application Security Verification Standard** (ASVS) é um catálogo de requisitos verificáveis de segurança de aplicações, organizado em capítulos e níveis, que serve para especificar, construir, testar e contratar. O arquiteto não aplica o ASVS inteiro: constrói um **perfil** — os capítulos que se aplicam ao tipo de aplicação, no nível que o risco justifica —, liga cada requisito às ameaças que ele trata e o transforma em critério de aceite. Esta aula continua o Módulo 4 — Aula 06, que levou ameaças a requisitos, e dá ao pipeline da Aula 01 o que verificar.

**Pré-requisitos:** [Secure SDLC e DevSecOps](01-secure-sdlc-devsecops.md) e [De ameaças a requisitos de segurança](../04-threat-modeling/06-threats-to-requirements.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Explicar a estrutura do ASVS 5.0 e o formato versionado dos identificadores.
- Construir um perfil de requisitos por tipo de aplicação, com nível escolhido por risco.
- Ligar requisitos do ASVS a ameaças e a critérios de aceite verificáveis.
- Usar o ASVS em contratos e na avaliação de software de terceiros.

## Conceito

### O que o ASVS é — e o que não é

A versão estável é a **5.0.0**, publicada em 30 de maio de 2025, sob licença CC BY-SA 4.0. O site do projeto lista três objetivos: servir de **métrica** para avaliar o grau de confiança em aplicações, de **orientação** para construir controles e de **base para especificar requisitos de verificação em contratos**.

O ASVS **não** é uma lista de riscos para conscientização, como os Top 10 da OWASP: é um padrão de requisitos. Os Top 10 dizem onde as aplicações costumam falhar; o ASVS diz o que precisa ser verdade para que não falhem — e como verificar.

### Estrutura

- **17 capítulos**, de V1 (*Encoding and Sanitization*) a V17 (*WebRTC*), entre eles V2 *Validation and Business Logic*, V6 *Authentication*, V8 *Authorization*, V15 *Secure Coding and Architecture* e V16 *Security Logging and Error Handling*. A lista completa deve ser lida no próprio padrão.
- **Três níveis cumulativos** (L1, L2 e L3): cada nível inclui os requisitos do anterior e acrescenta outros.
- **Identificadores** no formato `<capítulo>.<seção>.<requisito>` — por exemplo, `1.2.5` é um requisito da seção 1.2, *Injection Prevention*. Como os números podem mudar entre versões, o projeto recomenda citar com a versão: `v5.0.0-1.2.5`.

!!! warning "Fonte da estrutura"

    A versão, a data, a licença, os objetivos e o formato dos identificadores foram conferidos no site oficial do ASVS; a lista dos 17 capítulos, a definição dos níveis (o L2 exige todos os requisitos L1 e L2) e os requisitos citados, no texto do padrão no repositório oficial `OWASP/ASVS`, na tag `v5.0.0_release`. Antes de usar o perfil em contrato, confira os capítulos e os requisitos na versão citada.

## Fundamentos técnicos

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m12-l02-asvs-profile.mmd"
```

<figcaption>Figura 1 — A classificação da aplicação define o nível; nível, capítulos aplicáveis, exclusões registradas e requisitos próprios formam o perfil; cada requisito liga-se a uma ameaça do modelo e a um método de verificação, que gera evidência contra o critério de aceite; ameaça sem requisito é lacuna.</figcaption>
</figure>

### Do ASVS ao perfil

Um **perfil** é o subconjunto do ASVS que vale para um tipo de aplicação. Construí-lo é um trabalho de arquitetura, não de cópia:

1. **Classificar a aplicação:** dados tratados, exposição (internet, parceiros, interna), impacto de uma falha — a classificação de dados do Módulo 13 — Aula 01 e a análise de risco do Módulo 3.
2. **Escolher o nível** pela classificação. Um critério comum da organização evita que cada time escolha o seu: por exemplo, **L2 como base** para aplicações com dados pessoais ou financeiros expostas à internet, com **requisitos de L3 só nos fluxos** que movimentam dinheiro ou que expõem dados de saúde em grande volume. L3 em toda a aplicação fica para o caso em que quase todos os fluxos são desse tipo, ou em que um contrato ou regulador o exige.
3. **Selecionar os capítulos aplicáveis:** uma API sem interface web não precisa dos requisitos de navegador; uma aplicação sem WebRTC dispensa o V17. Cada capítulo excluído é registrado com o motivo.
4. **Acrescentar requisitos próprios** que o ASVS não cobre — regras de negócio, obrigações contratuais ou regulatórias.
5. **Ligar cada requisito a ameaças** do modelo da aplicação (Módulo 4) e a um **método de verificação**: teste automatizado, análise no pipeline, revisão de código ou teste manual.
6. **Fixar a versão** do ASVS no perfil e revisá-lo quando o padrão mudar.

### Requisito, ameaça e critério de aceite

| Ameaça (modelo da aplicação) | Requisito (perfil) | Verificação | Critério de aceite |
|:---|:---|:---|:---|
| Lojista lê transações de outro lojista trocando o identificador na URL | `v5.0.0-8.2.2` — acesso a cada dado só com permissão explícita sobre ele (nível 1) | Teste automatizado de autorização com dois lojistas | Acesso cruzado negado em 100% dos endpoints com identificador de objeto |
| Injeção em consulta ao banco | `v5.0.0-1.2.4` — consultas parametrizadas ou proteção equivalente (nível 1) | Análise estática e teste dinâmico | Nenhum achado confirmado de injeção; consultas parametrizadas |
| Conta assumida por credencial vazada | `v5.0.0-6.3.3` — autenticação multifator; no nível 3, com um fator de hardware (nível 2) | Teste da política de autenticação | MFA exigido nos fluxos definidos pelo perfil |
| Evento de fraude sem registro | `v5.0.0-16.3.2` — registro das recusas de autorização; no nível 3, de todas as decisões (nível 2) | Revisão do log em teste de ponta a ponta | Evento registrado com identidade, objeto e resultado |

V8 e V16 são **capítulos**; o que se verifica é o requisito, com versão e número completo. Se o texto mudar de exigência conforme o nível, como no 16.3.2, o perfil diz qual nível vale.

A tabela mostra o uso pretendido: o requisito é a ponte entre a ameaça e o teste. Ameaça sem requisito é lacuna. O contrário pede cuidado: um requisito **sem ameaça ligada** pode indicar que o modelo de ameaças está incompleto, e não que o requisito sobra. Três situações têm registros diferentes:

| Situação | Exemplo | Registro |
|:---|:---|:---|
| **Não aplicável** | Requisito de WebRTC numa API que não o usa | Motivo técnico, no relatório |
| **Aplicável e excluído** | Requisito do nível escolhido que a organização decide não cumprir agora | Exceção com dono do risco, compensação e validade |
| **Aplicável e não atendido** | Teste falhou | Achado, com prazo |

Só a primeira permite dizer que o nível foi atendido. Com as outras duas, o certo é "perfil baseado no nível L2, com estas exceções", e não "conforme ao L2". A OWASP não certifica produtos nem verificadores.

### ASVS em contratos e software de terceiros

Para software desenvolvido por terceiros ou adquirido, o perfil vira **anexo contratual**: "a solução atende ao perfil X, baseado no ASVS v5.0.0 nível L2, com as exclusões listadas; a evidência é o relatório de verificação, com o método de cada requisito". Isso transforma "o fornecedor garante a segurança" em algo que se pode verificar — e dá ao arquiteto uma lista objetiva para aceitar ou recusar a entrega.

## Exemplo empresarial

!!! example "Lumen Saúde — perfil para o portal do paciente"

    A Lumen contratou uma fábrica de software para refazer o portal do paciente, com acesso a resultados de exames. O contrato anterior dizia apenas "seguir boas práticas de segurança".

    O que a construção do perfil mostrou:

    - **Exclusões:** a fábrica pediu para excluir WebRTC e validação de arquivos. A primeira exclusão foi aceita, com motivo e gatilho para reavaliar: não há chamadas de vídeo nesta versão. A segunda foi recusada, porque o paciente envia pedidos médicos em PDF.
    - **Requisitos próprios:** registro de cada visualização de laudo, com o paciente e o profissional; consentimento do responsável para menores. O ASVS não traz nenhum dos dois.
    - **Verificação:** cada requisito com método e responsável. O relatório de verificação é critério de aceite de cada entrega, com o identificador versionado de cada requisito.
    - **Primeira entrega:** a verificação recusou dois requisitos de autorização. A correção entrou antes da produção, e não depois de um incidente.

    O portal tem quase todos os fluxos com o mesmo risco. **Em aberto:** como escolher o nível quando os fluxos de uma mesma aplicação têm riscos diferentes é o exercício desta aula, em outra empresa.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Requisito | "A aplicação deve ser segura" | Perfil do ASVS com nível, capítulos e exclusões justificadas |
| Escolha do nível | Cada time decide | Critério da organização ligado à classificação da aplicação |
| Rastreabilidade | Nenhuma | Ameaça → requisito → verificação → critério de aceite |
| Versão | Implícita | Identificadores citados com a versão do padrão |
| Terceiros | "Boas práticas" no contrato | Perfil como anexo e relatório de verificação como aceite |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na especificação de requisitos | Referência |
|:---|:---|:---|
| Requisitos na aquisição | Requisitos de segurança e de verificação explícitos em contratos de desenvolvimento e aquisição | SP 800-53: SA-4 (Acquisition Process) |
| Arquitetura de segurança | Requisitos ligados à arquitetura e às decisões registradas | SP 800-53: PL-8 (Security and Privacy Architectures) |
| Arquitetura e projeto do desenvolvedor | Projeto do fornecedor coerente com os requisitos especificados | SP 800-53: SA-17 (Developer Security and Privacy Architecture and Design) |
| Testes e avaliação | Verificação de cada requisito com método definido | SP 800-53: SA-11 (Developer Testing and Evaluation); SA-11(2) (Threat Modeling and Vulnerability Analyses) |
| Segurança de software de aplicação | Padrões de desenvolvimento seguro e verificação de terceiros | CIS v8.1: Controle 16 (Application Software Security) |
| Requisitos de segurança do desenvolvimento | Requisitos definidos para todo software desenvolvido ou adquirido | NIST SP 800-218: PO.1; OWASP ASVS 5.0 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o perfil vale para aplicações internas; o nível costuma ser menor, salvo quando tratam dados sensíveis ou dão acesso administrativo.
- **Cloud:** requisitos de configuração e de segredos do perfil se somam às políticas da plataforma (Módulos 9 e 10); o que a plataforma garante sai do perfil da aplicação e vira requisito herdado.
- **Híbrido e SaaS:** para SaaS, o perfil vira questionário e cláusula; o que não puder ser verificado diretamente precisa de evidência do fornecedor.

## Como especificar e implementar

- "Toda aplicação tem um perfil de requisitos baseado no ASVS, com versão citada, nível definido pelo critério da organização e exclusões justificadas."
- "Cada requisito do perfil aponta para as ameaças que trata e para um método de verificação com responsável."
- "Contratos de desenvolvimento e de aquisição incluem o perfil como anexo e o relatório de verificação como critério de aceite."
- "O perfil é revisado a cada mudança de versão do ASVS e a cada mudança significativa da aplicação."

## Trade-offs, limitações e antipadrões

- **Trade-off:** perfis por tipo de aplicação dão escala, mas escondem diferenças; uma aplicação atípica precisa de ajuste próprio.
- **Limitação:** o ASVS cobre a aplicação; infraestrutura, processos e cadeia de suprimentos precisam de outras referências (Aula 07; Módulos 9 a 11).
- **Antipadrão — aplicar o ASVS inteiro em L3** a toda aplicação: ninguém verifica, e o padrão vira documento ignorado.
- **Antipadrão — citar identificadores sem versão**, que mudam de significado entre versões.
- **Antipadrão — confundir ASVS com Top 10**: cobrir a lista de riscos mais comuns não equivale a atender requisitos verificáveis.

## Como validar

- Escolher uma aplicação e conferir se o perfil cita a versão, o nível, as exclusões e os motivos.
- Amostrar dez requisitos: cada um tem ameaça, método de verificação e evidência?
- Conferir num contrato recente se o perfil e o relatório de verificação são critério de aceite.
- Comparar o nível de base com a classificação da aplicação e a lista de fluxos em L3 com o modelo de ameaças.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Perfil completo | Versão do ASVS, nível, capítulos aplicáveis e exclusões com motivo |
| Rastreabilidade | Amostra de requisitos com ameaça, método de verificação e evidência |
| Nível coerente com o risco | Nível de base igual ao exigido pelo critério para a classificação da aplicação, e lista dos fluxos que recebem requisitos de L3, com o motivo |
| Contratos verificáveis | Perfil anexado e relatório de verificação usado como aceite |

## Como apresentar e justificar

- **Para a diretoria:** "Paramos de comprar software com a promessa de 'boas práticas'. O contrato diz exatamente o que precisa ser verdade e como vamos conferir antes de pagar."
- **Para os desenvolvedores:** "O perfil é a lista do que vocês precisam atender, com o teste de cada item. Não há surpresa no fim."

## Checklist de revisão arquitetural

- [ ] Perfil com versão citada do ASVS.
- [ ] Nível escolhido por critério da organização.
- [ ] Exclusões de capítulos justificadas.
- [ ] Requisitos ligados a ameaças e a métodos de verificação.
- [ ] Requisitos próprios para regras de negócio e obrigações.
- [ ] Perfil e relatório de verificação em contratos.

## Questões de compreensão

**1.** Por que citar `v5.0.0-1.2.5` em vez de `1.2.5`?

??? success "Resposta comentada"

    Porque os identificadores podem mudar entre versões do ASVS; a versão garante que o requisito citado no perfil ou no contrato seja exatamente o pretendido.

**2.** Qual a diferença entre o ASVS e um Top 10 da OWASP?

??? success "Resposta comentada"

    O Top 10 é uma lista de riscos frequentes para conscientização; o ASVS é um padrão de requisitos verificáveis, organizado em capítulos e níveis, para especificar, construir, testar e contratar.

**3.** O que fazer com um requisito do perfil que não se liga a nenhuma ameaça do modelo?

??? success "Resposta comentada"

    Reavaliar: ou o modelo de ameaças está incompleto e precisa da ameaça, ou o requisito não se aplica e deve sair do perfil, com o motivo registrado.

## Exercício de tomada de decisão

!!! question "Cenário: nível do perfil para a API de lojistas da Aurora"

    A Aurora vai especificar o perfil de requisitos da API de lojistas, que consulta transações, emite estornos e expõe dados de portadores mascarados. O modelo de ameaças põe no topo o estorno abusado e a conta assumida; no levantamento do time, parte dos requisitos que tratam os dois é de nível 3.

    São doze serviços, um por time, e 60 dias de verificação por semestre para todos. Verificar um serviço toma 1 dia no nível 1, 3 dias no nível 2 e 8 dias no nível 3. Um teste de invasão num serviço toma 8 dias. Três serviços têm fluxo de estorno ou de autenticação; acrescentar só neles os requisitos de nível 3 toma mais 2 dias por serviço. Se o nível variar por fluxo, um arquiteto classifica cada endpoint novo: cerca de 20 por semestre, meio dia cada.

    Compare **A — nível 1 em todos os serviços, com teste de invasão semestral nos três serviços críticos**, **B — nível 2 em todos, com requisitos de nível 3 em parte dos fluxos** e **C — nível 3 em todos os serviços** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Construir um perfil de requisitos com nível escolhido por risco; ligar requisitos do ASVS a ameaças e a critérios verificáveis.

**Entrega esperada:** Matriz ponderada preenchida, a conta de dias de verificação das três opções, a regra que define o nível de um fluxo e dois requisitos do perfil ligados a uma ameaça e à forma de verificação, em até uma página.

**Critérios de avaliação:**

- A conta mostra dias necessários e disponíveis em cada opção.
- A regra decide sozinha o caso de um endpoint novo.
- Cada requisito é citado pelo identificador completo, com a versão, e diz a ameaça que trata e quem o verifica, no pipeline ou em revisão.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — L1 com teste de invasão | B — L2 com L3 em parte dos fluxos | C — L3 em todos |
    |:---|:---|:---|:---|:---|
    | Cobertura das ameaças do topo do modelo | 3 | 2 | 3 | 3 |
    | Viabilidade da verificação | 2 | 3 | 2 | 1 |
    | Esforço de manutenção do perfil | 1 | 3 | 1 | 2 |
    | Clareza para contratos e auditoria | 1 | 1 | 3 | 3 |
    | **Total ponderado** | | **16** | **17** | **16** |

    - **Conta de verificação:** A, 12 × 1 + 3 × 8 = **36 dias**. B, 12 × 3 + 3 × 2 + 20 × 0,5 = **52 dias**: cabe, com 8 de folga. C, 12 × 8 = **96 dias**, acima dos 60.
    - **Pesos:** o perfil existe para tratar os riscos do modelo (peso 3); sem capacidade, o requisito não é verificado (peso 2); manutenção e clareza pesam 1.
    - **Recomendação: B,** por um ponto. C cobre as mesmas ameaças, mas pede 36 dias que não existem: parte dos requisitos ficaria só no papel. A é a mais simples e barata, e o teste de invasão acha falhas reais nos três serviços críticos; mas acha depois de prontas, não diz o que o time devia ter feito, e os outros nove serviços, que também expõem dados de portadores, ficam no mínimo.
    - **A nota que decide:** com um ponto de margem, tudo depende do 2 de A em cobertura. Ele se sustenta porque o teste de invasão semestral vê três dos doze serviços, duas vezes por ano, e os outros nove, que também expõem dados de portadores, ficam sem os requisitos de nível 2. Quem der 3 a A nesse critério chega a 19, e A vence; precisa então explicar o que protege os nove. Essa resposta vale o mesmo, se a explicação citar o cenário.
    - **Entrega de referência:** regra — todo endpoint que altera valor financeiro, e todo fluxo de autenticação, recebe os requisitos de L3. Dois requisitos, na tabela abaixo. O primeiro é de nível 1 e vale nas três opções; o segundo mostra o que a regra acrescenta.

        | Requisito | Ameaça | Verificação | Critério de aceite |
        |:---|:---|:---|:---|
        | `v5.0.0-8.2.2` (nível 1) | Acesso cruzado entre lojistas | Teste automatizado no pipeline, com dois lojistas | 100% dos endpoints com identificador de objeto negam o objeto do outro |
        | `v5.0.0-16.3.2`, no texto do nível 3, nos endpoints de estorno | Estorno abusado sem rastro | Teste de ponta a ponta, com revisão do log pelo time de segurança | Toda decisão de autorização, aceita ou recusada, registrada com quem, objeto, resultado e horário em UTC, sem dado de portador |

    - **Trade-off aceito e risco residual:** B é a pior opção em manutenção: gasta 10 dias por semestre só para classificar, e um fluxo mal classificado fica em L2 sem que ninguém perceba. O residual é tratado com a regra automática para endpoints que alteram valor e com a revisão do perfil a cada mudança significativa.
    - **O que mudaria a decisão:** com metade dos serviços tendo estorno ou autenticação e 40 endpoints novos por semestre, B passaria a 68 dias e deixaria de caber; com 100 dias disponíveis, C ficaria mais simples do que manter a fronteira; numa API só de consulta, sem estorno, B dispensaria os acréscimos de L3; uma exigência contratual de L3 inteiro funcionaria como filtro.

    **Erros comuns:**

    - Escolher o nível mais alto por segurança e criar requisitos que ninguém verifica.
    - Citar um capítulo, como V8, no lugar do requisito.
    - Citar requisito sem a versão do ASVS, o que muda o seu significado na edição seguinte.
    - Listar os fluxos críticos uma vez e não dizer como a lista cresce.

## Pontos-chave

- O ASVS é um padrão de requisitos verificáveis, não uma lista de riscos.
- Use um perfil: capítulos aplicáveis, nível por critério da organização, exclusões justificadas.
- Cite os requisitos com a versão.
- Cada requisito liga uma ameaça a um método de verificação e a um critério de aceite.
- Em contratos, o perfil é anexo e o relatório de verificação é aceite.

## Referências

### Fundamentação principal

- OWASP. *Application Security Verification Standard 5.0.0*. 30/05/2025. *(Site oficial conferido em 2026-10-28 e 2026-11-04: versão, data, licença, objetivos e formato dos identificadores; capítulos, níveis e os requisitos 1.2.5 e 6.2.1 conferidos em 2026-11-04, e 1.2.4, 6.3.3, 8.2.2 e 16.3.2 em 2026-12-17, no texto do padrão, repositório oficial OWASP/ASVS, tag `v5.0.0_release`.)*
- NIST. *SP 800-218 — SSDF Version 1.1*. *(PDF lido em 2026-11-04: PO.1.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SA-4, PL-8, SA-17, SA-11 e SA-11(2) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 16.

### Leitura complementar

- OWASP. *API Security Top 10 — 2023*.
- OWASP. *Threat Modeling Project*.

### Aplicação prática

- Monte o perfil de uma aplicação do seu contexto: nível, capítulos excluídos com motivo, dez requisitos ligados a ameaças e o método de verificação de cada um.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
