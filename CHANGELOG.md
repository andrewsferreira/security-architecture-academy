# Changelog

Todas as mudanças relevantes deste projeto são registradas aqui.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto adota [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Unreleased]

## [0.5.1] — 2026-12-18

Versão de correção da Release 5: nova apresentação do portal e página Visão executiva. Nenhuma aula, exercício, estudo de caso, ADR, avaliação, gabarito, referência ou modelo muda; endereços e identificadores continuam os mesmos.

### Added

- **Visão executiva** (`/executive-portfolio/`), em Sobre: arquitetura de segurança orientada ao negócio para CISOs, executivos e recrutadores, com o Caso E (Jatobá) como demonstração e os Casos A, B e C e a aula de APIs do Módulo 12 como contextos. Cenários fictícios identificados; indicadores marcados como não medidos; sem ROI ou resultado inventado.
- Página inicial: indicadores calculados só do conteúdo publicado, metodologia com a cadeia de decisão em seis etapas — negócio; riscos; requisitos e políticas; controles; arquitetura e implementação; monitoramento, evidências e revisão — e retroalimentação explícita.

### Changed

- Identidade visual: moldura azul-marinho e ciano funcional nos temas claro e escuro; tipografia, tabelas, código e destaques de documentação técnica.
- **Trilha de formação** substitui o Roadmap no mesmo endereço (`/about/roadmap/`), com os Níveis 0 a 5 e os módulos numerados; "Curriculum Roadmap" passa a se chamar "Currículo detalhado". Âncoras publicadas mantidas.
- Páginas de entrada sem números de versão e sem links para o repositório; contato pelo LinkedIn do mantenedor. Laboratórios mantêm os links de instalação.
- Diagramas Mermaid servidos pelo próprio portal (Mermaid 11.17.2, MIT): nenhuma requisição a terceiros.

## [0.5.0] — 2026-12-17

Release 5 — Nível 4: Arquitetura de Segurança Aplicada. Acrescenta os Módulos 12 a 15 aos níveis anteriores: o portal reúne os Níveis 0 a 4 (122 aulas).

As entradas comparam esta versão com a v0.4.0 publicada. O histórico das candidatas fica no repositório de desenvolvimento.

### Added

- **Módulo 12 — Application Security Architecture** (8 aulas), **Módulo 13 — Data Security Architecture** (7 aulas), **Módulo 14 — Vulnerability & Exposure Management Architecture** (8 aulas) e **Módulo 15 — Security Operations & Resilience Architecture** (7 aulas): 30 aulas com a seção "Controles e padrões relevantes", critérios de aceite em "Como validar" e exercício de decisão com matriz ponderada, pesos justificados, risco residual e condições que mudariam a escolha.
- **Caso E — Programa corporativo de Vulnerability Management** (Jatobá Varejo), com enunciado, rubrica, solução de referência e três ADRs.
- **Avaliação Integradora — Arquitetura de Segurança Aplicada** (`AS-N4`), integradora do Nível 4, com cenário fictício, oito tarefas, 100 pontos, rubrica com erros críticos, resultados de aprendizagem do Nível 4 e gabarito comentado separado.
- Modelos **Security Maturity Assessment** (`ART-SMA`) e **Vulnerability Management Program** (`ART-VMP`), com orientação por seção, critérios de qualidade e exemplo preenchido.

### Changed

- Research Library: registros novos e reconferidos nas publicações originais durante a produção do Nível 4 — entre eles OWASP ASVS 5.0, NIST SP 800-40 Rev. 4, SP 800-61 Rev. 3, SP 800-88 Rev. 2, SP 800-161 Rev. 1, IR 8374 Rev. 1, IR 8547, CVSS v4.0, EPSS, BOD 26-04 e elementos mínimos de SBOM de 2026.
- Research Library, página de segurança do Kubernetes: endereço e conteúdo atualizados. A página oficial atual não traz mais o modelo de camadas *Cloud, Cluster, Container e Code*, e as aulas do Módulo 0 que o citavam foram corrigidas (ver *Fixed*).
- Roadmap, matriz de cobertura, mapa de dependências, Learning Paths e índices: passam a incluir o Nível 4. A trilha Professional diz com que release o Caso E entra.
- **Módulo 11 — Aula 11:** ganha o link para o Módulo 12.

### Fixed

