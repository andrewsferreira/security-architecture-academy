---
id: M13-L02
title: "Aula 02 — Criptografia at rest, in transit e in use"
public_title: "Módulo 13 — Aula 02 — Criptografia at rest, in transit e in use"
description: Onde e contra quê a criptografia protege — camadas de cifragem em repouso (disco, serviço de armazenamento, banco, campo e cliente), TLS conforme o NIST SP 800-52 Rev. 2, proteção de dados em uso com computação confidencial, módulos validados pelo FIPS 140-3 e a transição para a criptografia pós-quântica do NIST IR 8547.
domain: data-security
tier: professional
status: published
prerequisites: [M13-L01, M01-L04]
objectives:
  - Escolher a camada de cifragem em repouso pela ameaça que se quer tratar.
  - Especificar TLS para tráfego externo e interno conforme o NIST SP 800-52 Rev. 2.
  - Avaliar quando a computação confidencial protege dados em uso e o que ela não cobre.
  - Planejar a transição para algoritmos pós-quânticos com agilidade criptográfica.
minutes: 75
sources: [NIST-SP800-52-R2, NIST-FIPS-140-3, NIST-IR-8547-FINAL, NIST-PQC-STATEMENT-2026-12, NIST-FIPS-203, CCC-ABOUT, AZURE-ENCRYPTION-OVERVIEW, AZURE-CONFIDENTIAL-COMPUTING, RFC-9846, AWS-KMS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [NIST-SP800-57-PT1-R5, AWS-KMS-XKS]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 02 — Criptografia at rest, in transit e in use { #criptografia-at-rest-in-transit-e-in-use }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M13-L02</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    "Os dados são cifrados" não diz muito: cifrados **onde**, **por quem**, com **qual chave** e **contra qual ameaça**? A cifragem de disco protege contra o roubo da mídia, mas não contra quem consulta o banco com uma credencial válida; a cifragem no campo protege contra o administrador do banco, mas obriga a aplicação a gerir chaves. Em trânsito, o NIST SP 800-52 Rev. 2 define versões e conjuntos de cifras aceitáveis de TLS. Em uso, a **computação confidencial** executa o processamento em um ambiente de execução confiável atestado por hardware. E o horizonte da **criptografia pós-quântica**, com o calendário final do NIST IR 8547 (outubro de 2026), torna a **agilidade criptográfica** um requisito de arquitetura.

**Pré-requisitos:** [Classificação e ciclo de vida de dados](01-data-classification-lifecycle.md) e [Criptografia aplicada](../01-security-fundamentals/04-applied-cryptography.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher a camada de cifragem em repouso pela ameaça que se quer tratar.
- Especificar TLS para tráfego externo e interno conforme o NIST SP 800-52 Rev. 2.
- Avaliar quando a computação confidencial protege dados em uso e o que ela não cobre.
- Planejar a transição para algoritmos pós-quânticos com agilidade criptográfica.

## Conceito

### Em repouso: a camada define a ameaça tratada

| Camada | Quem decifra | Protege contra | Não protege contra |
|:---|:---|:---|:---|
| **Disco ou volume** | Sistema operacional ou hipervisor | Roubo ou descarte da mídia física | Qualquer acesso pelo sistema em execução |
| **Serviço de armazenamento** (objetos, bancos gerenciados) | O serviço, com chave do provedor ou da organização | Acesso à mídia do provedor; com chave da organização, também o uso fora da política da chave | Quem tem permissão de leitura no serviço, salvo onde o serviço confere esse leitor na chave (Aula 07) |
| **Banco de dados (cifragem transparente)** | O motor do banco | Cópias de arquivos de dados e backups fora do banco | Consultas por usuários do banco, inclusive administradores |
| **Campo ou aplicação** | A aplicação, com chave em cofre | Administrador do banco, consultas diretas, vazamento de cópias | A própria aplicação comprometida |
| **Cliente** (antes de enviar ao serviço) | Só o cliente | O próprio provedor do serviço | Perda da chave pelo cliente — o dado fica irrecuperável |

Quanto mais perto da aplicação, maior a proteção contra quem administra a infraestrutura — e maior o custo: busca, indexação e relatórios ficam mais difíceis, e a gestão de chaves passa para quem desenvolve. A escolha começa pela pergunta "de quem estou protegendo este dado?" e termina em outra: "essa pessoa controla o lugar onde ele é decifrado?". Cifrar no campo não protege contra quem pode implantar código na aplicação, abrir o seu console ou usar a sua identidade.

### Em trânsito: TLS com configuração definida

O NIST SP 800-52 Rev. 2 (agosto de 2019) orienta a configuração de TLS em sistemas do governo dos EUA — e é a referência mais citada para configurações seguras em geral:

- Servidores **devem** usar TLS 1.2 e suportar TLS 1.3 desde 1º de janeiro de 2024; servidores de uso só governamental **não devem** usar TLS 1.0, SSL 3.0 nem SSL 2.0, e o uso de TLS 1.0 e 1.1 é desencorajado nos demais.
- Só conjuntos de cifras compostos por algoritmos aprovados; preferir chaves **efêmeras** (DHE/ECDHE), que dão sigilo futuro, e modos **AEAD** (GCM, CCM) a CBC; 3DES não é mais permitido.
- Pelo menos 112 bits de segurança; certificados X.509 v3, com RSA de 2048 bits ou mais ou ECDSA com P-256 ou P-384.

O TLS 1.3 é especificado pela RFC 9846 (2026), que tornou obsoleta a RFC 8446. Dentro da rede, o tráfego entre serviços também é cifrado — o mTLS da mesh (Módulo 12 — Aula 05) — porque "rede interna" não é zona confiável (Módulo 7).

### Em uso: computação confidencial

O Confidential Computing Consortium define computação confidencial como a **proteção de dados em uso pela execução do processamento em um ambiente de execução confiável (TEE) baseado em hardware e atestado**. O dado fica cifrado na memória para tudo o que está fora do TEE — inclusive o sistema operacional do host e o administrador do provedor —, e a **atestação** permite a um terceiro confirmar o que está rodando antes de liberar uma chave. Limites: protege contra quem controla a infraestrutura, não contra falhas do código que roda dentro do TEE; e exige que o desenho inclua a verificação da atestação, sem a qual o ganho é pequeno.

### Três requisitos que se confundem

"O provedor não pode ter acesso" pode querer dizer três coisas. Cada uma pede um desenho:

| Requisito | Chave do cliente no KMS do provedor | Chave externa; o serviço decifra no provedor | Cifrar e decifrar só fora do provedor | Processar em TEE atestado, no provedor |
|:---|:---|:---|:---|:---|
| **Custódia:** o provedor não guarda a chave | Não atende | Atende | Atende | Depende de onde a chave fica |
| **Autorização:** negar novos usos sem depender do provedor | Não atende | Atende; o que já foi decifrado continua em uso por um tempo | Atende | Atende, se a chave fica fora e só é liberada depois da atestação |
| **Confidencialidade:** o provedor não lê o conteúdo em claro | Não atende | **Não atende:** o serviço tem o dado em claro | Atende | Atende sob premissas: atestação conferida antes de liberar a chave, código do TEE confiável e confiança no fabricante do hardware |

A chave externa separa a **guarda**, e não o **lugar onde se decifra** (Módulo 11 — Aula 10). Um contrato que exige confidencialidade contra o provedor só é atendido pelas duas últimas colunas, e a última traz premissas que o contrato precisa aceitar.

### Módulos validados

O **FIPS 140-3** (março de 2019), alinhado à ISO/IEC 19790, define requisitos para módulos criptográficos em quatro níveis de segurança crescentes, validados pelo programa CMVP do NIST. Em contratos e requisitos, pedir "módulo validado pelo FIPS 140-3" no nível adequado é mais verificável que "criptografia forte".

### Transição pós-quântica

Em agosto de 2024, o NIST publicou os primeiros padrões pós-quânticos: **FIPS 203** (ML-KEM, estabelecimento de chaves), **FIPS 204** (ML-DSA, assinaturas) e **FIPS 205** (SLH-DSA, assinaturas baseadas em hash). O **NIST IR 8547**, final em outubro de 2026, define o calendário:

- As assinaturas vulneráveis a computadores quânticos — RSA, ECDSA e EdDSA — ficam **descontinuadas depois de 2030** e **proibidas depois de 2035**, em **todos os tamanhos hoje aceitos**. O mesmo vale para o estabelecimento de chaves: Diffie-Hellman e MQV, em corpos finitos e em curvas elípticas (SP 800-56A), e **RSA** (SP 800-56B). Ou seja, a chave de dados embrulhada com RSA também entra no inventário.
- Trocar RSA-2048 por RSA-3072 ou por P-256 **não** ganha prazo. O rascunho de 2024 antecipava só os tamanhos de 112 bits; a versão final trata todos da mesma forma. Quando as suas tabelas dizem "112 bits ou mais", esse é o piso do que ainda é aceito, e não um corte que poupe os maiores.
- Para estabelecimento de chaves, o ML-KEM-768 é indicado como conjunto de parâmetros padrão.
- Esquemas **híbridos** — clássico com pós-quântico — protegem contra falha de um dos componentes, mas acrescentam complexidade e são esperados como medida temporária, que leva a uma segunda transição.
- Sistemas federais de alto valor e alto impacto têm prazos anteriores: estabelecimento de chaves pós-quântico até 31/12/2030 e assinaturas até 31/12/2031.
- Em 03/12/2026, o NIST anunciou que publicará em breve um calendário revisado, com prazos mais curtos: use as datas acima como limite e confira a situação antes de fixar um plano.

Para o arquiteto fora do governo dos EUA, o calendário é a referência de mercado: fornecedores e bibliotecas seguirão essas datas. O risco que antecipa a transição é a **coleta agora, decifração depois**: dados cifrados hoje e guardados por um atacante podem ser decifrados quando houver capacidade quântica. Dados com confidencialidade longa — prontuários, segredos industriais — vêm primeiro.

## Fundamentos técnicos

### Onde cifrar, por classificação

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l02-encryption-layers.mmd"
```

<figcaption>Figura 1 — Camadas de cifragem de uma aplicação: TLS do cliente ao gateway e mTLS entre serviços; cifragem no campo pela aplicação para identificadores sensíveis, com chave do cofre; cifragem transparente do banco; cifragem do serviço de armazenamento com chave gerenciada pela organização; e, para processamento de dados restritos por terceiros, um ambiente de execução confiável atestado.</figcaption>
</figure>

| Classificação (Aula 01) | Em trânsito | Em repouso | Em uso |
|:---|:---|:---|:---|
| Interno | TLS 1.2 ou superior | Cifragem do serviço com chave do provedor | — |
| Confidencial | TLS 1.2+ externo; mTLS interno | Cifragem do serviço com chave gerenciada pela organização | — |
| Restrito | TLS 1.3 preferencial; mTLS interno | Chave da organização e cifragem no campo para identificadores e atributos sensíveis | Computação confidencial quando o processamento ocorre em infraestrutura de terceiros não confiável para o dado |

### Agilidade criptográfica

A transição pós-quântica será a segunda grande troca de algoritmos para muitas organizações em poucos anos. Agilidade é a capacidade de trocar algoritmos sem reescrever sistemas:

- **Inventário criptográfico:** onde se usa qual algoritmo, biblioteca, tamanho de chave e protocolo — inclusive em dispositivos e em software de terceiros.
- **Abstração:** aplicações chamam serviços e bibliotecas de criptografia centrais, não implementações embutidas.
- **Configuração:** algoritmos e parâmetros definidos por política, com testes de interoperabilidade.
- **Prioridade por vida útil do dado:** o que precisa continuar confidencial por mais tempo migra primeiro.

## Exemplo empresarial

!!! example "Lumen Saúde — laudos legíveis por qualquer DBA"

    Com a integração ao Azure ([Módulo 11 — Aula 09](../11-hybrid-multicloud/09-workload-communication.md)), os laudos do datacenter da Lumen passaram a ficar também na nuvem, num banco com cifragem transparente e numa conta de armazenamento com a cifragem padrão do provedor. Uma auditoria lembrou que qualquer administrador do banco lia os laudos por consulta direta — a cifragem transparente não protegia contra ele.

    O que a investigação mostrou:

    - **Quem lê hoje:** quatro administradores do banco e dois da plataforma, por consulta direta. A cifragem transparente protege o disco e a cópia do arquivo, e não a consulta.
    - **Trânsito, já decidido:** TLS 1.3 no portal; mTLS entre o serviço de laudos e o prontuário.
    - **Imagens de exames, já decidido:** na conta de armazenamento, com chave gerenciada pela Lumen (Aula 04).
    - **Inventário criptográfico, já decidido:** começa pelos laudos e pelo prontuário — dados de saúde com confidencialidade longa —, como primeira etapa do plano pós-quântico.
    - **Em aberto:** em que camada cifrar o texto do laudo, para que esses seis administradores deixem de lê-lo, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Escolha da camada | "Está cifrado" | Camada escolhida pela ameaça a tratar |
| Banco | Cifragem transparente como proteção contra todos | Cifragem no campo para atributos que o DBA não deve ler |
| TLS | Versões antigas habilitadas por compatibilidade | TLS 1.2 e 1.3, cifras AEAD com chaves efêmeras |
| Rede interna | Tráfego em claro | mTLS entre serviços |
| Dados em uso | Fora do escopo | Computação confidencial com atestação quando o provedor não é confiável para o dado |
| Algoritmos | Escolhidos por cada sistema | Inventário criptográfico, abstração e plano pós-quântico |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na criptografia | Referência |
|:---|:---|:---|
| Confidencialidade em trânsito | TLS e mTLS com configuração definida | SP 800-53: SC-8 (Transmission Confidentiality and Integrity); SC-8(1) (Cryptographic Protection) |
| Proteção em repouso | Cifragem na camada adequada à ameaça | SP 800-53: SC-28 (Protection of Information at Rest); SC-28(1) (Cryptographic Protection) |
| Proteção criptográfica | Algoritmos e módulos aprovados, com política | SP 800-53: SC-13 (Cryptographic Protection) |
| Gestão de chaves | Chaves geradas, guardadas e trocadas sob controle (Aula 04) | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Isolamento de processos | Ambientes de execução confiáveis para dados em uso | SP 800-53: SC-39 (Process Isolation) |
| Proteção de dados | Cifragem em trânsito e em repouso de dados sensíveis | CIS v8.1: Controle 3 (Data Protection) |
| Padrões | TLS, módulos e algoritmos pós-quânticos | NIST SP 800-52 Rev. 2; FIPS 140-3; FIPS 203, 204 e 205; NIST IR 8547 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a cifragem de disco e a transparente do banco são comuns; a cifragem no campo costuma faltar onde mais importa.
- **Cloud:** cifragem do serviço é padrão; a decisão é de quem é a chave (Aula 04) e se algum dado precisa de cifragem no campo ou no cliente.
- **Híbrido:** dados que atravessam ambientes precisam de cifragem no trecho exigido (Módulo 11 — Aula 01) e de um inventário criptográfico que cubra todos os ambientes.

## Como especificar e implementar

- "A camada de cifragem em repouso de cada conjunto de dados é escolhida pela ameaça a tratar e registrada no inventário."
- "Atributos sensíveis do nível Restrito são cifrados no campo pela aplicação, com chave em cofre e acesso mínimo."
- "Serviços expostos usam TLS 1.2 e 1.3 com cifras AEAD e chaves efêmeras; tráfego entre serviços usa mTLS."
- "Módulos criptográficos de chaves de nível Restrito são validados pelo FIPS 140-3 no nível definido."
- "A organização mantém inventário criptográfico e um plano de transição pós-quântica priorizado pela vida útil da confidencialidade dos dados."

## Trade-offs, limitações e antipadrões

- **Trade-off:** cifragem no campo protege contra administradores, mas complica busca, indexação e relatórios.
- **Limitação:** nenhuma camada protege contra a aplicação comprometida que tem direito de decifrar.
- **Antipadrão — cifragem transparente vendida como proteção contra acesso indevido** ao banco.
- **Antipadrão — TLS terminado na borda e tráfego interno em claro.**
- **Antipadrão — criptografia implementada por cada time**, sem inventário, impossível de migrar.

## Como validar

- Para um conjunto de dados Restrito, conferir com uma conta de administrador do banco se os atributos cifrados no campo aparecem em claro.
- Testar os endpoints expostos para versões e cifras aceitas.
- Conferir se o tráfego entre dois serviços é mTLS.
- Verificar se o inventário criptográfico cobre os sistemas com dados de confidencialidade longa.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Camada adequada à ameaça | Inventário com a camada de cifragem e a ameaça tratada por conjunto de dados |
| Atributos Restritos ilegíveis ao DBA | Consulta direta com conta administrativa retornando texto cifrado |
| TLS conforme a configuração definida | Teste de versões e cifras sem TLS 1.0/1.1, sem 3DES, com AEAD |
| Tráfego interno cifrado | Captura entre serviços mostrando mTLS |
| Plano pós-quântico | Inventário criptográfico e priorização por vida útil do dado |

## Como apresentar e justificar

- **Para a diretoria:** "O banco está 'cifrado', mas seis administradores leem os laudos. A proposta diz quem deixa de ler, quem continua lendo e como provamos isso — e começa a preparar a troca de algoritmos que o NIST marcou para depois de 2030."
- **Para os desenvolvedores:** "Usem a biblioteca e o cofre da plataforma; não implementem criptografia própria. Quando o algoritmo mudar, muda na biblioteca."

## Checklist de revisão arquitetural

- [ ] Camada de cifragem escolhida pela ameaça.
- [ ] Cifragem no campo para atributos Restritos.
- [ ] TLS 1.2/1.3 com AEAD e chaves efêmeras; mTLS interno.
- [ ] Módulos validados no nível definido.
- [ ] Computação confidencial avaliada para processamento por terceiros.
- [ ] Inventário criptográfico e plano pós-quântico.

## Questões de compreensão

**1.** Por que a cifragem transparente do banco não protege contra o administrador do banco?

??? success "Resposta comentada"

    Porque o motor do banco decifra os dados para quem consulta com permissão; ela protege os arquivos de dados e os backups fora do banco, não o acesso pelo próprio banco.

**2.** O que a atestação acrescenta à computação confidencial?

??? success "Resposta comentada"

    Permite verificar o que está rodando no ambiente de execução confiável antes de liberar chaves ou dados; sem a verificação, não há garantia de que o código no TEE é o esperado.

**3.** Por que dados de saúde entram cedo no plano pós-quântico?

??? success "Resposta comentada"

    Porque precisam continuar confidenciais por muitos anos; dados cifrados hoje e coletados por um atacante poderiam ser decifrados quando houver capacidade quântica.

## Exercício de tomada de decisão

!!! question "Cenário: cifragem dos laudos da Lumen"

    Os laudos que a Lumen mantém no Azure ficam num banco gerenciado, com cifragem transparente e chave do provedor. O requisito do comitê de privacidade é que administradores do banco e da plataforma não leiam o conteúdo dos laudos; a busca por paciente precisa continuar funcionando. "Administrador da plataforma", aqui, é quem cuida da assinatura, da rede e do banco. A aplicação roda em outra assinatura, é publicada por um pipeline com aprovação do time de laudos, e esses administradores não implantam código nela, não abrem o seu console nem administram a sua identidade. **Essa separação está no papel; ninguém a testou.** Compare **A — cifragem no campo, feita pela aplicação, com chave gerenciada pela Lumen**, **B — chave gerenciada pela Lumen no próprio serviço de banco, sem mudar a aplicação** e **C — cifragem de todo o registro no computador da clínica, que também decifra, com chave fora do Azure** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escolher a camada de cifragem em repouso pela ameaça que se quer tratar.

**Entrega esperada:** O filtro aplicado e a sua justificativa, a matriz ponderada preenchida, a fronteira de confiança (onde se decifra, quem controla esse lugar), o teste que a prova, o destino da busca por paciente e quem ainda consegue ler o laudo na solução, em até uma página.

**Critérios de avaliação:**

- O requisito do comitê é usado como filtro, antes da soma.
- A análise diz onde a decifração acontece, quem pode pedi-la e quem controla o código e a identidade que decifram.
- A nota máxima de proteção vem com a condição que a sustenta e com um teste.
- A perda de função na busca é declarada.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    **Filtro:** o requisito de que administradores do banco e da plataforma não leiam o conteúdo elimina B antes da soma — o serviço continua decifrando para quem consulta. A linha de B fica na tabela só para comparação. A e C passam **sob condição**: em A, a separação entre quem administra a plataforma e quem controla a aplicação; em C, que o administrador da plataforma não administre os computadores das clínicas. Guardar a chave fora do Azure não bastaria se a decifração acontecesse dentro dele.

    | Critério | Peso | A — Chave da Lumen e cifragem no campo | B — Chave da Lumen no serviço | C — Cifragem no cliente de todo o registro |
    |:---|:---|:---|:---|:---|
    | Proteção contra administradores do banco e da plataforma | 3 | 3 | 1 | 3 |
    | Busca por paciente e operação | 2 | 2 | 3 | 1 |
    | Esforço de implementação | 2 | 2 | 3 | 1 |
    | Risco de perda de acesso aos dados | 1 | 2 | 3 | 1 |
    | **Total ponderado** | | **19** | **18** | **14** |

    - **Pesos:** o requisito é impedir a leitura por administradores (peso 3); busca e esforço pesam 2; o risco de perda de acesso pesa 1, porque as chaves terão backup e procedimento (Aula 04).
    - **Recomendação: A.** B soma quase o mesmo porque é barata e simples, mas foi eliminada pelo filtro; C atende ao requisito, mas perde a busca e concentra todo o risco na chave fora do Azure.
    - **Condição e teste:** A vale enquanto a separação se confirmar. Com a conta de um administrador do banco e a de um da plataforma, tentar ler o campo, implantar uma versão, abrir o console da aplicação, atribuir a si a identidade dela e conceder a si uso da chave. As cinco tentativas falham e geram alerta. Se uma passar, A não cumpre o requisito: corrige-se a separação ou a decisão passa a C.
    - **Entrega de referência:** a aplicação cifra o texto do laudo e o identificador antes de gravar; a busca por paciente usa o hash com chave, só por igualdade. Continua a ler o laudo quem usa a aplicação com permissão — e quem comprometer a aplicação. O administrador do banco vê apenas o campo cifrado.
    - **Trade-off aceito e risco residual:** a busca por paciente passa a usar um hash com chave do identificador, que permite igualdade mas não buscas parciais; a aplicação comprometida continua lendo os laudos, e quem administra o diretório ou a organização acima das duas assinaturas pode desfazer a separação. O residual é tratado com acesso mínimo da identidade da aplicação à chave, alertas de volume de decifração e registro de cada leitura de laudo.
    - **O que mudaria a decisão:** se a busca parcial por nome fosse indispensável, seria preciso um serviço de busca separado com dados minimizados. Se um contrato exigisse proteger os laudos contra o **próprio provedor de nuvem**, o filtro mudaria: A deixaria de passar, porque a aplicação decifra dentro do Azure, e C passaria, porque só a clínica decifra.
    - **Duas situações para conferir esse filtro:** (1) a chave fica fora do Azure e o banco, ou a aplicação, decifra dentro dele — **não basta**: a custódia mudou, e o dado continua em claro no provedor; (2) o laudo chega cifrado pela clínica e só ela o decifra, ou a aplicação roda em ambiente confidencial que recebe a chave depois da atestação — **pode bastar**, no segundo caso sob as premissas da tabela da aula, a conferir com o contrato.

    **Erros comuns:**

    - Trocar o dono da chave e supor que o administrador do banco deixou de ler os dados.
    - Deixar uma alternativa que não cumpre o requisito vencer pelo custo.
    - Tratar a chave externa como prova de que o provedor não lê o dado.
    - Dar a garantia por provada sem perguntar quem controla o código e a identidade da aplicação.
    - Usar hash simples do identificador, que se reverte por enumeração.

### Atividade complementar: plano de transição pós-quântica

Cerca de 25 minutos, além da duração indicada da aula. A previsão não foi medida com estudantes.

O inventário criptográfico da Lumen, ainda parcial, traz seis usos:

| # | Uso | Algoritmos hoje | Por quanto tempo importa | Quem consegue trocar |
|:---|:---|:---|:---|:---|
| A | Laudos cifrados no campo | Dados com AES-256; chave de dados protegida com RSA-3072 no cofre | Confidenciais por 20 anos | Lumen |
| B | Portal do paciente | TLS 1.3 com ECDHE; certificado ECDSA de 90 dias | Transporta laudos, confidenciais por 20 anos | Lumen e a CDN |
| C | mTLS entre laudos e prontuário | TLS 1.3 com ECDHE; certificados internos de 24 horas | Transporta laudos, confidenciais por 20 anos | Lumen |
| D | Assinatura digital dos laudos | RSA-2048, com certificado de autoridade externa | A assinatura é verificada por 20 anos | Lumen e a autoridade |
| E | VPN das clínicas | IPsec com Diffie-Hellman, fixo no firmware | Transporta laudos, confidenciais por 20 anos | Só o fabricante; contrato renova em 2028 |
| F | Backups em fita | AES-256, com chave simétrica no HSM | Confidenciais por 20 anos | Lumen |

**O que entregar:** um plano com o que migra e o que fica; ondas com ordem justificada, dono e critério de saída; duas medidas de agilidade criptográfica; e a regra de revisão do plano. Até uma página.

**Como avaliar:**

- O plano separa estabelecimento de chaves, assinatura e cifra simétrica.
- A ordem vem da exposição e do tempo de confidencialidade, e não da facilidade.
- O uso que só o fabricante troca tem cláusula, prazo e medida provisória.
- O plano diz o que o faz mudar, porque o calendário do NIST será revisto.

??? success "Resolução comentada"

    **O que fica:** F. O NIST não espera aposentar a cifra simétrica do porte do AES-256. Em A, o problema também não é o AES: é o RSA que protege a chave de dados.

    | Onda | O que entra | Dono | Critério de saída |
    |:---|:---|:---|:---|
    | 0 — agora | Completar o inventário; pedir o plano pós-quântico da CDN, da autoridade e do fabricante da VPN | Arquitetura de segurança | Todo uso com dono, algoritmo e data; respostas registradas |
    | 1 — sigilo exposto | B, depois C: troca de chaves híbrida, ECDHE com ML-KEM. A: proteger de novo as chaves de dados, com chave simétrica no cofre ou com ML-KEM, sem recifrar os laudos | Plataforma e time de laudos | Percentual de conexões híbridas medido; nenhuma chave de dados nova protegida só com RSA |
    | 1, em paralelo | E: cláusula de suporte e data no contrato de 2028; até lá, laudos só em TLS dentro da VPN | Redes e compras | Cláusula assinada; captura sem laudo fora do TLS |
    | 2 — assinaturas | D: assinar com algoritmo pós-quântico quando a autoridade oferecer; renovar a proteção dos laudos já assinados antes que o RSA deixe de valer. Certificados de B e C em seguida | Time de laudos e PKI | Laudo antigo e laudo novo verificados; laudo com **uma** das assinaturas adulterada, recusado |

    **Por que essa ordem:** quem coleta o tráfego hoje pode decifrá-lo no futuro. Isso atinge a troca de chaves em A, B, C e E, e não as assinaturas: não adianta forjar depois a autenticação de uma conexão já encerrada. D não é urgente pelo sigilo, mas demora, porque depende de terceiro e de documentos de vida longa. B vem antes de C por estar na internet.

    **Assinatura dupla na transição:** se o laudo levar uma assinatura clássica e uma pós-quântica, ele só é válido quando **as duas** conferem (NIST IR 8547, Sec. 3.2.2). Aceitar qualquer uma deixa a proteção no nível da mais fraca: bastaria forjar a clássica e retirar a outra. Quem ainda não consegue conferir a nova é exceção com data, e o sistema registra que conferiu só uma.

    **Agilidade:** (1) algoritmos definidos por política numa biblioteca comum, e não em cada sistema; (2) teste de interoperabilidade e de reversão a cada mudança, com alerta quando uma conexão volta ao modo clássico.

    **Datas:** depois de 2030 e depois de 2035 são limites do NIST, e não metas. Uma escolha defensável é concluir a onda 1 até o fim de 2028 e a 2 até o fim de 2030. **Revisão:** semestral e sempre que o NIST publicar o novo calendário, uma biblioteca mudar de suporte ou um fornecedor mudar de prazo.

    **Risco residual:** o que já foi coletado continua exposto, e nenhuma migração desfaz isso. O híbrido é temporário e pede uma segunda troca.

    **Enganos frequentes:**

    - Começar trocando o AES-256.
    - Trocar o certificado e supor que o sigilo está resolvido: ele autentica; quem protege o sigilo é a troca de chaves.
    - Aceitar o laudo quando só uma das duas assinaturas confere.
    - Fixar datas sem dizer o que as faria mudar.

## Pontos-chave

- Custódia da chave, autorização de uso e confidencialidade contra o provedor são requisitos diferentes; a chave externa não atende ao terceiro.
- A camada de cifragem define contra quem ela protege.
- Cifragem transparente não protege contra quem consulta o banco.
- TLS 1.2/1.3 com AEAD e chaves efêmeras; mTLS dentro da rede.
- Computação confidencial protege dados em uso contra a infraestrutura, com atestação.
- IR 8547: algoritmos vulneráveis descontinuados depois de 2030 e proibidos depois de 2035 — comece pelo inventário criptográfico.

## Referências

### Fundamentação principal

- NIST. *SP 800-52 Rev. 2 — Guidelines for the Selection, Configuration, and Use of TLS Implementations*. Agosto de 2019. *(PDF lido em 2026-11-04: Sec. 3.1, 3.2, 3.3.)*
- NIST. *FIPS 140-3 — Security Requirements for Cryptographic Modules*. Março de 2019. *(PDF lido em 2026-11-04: alinhamento à ISO/IEC 19790 e quatro níveis.)*
- NIST. *IR 8547 — Transition to Post-Quantum Cryptography Standards*. Final, outubro de 2026. *(Página oficial e PDF lidos em 2026-11-04: Sec. 2.1, 3.2, 4.1 e 4.2; Sec. 2.1.3, 3 e 4.1.2 a 4.2 reconferidas em 2026-12-16.)*
- NIST. *NIST Statement on Implications of Recent Research on Cryptographic Security*. 03/12/2026. <https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security>. *(Lida em 2026-12-16.)*
- NIST. *FIPS 203, 204 e 205*. Agosto de 2024. *(Páginas oficiais conferidas.)*
- Confidential Computing Consortium. *A Technical Analysis of Confidential Computing*. Outubro de 2021. *(Sec. 2.1, p. 4, e Sec. 3.1, p. 6, lidas em 2026-12-17.)*
- Microsoft. *Azure encryption overview*: na cifragem no cliente, o provedor não tem a chave nem decifra. <https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-overview> *(Consultada em 2026-12-17.)* *Azure confidential computing overview*: proteção do dado em uso, inclusive contra o operador da nuvem, quando habilitada e bem configurada. <https://learn.microsoft.com/en-us/azure/confidential-computing/overview> *(Consultada em 2026-12-17. Nenhum serviço foi testado.)*
- IETF. *RFC 9846 — TLS 1.3*. 2026. *(Lida.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-8, SC-8(1), SC-28, SC-28(1), SC-13, SC-12 e SC-39 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3.

### Leitura complementar

- NIST. *SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management*.
- AWS. *External key stores — AWS KMS*.

### Aplicação prática

- Para um sistema com dados Restritos que você conhece, preencha: camada de cifragem em repouso, quem decifra, contra quem protege, configuração de TLS e posição no inventário criptográfico.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
