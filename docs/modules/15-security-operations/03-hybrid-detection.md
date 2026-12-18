---
id: M15-L03
title: "Aula 03 — Detecção em ambientes híbridos"
public_title: "Módulo 15 — Aula 03 — Detecção em ambientes híbridos"
description: Detectar ataques que atravessam datacenter, provedor de identidade e nuvens — resolução de identidade entre planos, detecções que cruzam ambientes, engenharia de detecção guiada por ameaças, regras como código com testes, living off the land, estratégias de detecção do ATT&CK e cobertura medida por técnica priorizada.
domain: security-operations
tier: architect
status: published
prerequisites: [M15-L02, M06-L05]
objectives:
  - Correlacionar a mesma identidade entre AD, provedor de identidade em nuvem e contas de nuvem.
  - Projetar detecções para os movimentos que atravessam ambientes.
  - Organizar a engenharia de detecção como código, com backlog guiado por ameaças e testes.
  - Medir a cobertura por técnica priorizada, e não por porcentagem do ATT&CK.
minutes: 60
sources: [CISA-LOTL-2024, ASD-EVENT-LOGGING-2024, MITRE-ATTACK, SIGMA-RULES, ASD-SIEM-SOAR-2025, NIST-SP800-53]
further_reading: [MS-KERBEROASTING-2024, AWS-CLOUDTRAIL-ORG-TRAIL, GCP-AUDIT-LOGS]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 03 — Detecção em ambientes híbridos { #deteccao-em-ambientes-hibridos }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">60 min · ID técnico: M15-L03</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    O atacante não respeita a fronteira entre o datacenter e a nuvem: rouba uma credencial no Active Directory, entra no provedor de identidade em nuvem, assume um papel numa conta da AWS e apaga os rastros onde der. Cada plano registra do seu jeito e chama o mesmo usuário por um nome diferente. Esta aula trata da detecção que **atravessa os planos**: resolução de identidade, detecções para os movimentos entre ambientes, *living off the land* e uma engenharia de detecção organizada como código — backlog guiado pelas ameaças, regras versionadas em formato aberto como o Sigma, testes com a técnica emulada, ajuste e retirada. A cobertura é medida pelas técnicas que importam, cada uma com dado, regra e teste.

**Pré-requisitos:** [SIEM, SOAR, XDR e EDR](02-siem-soar-xdr-edr.md) e [Identidade híbrida: Active Directory, Microsoft Entra ID e provedores cloud](../06-iam/05-hybrid-identity.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Correlacionar a mesma identidade entre AD, provedor de identidade em nuvem e contas de nuvem.
- Projetar detecções para os movimentos que atravessam ambientes.
- Organizar a engenharia de detecção como código, com backlog guiado por ameaças e testes.
- Medir a cobertura por técnica priorizada, e não por porcentagem do ATT&CK.

## Conceito

### Uma identidade, vários nomes

| Plano | Como o usuário aparece | Exemplo |
|:---|:---|:---|
| Active Directory | Nome da conta e SID | `AURORA\mfaria` |
| Provedor de identidade em nuvem | UPN e identificador do objeto | `mfaria@aurora.example` |
| Conta de nuvem federada | Papel assumido e nome da sessão | papel `OpsAdmin`, sessão `mfaria@aurora.example` |
| Endpoint | Usuário local e host | `mfaria` em `NB-0231` |

Sem uma **resolução de identidade** — a tabela que liga esses nomes à mesma pessoa ou conta de serviço, alimentada pelo IGA e pelo provedor de identidade —, a correlação entre planos não acontece.

### Movimentos que atravessam ambientes

Técnicas do ATT&CK (v20) que costumam aparecer na passagem entre planos:

| Movimento | Técnica | Detecção |
|:---|:---|:---|
| Credencial de serviço roubada no AD | T1558.003 (*Kerberoasting*) | Pedidos de ticket para contas de serviço com **cifra fraca, em volume anormal ou fora da linha de base** de quem pede; depois, entrada dessa conta onde ela nunca entrou. Só a cifra fraca não basta: com AES, uma senha fraca continua quebrável, e a regra não dispara |
| Uso de conta válida na nuvem | T1078.004 (*Cloud Accounts*) | Conta sincronizada do AD entrando em nuvem fora do padrão, ou assumindo papel novo |
| Persistência com conta nova | T1136.003 (*Create Account: Cloud Account*) | Criação de conta ou chave de acesso por identidade que não faz isso |
| Forja de tokens de federação | T1606.002 (*Forge Web Credentials: SAML Tokens*) | Tokens aceitos sem entrada correspondente no provedor; mudança no certificado de assinatura |
| Desligar a defesa | T1685 (*Disable or Modify Tools*) | Agente de EDR parado; política de registro alterada (alerta de silêncio, Aula 01) |
| Apagar ou desligar registros | T1685.005 e T1685.006 (limpeza de logs); T1685.002 (*Disable or Modify Cloud Log*); T1070 para outros rastros | Limpeza de logs; trilha de auditoria da nuvem desligada; histórico de comandos apagado |

### *Living off the land*

O guia conjunto de 2024 descreve atacantes que usam as ferramentas nativas do ambiente para não disparar antivírus. A detecção depende de **linha de base**: que ferramentas administrativas são usadas, por quem, em que hosts e com que linhas de comando; um conjunto mínimo de ferramentas aprovadas, com alerta ou bloqueio para as demais; análise de comportamento de usuários e entidades (UEBA); e, na nuvem, registro de todas as operações do plano de controle, inclusive em serviços e regiões não usados.

### Estratégias de detecção no ATT&CK

Desde a v18 (outubro de 2025), as *data sources* do ATT&CK foram descontinuadas. O framework organiza a detecção em **estratégias de detecção** — abordagens de alto nível para detectar uma técnica, que agrupam *analytics* por plataforma. Para o arquiteto, a consequência é prática: a técnica é o ponto de partida, e cada plataforma (Windows, Entra ID, AWS) precisa da sua análise.

## Fundamentos técnicos

### Correlação entre planos e regras como código

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l03-hybrid-detection.mmd"
```

<figcaption>Figura 1 — Eventos do AD, do provedor de identidade em nuvem e das contas de nuvem passam pela resolução de identidade, que liga os nomes à mesma conta; as regras de detecção correlacionam a sequência entre planos; as regras vivem num repositório, saem do backlog guiado pelas ameaças, passam por revisão e por teste com a técnica emulada antes de ir à plataforma, e voltam ao repositório para ajuste ou retirada.</figcaption>
</figure>

### O ciclo da engenharia de detecção

1. **Backlog guiado por ameaças:** técnicas priorizadas pelo modelo de ameaças e pela inteligência sobre quem ataca o setor.
2. **Hipótese e dado:** que comportamento revela a técnica e em que fonte ele nasce; se o dado não existe, o pedido vai à política de registro (Aula 01).
3. **Regra como código:** num formato aberto como o **Sigma** — YAML com `logsource`, `detection`, `condition`, `level` e `tags` com o prefixo `attack.` —, convertido para a linguagem de cada plataforma; versionada, com revisão por pares.
4. **Teste:** eventos de exemplo no pipeline e emulação da técnica em ambiente de teste.
5. **Implantação e ajuste:** acompanhamento de falsos positivos e falsos negativos; o guia de SIEM e SOAR de 2025 recomenda ajuste contínuo e retirada de regras obsoletas.
6. **Documentação para o analista:** o que a regra significa e o que fazer — o runbook do caso.

### Medir a cobertura

"Cobrimos 70% do ATT&CK" não diz nada útil. A medida que importa é, para cada técnica priorizada:

| Técnica | Dado disponível | Regra | Último teste | Resultado |
|:---|:---|:---|:---|:---|
| T1558.003 | Sim, nos controladores de domínio | Sim | 2026-10 | Detectou |
| T1606.002 | Parcial — falta o evento do provedor | Não | — | Lacuna |
| T1685 | Sim | Sim | 2026-09 | Detectou com atraso |

A tabela leva direto às ações: pedir o dado, escrever a regra, refazer o teste.

## Exemplo empresarial

!!! example "Aurora Pagamentos — três alertas que eram um ataque"

    Numa revisão pós-incidente, a Aurora encontrou três alertas de severidade média em três ferramentas: pedidos de ticket com cifra fraca no AD, entrada de uma conta de serviço no provedor de identidade em nuvem a partir de um IP de hospedagem e criação de uma chave de acesso numa conta da AWS. Cada analista fechou o seu como falso positivo.

    O que a revisão mostrou:

    - **Identidade:** a mesma conta aparecia com três nomes, um em cada ferramenta. Ninguém tinha como ver que era uma só.
    - **Regras:** as três eram as que vinham de fábrica. Nenhuma olhava para outro ambiente, e nenhuma tinha sido testada desde a instalação.
    - **O que quase escapou:** em outros 14 pedidos de ticket para contas de serviço, a cifra era forte, e o alerta nem existiu. Só o volume, fora do normal para aquela estação, chamaria a atenção.
    - **Correção do caso, já feita:** a conta de serviço virou conta gerenciada, e a chave de acesso foi revogada.
    - **Em aberto:** quem escreve e mantém as detecções daqui em diante, e como, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Identidade | Nome diferente em cada ferramenta | Resolução de identidade entre planos |
| Regras | Padrão do fornecedor, por plataforma | Backlog guiado por ameaças, regras de sequência entre planos |
| Ferramentas nativas | Ignoradas | Linha de base, conjunto mínimo e UEBA |
| Ciclo de vida | Regra criada e esquecida | Regra como código, revisão, teste, ajuste e retirada |
| Cobertura | Porcentagem do ATT&CK | Dado, regra e teste por técnica priorizada |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na detecção híbrida | Referência |
|:---|:---|:---|
| Monitoramento e correlação | Correlação de eventos entre planos | SP 800-53: SI-4 (System Monitoring); SI-4(16) (Correlate Monitoring Information); AU-6(3) (Correlate Audit Record Repositories) |
| Análise de comportamento | Linha de base e UEBA contra *living off the land* | SP 800-53: IR-4(13) (Behavior Analysis) |
| Indicadores de comprometimento | Uso de indicadores na detecção | SP 800-53: SI-4(24) (Indicators of Compromise) |
| Monitoramento contínuo | Cobertura acompanhada como indicador | SP 800-53: CA-7 (Continuous Monitoring) |
| Alertas e ajuste | Alertas centralizados e regras ajustadas | CIS v8.1: Controle 8 e Controle 13 |
| Técnicas e detecção | Backlog e estratégias de detecção por técnica | MITRE ATT&CK v20 |
| Formato de regra | Regras independentes de fornecedor | Sigma |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** controladores de domínio e estações administrativas concentram as detecções de credenciais.
- **Cloud:** o plano de controle e os serviços nativos de detecção de cada provedor são as fontes; papéis assumidos exigem rastrear a identidade de origem da sessão.
- **Híbrido:** a resolução de identidade e as regras de sequência são o que distingue a detecção híbrida de três detecções isoladas.

## Como especificar e implementar

- "A plataforma de detecção mantém resolução de identidade entre AD, provedor de identidade em nuvem e contas de nuvem, alimentada pelo IGA."
- "As técnicas priorizadas pelo modelo de ameaças têm, cada uma, dado disponível, regra versionada e teste com data; lacunas são registradas com plano."
- "Regras de detecção vivem em repositório, em formato aberto quando possível, com revisão por pares e teste com eventos de exemplo antes da implantação."
- "Há linha de base das ferramentas administrativas por papel, com alerta para uso fora dela."
- "O plano de controle de todas as contas e regiões, inclusive as não usadas, é registrado."

## Trade-offs, limitações e antipadrões

- **Trade-off:** regras de sequência reduzem ruído e aumentam o atraso — a detecção espera o segundo evento; técnicas críticas mantêm também a regra isolada.
- **Limitação:** a conversão de regras abertas para cada plataforma não é perfeita; o teste na plataforma de destino continua obrigatório.
- **Antipadrão — medir cobertura em porcentagem do ATT&CK.**
- **Antipadrão — regra sem teste,** que só se sabe que não funciona no incidente.
- **Antipadrão — fechar alertas isolados sem olhar a identidade nos outros planos.**

## Como validar

- Emular a sequência *Kerberoasting* → entrada em nuvem → chave nova num ambiente de teste e conferir o caso crítico.
- Revisar a tabela de cobertura e conferir a data do último teste de cada técnica priorizada.
- Conferir que uma regra nova não vai à produção sem revisão e teste no pipeline.
- Executar uma ferramenta administrativa fora da linha de base e conferir o alerta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Resolução de identidade | Caso com a mesma identidade nos três planos |
| Detecção entre planos | Sequência emulada gerando caso crítico |
| Regras como código | Histórico de revisão e teste da última regra implantada |
| Cobertura por técnica | Tabela atualizada com dado, regra e teste |
| *Living off the land* | Alerta para ferramenta fora da linha de base |

## Como apresentar e justificar

- **Para a diretoria:** "O ataque foi visto três vezes e fechado três vezes, porque cada ferramenta via só um pedaço. Pedimos que decidam quem fica responsável por juntar os pedaços."
- **Para os times:** "Nenhuma das três regras tinha sido testada desde a instalação. Qual das que vocês usam hoje vocês já viram disparar?"

## Checklist de revisão arquitetural

- [ ] Resolução de identidade entre planos.
- [ ] Regras de sequência para os movimentos entre ambientes.
- [ ] Linha de base de ferramentas administrativas.
- [ ] Backlog guiado por ameaças e regras como código.
- [ ] Teste antes da implantação; ajuste e retirada.
- [ ] Cobertura por técnica com dado, regra e teste.

## Questões de compreensão

**1.** Por que a resolução de identidade é a base da detecção híbrida?

??? success "Resposta comentada"

    Porque cada plano chama a mesma conta por um nome diferente; sem ligar esses nomes, eventos do mesmo ataque parecem de contas diferentes, e a sequência entre planos nunca é vista.

**2.** Por que "porcentagem do ATT&CK coberta" é uma má medida?

??? success "Resposta comentada"

    Porque trata todas as técnicas como iguais e conta regras que talvez nunca tenham sido testadas. A medida útil é, para as técnicas priorizadas, se há dado, regra e teste recente com resultado.

**3.** O que a engenharia de detecção ganha ao tratar regras como código?

??? success "Resposta comentada"

    Versionamento, revisão por pares, teste automatizado com eventos de exemplo antes da implantação e histórico para ajuste e retirada — o mesmo rigor aplicado a qualquer software que pode falhar silenciosamente.

## Exercício de tomada de decisão

!!! question "Cenário: a engenharia de detecção da Aurora"

    Depois dos três alertas fechados, a Aurora vai decidir como produzir e manter as detecções do ambiente híbrido. A última vaga de engenheiro de detecção da Aurora ficou aberta por cinco meses. O serviço gerenciado tem seis engenheiros, que atendem outros 40 clientes, e pode começar em dois meses. Compare **A — engenharia de detecção interna, com um engenheiro dedicado**, **B — as regras padrão de cada ferramenta, mantidas pelos fornecedores, com teste e ajuste mensal pela Aurora** e **C — regras escritas e mantidas pelo serviço gerenciado** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Organizar a engenharia de detecção como código, com backlog guiado por ameaças e testes; correlacionar a mesma identidade entre ambientes.

**Entrega esperada:** Matriz ponderada preenchida, os dois primeiros itens do backlog com técnica, fontes necessárias e teste e a chave usada para ligar a identidade entre AD, IdP e nuvem, em até uma página.

**Critérios de avaliação:**

- Os itens do backlog vêm do ataque que passou e do modelo de ameaças.
- Cada detecção tem um teste que a faz disparar.
- A proposta diz o que cobre o ambiente até a opção escolhida estar pronta.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Engenharia interna como código | B — Regras padrão | C — Regras pelo provedor |
    |:---|:---|:---|:---|:---|
    | Relevância para as ameaças da Aurora | 3 | 3 | 2 | 2 |
    | Qualidade e manutenção das regras | 2 | 2 | 2 | 3 |
    | Correlação entre planos | 2 | 3 | 1 | 2 |
    | Prazo até as regras novas funcionarem | 1 | 1 | 3 | 2 |
    | Custo | 1 | 1 | 3 | 2 |
    | **Total ponderado** | | **21** | **18** | **20** |

    - **Pesos:** a falha foi não ver o ataque que importa (peso 3); a qualidade das regras e a correlação entre planos pesam 2; prazo e custo pesam 1, porque o ambiente de pagamentos justifica o investimento e as regras padrão cobrem a espera.
    - **Recomendação: A.** É por um ponto, e ela perde em três critérios. Um engenheiro sozinho mantém pior do que uma equipe de seis, demora mais a começar e custa mais. A vence porque o modelo de ameaças e a identidade única são da Aurora, e o provedor divide a atenção com 40 clientes. B, testada todo mês, teria evitado a regra morta, mas continua a olhar um ambiente de cada vez.
    - **Entrega de referência:** item 1 — T1558.003, com eventos de ticket dos controladores de domínio e dois testes numa conta de teste: um pedido com cifra fraca e uma sequência de pedidos com AES, em volume acima da linha de base; item 2 — T1078.004, com entradas do provedor de identidade e teste de acesso da conta de serviço por endereço nunca visto. Chave — identificador único do IGA, ligado ao SID, ao UPN e ao nome da sessão na nuvem. Até lá, valem as regras padrão das ferramentas.
    - **O dado a favor da outra opção:** cinco meses sem ninguém é o maior risco de A, e o ponto forte de C. Até a contratação, o serviço gerenciado escreve as duas primeiras detecções, no repositório da Aurora, para que nada precise ser refeito. Sem contratação em oito meses, C com esse repositório vira a solução permanente.
    - **Trade-off aceito e risco residual:** a Aurora depende de uma pessoa, e o backlog avança devagar no início. O residual é tratado mantendo as regras padrão das ferramentas enquanto as próprias não existem e priorizando as seis técnicas do quadro de movimentos entre ambientes.
    - **O que mudaria a decisão:** se o provedor aceitar escrever a partir do modelo de ameaças da Aurora, com as regras no repositório dela, a relevância de C sobe para 3, e C vence por 23 a 21; um XDR que já correlacione os três planos reduziria o peso da correlação.

    **Erros comuns:**

    - Contar regras ativas como medida de cobertura.
    - Escrever a detecção num só plano e perder o movimento entre ambientes.
    - Deixar as regras sob controle exclusivo do provedor.

## Pontos-chave

- O mesmo usuário tem nomes diferentes em cada plano; a resolução de identidade os liga.
- Regras de sequência veem o ataque que atravessa ambientes.
- *Living off the land* se detecta por linha de base e comportamento.
- Engenharia de detecção como código: backlog, revisão, teste, ajuste, retirada.
- Cobertura por técnica priorizada, com dado, regra e teste.

## Referências

### Fundamentação principal

- CISA, NSA, FBI e parceiros. *Identifying and Mitigating Living Off the Land Techniques*. Fevereiro de 2024. *(Lido em 2026-11-04.)*
- ASD's ACSC, CISA e parceiros. *Best Practices for Event Logging and Threat Detection*. 2024.
- MITRE. *ATT&CK* v20 — T1558.003, T1078.004, T1136.003, T1606.002, T1685 (.002, .005, .006) e T1070; páginas de *data sources* e *detection strategies* lidas em 2026-11-04.
- SigmaHQ. *Sigma — Rules*. *(Lido em 2026-11-04.)*
- ASD's ACSC, CISA e parceiros. *Implementing SIEM and SOAR Platforms: Practitioner Guidance*. 2025.
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SI-4, SI-4(16), SI-4(24), AU-6(3), IR-4(13) e CA-7 conferidos no catálogo OSCAL.

### Leitura complementar

- Microsoft. *Kerberoasting — orientação de mitigação*.
- AWS. *CloudTrail — trilha da organização*; Google Cloud. *Cloud Audit Logs*.

### Aplicação prática

- Escolha três técnicas do modelo de ameaças de uma organização que você conhece e preencha a tabela de cobertura — dado, regra, último teste, resultado — para cada plano onde a técnica pode acontecer.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
