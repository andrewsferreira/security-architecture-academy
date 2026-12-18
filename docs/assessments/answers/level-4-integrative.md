---
title: "Gabarito — Avaliação Integradora — Arquitetura de Segurança Aplicada"
description: Solução de referência comentada da avaliação integradora do Nível 4 (Sabiá Logística) — requisitos e pipeline, autorização de APIs, dados e chaves, vulnerabilidade ou incidente, detecção, resposta e recuperação, validação e decisões, com alternativas aceitáveis, erros comuns, riscos residuais e condições que mudariam cada decisão.
status: published
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Gabarito — Avaliação Integradora — Arquitetura de Segurança Aplicada

!!! warning "Responda primeiro"

    Este é o gabarito da [avaliação integradora do Nível 4](../level-4-integrative.md). Faça a avaliação antes de ler. A solução abaixo é **uma** resposta de referência; respostas diferentes podem ser corretas se atenderem aos critérios objetivos e estiverem justificadas.

Cada tarefa traz a solução de referência e quatro blocos: alternativas aceitáveis, erros comuns, riscos residuais e o que mudaria a decisão. A resposta do estudante não precisa ter o mesmo tamanho.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/as-n4-to-be.mmd"
```

<figcaption>Figura 1 — Arquitetura-alvo de referência da Sabiá Logística.</figcaption>
</figure>

**A figura em texto.** O diagrama só é desenhado no portal; no repositório, aparece a referência ao arquivo `assets/diagrams/as-n4-to-be.mmd`. O conteúdo é este:

| Origem | Caminho | Destino |
|:---|:---|:---|
| Embarcadores e aplicativos | Sempre pelo gateway, que valida o token e aplica cotas e contrato | Serviços, cada um com identidade própria |
| Serviços | Perguntam ao ponto de decisão e impõem a autorização do objeto | Dados, com chaves separadas por finalidade |
| Pipeline | Federação, com proveniência verificada na admissão | Serviços |
| Serviços | Só a porta da integração de rotas | Roteirizador, em segmento isolado do datacenter |
| Fornecedor | Acesso privilegiado sob demanda, com sessão gravada | Roteirizador |
| Conta de produção e datacenter | Envio de registros | Conta de segurança, com registros imutáveis que alimentam o SIEM |
| Dados e roteirizador | Cópia | Conta de backup, imutável, com administração fora do Active Directory |

## Tarefa 1 — Requisitos, pipeline e terceiros

**(a) Perfil da API de entregas.** **ASVS v5.0.0, nível L2**, com L3 no registro das decisões de autorização. A API fica na internet e expõe dados pessoais em larga escala, o que pede mais do que o L1; o L3 inteiro acrescentaria requisitos que ninguém verificaria em 14 squads. Capítulos aplicáveis: V8 (*Authorization*), V9 (*Self-contained Tokens*) e V16 (*Security Logging and Error Handling*). Excluído: V17 (*WebRTC*), porque a API não o usa.

| Ameaça | Requisito | Verificação | Critério de aceite |
|:---|:---|:---|:---|
| Embarcador lê entrega de outro trocando o código | `v5.0.0-8.2.2` — acesso a cada dado só com permissão explícita | Teste automatizado com dois embarcadores | 100% das rotas com código negam o acesso cruzado |
| Motorista altera o próprio papel | `v5.0.0-8.2.3` — acesso por campo | Teste que envia `papel` | Campo recusado e tentativa registrada |
| Token de um serviço serve para todos | `v5.0.0-9.2.3` — só aceitar token destinado ao serviço | Teste com token de outra audiência | Resposta `invalid_token` |
| Leitura em massa sem rastro | `v5.0.0-16.3.2` — registrar recusas e, no L3, todas as decisões | Revisão do registro em teste de ponta a ponta | Quem, qual objeto, decisão e horário em UTC |

**(b) Pipeline.**

| Etapa | Controle | SSDF | Ameaça tratada |
|:---|:---|:---|:---|
| Planejamento | Modelagem de ameaças quando a mudança toca autenticação, autorização ou dado pessoal novo | PO, PW | Falha de projeto |
| Antes do push | Bloqueio de segredos | PS | O fato 4 |
| Pull request | Revisão por outra pessoa; análise estática do código novo, de dependências e da infraestrutura | PS, PW | Mudança sem revisão; injeção; configuração insegura |
| Build | Plataforma hospedada, efêmera; SBOM; proveniência assinada fora do alcance das etapas do usuário | PS, PW | Adulteração do artefato |
| Plano de infraestrutura | Política como código avalia **o plano**, e só o pipeline aplica | PO, PW | Mudança de notebook; recurso público |
| Publicação | Credencial temporária por federação OIDC, com papel por ambiente e condição presa ao repositório e ao ambiente | PS | Roubo da chave fixa |
| Homologação | Testes de autorização cruzada e testes dinâmicos | PW | As falhas do fato 2 |
| Operação | Recebimento de relatos externos, com triagem em horas | RV | Aviso da pesquisadora tratado como chamado comum |

A chave fixa é revogada quando a federação entra; não vai para um cofre. DevSecOps aqui não é ter mais ferramentas — elas já existem e geram um PDF —, e sim critério, dono e ação no momento da mudança.

**(c) Critérios.** **Bloqueia:** segredo; teste de autorização que falha; vulnerabilidade crítica alcançável ou com exploração conhecida; achado alto da análise estática em código novo; recurso público ou sem cifragem no plano. **Vira tarefa:** médios e baixos, e o legado, com prazo e dono no squad. **Exceção:** pedida pelo dono do serviço, aprovada pelo dono do risco, com compensação e validade; o pipeline lê a lista de exceções e volta a bloquear no vencimento. A revisão humana fica para os gatilhos da primeira linha da tabela: poucas mudanças, e não 30 por dia.

| Verificação | O que ela não encontra aqui |
|:---|:---|
| Análise estática | A leitura cruzada do fato 2: o código está "certo", e a regra de negócio é que falta |
| Análise de dependências | Falha ainda sem CVE; se o trecho vulnerável é alcançável |
| Bloqueio de segredos | Segredo fora dos formatos conhecidos, como o HMAC, sem padrão próprio cadastrado |

**(d) SBOM.** Gerado do artefato final a cada build e guardado com a proveniência, permite consultar por componente e versão e listar os artefatos em produção. **Não responde** se o código vulnerável é alcançável, se está sendo explorado nem o que há em software sem SBOM — como o roteirizador. E só vale se a informação ausente estiver marcada como desconhecida.

**(e) Cláusulas do roteirizador.** (1) Evidência anual de verificação contra o perfil acordado do ASVS, com as exclusões. (2) Prazo de correção por categoria e aviso de vulnerabilidade em até 48 horas. (3) Acesso só pelo caminho da Sabiá, com identidade nominal, MFA e sessão gravada. (4) SBOM a cada versão. Prazo de aviso de incidente e saída do contrato aparecem na Tarefa 6.

**Alternativas aceitáveis.** L2 sem nada do L3, com justificativa; outros capítulos, como V10 ou V14; Build L2 do SLSA no primeiro trimestre e L3 depois; assinatura de commits como reforço.

**Erros comuns.** Guardar a chave fixa no cofre e considerar resolvido; citar requisito sem versão; bloquear todo achado alto, inclusive o legado; dizer que o SBOM mostra vulnerabilidades; escrever "o fornecedor garantirá a segurança".

**Riscos residuais.** Quem tem permissão de escrita pode contornar o bloqueio de segredos informando um motivo, e quem aprova mudanças passa a ter poder de produção. Donos: líderes dos squads, com alerta à especialista em aplicações.

**O que mudaria a decisão.** Pagamento dentro da plataforma, que levaria os fluxos financeiros ao L3; um contrato que exigisse revisão independente de cada versão.

## Tarefa 2 — APIs, identidade e containers

**(a) Riscos, camadas e testes.** O gateway sabe **que o token é válido**; só o serviço sabe **de quem é a entrega**.

| Fato | Risco (OWASP API 2023) | Camada | Teste que falha hoje |
|:---|:---|:---|:---|
| `GET` devolve qualquer entrega | API1 — autorização de objeto; API3 nos campos expostos | Serviço | Token do embarcador A pede entrega do B: hoje recebe 200 |
| `PATCH` aceita `papel` | API3 — propriedade, com efeito de API5 (função) | Serviço | Motorista envia `papel: supervisor`: hoje é aceito |
| Audiência única e token repassado | API2 — autenticação | Servidor de autorização e todos os serviços | Token emitido para `entregas` chama `motoristas`: hoje é aceito |
| v1 fora do gateway | API9 — inventário | Borda e gateway | Chamada direta ao balanceador: hoje responde |

**Inventário da v1:** contrato publicado em 2022; dono, squad de entregas; dados, Confidencial e Restrito; 31 consumidores identificados; ambiente, produção; substituta, v2; data de desligamento, a da Tarefa 8. O gateway passa a rotear só o que está no inventário, e o tráfego observado é comparado com ele toda semana.

**(b) Autorização.**

| Papel | `GET /v2/entregas/{codigo}` | `PATCH /v2/motoristas/{id}` |
|:---|:---|:---|
| Embarcador | Só entregas próprias; sem posição do motorista depois de concluída | — |
| Destinatário | Só a própria; posição apenas durante a entrega | — |
| Motorista | Só as da sua rota do dia; CPF mascarado | Só o próprio registro: telefone e foto |
| Supervisor | As da sua base | Os da sua base, inclusive `papel`, com reautenticação e registro |

A regra é **decidida** num ponto de decisão comum, com atributos de quem chama, do objeto e do contexto, e **imposta** no serviço, que tem o objeto em mãos. Vale para leitura, escrita, listagem e busca. A resposta é montada por lista positiva de campos; a entrada ignora o que o papel não pode alterar, e recusa quando o campo é sensível. O contrato da v2 não muda: um acesso indevido passa a receber "não encontrado".

**O que muda hoje.** O ponto de decisão comum leva meses; a leitura cruzada não pode esperar. No mesmo dia, nas **duas** versões, a resposta passa a sair sem CPF, nome, endereço, foto e posição — com só código e situação da entrega —, e o `PATCH` passa a recusar o campo `papel`. Cada rota recupera os campos quando o filtro "entrega do embarcador do token" estiver no serviço e o teste com dois embarcadores passar. A rota em que nem isso for possível é suspensa. Até lá, um cliente ainda pode descobrir a situação de uma entrega alheia: é o residual, sem dado pessoal e por dias. Cota, alerta e lista de clientes ajudam a detectar, mas não impedem que um cliente válido leia o que é de outro.

**(c) Token.** O serviço confere: tipo (`at+jwt` ou `application/at+jwt`), emissor exato, audiência com o seu próprio nome, assinatura com as chaves do emissor e algoritmo de uma **lista configurada**, validade e, depois, escopo. O token novo tem audiência de um serviço, escopo por operação (`entrega:ler`), validade de minutos e, entre serviços, é obtido por **troca**, com o serviço que age registrado no *claim* `act`. Entre serviços, o token fica preso ao certificado de quem o recebeu (`cnf`), porque ali já há mTLS: copiado, não serve. Para os embarcadores, a mesma restrição por mTLS entra aos poucos, sem mudar as chamadas; até lá, o token é curto e de uma só audiência, e esse é o risco residual declarado. **Prova:** apresentar o token com outro certificado e receber recusa.

**(d) Entre serviços.** Negar por padrão; cada serviço com identidade própria e mTLS.

| Origem | Destino | Permitido |
|:---|:---|:---|
| `gateway` | `entregas` | `GET` e `POST` em `/entregas` |
| `entregas` | `rotas` | `GET /rotas/{entrega}` |
| `rotas` | roteirizador, no datacenter | Só a porta da integração |
| `notificacoes` | Internet | Só os endereços cadastrados dos embarcadores, pelo proxy de saída, sem endereços internos |
| Qualquer outro par | — | Negado e registrado |

**(e) Portões.**

| Portão | Exigência |
|:---|:---|
| Build | Imagem base aprovada e mínima; sem segredo; sem vulnerabilidade crítica alcançável |
| Registry | Próprio; tag imutável ou *digest*; escrita só pelo pipeline |
| Admissão | Assinatura e proveniência do pipeline; registry da Sabiá; perfil **Restricted**; limites de recursos |
| Execução | Detecção de comportamento; nós e runtime atualizados |

Os 38 serviços saem do namespace único: um namespace e uma conta de serviço por serviço ou domínio. Dos seis privilegiados, os que só copiaram configuração voltam ao Restricted. Se um agente precisar mesmo de privilégio, vai para namespace próprio, com exceção datada.

**Alternativas aceitáveis.** mTLS em biblioteca e políticas de rede, no lugar de mesh; tokens opacos com introspecção para operações críticas; biblioteca de política em vez de serviço; responder 403 em vez de 404.

**Erros comuns.** Deixar a leitura cruzada aberta até o ponto de decisão ficar pronto; rejeitar `none` e aceitar qualquer outro algoritmo; resolver no gateway com regra por URL; trocar o código sequencial por um aleatório e parar aí; filtrar campos no aplicativo; aceitar o *ID token* na API; ligar a admissão só em modo de aviso, sem data.

**Riscos residuais.** Um serviço comprometido ainda lê o que a sua identidade permite, e o ponto de decisão vira dependência de todos. Dono: diretora de produto.

**O que mudaria a decisão.** Poucos serviços, caso em que separar em 38 identidades custaria mais do que protege; embarcadores capazes de mudar a integração, o que permitiria DPoP.

## Tarefa 3 — Dados, retenção e chaves

**(a) Inventário.** As bases legais e os prazos são propostas, a confirmar com o encarregado e o jurídico.

| Conjunto | Classe | Dono e custodiante | Cópias | Finalidade | Retenção proposta | Eliminação e evidência |
|:---|:---|:---|:---|:---|:---|:---|
| Entrega e destinatário | Confidencial | Diretor comercial; plataforma | Banco, data lake, ERP, painel, SaaS | Entregar e responder a reclamações | 12 meses; depois, só o que obrigação legal exigir | Evento por código de entrega; confirmação de cada sistema |
| Descrição de entregas de farmácias | **Restrito** — pode revelar dado de saúde | Diretor comercial; plataforma | Banco, data lake, SaaS | Manuseio da carga | 90 dias; não vai ao painel | Campo apagado na origem e nas cópias; relatório ao embarcador |
| Posição dos motoristas | **Restrito** | Diretor de operações; plataforma | Banco, data lake | Rastrear a entrega em curso | 30 dias em detalhe; depois, agregado por região e hora | Expiração no armazenamento; teste mensal |
| Foto da entrega | Confidencial | Diretor de operações; plataforma | Armazenamento de objetos | Comprovar a entrega | 6 meses | Regra de ciclo de vida; contagem por mês |

Os backups não são reescritos: as cópias expiram em até 90 dias, e uma lista de eliminados impede que o dado volte numa restauração. **Suspensão por incidente:** registros e entregas alcançados pelo token ficam preservados, com prazo e dono, antes de ligar qualquer regra. A obrigação vira requisito testável: "necessidade" passa a ser "nenhum painel recebe CPF"; "eliminação", "a entrega X não existe em nenhuma das cinco cópias, salvo backup, até a data Y".

**(b) Chaves, TLS, senhas e transição.**

| Chave | Protege | Administra | Usa |
|:---|:---|:---|:---|
| `kek-entregas` | Chaves de dados do banco e do data lake | Segurança | A identidade do banco e a do data lake, que decifram para quem tem acesso ao dado |
| `kek-restrito` | Descrição de farmácias e posição dos motoristas, cifradas no campo | Segurança | Só os dois serviços que precisam |
| `kek-backup` | Cópias, na conta de backup | Responsável pelo backup, fora da produção | Serviço de backup |
| `hmac-<embarcador>` | Avisos de entrega, uma por embarcador | Plataforma | Serviço de notificações |

Cifragem envelope: cada objeto tem a sua chave de dados, cifrada pela chave principal. Quem administra não usa; mudança de política exige duas pessoas.

**O que cada chave barra.** `kek-entregas` separa a guarda, permite auditar e cortar o acesso de todos, mas não barra quem já lê o banco ou o data lake. Quem barra esse leitor é `kek-restrito`, porque o campo já chega cifrado. Uma resposta que conte a chave do banco como barreira contra o leitor só está certa se disser que o serviço confere a permissão dele na chave.

| Item do fato 4 | Estado | Ação |
|:---|:---|:---|
| Token de serviço | Comprometido; já revogado | Investigar o uso; substituir por credencial curta, por embarcador |
| Segredo HMAC | **Comprometido e em uso** | **Parar de usar hoje** e avisar os embarcadores que recusem a assinatura antiga; uma chave nova por embarcador; avisar que avisos recebidos desde a exposição podem ter sido forjados |
| `chave-prod` | Ativa; sem indício de exposição | Passar a **desativada** (só decifra) depois da migração; destruir quando nada mais depender dela |

**Como trocar sem aceitar a chave exposta.** Quem confere a assinatura é o embarcador; enquanto ele aceitar a antiga, qualquer um com o segredo forja um aviso, mesmo que a troca dure "poucos dias". Então: (1) a Sabiá deixa de assinar com a antiga no mesmo dia; (2) os avisos ficam em fila, e o embarcador consulta a situação pela API, já sem dados pessoais; (3) a chave nova é entregue por canal autenticado, como o portal com MFA, e nunca por um aviso assinado com a antiga; (4) cada embarcador que instala a chave recebe a sua fila, assinada com ela. Duas assinaturas na mesma mensagem só são aceitáveis se a **nova for obrigatória**; a antiga, sozinha, nunca vale.

O segredo HMAC protege **autenticidade**, e não sigilo: o dano possível é um aviso falso de entrega, e recifrar dados não resolveria. O banco não precisa ser recifrado por causa do fato 4.

**TLS.** Externo: 1.2 e 1.3, com cifras AEAD e chaves efêmeras; certificado RSA de 2048 bits ou mais, ou ECDSA P-256. Os nove embarcadores vão para um endereço separado, só com TLS 1.2, com data final; TLS 1.0 e 1.1 saem do endereço principal agora. Interno: mTLS entre serviços. **Senhas:** função de hash própria para senhas, com sal e custo, e o hash antigo embrulhado na função nova até o próximo acesso — sem esperar que 5.200 motoristas entrem. **Pós-quântica:** primeiro o estabelecimento de chaves na borda, porque o tráfego com dado de saúde pode ser gravado hoje; depois a assinatura de artefatos; por último, certificados internos, curtos e fáceis de trocar. Antes de tudo, o inventário de onde cada algoritmo é usado.

**(c) Resposta à consultoria.** **Não é anônimo.** O CPF tem poucos valores possíveis: calcula-se o hash de todos e compara-se. Mesmo com HMAC, seria **pseudonimização**, e a rota diária, que termina em casa, identifica a pessoa sem nenhum CPF. A LGPD continua a valer. A **computação confidencial** protege o dado em uso contra quem opera a infraestrutura; não muda a natureza do dado, a finalidade nem quem o recebe. Valeria a pena se a Sabiá precisasse processar dado Restrito em infraestrutura de terceiro sem confiar no operador, com atestação verificada antes de liberar a chave. **Decisão:** não entregar. Se houver interesse, oferecer agregado por região e hora, com avaliação de reidentificação e finalidade aprovada pelo encarregado.

**(d) Canais de saída.** Primeiro, **APIs e exportação em volume**: foi por ali que o dado saiu. Segundo, **SaaS de atendimento e e-mail**, por onde passam CPF e descrição de farmácia. Implantação: simular por quatro semanas; medir falsos positivos; ajustar, usando o rótulo do inventário em vez de só o padrão de CPF; piloto com o atendimento; avisar com justificativa; e só então bloquear. O desenho é um só: a auditoria do banco registra quem leu as colunas Restritas e quanto, o gateway registra o volume por cliente, a DLP vê o que sai, e os três geram o mesmo tipo de caso no SIEM. O jurídico participa, porque a política também monitora empregados.

**(e) Governança federada.**

| Decisão | Quem | Mecanismo |
|:---|:---|:---|
| Classes e retenção máxima por classe | Fórum de dados (global) | Rótulo obrigatório; ciclo de vida do armazenamento |
| Regiões e destinos permitidos | Fórum de dados (global) | Guardrail da nuvem; contrato do SaaS |
| Quem acessa a posição dos motoristas | Diretor de operações (local) | Acesso por atributo, com tempo limitado |
| Retenção menor do que a máxima | Dono do conjunto (local) | Parâmetro no catálogo |

**Alternativas aceitáveis.** Outros prazos, se executáveis e justificados; tokenizar o CPF na entrada; reenviar avisos em fila por arquivo no portal, em vez de consulta pela API; exigir nova senha de todos os motoristas.

**Erros comuns.** Chamar hash de anonimização; esquecer o data lake e o SaaS; ligar a eliminação antes de preservar a evidência; recifrar o banco por causa do HMAC; manter a assinatura antiga válida "só durante a transição"; trocar a chave sem trocar quem a administra; bloquear tudo no primeiro dia.

**Riscos residuais.** Cópias já feitas com o token não voltam; até 90 dias de dados eliminados continuam nos backups. Donos: encarregado de dados e diretor comercial.

**O que mudaria a decisão.** Contrato que exija prazo específico; lei que obrigue a guardar mais; decisão de migrar o data lake, quando valeria cifrar de novo com as chaves separadas.

## Tarefa 4 — Vulnerabilidade ou incidente

**(a) Cobertura.**

| Medida | Conta | Resultado |
|:---|:---|:---|
| Amplitude | 590 verificados ÷ 910 descobertos | **64,8%** |
| Profundidade | 380 com credencial ou agente ÷ 590 verificados | **64,4%** |
| Desconhecidos | 910 − 640, se o inventário estiver todo dentro do descoberto | Pelo menos **270** |

Contra o inventário, a conta daria 590 ÷ 640 = **92,2%**: um número bonito, que exclui justamente o que ninguém conhece. Vistos por dentro, são 380 de 910, ou 41,8%. A **frequência** não pode ser calculada: faltam as datas.

**(b) Fila.** Repetição de 70 em 200, ou 35%. Distintos: 4.800 × 0,65 = **3.120**. No ritmo de 260 por mês, **12 meses**, sem contar os novos. A regra de 30 dias promete doze vezes mais do que a equipe entrega: não é meta, é ficção — e faz o A3 competir com o A1. A amostra é pequena; a estimativa serve para decidir, não para relatar.

**(c) CVSS-BTE do A3.**

`CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N/E:U/CR:L/IR:L/AR:L`

| Métrica | Valor | Por quê |
|:---|:---|:---|
| E — maturidade da exploração | U (não relatada) | A inteligência contratada não relata ataque nem prova de conceito. Sem fonte consultada, o valor certo é X, que pontua como o pior caso |
| CR, IR, AR — requisitos | L | Servidor de testes, sem dados reais, e nenhum serviço depende dele |
| MAV — vetor modificado | X (mantém N) | "Interno" não quer dizer adjacente, e o isolamento nunca foi testado. Com teste que mostre acesso só pela própria sub-rede, passa a A |

Base **9,3** (crítica); BTE **6,5** (média). Outras escolhas defensáveis e as suas notas, conferidas na calculadora do FIRST:

| Escolha | Nota | Quando vale |
|:---|:---|:---|
| Referência: E:U e requisitos L | **6,5** | Fatos do cenário |
| Referência com MAV:A | **4,5** | Só com o isolamento testado |
| E:X e requisitos L | **8,9** | Quem não dá por boa a inteligência contratada |
| E:U e requisitos X | **8,1** | Quem não aceita a palavra da equipe sobre o impacto |

Todas valem nota integral se a justificativa citar o fato e o que falta provar. Nenhuma muda a decisão: o A3 não passa à frente do A1 nem do A2. Cada métrica precisa ser defensável: baixar requisitos para melhorar o indicador é fraude contra si mesmo.

**(d) Os seis achados.**

| Achado | Tipo | Categoria e prazo | Dono da correção | Resposta | Abre incidente? |
|:---|:---|:---|:---|:---|:---|
| A1 | Vulnerabilidade de software | **Agir** — 3 dias | Squad do gateway | Corrigir; verificar em 24 horas | Se houver indício. Com 7 dias de registros, "nada encontrado" é **inconclusivo** para o período anterior |
| A2 | Vulnerabilidade de software, em sistema sem suporte | **Agir** — conter já, pelo incidente; 3 dias para a mitigação do achado | Infraestrutura | Mitigar agora; evitar, com a troca antecipada | **Sim, já.** A tarefa agendada e as conexões são indício |
| A3 | Vulnerabilidade de software | **Acompanhar** — ciclo de rotina, com teto de 60 dias: o cenário não diz se a exploração é automatizável, e o modelo assume que sim | Infraestrutura | Corrigir na rotina | Não |
| A4 | Caminho de identidade | **Agir** — 3 dias, pelo caminho que abre | Identidade | Corrigir: conta gerenciada, sem grupo administrativo | Entra no escopo do incidente do A2: pode já ter sido usada |
| A5 | Exposição | **Agir** — horas | Plataforma | Corrigir: registrar a configuração, fechar em seguida e impor bloqueio por política | **Sim, já.** É o **terceiro incidente**, com dados pessoais públicos há oito meses. A Tarefa 6 o conduz |
| A6 | Falha de aplicação | **Agir** — conter **no mesmo dia**. Com a contenção testada, passa a Atender: correção estrutural em 14 dias | Squad de entregas | Mitigar e evitar: resposta sem dados pessoais, gateway, autorização e desligamento | Entra no escopo do incidente do token, que também lia a v1. O mesmo vale para a v2 |

**Exposição enquanto o prazo corre.** O prazo diz quando a correção fica pronta. Esta tabela diz o que continua ao alcance de alguém até lá:

| Achado | O que resta exposto durante o prazo | O que reduz hoje |
|:---|:---|:---|
| A1 | O gateway, na internet, com falha que já é explorada, por até 3 dias | Regra de bloqueio para a exploração conhecida e restrição da função afetada, no mesmo dia. Nenhuma das duas substitui a correção; se não puderem ser aplicadas, corrigir em horas |
| A2 | Nada pela internet, depois do isolamento. Resta a porta da integração, vigiada | Isolamento imediato, pelo incidente |
| A3 | Servidor alcançável na rede interna, por até 60 dias, com isolamento que ninguém testou | Testar o isolamento nesta semana. Se falhar, o prazo é revisto |
| A4 | Senha antiga de conta administrativa, por até 3 dias | Tirar a conta do grupo administrativo no primeiro dia; alerta para qualquer uso |
| A5 | Nada, depois do fechamento. As cópias já feitas não voltam | Fechamento em minutos, depois de registrar a configuração |
| A6 | Código e situação de entregas alheias, sem dado pessoal, por até 14 dias | Resposta reduzida ou rota suspensa, com o teste de dois embarcadores |

**Por que o A2 não fica em 14 dias.** O modelo do curso dá 14 dias a uma exploração confirmada em ativo **interno**. O prazo supõe segmentação testada, e aqui o fornecedor entra por VPN permanente com conta de administrador: "interno" é só o endereço. A BOD 26-04 chega ao mesmo lugar por outro caminho: no KEV, automatizável e com controle total, são 3 dias com triagem forense, exposto ou não. É referência, e não obrigação para a Sabiá. E há mais: o indício tira o A2 da régua de prazos. A correção segue o achado; a contenção, o incidente.

**Por que o A6 não espera 14 dias.** O prazo é da correção, e não da exposição. Qualquer um dos 31 embarcadores lê entregas de outro hoje, e restringir a v1 a eles não impede isso. Primeiro a resposta perde os dados pessoais, ou a rota é suspensa; depois corre o prazo.

**Respostas a risco.** *Corrigir* A1, A3, A4 e A5; *mitigar* A2 e A6; *evitar* é retirar o roteirizador antigo e a v1. *Transferir* caberia num roteirizador em SaaS, em que a correção passa ao provedor, e a responsabilidade, não. *Aceitar* não serve a nenhum dos seis hoje.

**Grupos de manutenção.** A1 e A6: **implantação contínua**, corrigidos por imagem nova, sem janela. A2: **ativos sem correção**, com plano próprio. A3: servidores do datacenter, na janela mensal. A4: identidades de serviço, sem janela, mas com teste de cada sistema que usa a conta. A5: configuração de nuvem, aplicada e mantida por política.

**(e) Caminho de ataque.** VPN do fornecedor → A2 (controle do servidor) → A4 (ticket e senha fraca de `svc-erp`) → grupo administrativo do domínio → identidade federada → conta de produção da nuvem → backups. **Ponto de estrangulamento: A4.** Sem o grupo administrativo, o comprometimento do A2 para no servidor; e outros caminhos, como o que vem da Curió pela confiança entre domínios, passam pelo mesmo nó. O A4 não tem CVE nem nota e sobe para o primeiro dia, com o A2 e o A5.

**(f) Ciclo de vida.** Novo → atribuído → em correção → corrigido ou mitigado → **validado**. A repetição entre ferramentas vira um achado com várias fontes; a chave é ativo mais identificador. O chamado fechado não fecha o achado, e sumir da fonte também não: o agente mudo do fato 10 faria "desaparecer" todos os achados daquela máquina. Só fecha com verificação concluída, posterior à correção, no mesmo ativo e com a mesma profundidade; sem isso, o estado é **não verificado**, e o prazo continua a correr. Se reaparece, reabre com a data original. Com indício, credencial exposta ou dado pessoal acessível, cria-se um **incidente ligado**: os dois correm em paralelo, e cada um fecha pelo seu critério. A contenção reversível é imediata; antes de corrigir ou recriar o ativo, a equipe de resposta preserva a evidência.

**(g) As quatro situações.** A regra é a mesma dos seis achados: abre incidente quando há indício de comprometimento, credencial válida ao alcance de quem não devia, dado pessoal acessível a quem não devia ou atividade suspeita no ativo (Módulo 14 — Aula 06).

| Situação | Incidente? | Fato que decide | O que fazer | O que mudaria |
|:---|:---|:---|:---|:---|
| S1 | Não | A senha não ficou ao alcance de terceiros, e o registro de acessos, completo, prova isso | Achado: trocar a senha, tirá-la do código e do histórico, bloquear segredo antes do push | Registro incompleto, acesso de alguém sem direito ou a mesma senha em produção |
| S2 | Não | A verificação cobriu o período inteiro e foi conclusiva. Gravidade e exploração pública dizem o que **poderia** ter acontecido | Corrigir no prazo da categoria; registrar o que foi examinado e o período | Registros que cobrissem só parte dos 12 dias: o resultado seria inconclusivo, e não negativo |
| S3 | Não | As tentativas falharam, e a correção era anterior a elas. É um **evento**, e não um incidente | Registrar; procurar a mesma falha em outros ativos; tratar a exploração como confirmada no modelo | Uma resposta de sucesso, ou um ativo ainda sem a correção entre os alvos |
| S4 | **Sim** | Credencial válida usada por quem não tinha mais direito, com dados pessoais copiados. Não há CVE nem falha do fornecedor: faltou desativar a conta | Encerrar sessões e conta já; preservar os registros do SaaS; avisar os embarcadores em 24 horas, como operadora; rever todos os desligamentos | Nada reverte a abertura; a apuração muda a severidade |

As quatro situações são independentes do cenário e **não entram** na conta de incidentes da Sabiá, que continua a ser de três, ou de quatro com o A6 à parte. Abrir a S1 com severidade baixa, por cautela, é aceitável se o motivo estiver escrito, e também não muda essa conta. Abrir as quatro não é: quem chama tudo de incidente repete, do outro lado, o erro de chamar tudo de achado.

**Alternativas aceitáveis.** Outro modelo explícito, como o SSVC ou a tabela da BOD 26-04; as outras notas do A3 na tabela; suspender a v1 de vez no primeiro dia; abrir um incidente próprio para o A6. **Nesse caso são quatro incidentes**, e a contagem acompanha até o fim: registro e responsável próprios na Tarefa 6, uma linha a mais no plano e o número certo no resumo ao conselho. O erro não é contar três ou quatro; é mudar a conta de uma tarefa para outra.

**Erros comuns.** Ordenar pela nota base, com o A3 empatado com o A1 e o A2; deixar A4, A5 e A6 fora por falta de CVE; dar 14 dias ao A6 com cota e alerta como compensação; responder "sem sinais de comprometimento" sem dizer o que foi examinado; corrigir o A5 e encerrar; medir cobertura contra o inventário.

**Riscos residuais.** Ao menos 320 ativos seguem sem verificação, e o que aconteceu antes da janela de registros não será conhecido. Dono: CISO.

**O que mudaria a decisão.** Segmentação testada em volta do roteirizador, que sustentaria 14 dias em um caso **sem** indício; entrada do A3 no KEV; uso do servidor de testes com dados reais.

## Tarefa 5 — Telemetria e detecção

**(a) Os seis passos.** Técnicas do ATT&CK v20.

| Passo | Técnica | Fonte | Campos | Dado no SIEM hoje? | Detecção hoje? |
|:---|:---|:---|:---|:---|:---|
| 1. VPN do fornecedor fora do horário | T1133 (*External Remote Services*) | Firewall | Conta, IP, horário, duração | Sim | Não |
| 2. Tarefa agendada no roteirizador | T1053.005 (*Scheduled Task*) | Registro de segurança do Windows | Conta, comando, servidor | **Não** | Não |
| 3. Ticket para `svc-erp` | T1558.003 (*Kerberoasting*) | Controladores de domínio | Conta, serviço, tipo de cifra, origem | **A confirmar**: a fonte chega, mas ninguém conferiu a auditoria | Não |
| 4. `svc-erp` entra na nuvem | T1078.004 (*Cloud Accounts*) | Provedor de identidade e trilha da nuvem | Identidade, papel, IP, sessão | Não | Não |
| 5. Nova chave de acesso | T1098.001 (*Additional Cloud Credentials*) | Trilha da nuvem | Quem criou, para quem | Não | Não |
| 6. Trilha desligada | T1685.002 (*Disable or Modify Cloud Log*) | Trilha da nuvem e alerta de silêncio | Quem, qual trilha, horário | Não | Não |

**(b) Cobertura.** Hoje: dado **confirmado para 1 de 6** passos e condicional para mais um; **nenhuma regra conhecida** para os seis, pela lista do SOC. Não é o mesmo que provar que nada seria visto: as regras de malware podem disparar por acaso, e nada foi testado. O primeiro trabalho é conferir a auditoria dos controladores e executar os seis passos em teste. Meta em 90 dias: dado para 6 de 6, detecção **testada** para 5 de 6. O passo 2 fica em aberto enquanto o registro do servidor antigo depender de encaminhamento sem agente. "Cobrimos 70% do ATT&CK" não responderia nada.

**(c) Duas detecções entre ambientes.**

| | D1 — conta de serviço onde nunca esteve | D2 — do fornecedor à credencial |
|:---|:---|:---|
| Identidade | `SABIA\svc-erp` e a identidade federada do mesmo objeto, ligadas por tabela de resolução | Conta `fornecedor`, depois a conta que ela alcançou, pelo servidor de origem |
| Janela | 24 horas | 12 horas |
| Lógica | Pedido de ticket para a conta com cifra fraca, em volume anormal ou fora da linha de base de quem pede, **e depois** qualquer entrada dela no provedor de identidade ou na nuvem | Sessão de VPN fora da janela aprovada, **e depois** criação de credencial na nuvem por identidade vista no roteirizador |
| Falso positivo esperado | Troca planejada do ERP | Manutenção emergencial sem registro |
| Primeira ação | Revogar sessões da conta na nuvem e acionar o dono do ERP; não reiniciar o servidor | Encerrar a VPN e abrir incidente de severidade 3 |

As regras ficam em repositório, com revisão, evento de exemplo e teste a cada mudança. O teste de D1 inclui um ticket com **AES**: a senha de `svc-erp` é de 2019, pode ser quebrada mesmo com cifra forte, e uma regra que só olhasse a cifra fraca não dispararia.

**(d) Requisitos.** **Tempo:** UTC e duas fontes sincronizadas; o datacenter deixa de registrar em horário local. **Integridade:** envio imediato para uma **conta de segurança**, com armazenamento imutável; administradores da produção não alteram nem apagam. **Retenção:** 12 meses para autenticação, gateway e trilha da nuvem, seis deles pesquisáveis. O fato 4 mostra por quê: a exposição durou 30 dias, e os registros, 7. **Dados pessoais:** nada de token, senha ou conteúdo da entrega; CPF substituído pelo identificador interno; acesso por finalidade. **Silêncio:** fonte crítica sem evento por uma hora abre caso; o EDR mudo por cinco semanas teria aparecido no primeiro dia. **Maturidade:** medir inventário de fontes, cobertura, operação, retenção e gestão, e não volume.

**(e) Papéis.** **EDR:** vê e age no host; cobre estações e servidores suportados, e não o roteirizador antigo. **SIEM** do SOC: correlaciona todas as fontes; é onde D1 e D2 vivem. **SOC contratado:** opera e tria; com contrato revisto, isola estação e revoga sessão comum. Cada registro novo é escolhido pelo passo que revela, porque o preço costuma seguir o volume. **Não comprar agora:** SOAR, porque ainda não há alerta estável para automatizar; nem XDR de outro fornecedor, que repetiria o EDR e continuaria sem ver o gateway.

**Alternativas aceitáveis.** Contar "entre 1 e 2 de 6", se o motivo estiver escrito; repositório próprio primeiro, com o SIEM recebendo só o que tem valor de detecção; retenção maior por exigência de contrato; XDR do fornecedor do EDR, se substituir o atual e o SIEM continuar com as demais fontes.

**Erros comuns.** Marcar "coberto" porque o dado existe; dar por certo o dado que ninguém conferiu; correlacionar por endereço IP; deixar a trilha na conta que ela registra; mandar tudo ao SIEM sem perguntar o que detecta; registrar o token inteiro.

**Riscos residuais.** O passo 2 depende de um servidor sem suporte, e a linha de base das primeiras semanas pode aprender atividade maliciosa como normal. Dono: analista de operações.

**O que mudaria a decisão.** Troca antecipada do roteirizador, que eliminaria o passo 2; um SOC sem capacidade de receber as fontes da nuvem.

## Tarefa 6 — Resposta e recuperação

**(a) Os casos abertos.** Esta referência conduz três: o token, o roteirizador e as fotos. O enunciado não diz quantos são nem quais; quem abriu o A6 à parte conduz quatro. O roteirizador está no item (b).

**O token.** O modelo da SP 800-61 Rev. 3 trata a resposta como parte da gestão de riscos: o que falta aqui — registros, inventário, contrato — é preparação, e o que se aprende volta para lá.

| Quando | Como deveria ter sido | Quem |
|:---|:---|:---|
| D0, 10h | Credencial válida e amostra com dados reais: **incidente**, e não chamado. Começa a contar o prazo: já se sabe que dados pessoais foram afetados | Analista de operações |
| D0, até 10h30 | **Conter e preservar ao mesmo tempo.** Revogar o token e parar de assinar com o segredo HMAC exposto; severidade 3 | Analista de operações, com decisão pré-autorizada |
| D0, até 10h30, em paralelo | Exportar os registros do gateway, que cobrem D−7 em diante, e suspender a expiração. Revogar não apaga o que já foi registrado | SOC ou segundo analista |
| D0, à tarde | Acionar encarregado e jurídico; responder à pesquisadora | CISO |
| D1, terça, 10h | Aviso aos embarcadores, pelos contratos: 24 horas | Diretor comercial, com o encarregado |
| D3, quinta | ANPD e motoristas, em três dias úteis: risco relevante pela larga escala e pela posição das pessoas; complementação em 20 dias úteis | Encarregado, pela controladora |

**Por que não exportar primeiro.** Cada minuto com a credencial ativa é mais leitura possível, e a revogação não depende da exportação. Só se adia a contenção por decisão escrita, com motivo, limite de tempo e quem aceita o risco, de preferência com o jurídico. Coleta volátil, como memória de um servidor, é outro caso: ali se isola da rede sem desligar.

São dois papéis. Como **controladora** dos dados dos motoristas, a Sabiá comunica a ANPD e os titulares. Como **operadora** dos dados dos destinatários, avisa os embarcadores, que decidem as próprias comunicações. A confirmação de quarta-feira não muda a data: a amostra de segunda já mostrava os dados. A severidade sobe a 4 se a avaliação concluir por risco relevante ou se o caso ficar público.

**O que não se sabe.** O token ficou exposto por 30 dias (19 até o aviso e 11 até a revogação). Com a exportação a partir de D0, haveria registros de no máximo 18 deles. Sem ela, em D28 não há **nenhum**. A conclusão honesta é "não é possível descartar a leitura das entregas dos 400 embarcadores", e não "não houve acesso".

**Agora (D28).** Abrir o incidente hoje; parar de usar o segredo HMAC e fazer a troca da Tarefa 3; tirar os dados pessoais das respostas da v1 e da v2 até a autorização estar provada; procurar rastro em outras fontes, como banco e balanceador; comunicar sem esperar a investigação, com os **motivos da demora**; registrar decisões em UTC; guardar o registro por pelo menos cinco anos. Pedir ao jurídico que confirme a contagem dos prazos.

**As fotos (A5), terceiro incidente.** O enunciado não diz que é incidente; quem diz é a regra da Tarefa 4: dado pessoal ao alcance de quem não devia. Tem registro próprio: a causa, os dados, o início e o alcance não são os do token.

| Quando, em D28 | O quê | Quem |
|:---|:---|:---|
| 9h | A verificação já mostra dados pessoais públicos: **incidente**, severidade 3. Os prazos começam aqui | Analista de operações |
| Até 9h30 | **Registrar antes de mudar:** política e configuração de acesso público, data em que passou a valer, lista dos arquivos e um acesso de teste sem credencial. A cópia vai para fora da conta de produção | Plataforma, com o líder da resposta |
| Em seguida | **Fechar** o acesso público e impor o bloqueio por política. Não apagar nem mover as fotos, e suspender a regra de retenção delas | Plataforma |
| À tarde | Ligar o registro de acessos; procurar sinais indiretos: volume de saída, fatura, registros da CDN e cópias em buscadores | Analista de operações |
| Até D29, 9h | Avisar os embarcadores: 24 horas, pelos contratos | Diretor comercial, com o encarregado |
| Até D31, quinta | ANPD e motoristas, em três dias úteis, se a avaliação concluir por risco relevante | Encarregado, pela controladora |

**Por que registrar antes de fechar, se no token nada esperou?** Revogar o token não apaga prova. Aqui, a configuração **é** a prova de que o acesso era público, e fechar a altera. O registro leva minutos. Se não puder ser feito até as 9h30, fecha-se assim mesmo. Exportar volumes grandes não segura o fechamento.

**Dois papéis, de novo.** O destinatário, a porta e o endereço são dados que a Sabiá trata como **operadora**: ela avisa os embarcadores, e cada um decide sobre a ANPD e os titulares. O código do motorista no nome do arquivo é dado de que ela é **controladora**: a avaliação e a comunicação são dela. Um embarcador atingido pelos dois casos pode receber um aviso só, com os dois fatos separados.

**O que não se sabe.** São oito meses sem registro de acesso. A conclusão é "qualquer pessoa pôde ver e copiar", e não "não há sinal de acesso". O incidente fecha com a avaliação assinada, os avisos feitos e a política testada em todos os armazenamentos, e não quando o acesso público é desligado.

**(b) Playbook do caso mais urgente: o roteirizador.** O motivo: é o único com sinal de alguém dentro agora, para as rotas das 5h e tem o menor tempo máximo de parada, 8 horas. O enunciado não diz qual é o caso. A entrada veio do acesso do fornecedor, e por isso o playbook é o de fornecedor comprometido (Módulo 15 — Aula 07).

| Ordem | Passo | Decide | Automático? |
|:---|:---|:---|:---|
| 1 | Abrir incidente; canal **fora de banda**, com lista de contatos já impressa; o e-mail pode estar sendo lido | CISO | Não |
| 2 | Encerrar a VPN e bloquear a conta `fornecedor` | Líder da resposta, pré-autorizado | Sim: sessão de terceiro, reversível |
| 3 | Cortar a saída do servidor para a internet e isolá-lo **sem desligar**, mantendo só a porta da integração; rotas das 5h pelo modo degradado: as do dia anterior, ajustadas à mão | CISO, com o diretor de operações avisado | **Nunca** — servidor crítico |
| 4 | Em paralelo com o 3: preservar memória e disco; exportar registros; cadeia de custódia | Líder da resposta | Não |
| 5 | Trocar a senha de `svc-erp` e das contas vistas no servidor; caçar a partir delas no domínio e na nuvem | Líder da resposta | Só enriquecimento |
| 6 | Pedir ao fornecedor o que ele sabe; avaliar dados pessoais e prazos | Jurídico e encarregado | Não |
| 7 | Reconstruir a partir de cópia anterior à tarefa agendada; só então reabrir o acesso | CISO | Não |

**(c) Acesso de terceiros.** Vale para o fornecedor do roteirizador e para os três da Curió. Fim da VPN permanente. Identidade nominal por pessoa, MFA resistente a phishing, acesso sob demanda por janela aprovada, sessão gravada, sem administração local permanente. Contrato: aviso de incidente em 24 horas, conteúdo mínimo, subcontratados declarados, direito de auditoria e suporte na saída.

**(d) Recuperação.** Em fila única — Active Directory, depois roteirizador, depois rastreamento —, com uma hora de verificação por sistema, o roteirizador voltaria em 6 + 1,5 + 1 = **8,5 horas**, e o rastreamento, em 8,5 + 3 + 1 = **12,5**: os dois estouram o MTD por meia hora. Uma resposta que pare aqui, mostre o estouro e peça vazão, ordem diferente ou MTD revisto **está correta**.

O plano abaixo é melhor, mas depende de duas condições. A primeira é fato do cenário: reconstruir o domínio não ocupa a vazão de restauração, então os dados do roteirizador já podem ser restaurados nesse meio-tempo, em ambiente limpo. A segunda é uma **hipótese**, só crença do time: o rastreamento sobe sem o domínio. Ela é testada antes de o plano valer; se falhar, o rastreamento espera o domínio e fica pronto em 7 horas, ou em 8 se a mesma equipe verificar um sistema por vez — ainda dentro do MTD.

| Sistema | Restauração (2 TB/h) | Verificação e integração | Pronto | MTD |
|:---|:---|:---|:---|:---|
| Active Directory, DNS | Reconstrução, 0 a 6 h | — | 6 h | — |
| Roteirizador (3 TB) | 0 a 1,5 h | 6 a 7 h, depois do domínio | **7 h** | 8 h |
| Rastreamento (6 TB) | 1,5 a 4,5 h | 4,5 a 5,5 h | **5,5 h** | 12 h |
| ERP (8 TB) | 4,5 a 8,5 h | 8,5 a 9,5 h | **9,5 h** | 48 h |

A margem do roteirizador é de uma hora, sobre números **nunca medidos**: os 2 TB por hora, as 6 horas do domínio e a hora de verificação. São estimativas, e não garantia. O objetivo (RTO) fica abaixo do MTD — 7 horas para o roteirizador, 8 para o rastreamento — e só é assumido depois de um ensaio que meça também a integração e a conferência dos dados entre sistemas. **Backup:** conta separada, fora da organização de produção se possível; administradores em identidade própria, fora do Active Directory; bloqueio **irreversível** depois de aprovada a retenção; política que nega exclusão a qualquer identidade de produção; alerta de mudança. O ponto de restauração precisa ser anterior ao comprometimento, e não só à cifragem. O backup não resolve o vazamento: para ele contam a Tarefa 3 e a detecção de saída.

**(e) Prontidão.**

| Resultado do perfil | Lacuna | Ação |
|:---|:---|:---|
| PR.DS-11 — backups protegidos e testados | Console no domínio; bloqueio removível; um arquivo testado | Conta separada, bloqueio irreversível, ensaio em escala |
| RC.RP-03 — integridade verificada antes de usar | Nenhum ambiente limpo | Ambiente isolado e roteiro de verificação |
| GV.SC-08 — fornecedores no planejamento | Contrato sem segurança; sem modo degradado | Cláusulas, playbook e exercício conjunto |

**Alternativas aceitáveis.** Playbook do token ou das fotos, se o motivo for o prazo de aviso já vencido e o roteirizador estiver contido no item (a); conduzir quatro incidentes, se o A6 foi aberto à parte na Tarefa 4; desligar o roteirizador de vez, se as rotas manuais sustentarem a operação; severidade 4 desde D0; plano de recuperação em sequência, com o estouro mostrado e a decisão pedida; observar o atacante por horas antes de isolar, só com decisão escrita, limite e jurídico consultado.

**Erros comuns.** Contar o prazo a partir de quarta-feira; fechar as fotos e dar o caso por encerrado, ou juntá-las ao incidente do token; comunicar à ANPD como se a Sabiá fosse controladora de tudo, ou não comunicar nada por ser operadora; esperar a exportação dos registros para revogar; corrigir o servidor antes de preservar; discutir o caso por e-mail; restaurar pela importância, sem olhar dependência; somar horas sem dizer que são estimativas; dar por certa uma independência que ninguém testou.

**Riscos residuais.** O alcance real do token e das fotos nunca será conhecido; uma hora de margem é pouco. Donos: encarregado e diretor de operações.

**O que mudaria a decisão.** Vazão medida menor do que 2 TB por hora; indício de que o atacante já está no domínio, que levaria à crise e à desconexão do datacenter.

## Tarefa 7 — Validação e maturidade

**(a) Cinco perguntas.**

| Pergunta | Teste | Frequência | Aceite |
|:---|:---|:---|:---|
| A entrega de outro embarcador é negada em toda rota? | Teste automatizado no pipeline | A cada publicação | 100% das rotas; falha bloqueia |
| O A1 era explorável, e o gateway corrigido resiste? | Teste controlado em homologação | A cada caso Agir | Exploração falha, com registro |
| D1 e D2 disparam, inclusive com ticket AES? | Emulação com o SOC (*purple team*) | Trimestral | Evento, alerta e ação em até 30 minutos |
| O isolamento do roteirizador segura? | Tentativa de sair do segmento | Mensal e a cada mudança de regra | Só a porta da integração responde |
| A operação mínima volta em 8 e 12 horas? | Restauração em escala, em ambiente isolado | Semestral | Tempo medido e dado íntegro |

O **teste de invasão** anual entra depois: mostra como as falhas se combinam. Se ele encontrar de novo uma falha de autorização, o problema é do pipeline, e não do teste.

**(b) Tabletop — "o fornecedor ligou às 3h".** 90 minutos, executivo. **Objetivos:** (1) decidir isolar o roteirizador em até 20 minutos; (2) sair do e-mail em até 10; (3) identificar quem avisa embarcadores e ANPD, e até quando, em até 30. **Cenário:** o fornecedor admite invasão; as rotas das 5h estão em risco. **Injeções:** aos 10 minutos, o atacante responde a uma conversa interna; aos 25, uma amostra de posições de motoristas é publicada; aos 45, o diretor de operações está incomunicável; aos 60, um embarcador farmacêutico pede posição formal. **Participantes:** CISO, diretores de operações, comercial e de produto, jurídico, encarregado e comunicação; um facilitador e um avaliador que anota tempos. **Achado:** "o substituto do diretor não sabia que podia decidir" → dono, prazo de 30 dias, tabela de alçadas corrigida, **repetição da injeção** no exercício seguinte. Só então fecha.

**(c) Maturidade da Curió.**

| Capacidade | Nível | Evidência | Alvo em 12 meses | Por quê |
|:---|:---:|:---|:---:|:---|
| Inventário de ativos | 0 | Não existe | 3 | Sem ele, nada mais se mede |
| Identidade e acesso | 1 | MFA só no e-mail; AD próprio; confiança bidirecional | 3 | É o caminho até a Sabiá |
| Gestão de vulnerabilidades | 0 | Nenhuma verificação relatada | 2 | Entra na plataforma da Sabiá; 240 pessoas não sustentam programa próprio |
| Backup e recuperação | 1 | Disco externo; nenhum teste relatado | 3 | Parada total, se houver ransomware |
| Detecção e resposta | 0 | Nenhuma fonte; uma pessoa na TI | 2 | Coberta pelo SOC; plano local simples |

Onde o cenário não fala, o nível é 0 **até prova em contrário**, e a entrevista com a Curió é o primeiro passo. O alvo não é 4 em nada: o risco não justifica o custo.

**(d) Integração.** **Semana 1:** suspender a confiança entre os domínios, ou limitá-la a um sentido com autenticação seletiva; descobrir a superfície externa; tratar como Agir o que estiver no KEV e exposto. **Até 60 dias:** inventário, agentes, MFA e dono do risco local, que é o gerente da Curió. **Até 6 meses:** backup no padrão da Sabiá; registros no SIEM. **Até 12 meses:** medida com a régua do grupo, com a transição declarada ao conselho.

| Nível (SP 800-161) | Decisão sobre os três fornecedores |
|:---|:---|
| Organização | Política única: criticidade, acesso e cláusulas mínimas valem para a Curió desde já |
| Processo | Classificar os três pelo que param e pelo que alcançam; só os críticos têm contrato revisto em 60 dias |
| Operação | Encerrar acessos remotos permanentes; nominal, sob demanda e gravado |

**(e) Pilar de dados da CISA.** A Sabiá está no estágio **Tradicional**: inventário e classificação inexistentes, acesso amplo e permanente, uma chave para tudo. Para o **Inicial**: inventário dos quatro conjuntos da Tarefa 3, rótulos, retenção automática e chaves separadas. A descrição vem da Tabela 6 do modelo da CISA: no Tradicional, inventário manual, acesso por controles estáticos e chaves geridas de forma manual ou improvisada; no Inicial, o inventário começa a ser automatizado, os rótulos são definidos e a gestão de chaves vira política. Dois princípios da SP 800-207 que o desenho da Tarefa 3 passa a cumprir: **todas as fontes de dados são recursos**, porque cada conjunto tem política e chave próprias; e **acesso por sessão**, porque a posição dos motoristas só é lida por tempo limitado, e não por papel permanente.

**Alternativas aceitáveis.** Outras perguntas, se o teste as responder; tabletop técnico em vez de executivo; nível 1 em vulnerabilidades, se houver evidência; romper a confiança de vez.

**Erros comuns.** Usar teste de invasão para descobrir o que a varredura acharia; objetivo "melhorar a comunicação"; nota 2 "porque parece razoável"; alvo 4 em tudo; inventariar a Curió antes de tratar a confiança.

**Riscos residuais.** Até a conclusão da fase de 60 dias, a Curió continua sem detecção própria. Dono: gerente da Curió, com o CISO.

**O que mudaria a decisão.** Venda ou fusão completa da Curió; exercício que mostrasse que a operação mínima não cabe no MTD, o que mudaria a primeira iniciativa do plano.

## Tarefa 8 — Decisão, exceção e conselho

**(a) ADR — Encerramento da API v1.** **Contexto:** a v1 não passa pelo gateway, não autoriza por objeto e atende 31 embarcadores. **Filtro:** a leitura cruzada de dados pessoais é barrada antes de qualquer prazo; e, pela regra do conselho, nenhuma exceção vale sem compensação e data. A e B começam pela mesma contenção, **no primeiro dia**: a resposta da v1 sai sem dados pessoais, com a prova do teste de dois embarcadores.

| Critério | Peso | A — Conter hoje e desligar em 30 dias | B — Conter hoje, corrigir em 14 dias e desligar em 120 | C — Manter com monitoração até todos migrarem |
|:---|:---|:---|:---|:---|
| Redução do risco de leitura cruzada | 3 | 3 | 3 | 1 |
| Continuidade dos 31 embarcadores | 2 | 1 | 3 | 3 |
| Esforço dos squads | 2 | 2 | 1 | 3 |
| Prazo até eliminar a versão | 1 | 3 | 2 | 1 |
| **Total ponderado** | | **18** | **19** | **16** |

**C** não passa no filtro: monitorar não impede a leitura, e "até todos migrarem" não é data. A nota fica como registro. **Pesos:** o risco pesa 3 porque é a falha que o fato 4 tornou concreta; continuidade e esforço pesam 2, porque os dois diretores respondem por eles; o prazo pesa 1.

**Decisão: B.** No primeiro dia, a v1 deixa de devolver dados pessoais. Em até 14, passa a existir só atrás do gateway, com autorização por objeto no serviço, e cada rota recupera os campos quando o teste de acesso cruzado passa; em 120, é desligada. Com a resposta reduzida **testada antes da aprovação**, o A6 deixa de expor dados pessoais e passa de Agir a Atender, com 14 dias. A reclassificação é aprovada pelo CISO e pela diretora de produto e cai se o teste falhar. Restringir a v1 aos 31 embarcadores, com cota e alerta, é reforço: não impede que um deles leia o que é de outro. **Consequências negativas:** um squad para outra entrega por duas semanas; gasta-se com código que vai morrer; por até 14 dias, os 31 recebem respostas sem nome, endereço e foto, e alguns processos deles param. **Reabrir a decisão** se a contenção não estiver pronta no 14º dia — nesse caso, vale A. A margem de um ponto diz que A é defensável: se os 31 puderem migrar em um mês, ela passa à frente. O mesmo acontece se a resposta reduzida parar a operação deles: a continuidade de B cai para 2, e A vence por 18 a 17.

**(b) Exceção: o roteirizador.** É o único achado da amostra sem correção possível, e cabe ao estudante reconhecê-lo. A exceção é do **achado** — sistema sem correção possível —, e só vale **depois** que o incidente do A2 estiver contido.

| Campo | Conteúdo |
|:---|:---|
| Motivo | Fabricante sem suporte; troca em 14 meses, a antecipar para 6 |
| Dono do risco | Diretor de operações, com o CISO (alçada de Agir) |
| Compensação | Segmento isolado, só a porta da integração; sem internet; acesso do fornecedor sob demanda e gravado; lista de programas permitidos |
| Como foi validada | Tentativa de saída do segmento e de execução não permitida, com resultado registrado |
| Validade | 30 dias, renovável por nova decisão e novo teste; nunca automática. Por ser ativo **sem correção**, segue o plano do grupo, e não a validade por categoria (Módulo 14 — Aula 06) |
| Gatilho de reabertura | Qualquer indício no servidor; falha do teste mensal; mudança na regra de rede; nova vulnerabilidade automatizável |

**(c) Plano.**

| Quando | O quê | Depende de | Critério de saída |
|:---|:---|:---|:---|
| **Já, sem ser iniciativa** | Três incidentes abertos e comunicados (token, roteirizador e fotos); leitura cruzada barrada na v1 **e** na v2; assinatura antiga recusada e HMAC trocado; fotos fechadas, com a configuração registrada antes; A1 corrigido; `svc-erp` sem privilégio; VPN encerrada; confiança com a Curió limitada | — | Validação de cada item |
| **Iniciativa 1** — meses 1 a 4 (abril a julho): registros e recuperação | Conta de segurança, fontes da nuvem e do gateway, D1 e D2; conta de backup e ensaio | Contrato do SOC revisto | 5 de 6 passos detectados em teste; operação mínima dentro do MTD |
| **Iniciativa 2** — meses 3 a 7 (junho a outubro): do código à API | Pipeline federado, autorização por objeto, fim da v1, namespaces | — | 100% das rotas testadas; nenhuma chave fixa; v1 desligada |
| **Iniciativa 3** — meses 5 a 7 e 10 a 12 (agosto a outubro; janeiro a março): troca do roteirizador e dados | Novo roteirizador até setembro; depois, inventário completo, retenção e chaves separadas | Iniciativa 1, para não mudar sem ver | Servidor antigo desligado antes do congelamento; evidência de eliminação aceita pelo embarcador |
| **Congelamento** — meses 8 e 9 (novembro e dezembro) | Nada estrutural. Continuam: correções de Agir e Atender, resposta a incidentes, ensaios em ambiente isolado, medição e inventário | — | Nenhuma mudança estrutural publicada no período |

A evidência do embarcador farmacêutico vence em 60 dias: a retenção da descrição das entregas de farmácias é antecipada, fora da iniciativa 3. Se a troca do roteirizador atrasar além de outubro, ela **espera janeiro**: a exceção é renovada por nova decisão, e o risco volta ao conselho. A contratação é de engenharia de detecção.

**(d) Indicadores.**

| Indicador | Tipo | Fórmula | Fonte | Decisão que apoia |
|:---|:---|:---|:---|:---|
| Achados Agir fora do prazo | KRI | Contagem e idade do mais antigo | Plataforma de achados | Realocar um squad |
| Passos do ataque provável detectados em teste | KRI | Detectados ÷ 6 | Relatório do *purple team* | Investir em fonte ou em regra |
| Horas até a operação mínima, medidas | KRI | Tempo do último ensaio ÷ MTD | Ensaio de restauração | Aceitar o risco ou ampliar a vazão |
| Correção no prazo, por categoria | KPI | Validados no prazo ÷ achados com prazo encerrado no período | Plataforma de achados | Cobrar o dono |
| Amplitude da cobertura | KPI | Verificados ÷ descobertos | Reconciliação das fontes | Priorizar a descoberta |

**Piso comum com a Curió:** categorias, prazos máximos, Agir fora do prazo e amplitude. **Local:** criticidade dos ativos, prazos mais curtos e quem corrige.

**(e) Resumo executivo** (referência, 224 palavras):

> Três incidentes foram tratados como tarefas ou nem tinham sido vistos. Um código de acesso ficou público por trinta dias e permitia ler as entregas dos 400 clientes e a localização dos motoristas. As fotos das entregas ficaram oito meses abertas a qualquer pessoa na internet. E há sinais de invasão no sistema que calcula as rotas. Não sabemos quem viu o quê, porque não guardávamos os registros.
>
> Já fechamos os acessos expostos e estamos avisando clientes, motoristas e a autoridade de proteção de dados, com atraso, que explicaremos.
>
> Propomos três iniciativas em doze meses: enxergar um ataque e voltar a operar em horas; impedir que um cliente veja dados de outro; e guardar só os dados necessários, trocando o sistema de rotas antigo.
>
> Pedimos ao conselho quatro decisões:
>
> 1. Aprovar as três iniciativas e a contratação de uma pessoa para detecção.
> 2. Desligar a versão antiga da integração em 120 dias, com apoio comercial aos 31 clientes que a usam.
> 3. Antecipar para seis meses a troca do sistema de rotas, aceitando até lá um risco reduzido e testado todo mês.
> 4. Limitar agora a ligação com a Curió, até que ela cumpra o mesmo mínimo.
>
> Restam três riscos: dados já copiados não voltam; a recuperação só será certa depois do primeiro ensaio; e o sistema de rotas continuará frágil até a troca.

**Alternativas aceitáveis.** Resumo com quatro incidentes, se o A6 foi aberto à parte na Tarefa 4; A no ADR, com plano de apoio aos 31; suspender a v1 no primeiro dia; outra decisão arquitetural, se o enunciado for atendido quanto à v1; exceção mais curta; iniciativas em outra ordem, desde que a visibilidade não fique por último.

**Erros comuns.** Dar prazo à v1 com cota e alerta como compensação; matriz que confirma uma escolha já feita; exceção "até a troca, em 14 meses"; esconder um incidente do conselho atrás do plano, ou contar no resumo menos incidentes do que os abertos na Tarefa 4; pôr a revogação do HMAC no mês 3; indicador "número de treinamentos".

**Riscos residuais.** Três iniciativas com quatro pessoas é o limite: se a contratação atrasar, a iniciativa 3 desliza. Dono: CISO.

**O que mudaria a decisão.** Migração rápida dos 31 embarcadores; comprovação de que o atacante chegou ao domínio, que suspenderia o plano até a erradicação; corte do orçamento, que manteria só a iniciativa 1 e a contenção da v1.
