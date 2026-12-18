---
id: M13-L03
title: "Aula 03 — Tokenização, hashing e mascaramento"
public_title: "Módulo 13 — Aula 03 — Tokenização, hashing e mascaramento"
description: Como reduzir a exposição de dados sensíveis sem impedir o uso — tipos de token e cofre segundo as diretrizes do PCI SSC, hashing de identificadores e de senhas conforme o NIST SP 800-63B-4, cifragem que preserva formato, mascaramento estático e dinâmico, e a diferença entre pseudonimização e anonimização para a LGPD.
domain: data-security
tier: professional
status: published
prerequisites: [M13-L01, M13-L02]
objectives:
  - Escolher entre tokenização, hashing, cifragem que preserva formato e mascaramento pelo uso pretendido do dado.
  - Projetar um serviço de tokenização com cofre e destokenização controlada.
  - Armazenar senhas e identificadores de baixa entropia com hashing adequado.
  - Distinguir pseudonimização de anonimização e suas consequências na LGPD.
minutes: 60
sources: [PCI-TOKENIZATION-2015, NIST-SP800-63-4, NIST-SP800-38G-R1-2PD, NIST-SP800-188, LGPD-L13709, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [PCI-DSS-401, PCI-FAQ-1308, NIST-SP800-57-PT1-R5]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 03 — Tokenização, hashing e mascaramento { #tokenizacao-hashing-e-mascaramento }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M13-L03</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Cifrar protege o dado guardado; muitas vezes, o melhor é que a maioria dos sistemas **nem tenha** o dado. **Tokenização** troca o valor sensível por um substituto sem valor fora do sistema que o emitiu. **Hashing** transforma o valor de forma irreversível — útil para comparar sem guardar, desde que o valor original não seja fácil de adivinhar. **Cifragem que preserva formato** mantém o comprimento e o alfabeto do dado, para sistemas que não aceitam mudanças de esquema. **Mascaramento** esconde parte do dado na exibição ou em cópias para teste. Cada técnica serve a um uso — e nenhuma, sozinha, transforma dado pessoal em anonimizado.

**Pré-requisitos:** [Classificação e ciclo de vida de dados](01-data-classification-lifecycle.md) e [Criptografia at rest, in transit e in use](02-encryption-rest-transit-use.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher entre tokenização, hashing, cifragem que preserva formato e mascaramento pelo uso pretendido do dado.
- Projetar um serviço de tokenização com cofre e destokenização controlada.
- Armazenar senhas e identificadores de baixa entropia com hashing adequado.
- Distinguir pseudonimização de anonimização e suas consequências na LGPD.

## Conceito

### Qual técnica para qual uso

| Uso pretendido | Técnica | Por quê |
|:---|:---|:---|
| Sistemas precisam referenciar o dado, poucos precisam do valor original | **Tokenização** com cofre | O token circula; só o serviço de tokenização recupera o valor |
| Comparar se dois valores são iguais, sem recuperar o original | **Hash com chave** (HMAC) | Irreversível para quem não tem a chave; permite junção e busca por igualdade |
| Verificar uma senha | **Função de hash de senhas** com sal e custo | Projetada para ser lenta contra adivinhação em massa |
| Sistema legado que exige o mesmo formato | **Cifragem que preserva formato** | Mantém comprimento e alfabeto, com chave |
| Exibir parte do dado ou usar em teste | **Mascaramento** dinâmico ou estático | Reduz o que o usuário ou o ambiente veem |
| Analisar sem identificar pessoas | **Desidentificação** com avaliação de risco de reidentificação | Técnicas tradicionais ou métodos formais, como privacidade diferencial |

### Tokens, segundo o PCI SSC

As *Tokenization Product Security Guidelines* do PCI SSC (versão 1.0, abril de 2015), escritas para o número do cartão (PAN), dão uma classificação que vale para qualquer dado sensível:

- **Irreversível:** nunca pode ser convertido de volta ao valor original. Pode ser **autenticável** — uma função de mão única que permite verificar se um valor foi usado, sem destokenizar — ou **não autenticável**, sem ligação a um valor específico.
- **Reversível criptográfico:** gerado a partir do valor com criptografia forte; o valor não é guardado, a chave é.
- **Reversível não criptográfico:** o valor só é recuperado por consulta a um **cofre** que guarda a correspondência entre token e valor.

As diretrizes pedem que a recuperação do valor original a partir **apenas do token** seja computacionalmente inviável (GT 5), cifragem obrigatória do PAN no cofre e controles de acesso — inclusive por papel — para as requisições de tokenização e destokenização. O documento também afirma que **não trata do escopo** do ambiente de dados de cartão: a redução de escopo do PCI DSS é avaliada pelo avaliador, não decorre automaticamente do uso de tokens.

### Hashing: quando é e quando não é proteção

Um hash simples de um identificador de **baixa entropia** — CPF, telefone, número de cartão — não protege: quem tem o hash calcula o hash de todos os valores possíveis e compara. Para identificadores, usa-se **hash com chave** (HMAC), com a chave fora da base de dados. No PCI DSS v4.0.1, isso tem mais uma razão: quando a versão em hash e a versão truncada do mesmo PAN convivem no ambiente, o requisito 3.5.1 pede controles adicionais para que não sejam correlacionadas. O PCI SSC esclarece, em sua base de perguntas frequentes, que o hash com chave, com a gestão de chaves correspondente, serve como esse controle.

Para senhas, o NIST SP 800-63B-4 (Sec. 3.1.1.2) diz que senhas **devem** ser guardadas com **sal** e **hash** por um esquema adequado de hashing de senhas, de preferência um esquema aprovado; o sal **deve** ter pelo menos 32 bits; o **fator de custo** deveria ser o mais alto possível sem prejudicar o desempenho do verificador; e recomenda uma iteração adicional de hash com chave ou cifragem, com a chave **guardada separada** dos hashes — de preferência em um HSM.

### Cifragem que preserva formato

A cifragem que preserva formato (FPE) cifra um número de 16 dígitos em outro de 16 dígitos. O NIST SP 800-38G (março de 2016) especificou os métodos FF1 e FF3; a segunda versão preliminar da Rev. 1 (fevereiro de 2025) **deixa de especificar o FF3**, depois de uma fraqueza no *tweak schedule* que afetava o FF3 e o FF3-1, mas não o FF1, aumenta o tamanho mínimo de domínio do FF1 e proíbe aritmética de ponto flutuante nas implementações. FPE é sensível a domínios pequenos: poucos valores possíveis enfraquecem a proteção.

### Pseudonimização não é anonimização

Tokenização, hash com chave e FPE produzem dados **pseudonimizados**: quem tem o cofre, a chave ou a informação adicional reidentifica. Para a LGPD, continuam sendo **dados pessoais**. Dado **anonimizado** (art. 5º, III) é o que não permite identificar o titular por meios técnicos razoáveis e disponíveis; pelo art. 12, a avaliação do que é razoável considera fatores objetivos, como custo e tempo para reverter e as tecnologias disponíveis. O NIST SP 800-188 (setembro de 2023) trata da desidentificação de conjuntos de dados com técnicas tradicionais e métodos formais, como a **privacidade diferencial**, e alerta para os limites das técnicas tradicionais diante da reidentificação.

## Fundamentos técnicos

### Serviço de tokenização

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l03-tokenization.mmd"
```

<figcaption>Figura 1 — O ponto de captura envia o valor sensível ao serviço de tokenização, que guarda o valor cifrado no cofre e devolve um token; os sistemas de negócio usam só o token; a destokenização é permitida apenas a papéis autorizados, com registro de cada requisição; as chaves do cofre ficam num HSM.</figcaption>
</figure>

Decisões de projeto:

- **Ponto de captura:** quanto mais cedo o valor é tokenizado, menos sistemas o veem. O ideal é que o valor vá direto do cliente ao serviço de tokenização.
- **Formato do token:** tokens que preservam formato facilitam a integração com sistemas antigos, mas não podem ser confundidos com valores reais — por exemplo, um token de cartão que passe na verificação de dígito de um número válido.
- **Destokenização:** poucos papéis, autenticação forte, limites de volume e registro de cada requisição. É o ponto mais sensível do desenho.
- **Cofre:** cifrado, com chaves em HSM (Aula 04), isolado e monitorado como o sistema mais crítico.
- **Determinismo:** tokens determinísticos (mesmo valor → mesmo token) permitem junção entre bases, mas revelam repetições; tokens aleatórios escondem repetições, mas exigem o cofre para comparar.

### Mascaramento

- **Dinâmico:** aplicado na apresentação — a tela mostra os quatro últimos dígitos; o dado completo continua na base. Útil para atendimento; não protege contra quem consulta a base.
- **Estático:** aplicado na cópia — a base de teste recebe dados mascarados ou sintéticos, sem possibilidade de voltar ao original. É a resposta ao antipadrão "cópia da produção em teste" (Aula 01).

## Exemplo empresarial

!!! example "Aurora Pagamentos — o PAN que estava em todo lugar"

    Um mapeamento de fluxos da Aurora encontrou o número do cartão em claro em sete sistemas: autorizador, conciliação, antifraude, relatórios de lojistas, atendimento, data lake e logs de depuração. Todos estavam no escopo do PCI DSS.

    O que a investigação mostrou:

    - **Quem precisa do número completo:** só o autorizador e o tratamento de contestações (*chargeback*). Relatórios e data lake usam o PAN só para saber se duas compras são do mesmo cartão.
    - **Uma tentativa anterior:** um time tinha trocado o PAN por SHA-256 sem chave numa das bases. Um analista recuperou os números de uma amostra em menos de uma hora, por enumeração.
    - **Logs, já decidido:** filtro na coleta para números com padrão de PAN.
    - **Escopo:** nenhum sistema sai do escopo do PCI DSS sem a confirmação do avaliador.
    - **Em aberto:** o que colocar no lugar do PAN nos relatórios e no data lake é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Dado sensível | Copiado para todo sistema que precisa referenciá-lo | Token circula; valor só no cofre |
| Comparação | Hash simples do identificador | Hash com chave, chave fora da base |
| Senhas | Hash rápido, às vezes sem sal | Sal de pelo menos 32 bits, esquema de hashing de senhas com custo, chave separada |
| Legado com formato fixo | Dado em claro | Token ou FPE com o método vigente |
| Teste | Cópia da produção | Mascaramento estático ou dados sintéticos |
| Anonimização | "Tiramos o nome" | Avaliação de risco de reidentificação; pseudonimizado tratado como pessoal |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam — e obrigações legais, que não são voluntárias:

| Controle ou padrão | Objetivo em tokenização, hashing e mascaramento | Referência |
|:---|:---|:---|
| Desidentificação | Remover, mascarar, cifrar, aplicar hash ou substituir identificadores diretos | SP 800-53: SI-19 (De-identification); SI-19(4) (Removal, Masking, Encryption, Hashing, or Replacement of Direct Identifiers) |
| Autenticação por senha | Senhas guardadas com sal e hash adequados | SP 800-53: IA-5(1) (Password-based Authentication) |
| Imposição de acesso | Destokenização restrita a papéis autorizados | SP 800-53: AC-3 (Access Enforcement); AC-6 (Least Privilege) |
| Gestão de chaves | Chaves do cofre, do HMAC e da FPE em HSM | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Registro | Cada destokenização registrada e monitorada | SP 800-53: AU-2 (Event Logging); AU-6 (Audit Record Review, Analysis, and Reporting) |
| Proteção de dados | Dados sensíveis minimizados e protegidos | CIS v8.1: Controle 3 (Data Protection) |
| Diretrizes e normas | Tokenização, senhas e FPE | PCI SSC *Tokenization Product Security Guidelines* (2015); NIST SP 800-63B-4; NIST SP 800-38G |
| Obrigações legais | Anonimizado × pseudonimizado | LGPD: arts. 5º, III, e 12 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** serviços de tokenização costumam ser produtos com HSM próprio; o desafio é tirar o valor dos sistemas legados.
- **Cloud:** provedores e parceiros de pagamento oferecem tokenização como serviço; a decisão é onde fica o cofre e quem destokeniza.
- **Híbrido:** tokens circulam entre ambientes; o cofre fica num só lugar, com acesso privado (Módulo 11 — Aula 09).

## Como especificar e implementar

- "Dados Restritos usados só como referência são tokenizados no ponto de captura; o valor original fica apenas no cofre."
- "A destokenização é permitida a papéis nominalmente aprovados, com autenticação forte, limite de volume e registro de cada requisição."
- "Identificadores de baixa entropia usados para comparação são processados com hash com chave; a chave fica fora da base."
- "Senhas são guardadas com sal de pelo menos 32 bits, esquema de hashing de senhas com custo e chave adicional guardada separadamente."
- "Ambientes de teste recebem dados mascarados estaticamente ou sintéticos."
- "Conjuntos de dados tratados como anonimizados têm avaliação documentada do risco de reidentificação."

## Trade-offs, limitações e antipadrões

- **Trade-off:** tokens determinísticos facilitam junções, mas revelam repetições; aleatórios escondem, mas exigem o cofre.
- **Limitação:** o cofre concentra o risco — comprometê-lo devolve todos os valores.
- **Antipadrão — hash simples de CPF ou de cartão** tratado como anonimização.
- **Antipadrão — mascaramento só na tela**, com o dado completo exportável pelo mesmo usuário.
- **Antipadrão — FF3 ou FF3-1 em implementação nova.**

## Como validar

- Tentar recuperar valores a partir de uma amostra de tokens sem acesso ao serviço de tokenização.
- Conferir quem pode destokenizar e se cada requisição aparece no SIEM.
- Procurar o valor sensível em claro nos sistemas que deveriam ter só o token, inclusive logs.
- Conferir os parâmetros de armazenamento de senhas.
- Para um conjunto "anonimizado", pedir a avaliação de reidentificação.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Valor ausente dos sistemas de negócio | Varredura sem o valor sensível em claro fora do cofre, inclusive logs |
| Destokenização controlada | Lista de papéis autorizados e registro de cada requisição no SIEM |
| Hash adequado | Identificadores com hash com chave; senhas com sal ≥ 32 bits, esquema com custo e chave separada |
| Teste sem dados reais | Bases de teste mascaradas ou sintéticas |
| Anonimização avaliada | Documento de avaliação do risco de reidentificação |

## Como apresentar e justificar

- **Para a diretoria:** "O número do cartão está em sete sistemas, e só dois precisam dele. Cada sistema que deixa de tê-lo é um lugar a menos para vazar, e pode sair da auditoria anual, se o avaliador confirmar."
- **Para os desenvolvedores:** "Digam para que usam o número do cartão. Para agrupar, conferir ou mostrar, quase nunca é preciso ter o número completo."

## Checklist de revisão arquitetural

- [ ] Técnica escolhida pelo uso do dado.
- [ ] Tokenização no ponto de captura; cofre isolado com chaves em HSM.
- [ ] Destokenização restrita e registrada.
- [ ] Hash com chave para identificadores; esquema de hashing de senhas com custo.
- [ ] Mascaramento estático para teste; dinâmico só como complemento.
- [ ] Pseudonimizado tratado como pessoal; anonimização avaliada.

## Questões de compreensão

**1.** Por que um hash simples de CPF não protege o dado?

??? success "Resposta comentada"

    Porque o número de CPFs possíveis é pequeno o suficiente para calcular o hash de todos e comparar; sem uma chave secreta, o hash é revertido por enumeração.

**2.** O uso de tokens reduz automaticamente o escopo do PCI DSS?

??? success "Resposta comentada"

    Não. As diretrizes de tokenização do PCI SSC dizem que não tratam do escopo; a redução depende de os sistemas não armazenarem, processarem ou transmitirem o PAN nem afetarem a segurança do ambiente de cartão, e é avaliada pelo avaliador.

**3.** Dados tokenizados são anonimizados para a LGPD?

??? success "Resposta comentada"

    Não. Quem tem acesso ao cofre reidentifica; são dados pseudonimizados e continuam sendo dados pessoais.

## Exercício de tomada de decisão

!!! question "Cenário: o PAN nos relatórios de lojistas da Aurora"

    O sistema de relatórios de lojistas e o data lake da Aurora usam o PAN para agrupar transações por cartão e para conciliar com as bandeiras. O objetivo é tirar os dois sistemas do escopo do PCI DSS, mantendo os relatórios. A troca na captura depende do fornecedor do gateway de pagamento, que pede quatro meses. Compare **A — cifragem que preserva o formato do PAN, que não altera os relatórios, com a chave num serviço separado, chamado pelos dois sistemas**, **B — mascaramento dinâmico na interface, implantado em poucas semanas, com o PAN mantido na base** e **C — substituição do PAN por outro valor já na captura, com mudança nos dois sistemas** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escolher entre tokenização, hashing, cifragem que preserva formato e mascaramento pelo uso do dado; proteger identificadores de baixa entropia.

**Entrega esperada:** Matriz ponderada preenchida, o desenho de onde o token nasce e de quem pode destokenizar e a forma de agrupar por cartão sem o PAN, em até uma página.

**Critérios de avaliação:**

- A redução de escopo depende de o sistema não ter o PAN nem como recuperá-lo.
- A conciliação com as bandeiras continua possível, por um papel específico.
- A chave usada para agrupar fica fora do data lake.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — FPE com chave separada | B — Mascaramento na interface | C — Token e hash com chave |
    |:---|:---|:---|:---|:---|
    | Redução de escopo potencial | 3 | 2 | 1 | 3 |
    | Exposição do PAN se a base vazar | 3 | 2 | 1 | 3 |
    | Preservação dos relatórios e da conciliação | 2 | 3 | 3 | 2 |
    | Esforço de implantação | 1 | 2 | 3 | 1 |
    | **Total ponderado** | | **20** | **15** | **23** |

    - **Pesos:** tirar os sistemas do escopo e reduzir a exposição em caso de vazamento são os objetivos (peso 3); os relatórios precisam continuar funcionando (peso 2); o esforço pesa 1.
    - **Recomendação: C.** B deixa o PAN na base — os sistemas continuam no escopo e o vazamento continua expondo o número. A mantém os relatórios e separa a chave, mas os dois sistemas continuam com um dado reversível e com o direito de chamar quem o reverte: só o avaliador pode dizer se algum deles sai do escopo.
    - **Entrega de referência:** o token nasce na captura, antes da API de lojistas; destokenizam só o autorizador e o papel de conciliação, em processo isolado no escopo. O agrupamento usa HMAC do PAN, com a chave no HSM e fora do data lake. A saída de cada sistema do escopo é confirmada pelo avaliador.
    - **O dado a favor da outra opção:** quatro meses com o PAN nos dois sistemas é um custo real de C. Enquanto isso, B entra como contenção, em semanas, sem promessa de tirar nada do escopo. Se o fornecedor passar de um ano, A, com a chave separada, vira a etapa intermediária.
    - **Trade-off aceito e risco residual:** a conciliação com as bandeiras passa a exigir destokenização por um papel específico; o hash com chave permite agrupar, mas, se a chave vazar junto com a base, os hashes podem ser revertidos por enumeração. O residual é tratado com a chave do HMAC no HSM, fora do data lake, e com a destokenização da conciliação em processo isolado no escopo.
    - **O que mudaria a decisão:** se as bandeiras aceitassem conciliar pelo token da rede (emitido pela bandeira), a destokenização da conciliação desapareceria; se um sistema legado não aceitasse mudanças de formato, A com a chave fora do sistema seria a alternativa para ele, avaliada com o avaliador.

    **Erros comuns:**

    - Mascarar na tela e manter o PAN na base.
    - Guardar a chave junto do dado que ela protege.
    - Declarar o sistema fora do escopo do PCI DSS sem a confirmação do avaliador.

## Pontos-chave

- Cada técnica serve a um uso: referenciar, comparar, verificar senha, manter formato, exibir ou analisar.
- O token só vale no sistema que o emitiu; a destokenização é o ponto crítico.
- Hash simples de identificador de baixa entropia não protege — use hash com chave.
- Senhas: sal de pelo menos 32 bits, esquema com custo e chave separada.
- Pseudonimizado continua pessoal; anonimizado exige avaliação de reidentificação.

## Referências

### Fundamentação principal

- PCI SSC. *Tokenization Product Security Guidelines*. Versão 1.0, abril de 2015. *(PDF lido em 2026-11-04: tipos de token, pp. 7–8; GT 5, p. 15; GT 10, p. 18; domínio 3, p. 24; RC 2A, pp. 40–41; Introdução, p. 4.)*
- NIST. *SP 800-63B-4 — Authentication and Authenticator Management*. Julho de 2025. *(Sec. 3.1.1.2 lida em 2026-11-04 na versão HTML oficial.)*
- NIST. *SP 800-38G Rev. 1 (2nd Public Draft) — Methods for Format-Preserving Encryption*. Fevereiro de 2025. *(Página oficial lida em 2026-11-04.)*
- NIST. *SP 800-188 — De-Identifying Government Datasets: Techniques and Governance*. Setembro de 2023. *(PDF oficial lido em 2026-12-17: sumário executivo, Sec. 2.1, 2.2 e 3.2.1 — limites das técnicas tradicionais e risco de reidentificação.)*
- Brasil. *Lei nº 13.709/2018 (LGPD)*. *(Arts. 5º, III, e 12 conferidos em 2026-11-04 na norma atualizada da Câmara dos Deputados.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SI-19, SI-19(4), IA-5(1), AC-3, AC-6, SC-12, AU-2 e AU-6 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3.

### Leitura complementar

- PCI SSC. *PCI DSS v4.0.1*. *(Requisito 3.5.1 conferido pelo FAQ 1308; o padrão integral exige aceite de licença e não foi lido.)*
- PCI SSC. *FAQ 1308 — How can an entity ensure that hashed and truncated versions cannot be correlated?* Junho de 2025. <https://www.pcisecuritystandards.org/faqs/1308/>. *(Lido em 2026-12-17.)*
- NIST. *SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management*.

### Aplicação prática

- Mapeie onde um dado Restrito do seu contexto aparece em claro e indique, para cada sistema, se ele precisa do valor, de uma referência, de uma comparação ou só de exibir parte — e a técnica correspondente.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
