---
id: M13-L01
title: "Aula 01 — Classificação e ciclo de vida de dados"
public_title: "Módulo 13 — Aula 01 — Classificação e ciclo de vida de dados"
description: Como uma organização decide quanto proteger cada dado — esquema de classificação com regras de tratamento, categorias da LGPD (dado pessoal, sensível e anonimizado), inventário e fluxos de dados, papéis de dono e custodiante, e controles em cada fase do ciclo de vida, da coleta à eliminação.
domain: data-security
tier: fundamental
status: published
prerequisites: [M03-L04, M03-L05]
objectives:
  - Construir um esquema de classificação com poucos níveis e regras de tratamento verificáveis.
  - Relacionar a classificação às categorias de dados da LGPD.
  - Manter inventário e fluxos de dados com dono e custodiante.
  - Definir controles para cada fase do ciclo de vida, inclusive retenção e eliminação.
minutes: 60
sources: [LGPD-L13709, CIS-CONTROLS-V8-1, NIST-SP800-88-R2, NIST-SP800-53, AWS-MACIE, MS-WHAT-IS-DSPM]
further_reading: [NIST-SP800-188, ISO-27002-2022]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 01 — Classificação e ciclo de vida de dados { #classificacao-e-ciclo-de-vida-de-dados }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--fundamental">Fundamental</span>
<span class="saa-meta">60 min · ID técnico: M13-L01</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Não se protege bem o que não se sabe que existe, onde está e quanto vale. A **classificação** atribui a cada conjunto de dados um nível que determina **regras de tratamento** — quem acessa, como trafega, onde pode ficar, por quanto tempo e como é eliminado. A LGPD acrescenta categorias com efeito jurídico: dado pessoal, **dado pessoal sensível** e **dado anonimizado**. O **ciclo de vida** — coleta, armazenamento, uso, compartilhamento, arquivamento e eliminação — mostra onde cada regra é aplicada. Sem **inventário**, **fluxos** e **dono**, a classificação vira um rótulo em documento; com eles, vira entrada para criptografia, DLP, acesso e retenção, temas das próximas aulas.

**Pré-requisitos:** [ISO/IEC 27001/27002, LGPD e PCI DSS](../03-governance-risk/04-iso-lgpd-pci.md) e [Business Impact Analysis, RTO e RPO](../03-governance-risk/05-bia-rto-rpo.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Construir um esquema de classificação com poucos níveis e regras de tratamento verificáveis.
- Relacionar a classificação às categorias de dados da LGPD.
- Manter inventário e fluxos de dados com dono e custodiante.
- Definir controles para cada fase do ciclo de vida, inclusive retenção e eliminação.

## Conceito

### Classificação é regra de tratamento

Um esquema de classificação útil tem **poucos níveis**, critérios objetivos para enquadrar cada dado e, para cada nível, **regras de tratamento** que alguém consegue verificar:

| Nível | Critério de enquadramento | Exemplos de regra de tratamento |
|:---|:---|:---|
| **Público** | Divulgação não causa dano | Publicação aprovada pelo dono |
| **Interno** | Dano baixo se divulgado fora da organização | Acesso por identidade corporativa; sem compartilhamento externo sem aprovação |
| **Confidencial** | Dano relevante a pessoas, à organização ou a parceiros | Cifragem em trânsito e em repouso; acesso por necessidade; registro de acesso; sem armazenamento fora dos ambientes aprovados |
| **Restrito** | Dano grave — dados sensíveis, de pagamento, segredos de negócio | Tudo do nível anterior, com chaves gerenciadas pela organização, acesso nominal aprovado, DLP e monitoração de uso, mascaramento fora da produção |

O critério de dano vem da análise de impacto do Módulo 3: o que acontece se o dado for divulgado, alterado ou ficar indisponível. Os nomes e o número de níveis variam; o que importa é que cada nível mude o que se faz com o dado.

### Categorias da LGPD

A classificação interna convive com categorias que a lei define:

- **Dado pessoal sensível** (art. 5º, II): dado pessoal sobre origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, e também dado referente à saúde ou à vida sexual e dado genético ou biométrico, quando vinculado a uma pessoa. Tem hipóteses de tratamento próprias (art. 11).
- **Dado anonimizado** (art. 5º, III): dado relativo a titular que não possa ser identificado, considerando meios técnicos razoáveis e disponíveis no tratamento. Pelo art. 12, não é considerado dado pessoal — salvo quando o processo de anonimização for revertido utilizando exclusivamente meios próprios ou quando, com esforços razoáveis, puder ser revertido; o que é razoável considera fatores objetivos, como custo e tempo para reverter, as tecnologias disponíveis e a utilização exclusiva de meios próprios (§ 1º).
- **Eliminação** (art. 5º, XIV): a exclusão de dado ou de conjunto de dados armazenados, independentemente do procedimento empregado.

Dados pessoais sensíveis tendem a cair no nível mais alto do esquema. Dados **pseudonimizados** — que dependem de uma informação guardada à parte para reidentificar — continuam sendo dados pessoais e não se confundem com anonimizados (Aula 03).

### Dono e custodiante

- **Dono do dado:** área de negócio que decide a classificação, quem pode acessar e por quanto tempo guardar.
- **Custodiante:** quem opera os sistemas e aplica os controles — plataforma, banco de dados, segurança.

Sem dono, ninguém decide; sem custodiante, ninguém aplica.

## Fundamentos técnicos

### Inventário e fluxos

Os CIS Controls v8.1 tratam o tema no Controle 3 (*Data Protection*), com salvaguardas para processo de gestão de dados, inventário, esquema de classificação, documentação de fluxos, retenção, eliminação segura e registro de acesso a dados sensíveis. Na arquitetura, isso se traduz em:

- **Inventário** por conjunto de dados: classificação, dono, sistemas e ambientes onde reside, base legal quando há dados pessoais, retenção.
- **Fluxos**: de onde o dado vem, por onde passa e para onde vai — inclusive terceiros e outras nuvens. O diagrama de fluxo de dados do Módulo 4 é o mesmo artefato, agora com a classificação de cada fluxo.
- **Descoberta automatizada** em armazenamentos e bancos (serviços de descoberta de dados sensíveis e DSPM, Módulo 11 — Aula 06) para encontrar o que o inventário não registrou.

### Controles por fase do ciclo de vida

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l01-data-lifecycle.mmd"
```

<figcaption>Figura 1 — Ciclo de vida do dado com os controles de cada fase: coleta com minimização e classificação na origem; armazenamento em ambiente aprovado e cifrado; uso com acesso por necessidade e registro; compartilhamento com contrato, cifragem e DLP; arquivamento com retenção definida; eliminação com método verificável — e o inventário acompanhando todas as fases.</figcaption>
</figure>

| Fase | Controle | Referência |
|:---|:---|:---|
| Coleta | Minimização — coletar só o necessário para a finalidade; classificação na origem | LGPD, art. 6º, III (necessidade) |
| Armazenamento | Ambientes aprovados por nível; cifragem (Aula 02); chaves (Aula 04) | — |
| Uso | Acesso por necessidade; mascaramento em telas e relatórios (Aula 03); registro de acesso | — |
| Compartilhamento | Contrato e base legal; canal cifrado; DLP (Aula 05) | — |
| Arquivamento | Retenção definida por dono, lei e contrato | LGPD, arts. 15 e 16 |
| Eliminação | Método adequado ao meio, verificável e registrado | NIST SP 800-88 Rev. 2 (orientações de sanitização de mídia) |

### Retenção e término do tratamento

A LGPD prevê o término do tratamento quando a finalidade é alcançada ou o dado deixa de ser necessário, ao fim do período de tratamento, por comunicação do titular — inclusive a revogação do consentimento — ou por determinação da ANPD (art. 15). Depois do término, os dados são eliminados, autorizada a conservação em hipóteses como cumprimento de obrigação legal ou regulatória, estudo por órgão de pesquisa (com anonimização sempre que possível), transferência a terceiro nos termos da lei ou uso exclusivo do controlador, vedado o acesso por terceiro e desde que anonimizados (art. 16). Para a arquitetura, isso significa que **cada conjunto de dados precisa de uma regra de retenção executável** — e que backups, réplicas e ambientes de teste entram na conta.

A NIST SP 800-88 Rev. 2, publicada em setembro de 2025, substitui a Rev. 1 como referência de sanitização de mídia. Ela define três métodos, em ordem de rigor: ***clear***, contra recuperação simples; ***purge***, contra recuperação em laboratório; e ***destroy***, que inutiliza a mídia. Para armazenamento lógico, como o de nuvem, a eliminação criptográfica pode ser a única forma viável de *purge*, porque o dono do dado não alcança o disco (Sec. 3.1.2); as condições estão na Aula 04. O registro da eliminação faz parte do método: o que, como, com que ferramenta e quem conferiu (Sec. 4.6).

## Exemplo empresarial

!!! example "Lumen Saúde — seis níveis que ninguém aplica"

    A Lumen tem uma política com seis níveis de classificação que ninguém aplica, e o inventário de dados são quatro planilhas de áreas diferentes. Uma descoberta automatizada nas contas de armazenamento do Azure encontrou laudos em um container de "testes" criado por um fornecedor.

    O que a investigação mostrou:

    - **Na prática:** em 200 arquivos amostrados, os times tinham usado só dois dos seis rótulos. Perguntados, não souberam dizer o que muda entre os níveis 3, 4 e 5.
    - **Inventário, já decidido:** um só, por conjunto de dados, com dono de negócio, custodiante, classificação, base legal, retenção e ambientes.
    - **Descoberta, já decidida:** semanal nos armazenamentos, comparada ao inventário; achado fora do inventário vira incidente de classificação, com prazo.
    - **Retenção, já decidida:** executada por automação nos armazenamentos e nos backups, com exceções registradas pelo encarregado.
    - **Em aberto:** quantos níveis, e com que regras, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Esquema | Muitos níveis, sem regra de tratamento | Poucos níveis, cada um com regras verificáveis |
| Inventário | Planilhas por área | Inventário único com dono, custodiante, classificação e retenção |
| Descoberta | Nenhuma | Descoberta automatizada comparada ao inventário |
| Teste | Cópia da produção | Dados mascarados ou sintéticos |
| Retenção | "Guardar tudo" | Regra por conjunto de dados, executada também em backups e réplicas |
| Eliminação | Apagar o arquivo | Método adequado ao meio, verificável e registrado |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam — e obrigações legais, que não são voluntárias:

| Controle ou padrão | Objetivo na classificação e no ciclo de vida | Referência |
|:---|:---|:---|
| Categorização | Nível de impacto definido para cada conjunto de dados | SP 800-53: RA-2 (Security Categorization) |
| Localização da informação | Saber onde cada dado classificado reside, com descoberta automatizada | SP 800-53: CM-12 (Information Location); CM-12(1) (Automated Tools to Support Information Location) |
| Atributos de segurança | Rótulos de classificação associados aos dados | SP 800-53: AC-16 (Security and Privacy Attributes) |
| Retenção | Guarda pelo tempo definido por dono, lei e contrato | SP 800-53: SI-12 (Information Management and Retention) |
| Sanitização | Eliminação verificável conforme o meio | SP 800-53: MP-6 (Media Sanitization) |
| Proteção de dados | Gestão, inventário, classificação, fluxos, retenção e eliminação | CIS v8.1: Controle 3 (Data Protection) |
| Obrigações legais | Necessidade, término do tratamento, eliminação e conservação autorizada | LGPD: arts. 5º (II, III e XIV), 6º (III), 12, 15 e 16 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** compartilhamentos de arquivos e bancos antigos concentram dados sem dono; a descoberta costuma começar por eles.
- **Cloud:** serviços nativos de descoberta e rótulos de recursos ajudam a ligar dados a classificação; a retenção pode ser imposta por política do armazenamento.
- **Híbrido e SaaS:** os fluxos para terceiros e entre nuvens são os mais esquecidos no inventário — e os que mais pesam em incidentes.

## Como especificar e implementar

- "A organização mantém um esquema de classificação com no máximo quatro ou cinco níveis, cada um com regras de tratamento verificáveis."
- "Todo conjunto de dados tem classificação, dono, custodiante, ambientes onde reside, base legal quando há dados pessoais e regra de retenção."
- "Fluxos de dados classificados são documentados, inclusive para terceiros e outras nuvens."
- "Descoberta automatizada compara os dados encontrados ao inventário; divergências viram tarefa com prazo."
- "Retenção é executada por automação, inclusive em backups e réplicas; eliminação usa método adequado ao meio e é registrada."

## Trade-offs, limitações e antipadrões

- **Trade-off:** mais níveis descrevem melhor as diferenças, mas reduzem a aplicação; poucos níveis com regras claras costumam funcionar melhor.
- **Limitação:** a descoberta automatizada encontra padrões conhecidos; dados sensíveis em formato livre (laudos em texto, imagens) exigem regras próprias.
- **Antipadrão — classificação sem consequência**: o rótulo existe, mas nada muda no tratamento.
- **Antipadrão — cópia de produção em teste.**
- **Antipadrão — retenção que esquece backups**, que guardam por anos o que a regra mandou eliminar.

## Como validar

- Escolher cinco conjuntos de dados e conferir se o inventário tem dono, classificação, ambientes, base legal e retenção.
- Comparar o resultado da descoberta automatizada com o inventário.
- Procurar dados Restritos em ambientes de teste.
- Conferir se a retenção foi executada num armazenamento e nos backups correspondentes.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Inventário completo | Amostra de conjuntos de dados com todos os campos preenchidos |
| Descoberta conciliada | Achados fora do inventário tratados no prazo |
| Teste sem dados reais | Varredura dos ambientes de teste sem dados Restritos |
| Retenção executada | Registros de eliminação no armazenamento e nos backups |
| Regras verificáveis por nível | Cada regra do esquema ligada a um controle técnico ou processual com evidência |

## Como apresentar e justificar

- **Para a diretoria:** "Hoje não sabemos dizer onde estão todos os laudos. O inventário e a descoberta já foram aprovados. Falta decidir quantos níveis de proteção as pessoas conseguem usar sem errar, e o que se perde com mais e com menos."
- **Para os times:** "Para cada nível de hoje, digam o que vocês fazem de diferente com o dado. A resposta vale mais do que a opinião sobre o número de níveis."

## Checklist de revisão arquitetural

- [ ] Esquema com poucos níveis e regras verificáveis.
- [ ] Categorias da LGPD mapeadas ao esquema.
- [ ] Inventário com dono, custodiante, classificação, base legal e retenção.
- [ ] Fluxos documentados, inclusive com terceiros.
- [ ] Descoberta automatizada conciliada ao inventário.
- [ ] Retenção e eliminação executadas, inclusive em backups.

## Questões de compreensão

**1.** Por que dados pseudonimizados não são dados anonimizados para a LGPD?

??? success "Resposta comentada"

    Porque a reidentificação continua possível com a informação guardada à parte; o art. 12 exclui da categoria de dado pessoal só o dado que não possa ser associado ao titular por meios técnicos razoáveis — e o dado volta a ser pessoal quando a anonimização é revertida com meios próprios ou pode ser revertida com esforços razoáveis.

**2.** O que torna um esquema de classificação útil?

??? success "Resposta comentada"

    Poucos níveis, critérios objetivos de enquadramento e regras de tratamento verificáveis para cada nível — de modo que a classificação mude o que se faz com o dado.

**3.** Por que a retenção precisa considerar backups e réplicas?

??? success "Resposta comentada"

    Porque eles guardam cópias do dado; se a eliminação só acontece no sistema principal, a organização continua tratando o dado depois do término do tratamento.

## Exercício de tomada de decisão

!!! question "Cenário: esquema de classificação da Lumen"

    A política atual da Lumen tem seis níveis, sem regras de tratamento, e nenhum time a aplica. O comitê de privacidade quer um esquema que os times usem e que dê evidência ao encarregado. Cada nível do esquema pede uma hora de treinamento para 1.200 pessoas. Compare **A — dois níveis, público e restrito, com uma regra simples para cada um**, **B — quatro níveis, com uma regra para cada um e os dados atuais reclassificados** e **C — os seis níveis atuais, com regras para cada um, sem reclassificar o que já existe** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Construir um esquema de classificação com poucos níveis e regras verificáveis; relacionar a classificação às categorias da LGPD.

**Entrega esperada:** Matriz ponderada preenchida, o esquema escolhido, com uma regra de tratamento por nível e o lugar dos dados de saúde e de faturamento nele, em até uma página.

**Critérios de avaliação:**

- Cada nível tem ao menos uma regra que se pode verificar em um sistema.
- Os dados pessoais sensíveis têm tratamento próprio, além do nível.
- A proposta diz por que os times a aplicariam, ao contrário da atual.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — Dois níveis | B — Quatro níveis com regras | C — Seis níveis com regras |
    |:---|:---|:---|:---|:---|
    | Diferenciação das regras de proteção | 2 | 1 | 2 | 3 |
    | Aplicação pelos times | 3 | 3 | 2 | 1 |
    | Custo de proteger o que não precisa | 2 | 1 | 3 | 2 |
    | Evidência para o encarregado | 1 | 2 | 3 | 2 |
    | **Total ponderado** | | **15** | **19** | **15** |

    - **Pesos:** um esquema que os times não aplicam não protege nada — foi o problema da política atual (peso 3); diferenciação e custo pesam 2; evidência pesa 1, porque decorre da aplicação.
    - **Recomendação: B.** B perde em dois critérios: com quatro níveis, os times erram mais do que com dois, e as regras distinguem menos do que com seis. Ela vence pelo custo: não obriga a tratar como restrito o que é só interno, nem a manter seis conjuntos de controles. A é a mais fácil de aplicar e a mais cara de sustentar; C distingue melhor no papel, e os times já mostraram que não a usam.
    - **Entrega de referência:** Público — publicação aprovada pelo dono; Interno — só identidade corporativa; Confidencial — cifragem, acesso por necessidade e registro de acesso; Restrito — acesso nominal, chave da organização e mascaramento fora da produção. Laudos e prontuário ficam em Restrito, com as regras extras para dado sensível; faturamento também, sem essas regras.
    - **O dado a favor da outra opção:** são 4.800 horas em B e 2.400 em A, e B ainda reclassifica o que já existe, o que C dispensa. A diferença se paga se os dois níveis do meio mudarem o tratamento de muito dado; se a amostra mostrar que quase tudo é Interno ou Restrito, A com uma exceção para dado de saúde fica melhor.
    - **Trade-off aceito e risco residual:** dados com sensibilidades diferentes dividem um mesmo nível — por exemplo, dados de faturamento e laudos no topo. O residual é tratado com regras adicionais para as categorias da LGPD dentro do nível Restrito (dados de saúde com mascaramento obrigatório fora da produção e registro de cada acesso).
    - **O que mudaria a decisão:** uma exigência contratual de um parceiro de pesquisa com níveis próprios poderia exigir um mapeamento explícito entre esquemas, sem mudar o interno; se a Lumen tratasse dados de defesa ou de governo com classificação legal própria, os níveis legais funcionariam como filtro.

    **Erros comuns:**

    - Criar níveis que não mudam nenhum tratamento.
    - Usar a classificação interna no lugar das categorias da lei.
    - Colocar tudo no nível mais alto por precaução.

## Pontos-chave

- Classificação útil é regra de tratamento verificável, com poucos níveis.
- A LGPD define dado sensível, anonimizado e eliminação; pseudonimizado continua pessoal.
- Inventário e fluxos com dono e custodiante transformam o rótulo em controle.
- Cada fase do ciclo de vida tem controles — da minimização na coleta à eliminação verificável.
- Retenção vale também para backups, réplicas e testes.

## Referências

### Fundamentação principal

- Brasil. *Lei nº 13.709/2018 (LGPD)*. *(Arts. 5º, 6º, 12, 15, 16, 37, 38, 46 e 49 conferidos em 2026-11-04 na norma atualizada publicada pela Câmara dos Deputados; arts. 5º, II, 11, 37, 46, 48 e 49 conferidos no Planalto em 2026-10-28.)*
- CIS. *CIS Critical Security Controls v8.1* — Controle 3. *(Salvaguardas conferidas na especificação de avaliação da v8.)*
- NIST. *SP 800-88 Rev. 2 — Guidelines for Media Sanitization*. Setembro de 2025. *(PDF oficial lido em 2026-12-17: Sec. 2.2, 3.1, 3.2, 4.5 e 4.6.)*
- AWS. *What is Amazon Macie?* *(Lido.)*
- Microsoft. *What is data security posture management (DSPM)?* *(Lido; texto de fornecedor.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — RA-2, CM-12, CM-12(1), AC-16, SI-12 e MP-6 conferidos no catálogo OSCAL.

### Leitura complementar

- NIST. *SP 800-188 — De-Identifying Government Datasets: Techniques and Governance*. Setembro de 2023.
- ISO/IEC. *27002:2022 — Information security controls*.

### Aplicação prática

- Escolha três conjuntos de dados que você conhece e preencha a linha de inventário de cada um: classificação, dono, custodiante, ambientes, base legal, retenção e método de eliminação.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