- **Módulo 0 — Aula 01** e **Módulo 0 — Aula 05:** a referência ao Kubernetes passa do modelo de camadas Cloud, Cluster, Container e Code — que a página oficial não traz mais — para as fases do ciclo de vida da carga (Develop, Distribute, Deploy, Runtime), com endereço novo. Objetivos e exercício não mudam.
- **Módulo 7 — Aula 05:** a leitura complementar sobre o Kubernetes traz o título atual da página. Nada mais muda na aula.
- **Módulo 1 — Aula 04:** o NIST IR 8547 deixa de ser apresentado como rascunho. A aula traz o calendário da versão final (27/10/2026) e o anúncio do NIST, de 03/12/2026, de que ele será revisado.
- **Módulo 4 — Aula 04:** a limpeza de logs do exercício passa da técnica T1070 para a T1685 (subtécnicas .005 e .006), como no ATT&CK v20.
- **Módulo 10 — Aula 07:** a frase sobre os Módulos 12 a 17 passa a dizer com que release cada grupo entra no portal, e deixa de depender da data em que é lida.
- **Módulo 1 — Aula 04:** no exercício de decisão, a chave gerenciada pela organização deixa de contar sempre como barreira contra quem lê o armazenamento. A resolução separa os serviços que conferem o leitor na chave dos que decifram com a própria identidade, traz a alternativa D (cifragem na aplicação com chave no KMS) e recomenda B ou D conforme o modelo.
- **Modelo `ART-HSAB`:** o critério de aceite de chaves deixa de ser "leitura sem permissão na chave é negada" para todos os serviços. O modelo e o exemplo da Lumen distinguem corte geral, autorização individual e cifragem na aplicação, no campo ou na coluna, e registram quem decifra, o tempo de propagação, a recuperação e o que o cenário não define.
- **Módulo 1 — Aula 02:** em *defense in depth*, o texto, a legenda, a descrição acessível e um rótulo da figura deixam de apresentar a cifragem do banco como barreira contra quem comprometeu a aplicação. Uma tabela diz contra quem cada camada vale.
- **Módulo 9 — Aula 05:** a aula separa a autorização de leitura, a política da chave, o efeito da *Bucket Key* no S3, a propagação e a chave desativada no Amazon RDS. O corte de um parceiro começa pela permissão no recurso e deixa de ser descrito como imediato. Matriz e recomendação não mudam.
- **Módulo 10 — Aula 06:** KMS, Key Vault e Cloud KMS têm a mesma função, e não a mesma autorização. Uma tabela mostra quem é conferido na chave em cinco serviços e configurações, com diferenças dentro do mesmo provedor.
- **Módulo 11 — Aula 05:** no BigQuery, quem usa a chave é a conta de serviço, e não quem consulta. A aula diz até onde os registros identificam a pessoa quando há contas de serviço no meio. Matriz e recomendação não mudam.
- **Módulo 11 — Aula 10:** controle de chaves separado em custódia, autorização de uso, capacidade de negar sem o provedor e acesso ao dado já decifrado. A chave do cliente no KMS deixa de constar como resposta a "o provedor não pode usar sozinho", e o gerenciador externo deixa de ser descrito como controle exclusivo. O rótulo da figura acompanha.
- **Módulo 10 — Aula 05:** a frase para a diretoria deixa de dizer que o perímetro do VPC Service Controls impede qualquer cópia por quem tem acesso legítimo. Ela diz que o perímetro barra a cópia pelos serviços protegidos para fora dele, e que não controla o resultado que uma pessoa autorizada recebe numa consulta. Exercício e matriz não mudam.
- **Modelo `ART-HSAB`, requisito HREQ-03:** o exemplo da Lumen deixa de dizer que os dados de pesquisa "não saem do perímetro". O requisito passa a cobrir a cópia pelos serviços protegidos, e o resultado das consultas entra entre os riscos residuais.
- As páginas corrigidas ganham a linha "Correção posterior", com versão, data no horário de Brasília e resumo. Enquanto a versão não é publicada, ela aparece como prevista. O registro da revisão ou da aprovação original não muda.
- **Caso A:** grafia de "microsegmentação" uniformizada na solução e no ADR-002.

## [0.4.0] — 2026-12-16

Release 4 — Nível 3: Arquitetura Cloud e Híbrida. Acrescenta os Módulos 9 a 11 aos níveis anteriores: o portal reúne os Níveis 0 a 3 (92 aulas).

### Added

- **Módulo 9 — AWS Security Architecture** (7 aulas), **Módulo 10 — Azure e Google Cloud** (7 aulas) e **Módulo 11 — Hybrid & Multicloud Security Architecture** (11 aulas, entre elas responsabilidade compartilhada, soberania, latência e vendor lock-in, e três modelos de referência híbridos com As-Is e To-Be): 25 aulas com a seção "Controles e padrões relevantes", critérios de aceite em "Como validar" e exercício de decisão com matriz ponderada, pesos justificados, risco residual e condições que mudariam a escolha.
- **Caso B — Migração para AWS** (Ipê Educação) e **Caso C — Arquitetura híbrida com Azure e AWS** (Vértice Seguros), com enunciado, rubrica, solução de referência e três ADRs cada.
- **Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud** (`AS-N3`), integradora do Nível 3, com cenário fictício, oito tarefas, 100 pontos, rubrica com erros críticos, resultados de aprendizagem do Nível 3 e gabarito comentado separado.
- Modelo **Hybrid Security Architecture Blueprint** (`ART-HSAB`), com orientação por seção, critérios de qualidade e exemplo preenchido.

### Changed

- Registro editorial: as páginas novas desta versão mostram "Aprovação da release" e "Processo de revisão", em vez de "Revisado por"; a página [Processo editorial](docs/about/editorial-process.md) explica a diferença. As versões anteriores não mudam.
- As tabelas dos índices de estudos de caso e de modelos passam a ser geradas do manifesto, para que cada release mostre só os itens do seu escopo.
- Research Library: registros novos e reconferidos nas fontes oficiais durante a revisão do Nível 3 (entre eles documentação da AWS, da Microsoft e do Google Cloud sobre landing zones, IAM, políticas, conectividade híbrida, chaves externas e responsabilidade compartilhada, e a Resolução CD/ANPD nº 19/2024).
- Revisão de fontes da finalização: Direct Connect com MACsec, atualizações de versão do RDS, relação administrador–membro do GuardDuty, eventos de dados do S3 no CloudTrail e Resolução CD/ANPD nº 19/2024 conferidos nas publicações oficiais; grafia "container" uniformizada nas páginas do Nível 3, com "container de blobs" para o recurso do Azure Storage.
- Auditoria final dos Módulos 9 a 11: Módulo 10 — Aula 04 com o nome atual do framework do Google (Well-Architected Framework); divergência entre as páginas do AWS Control Tower sobre os controles mandatory na landing zone 4.0 registrada no Módulo 9 — Aula 02; referência de OIDC do GitHub Actions citada no Módulo 9 — Aula 03; T1098.001 acrescentada à correlação de persistência do Módulo 11 — Aula 04; afirmações de frequência sem fonte reescritas; listas de controles conferidos alinhadas às tabelas; registro da Resolução CD/ANPD nº 19/2024 apontando para a página oficial da ANPD.
- Exercícios de decisão dos Módulos 9 a 11: cada um passa a indicar os objetivos avaliados, a entrega esperada e os critérios de avaliação antes da resolução, e a resolução de referência termina com os erros comuns, como nos Módulos 5 a 8.
- Exercícios dos Módulos 9 e 10: análise de sensibilidade com critérios adicionais em nove aulas e, no Módulo 9 — Aula 06, conferência da seleção com uma matriz por ação.
- Módulo 10 — Aula 07: mapeamento para o SC-100 ampliado e conferido com o guia de estudo vigente (habilidades a partir de 21/10/2026).
- Diagramas: arquitetura-alvo do Módulo 9 — Aula 07 e hierarquias do Módulo 10 — Aula 06 na vertical; achados do Security Hub CSPM como fonte do Security Lake no Módulo 9 — Aula 06; número de clínicas da Lumen corrigido no Modelo B do Módulo 11 — Aula 11.
- Revisão de fontes de 2026-12-16: descontinuação do DSPM do Security Command Center registrada no Módulo 11 — Aula 06; etapas da redução de validade de certificados TLS conferidas nos Baseline Requirements do CA/Browser Forum.
- Revisão independente de 2026-12-16 dos Módulos 9 a 11: troca de PTA para PHS descrita como manual (Módulo 10 — Aula 02); logs *Data Access* do BigQuery, ativos por padrão, distinguidos dos demais serviços (Módulo 10 — Aulas 04 e 05); efeito dos guardrails de permissão separado do dos guardrails de configuração (Módulo 10 — Aula 06); conexão gerenciada da AWS com outras nuvens e o alcance do seu MACsec (Módulo 11 — Aula 01); identidade de emergência da AWS separada do usuário root (Módulo 11 — Aula 03); Resolução CD/ANPD nº 32/2026, que reconhece a adequação da União Europeia (Módulo 11 — Aula 10); análise de sensibilidade em quatro exercícios do Módulo 11 com margem pequena.
- Fontes: o NIST SP 1800-11 passa a verificado para as afirmações citadas; o escopo do PCI DSS no Módulo 11 — Aula 11 passa a se apoiar no suplemento de escopo e segmentação do PCI SSC, e o PCI DSS v4.0.1 vai para a leitura complementar.
- "Como usar a Academy": o texto das avaliações passa a citar só os módulos que têm avaliação própria (Módulo Inicial, Módulo 1 e Módulo 2), no lugar de "uma por módulo".
- Módulo 11 — Aula 11: análise de escopo PCI DSS do piloto da Aurora no Google Cloud, por conexões, identidade e componentes em comum, em vez de só pela ausência de dados de cartão; a Aula 03 remete a ela.
- Módulo 11 — Aula 11: distinção entre teste de conectividade, validação funcional e teste de intrusão da segmentação; requisitos 11.4.5 e 11.4.6 do PCI DSS v4.0.1 (periodicidade, novo teste após mudanças, efetividade do isolamento, qualificação e independência de quem testa), com critério de aceite próprio.
- Módulo 10 — Aula 04: questão sobre os princípios e as áreas de foco do pilar de segurança do Google Cloud, e nota sobre a mudança do plano da Lumen no Módulo 11 — Aula 10.
- Módulo 10 — Aula 07: apresentada como conteúdo complementar e opcional, de orientação profissional e certificação; identificador e endereço mantidos.
- Casos B e C e modelo de blueprint híbrido: ambientes, prazos de transição e riscos residuais alinhados entre as seções.

## [0.3.0] — 2026-11-05

Release 3 — Nível 2: Arquiteturas de Infraestrutura. Acrescenta os Módulos 5 a 8 aos Níveis 0 e 1: o portal reúne os Níveis 0 a 2 (67 aulas).

### Added

- **Módulo 5 — Network Security Architecture** (7 aulas), **Módulo 6 — Identity & Access Management** (9 aulas), **Módulo 7 — Zero Trust Architecture** (7 aulas) e **Módulo 8 — On-Premises e Sistemas Legados** (7 aulas): 30 aulas com a seção "Controles e padrões relevantes", critérios de aceite em "Como validar" e exercício de decisão com matriz ponderada, pesos justificados, risco residual e condições que mudariam a escolha.
- **Avaliação intermediária** (`AS-MID`), com cenário fictício, oito tarefas, rubrica, resultados de aprendizagem do Nível 2 e gabarito comentado separado.
- Modelos para o estudante: **Security Architecture Assessment** (`ART-SAA`), **Threat Model** (`ART-TM`), **Security Control Matrix** (`ART-SCM`) e **Risk Register** (`ART-RR`), com orientação por campo, critérios de qualidade e exemplos preenchidos.

### Changed

- Research Library: registros reconferidos nas fontes oficiais durante a revisão do Nível 2 (entre eles NIST SP 800-207, 800-207A, 800-162, 800-128 e 800-215, RFC 9700, RFC 8996, OpenID Connect Core, guias da Microsoft, Google Cloud e AWS, #StopRansomware Guide e os nomes dos CIS Controls v8.1). Na finalização, o fact sheet primário da CISA sobre MFA resistente a phishing e a página de introdução à arquitetura de segurança do Azure Architecture Center foram lidos e passaram a verificados; a Aula 04 do Módulo 5 passou a localizar a NIST SP 800-46 Rev. 2 por seção.
- Research Library: o campo `modules` de cada referência passa a listar todo módulo cujas páginas a citam (fonte ou leitura complementar), além dos módulos para os quais é leitura recomendada; a regra é verificada pelo validador. Os registros foram completados sem remoções.
- Mapa de competências: a coluna do Nível 2 passa a refletir o conteúdo publicado (C5, C8, C9 e C10), incluindo a avaliação intermediária.
- Exercícios de decisão dos Módulos 5 a 8: cada um passa a indicar os objetivos de aprendizagem avaliados, a entrega esperada e os critérios de avaliação antes da resolução, e a resolução de referência termina com os erros comuns.
- Pré-requisitos: o Módulo 4 passa a declarar o Módulo 3 (a Aula 05 parte da BIA e a página do módulo já pedia a Aula 06 do Módulo 3), com o grafo de dependências e o currículo regenerados; as páginas dos Módulos 4, 7 e 8 passam a listar as aulas do Módulo 3 usadas pelas suas aulas.
- Research Library: NTLM nos Módulos 6 e 8 passa a ter como fonte primária a lista oficial de recursos obsoletos do Windows (obsolescência em junho de 2024; NTLMv1 removido no Windows 11 24H2 e no Windows Server 2025), mantendo a imprensa especializada só para o plano em fases; o artigo de Saltzer e Schroeder passa a apontar para o texto mantido pelo autor, com os princípios conferidos no original; novos registros parcialmente verificados para o relato *BeyondCorp* (2014), citado como origem histórica no Módulo 7, e para o arcabouço Mplify 169 de SSE (2026), referência neutra citada no Módulo 5.
- Errata: título completo do controle IA-2 da SP 800-53 na Aula 03 do Módulo 2.
- Publicação: as páginas que a exportação marca como publicadas registram a revisão como "Revisado por" seguido do revisor e da data; candidata da R3 renomeada para `v0.3.0-rc2`.

## [0.2.1] — 2026-10-28

Versão de correção da Release 2 — Fundamentals: conclusão do Nível 1. O escopo não muda: Níveis 0 e 1, Módulo Inicial ao Módulo 4, com as mesmas aulas, avaliações, gabaritos e endereços.

### Added

- Smoke tests do site publicado (`scripts/smoke_test_site.py`), executados pelo workflow de publicação depois do deploy: páginas principais, versão exibida, `sitemap.xml`, assets essenciais e endereços que não podem existir, com tentativas limitadas para a propagação do GitHub Pages.

### Changed

- Diagramas largos: quando o diagrama ajustado à largura da coluna deixaria os rótulos com menos de 9 px — o caso de muitos diagramas em telas de celular —, ele passa a ocupar uma região com rolagem horizontal, com rótulos de 11 px, alcançável pelo teclado e indicada na legenda. Os demais diagramas não mudam, e na impressão todos voltam a caber na largura da página.
- O portal deixa de mostrar o botão de editar a página, que abria uma edição no repositório público — onde a mudança não chega ao portal. O botão de exibir o código-fonte continua; correções seguem o [CONTRIBUTING](CONTRIBUTING.md).
- Como usar a Academy: novas versões são acompanhadas pela página inicial, pelo CHANGELOG e pelo feed de commits da `main`; o repositório ainda não tem GitHub Releases.
- O CI do repositório público exige o `RELEASE-MANIFEST.yml`; antes, a verificação passava quando o arquivo estava ausente.
- O `RELEASE-MANIFEST.yml` indica quais metadados só existem depois da exportação (commit público e data de publicação).

### Fixed

- CHANGELOG: as versões v0.1.0, v0.1.1 e v0.2.0 foram publicadas com a própria versão em *Unreleased*, descrita como "em revisão" ou "não publicada". A partir desta versão, a seção da versão em preparo existe desde o commit aprovado, e a exportação final grava a data da release; `scripts/check_changelog.py` confere o CHANGELOG contra o manifesto no CI e no deploy. As seções das versões anteriores ficam como foram registradas.
- Formulário de issues: o contato do guia editorial apontava para uma página retirada do portal; passa a apontar para o guia de contribuição. O template de Pull Request deixa de citar material interno.
- Rubrica da avaliação do Módulo 2 (`AS-M02`): *Adequado* nas tarefas da Parte 2 passa a 9, 7, 9 e 12 pontos (70% de cada tarefa, arredondado para cima, como na rubrica padrão). Quem acerta 7 das 10 questões da Parte 1 e é *Adequado* nas quatro tarefas soma 72 e é aprovado — antes somava 69. Pontuação máxima, enunciados, gabarito, ID e endereço não mudam. Teste de regressão das rubricas.

## [0.2.0] — 2026-10-28

Release 2 — Fundamentals: conclusão do Nível 1, publicada no GitHub Pages. Com a Release 1, o portal reúne os Níveis 0 e 1 completos (37 aulas).

### Added

- **Módulo 3 — Governança, Riscos e Controles** (8 aulas) e **Módulo 4 — Métodos de Design e Threat Modeling** (7 aulas): com a Release 1, o portal passa a reunir os Níveis 0 e 1 completos — 37 aulas.
- **Avaliação integradora do Nível 1** (`AS-N1`), com cenário fictício, rubrica, resultados de aprendizagem do Nível 1 e gabarito comentado separado. A avaliação final de Fundamentals (`AS-FUND`) não muda.
- Matriz de decisão ponderada nos exercícios das 15 aulas dos Módulos 3 e 4, com testes que conferem a aritmética.

### Changed

- Publicação progressiva por nível: a R1 continua com o Módulo Inicial e os Módulos 1 e 2 (v0.1.0 e v0.1.1); a R2 completa o Nível 1; as Releases 3 a 6 trazem os Níveis 2 a 5. A página inicial, o ROADMAP e as trilhas mostram o estado de cada release a partir do manifesto.
- Mapas dos módulos já publicados (Módulo Inicial, Módulos 1 e 2) com os nomes públicos dos módulos no título e nos rótulos; páginas e endereços não mudam.
- Avaliação final de Fundamentals (`AS-FUND`, publicada na R1) renomeada para **Avaliação integradora do Módulo Inicial ao Módulo 2**, porque Fundamentals passa a abranger os Níveis 0 e 1; a abertura e o encerramento indicam que ela conclui a etapa do Módulo Inicial ao Módulo 2 e que a avaliação integradora do Nível 1 conclui Fundamentals. ID, endereço e âncoras não mudam.
- Introdução do Curriculum Roadmap atualizada para as releases por nível.
- Como usar a Academy, plano de estudos e trilhas: disponibilidade gerada do manifesto e percursos até a avaliação integradora do Nível 1.
- Research Library: registros de verificação de MITRE ATT&CK v20, Resolução CD/ANPD nº 15/2024, LGPD, PCI DSS v4.0.1, NIST SP 800-53 Release 5.2.0, CIS Controls v8.1 e OWASP ASVS 5.0.0 atualizados.

### Fixed

- Rubrica da avaliação integradora do Módulo Inicial ao Módulo 2 (`AS-FUND`): *Adequado* nas tarefas de 15 pontos passa de 10 para 11 (70% arredondado para cima, como na rubrica padrão); quem é *Adequado* em todas as tarefas soma 71 e é aprovado. Teste de regressão das rubricas.

## [0.1.1] — 2026-10-27

Estabilização da Release 1 — Fundamentals, publicada no GitHub Pages.

### Changed

- Nomenclatura pública de módulos e aulas: o Módulo 00 passa a ser exibido como **Módulo Inicial** e os demais como **Módulo 1** a **Módulo 17**; as aulas, como **Aula 01**, **Aula 02**… pela ordem do manifesto, reiniciando a cada módulo. Títulos de página, menu, índices, currículo, trilhas, avaliações, laboratórios e referências cruzadas usam os nomes públicos; os IDs técnicos (`M00-L01`…), arquivos, URLs e âncoras não mudam. Regras em `scripts/naming.py`, aplicadas por `make curriculum`.
- Última aula de cada módulo com "Próximos passos": laboratório e avaliação do módulo, atividades integradoras e o módulo seguinte, quando publicado.
- ROADMAP, Como usar a Academy, plano de estudo e matriz de cobertura atualizados para a Release 1 publicada.
- Navegação pública reorganizada em sete grupos: Início, Começar, Fundamentals, Prática, Research Library, Currículo e Roadmap, Sobre. Fundamentals agrupa os módulos por nível (Nível 0 — Módulo Inicial e Módulo 1; Nível 1 — Módulo 2), a Research Library deixa de ficar dentro da Prática e não há mais aba Módulos. Os endereços das páginas não mudam.
- Portal atualizado para o Zensical 0.0.72.
- Versões de correção de uma release registradas em `patches` no manifesto, com aprovação e publicação próprias; o manifesto da árvore pública passa a trazer o histórico de versões.

### Removed

- Documentação operacional do repositório de desenvolvimento deixa a árvore pública: Handbook (`internal/`), guia de ambiente local, templates de autoria e padrões internos. As demais páginas mantêm o endereço e as âncoras da v0.1.0.

### Fixed

- A exportação final da v0.1.0 trocou o selo "In Review" por "Published" na legenda de status do currículo, no Modelo de conteúdo e no Design System; legendas e Handbook deixam de ser alterados, com teste de regressão.
- Gabarito da avaliação diagnóstica ainda dizia que os módulos de fundamentos não estavam publicados.
- Nos índices do Módulo Inicial e do Módulo 1, o selo de nível causava rolagem horizontal a 360 px de largura.

## [0.1.0] — 2026-10-27

Release 1 — Fundamentals publicada no GitHub Pages: Módulos 00, 01 e 02 (22 aulas), laboratórios 00 a 02, Caso A, avaliação diagnóstica, avaliações de módulo, avaliação final integradora e modelos. A lista abaixo reúne todo o desenvolvimento até esta primeira publicação.

### Added

- Página institucional para o GitHub Pages antes da Release 1 (`landing/`): objetivo do projeto e fundamentos que serão tratados, sem conteúdo de aulas; gerada por `scripts/export_landing.py` com manifesto verificável e workflows próprios.
- Fundação da plataforma (fase 1):
    - Identidade visual original: logotipos claro e escuro, isotipo, banners, social preview e favicons, gerados por `scripts/build_brand.py`.
    - Portal de documentação com Zensical, modo claro/escuro, busca, navegação em abas, homepage própria e fontes auto-hospedadas.
    - Handbook: Design System, guia editorial, modelo de conteúdo, padrões de diagramas, referência de componentes e fluxo de contribuição.
    - `curriculum/manifest.yml` com 18 módulos planejados e Curriculum Roadmap gerado automaticamente.
    - 13 templates educacionais.
    - 10 fontes de diagramas Mermaid demonstrativos com descrição acessível.
    - Validações: estrutura, manifesto, assets, contraste WCAG, links internos e testes.
    - Workflows de CI, publicação no GitHub Pages e verificação semanal de links externos; Dependabot.
    - Documentação de comunidade: CONTRIBUTING, Código de Conduta, política de segurança, issue forms e PR template.
    - Proposta de licenciamento (licença ainda não aplicada).
- Planejamento acadêmico (fase 0):
    - Manifesto v2: seis níveis, três trilhas (Fundamentals, Professional, Advanced), quatro fases, 14 domínios, 18 módulos (M00–M17) com 135 aulas e o complemento C01; coleções de estudos de caso, laboratórios, avaliações e artefatos.
    - `CURRICULUM.md` e páginas do portal geradas do manifesto; grafo de dependências em Mermaid.
    - Mapa de competências, matriz de cobertura, mapeamento de certificações, learning paths e plano de estudos.
    - `curriculum/sources.yml`: registro de fontes com data de verificação e marcação "não verificada".
    - Padrão de aula com 14 elementos e de laboratório com 10 elementos (`authoring/`).
    - `GETTING-STARTED.md` e registro de progresso das entregas.
- MVP educacional (fase 1):
    - Módulo 02 — Introdução à Arquitetura de Segurança, com 8 aulas e 14 diagramas.
    - Caso A — Meridiana Distribuidora: enunciado, solução de referência, As-Is/To-Be e ADR-001 a ADR-003.
    - Laboratório 02 — modelagem arquitetural como código (`examples/lab-02-architecture-modeling/`), com testes.
    - Avaliação diagnóstica e avaliação do Módulo 02, com gabaritos separados e rubricas.
    - Modelos para o estudante: ADR, especificação de requisitos de segurança e checklist de revisão.
- `scripts/check_decision_matrices.py`: recalcula os totais ponderados das matrizes de decisão.
- Research Library:
    - `research/bibliography.yml` (schema 2): 51 referências com IDs estáveis, estados independentes de acesso, redistribuição e verificação, e 106 capítulos ou seções localizados (26 lidos), com páginas impressas.
    - Livros *Security Engineering*, 3ª ed. (Anderson) e *Building Secure and Reliable Systems* (Google); SP 800-160 Vol. 1 Rev. 1 e SP 800-207 com sumários conferidos; catálogo de white papers SABSA; AWS, Azure, Google Cloud e CSA.
    - `research/knowledge-map.yml` com 32 conceitos × fonte × localização × módulo; cinco notas de leitura originais; plano de leitura; registro de verificação com ações manuais pendentes.
    - Revisão bibliográfica retroativa do Módulo 02: `further_reading` e *Leituras de aprofundamento* nas oito aulas, identificadas como posteriores à escrita; pendências registradas.
    - Portal: seção *Research Library* com registro, livros, frameworks, cloud, plano de leitura, matriz de referências, cobertura bibliográfica, metodologia e notas.
    - `scripts/validate_references.py` (CI e deploy): esquema, IDs, citações das aulas, consistência do mapa de conhecimento, referências não usadas, módulos sem fontes e arquivos privados versionados; `--report` e `--links`.
    - `private-research/` ignorada pelo git; PDFs e EPUBs ignorados em todo o repositório.
- Release 1 — Fundamentals (publicada nesta versão):
    - Módulo 00 — Fundamentos de Infraestrutura e Computação (7 aulas) e Módulo 01 — Fundamentos de Segurança (7 aulas).
    - Laboratório 00 — plano de endereçamento e segmentação (`examples/lab-00-network-plan/`, 6 testes) e Laboratório 01 — mecanismos de segurança: integridade, HMAC, armazenamento de senhas e autorização (`examples/lab-01-security-mechanisms/`, 5 testes), executados em diretório limpo.
    - Avaliações dos Módulos 00 e 01 e avaliação final integradora de Fundamentals (Livraria Ipê), com gabaritos comentados e critérios objetivos.
    - Diagramas do fluxo identificação → autenticação → autorização → registro (M01-L01), das funções dos controles ao longo de um incidente (M01-L06), do ciclo de vida de ADRs (M02-L08) e das camadas da arquitetura com serviços de segurança transversais (M02-L02).
- Release 2 — Professional (em desenvolvimento, fora do portal público): Módulos 03 a 10 escritos (59 aulas, em revisão) e Módulo 11 em escrita (9 de 11 aulas em rascunho).
- Modelo de releases progressivas:
    - Seção `releases` no manifesto (R1, R2, R3), validada por `validate_manifest.py`: escopo cumulativo e disjunto, aprovação obrigatória para `approved`/`published`, URL e data só após publicação.
    - `scripts/export_release.py` e alvos `make release-candidate` / `make release-export`: geram a árvore pública só com o escopo aprovado, transformam manifesto e navegação e rodam todas as validações na árvore gerada.
    - Bloco de disponibilidade da homepage gerado do manifesto ("Disponível" só para release publicada).
    - Plano de releases com escopo, isolamento entre desenvolvimento e publicação, procedimento e rollback sem operações destrutivas; checklist de publicação por release.
- Research Library: 189 referências; rastreabilidade conceito → fonte → aula → diagrama na matriz de referências; conceitos dos Módulos 00 a 10.
- Licenças: conteúdo sob CC BY 4.0 (`LICENSE`) e código sob MIT (`LICENSE-CODE`); identidade visual com direitos reservados.

### Changed

- M02-L06 renomeada para "Frameworks, padrões e certificações: NIST, SABSA, TOGAF, CISSP e ISSAP", com a distinção entre framework, método, padrão, arquitetura de referência e certificação profissional e o limite de interpretação da NIST SP 800-160; título atualizado no manifesto, nos índices e nas páginas geradas.
- Alternativas das avaliações de M00, M01 e M02 reescritas para que a correta não seja sistematicamente a mais longa nem a única com justificativa; respostas da avaliação diagnóstica redistribuídas entre as letras. `tests/test_assessments.py` confere gabaritos, resumos e distribuição.
- Referências à ISO/IEC/IEEE 42010 qualificadas de forma uniforme como norma paga não consultada na íntegra.
- Exportação de releases por allowlist explícita (`curriculum/public-allowlist.yml`), com `RELEASE-MANIFEST.yml` na árvore pública (escopo, aprovação, commit de origem e SHA-256 de cada arquivo), verificado por `scripts/verify_release_manifest.py`; o modo final exige o commit aprovado pelo mantenedor e recusa mudanças posteriores.
- Deploy no GitHub Pages exige a tag da release aprovada apontando para o commit atual da `main`, manifesto de release íntegro e aprovado, verificação de atribuição de autoria e testes.
- Padrões do projeto em `PROJECT-STANDARDS.md`, com a política de autoria e créditos; `scripts/check_attribution.py` no `make check`, no CI, na exportação e no deploy.
- Relatórios de processo (progresso, plano de releases, pacotes de revisão, auditorias) ficam só no repositório de desenvolvimento.
- `curriculum/sources.yml` substituído por `research/bibliography.yml`; IDs de fontes migrados para o padrão estável em maiúsculas.
- Publicação no GitHub Pages congelada: o deploy só roda manualmente (`workflow_dispatch` com confirmação), sem gatilho em push.
- Verificação semanal de links passa a incluir o registro bibliográfico.
- Templates de autoria movidos de `templates/` para `authoring/`; campo `level` substituído por `tier`.
- Páginas `in-review` podem entrar na navegação em branches de revisão; o deploy (`--release`) exige `published`.
- Jornada de aprendizagem do README e da homepage atualizada para seis níveis.
- README, roadmap, learning paths e fluxo de contribuição reorganizados em torno das três releases; a versão `1.0.0` passa a corresponder à formação completa revisada.
- Testes do manifesto independentes do estado atual do conteúdo, para rodarem também na árvore pública exportada.

### Fixed

- M01-L05 apresentava forward secrecy como propriedade de todo handshake TLS 1.3: o texto agora distingue o handshake autenticado por certificado (DH efêmero e `CertificateVerify`) dos modos com chave pré-compartilhada (PSK isolado sem forward secrecy; 0-RTT sem forward secrecy e sujeito a replay) e descreve o mTLS, conforme o RFC 9846 (§2, §2.2 e §2.3).
- LAB-00 informava 6 achados altos e 4 médios no As-Is; a ferramenta produz 8 altos, 2 médios e 1 baixo. Enunciado corrigido, com teste que fixa as contagens.
- M00-L06: afirmação estatística sobre a origem de incidentes em cloud, sem fonte, reformulada.
- Diagramas ilegíveis no portal: a figura era ajustada à largura da legenda (agora ocupa a coluna de conteúdo) e 19 diagramas largos da Release 1 passaram de `flowchart LR` para `flowchart TB`; regra de largura documentada no guia de diagramas.
- A alternativa "(c)" de questões e gabaritos era exibida como "©" pela extensão de símbolos tipográficos; a conversão foi desativada, com teste de regressão.
- Exercícios de decisão de M00, M01 e M02-L08 sem a matriz ponderada exigida pelo modelo de conteúdo: alternativas, critérios e matrizes acrescentados, mantendo as recomendações.
- Redação do Business Attributes Profile do SABSA alinhada ao W100 (M02-L06 e M02-L07): definição e métrica; a justificativa por atributo é identificada como prática recomendada pelo curso.
- Fluxo de contribuição deixava a entender que o merge na `main` disparava o deploy; o deploy é manual.
- Referências ao white paper SABSA W101 corrigidas: download direto confirmado no catálogo oficial (antes "forma de acesso não confirmada").
- Detecção de marcadores de rascunho passa a diferenciar maiúsculas (a palavra "todo", em português, não é mais confundida com `TODO`).
