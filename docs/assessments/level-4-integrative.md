---
id: AS-N4
title: "Avaliação Integradora — Arquitetura de Segurança Aplicada"
description: Avaliação integradora do Nível 4, no cenário fictício da Sabiá Logística. O estudante escreve requisitos e pipeline, autoriza APIs por objeto, governa dados e chaves, decide o que corrigir e o que tratar como incidente, desenha detecção e recuperação e defende as decisões, com rubrica, critérios objetivos e tratamento de erros críticos.
status: published
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Avaliação Integradora — Arquitetura de Segurança Aplicada

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Avaliação integradora do Nível 4 · Módulos 12 a 15</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">10 a 14 h (previsão) · 8 tarefas · 100 pontos</span>
</div>

## Instruções

- Esta avaliação encerra o **Nível 4 — Arquitetura de Segurança Aplicada** (Módulos 12 a 15). Nas aulas, os exercícios pedem para comparar opções prontas; aqui, você **escreve** as opções: requisitos, políticas, desenhos, planos e decisões.
- Faça as oito tarefas em um documento próprio. Diagramas podem ser feitos à mão, em Mermaid ou em qualquer ferramenta. Divida em várias sessões: cada tarefa fecha sozinha. Siga a ordem: a Tarefa 6 parte de uma conclusão que a Tarefa 4 pede a você.
- **Não é preciso conta em nuvem, ferramenta paga, varredura nem dado real.** Nada é executado contra sistemas. Não use dados da sua empresa.
- **Aprovação:** 70 pontos ou mais **e** nenhuma tarefa avaliada como *Insuficiente*. Com as duas condições, o menor total aprovado é **72**: *Adequado* em todas as tarefas. Um [erro crítico](#erros-criticos) torna a tarefa *Insuficiente*.
- Use os modelos do portal quando ajudarem: [ADR](../artifacts/architecture-decision-record.md), [Vulnerability Management Program](../artifacts/vulnerability-management-program.md), [Security Maturity Assessment](../artifacts/security-maturity-assessment.md) e [Risk Register](../artifacts/risk-register.md).
- Confira o [gabarito comentado](answers/level-4-integrative.md) somente ao final. Ele traz **uma** solução: outra, bem justificada e dentro dos critérios, vale o mesmo.
- Esta avaliação não é aconselhamento jurídico: em temas de LGPD e contratos, indique a natureza da obrigação e o que confirmar com o jurídico ou com o encarregado de dados.

**Tempo.** As 10 a 14 horas são uma **previsão**. Ela ainda não foi medida com estudantes; se você gastar muito mais ou muito menos, o desvio é da previsão, e não seu.

| Tarefa | Tempo estimado |
|:---|:---|
| 1 — Requisitos, pipeline e terceiros | 75 a 105 min |
| 2 — APIs, identidade e containers | 75 a 105 min |
| 3 — Dados, retenção e chaves | 90 a 120 min |
| 4 — Vulnerabilidade ou incidente | 105 a 150 min |
| 5 — Telemetria e detecção | 60 a 80 min |
| 6 — Resposta e recuperação | 75 a 110 min |
| 7 — Validação e maturidade | 55 a 75 min |
| 8 — Decisão, exceção e conselho | 65 a 95 min |
| **Total** | **10 a 14 h** |

## Cenário

A **Sabiá Logística** (organização fictícia) faz entregas urbanas para 400 embarcadores, entre lojas virtuais e farmácias. Tem 2.300 colaboradores, 5.200 motoristas autônomos, 14 squads de produto e uma equipe de segurança de quatro pessoas: o CISO, uma especialista em aplicações, um analista de operações e uma analista de riscos.

1. **Plataforma.** O rastreamento roda em 38 microsserviços, em um cluster Kubernetes, na conta de produção da nuvem. Todos ficam **no mesmo namespace e usam a mesma conta de serviço**. O tráfego entre eles é HTTP sem cifragem. Onze serviços usam imagens públicas com a tag `latest`, e seis pods rodam como privilegiados porque copiaram a configuração de um agente de registros.
2. **APIs.** A v2 passa pelo gateway, que confere a assinatura e a validade do token. Três fatos: `GET /v2/entregas/{codigo}` devolve qualquer entrega a qualquer token válido, com CPF do destinatário e posição do motorista; `PATCH /v2/motoristas/{id}` aceita o campo `papel`; e todos os tokens têm a audiência `sabia-apis`, valem 12 horas e são **repassados** de serviço em serviço. A **v1**, de 2022, é alcançada direto no balanceador, sem gateway, e ainda atende 31 embarcadores.
3. **Entrega de software.** Os squads publicam cerca de 30 vezes por dia. O pipeline usa uma chave fixa da nuvem, com poder de administrador. Quem abre uma mudança pode aprová-la. Dois engenheiros aplicam a infraestrutura como código **dos próprios notebooks**. A análise estática e a de dependências rodam à noite e geram um PDF que ninguém lê.
4. **O token.** Um prestador publicou em repositório público a configuração de uma integração. Nela havia um **token de serviço** válido por 12 meses, com leitura das entregas dos 400 embarcadores, e o **segredo HMAC**, único para todos, com que a Sabiá assina os avisos de entrega. Dezenove dias depois, numa **segunda-feira às 10h** (D0), uma pesquisadora avisou e anexou 40 registros reais, com nomes de destinatários e posições de motoristas. O aviso virou um **chamado de vulnerabilidade**: "severidade alta, prazo de 30 dias". Na quarta-feira, às 16h, um analista confirmou a origem dos registros. O token foi revogado na **sexta-feira da semana seguinte** (D11). O segredo HMAC continua em uso. Ninguém avisou embarcadores, encarregado ou ANPD. Hoje é D28, uma segunda-feira do fim de **março**.
5. **Roteirizador.** Software comercial que calcula as rotas da manhã, num servidor Windows do datacenter **sem suporte do fabricante**; a troca está prevista para daqui a 14 meses. O fornecedor entra por uma **VPN permanente, com a conta compartilhada** `fornecedor`, que tem administração local. O contrato não trata de segurança. Há dez dias, um técnico achou no servidor uma tarefa agendada que ninguém reconhece e conexões para um endereço externo. O chamado diz: "aplicar mitigação".
6. **Dados.** São 61 milhões de entregas desde 2017, com nome, CPF, telefone, endereço e foto da entrega; a posição de cada motorista a cada 20 segundos; e, nas entregas de farmácias, a **descrição do conteúdo**. Há cópias no banco, no data lake, no ERP, no painel de indicadores e no SaaS de atendimento. Nada tem prazo de retenção. Um embarcador farmacêutico pediu, por contrato, **evidência de retenção e eliminação em 60 dias**. O cadastro antigo guarda as senhas dos motoristas em SHA-256 sem sal.
7. **Criptografia.** Uma única chave gerenciada, `chave-prod`, cifra o banco, o data lake, as fotos e os backups; os administradores da conta a administram **e** a usam. O balanceador ainda aceita TLS 1.0 e 1.1, por causa de nove embarcadores.
8. **Proposta da consultoria.** Uma consultoria quer o histórico de rotas para vender indicadores de mobilidade. Diz que o arquivo é "anônimo", porque o CPF do motorista vira SHA-256, e que processá-lo com **computação confidencial** "tira os dados do alcance da LGPD".
9. **Vulnerabilidades.** Três ferramentas somam **4.800 achados abertos**, sem dono, com uma regra só: "CVSS base 7 ou mais, 30 dias". Numa amostra de 200 achados, 70 eram repetições entre ferramentas. Os times fecham cerca de 260 achados distintos por mês. O inventário tem 640 ativos; a união das fontes de descoberta encontra 910; 590 são verificados, dos quais 380 com credencial ou agente.
10. **Telemetria.** O SOC terceirizado opera um SIEM 24×7 e avisa **por e-mail**; o contrato não o autoriza a conter nada. A lista de regras ativas, entregue pelo SOC, só tem as de malware e de varredura de portas. O SIEM recebe o firewall, o Active Directory e o EDR da sede. Não recebe a trilha da nuvem (guardada por 90 dias **na própria conta**, que os administradores podem alterar), o cluster nem o gateway, cujos registros duram **7 dias**. Ninguém conferiu se os controladores de domínio auditam os pedidos de ticket Kerberos. O datacenter registra em horário local; a nuvem, em UTC. Um agente de EDR ficou cinco semanas mudo sem ninguém notar.
11. **Continuidade.** Tempo máximo de parada (MTD): 8 horas para o roteirizador, 12 para o rastreamento, 48 para o ERP. O console de backup autentica no Active Directory, e os cofres ficam na conta de produção, com bloqueio que um administrador pode remover. O contrato de backup promete restaurar **2 TB por hora, um sistema por vez**; o único teste restaurou um arquivo. Volumes: roteirizador, 3 TB; rastreamento, 6 TB; ERP, 8 TB. A reconstrução do Active Directory foi estimada em 6 horas e não usa o serviço de restauração. O roteirizador só sobe com o domínio de pé. O time do rastreamento **acredita** que o serviço sobe sem o domínio, mas nunca testou. Verificar e integrar cada sistema restaurado leva cerca de uma hora.
12. **Curió Entregas.** Comprada há cinco meses: 240 pessoas, uma na TI. O seu Active Directory tem **confiança bidirecional** com o da Sabiá. Não há inventário; o backup é um disco externo; só o e-mail tem MFA; três fornecedores têm acesso remoto.
13. **Governança.** O conselho aprovou: "toda exceção tem dono, compensação e data"; "nenhuma mudança estrutural em novembro e dezembro"; e orçamento para **três iniciativas estruturais** em 12 meses, de abril a março, com uma contratação. A Sabiá é **controladora** dos dados dos motoristas. Nos dados dos destinatários, os contratos a definem como **operadora** dos embarcadores, com dever de avisá-los de incidentes em **24 horas**.

**Amostra de seis achados**

| Achado | Onde | Sinais | Situação |
|:---|:---|:---|:---|
| **A1** | Biblioteca do gateway de API, exposto à internet | CVSS-B 9,3; no KEV; automatizável; controle total | Correção disponível; comprometimento **não verificado** |
| **A2** | Servidor do roteirizador, interno | CVSS-B 9,3; no KEV; automatizável; controle total | Sem correção; tarefa agendada e conexões do fato 5 |
| **A3** | Servidor interno de testes, sem dados reais | CVSS-B 9,3; fora do KEV; EPSS de 0,4%; a inteligência contratada não relata ataque nem prova de conceito | Correção disponível. Nenhum serviço depende dele. A equipe diz que o segmento de testes é isolado; o isolamento **nunca foi testado** |
| **A4** | Conta de serviço `svc-erp` | Sem CVE; tem SPN, senha de 2019 e grupo administrativo | Sem dono |
| **A5** | Armazenamento das fotos de entrega | Sem CVE; leitura e listagem públicas há oito meses | Sem dono. Apontado pela verificação de postura **hoje, D28, às 9h** |
| **A6** | API v1 | Sem CVE; qualquer token válido lê qualquer entrega | "Aguardando o desligamento" |

**Sobre o A5.** As fotos mostram a porta da casa ou quem recebeu, e o nome de cada arquivo traz o código da entrega e o do motorista. O registro de acessos a esse armazenamento nunca foi ligado.

Vetor do A3: `CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`.

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/as-n4-as-is.mmd"
```

<figcaption>Figura 1 — Arquitetura atual da Sabiá Logística (As-Is).</figcaption>
</figure>

**A figura em texto.** O diagrama só é desenhado no portal. Quem lê no repositório vê apenas a referência ao arquivo `assets/diagrams/as-n4-as-is.mmd`; o conteúdo é este:

| Origem | Caminho | Destino |
|:---|:---|:---|
| Destinatários, motoristas e 400 embarcadores | Internet, pelo gateway de API (v2, registros por 7 dias) | 38 microsserviços: um namespace, uma conta de serviço |
| 31 dos embarcadores | Internet, direto no balanceador, **sem gateway** | API v1 e, por ela, os mesmos microsserviços |
| Microsserviços | Conta de produção da nuvem | Entregas, fotos e data lake, com uma só chave; backups na mesma conta |
| Microsserviços | Integração de rotas | Roteirizador, no datacenter, em sistema sem suporte e ligado ao ERP |
| Fornecedor do roteirizador | VPN permanente, conta compartilhada | Roteirizador |
| Active Directory, no datacenter | Identidade federada | Conta de produção da nuvem |
| Curió Entregas | Confiança bidirecional | Active Directory da Sabiá |
| Firewall, Active Directory e EDR da sede | Envio de registros | SIEM do SOC terceirizado, que não recebe nada da nuvem nem do gateway |
| Repositório público | Token e segredo HMAC expostos | Gateway |

### Partes interessadas

| Parte | Interesse principal |
|:---|:---|
| Diretora de produto | Publicar todo dia; dona da plataforma de rastreamento |
| Diretor de operações | Rotas prontas às 5h; dono do roteirizador |
| Diretor comercial | Não perder embarcadores; contra qualquer corte de API |
| CISO | Parar de responder a tudo com a mesma urgência |
| Encarregado de dados | Saber onde estão os dados e quem foi afetado |
| Gerente da Curió | Continuar entregando com a equipe que tem |

## Tarefa 1 — Requisitos, pipeline e terceiros (15 pontos)

**Contexto.** A diretora de produto aceita regras novas, desde que caibam no ritmo de 30 publicações por dia.

**Objetivos avaliados:** posicionar atividades de segurança no ciclo e definir critérios que o pipeline aplique (Módulo 12 — Aula 01); construir um perfil do ASVS, ligá-lo a ameaças e usá-lo com terceiros (Módulo 12 — Aula 02); projetar um pipeline com separação de funções, identidade federada e proveniência e tratar a infraestrutura como código (Módulo 12 — Aula 07); posicionar as verificações, conhecer os seus limites e usar o SBOM (Módulo 12 — Aula 08).

**Requisitos:** usar fatos do cenário; dizer, para cada controle, o que ele impede. **Restrição:** nenhuma fila de aprovação manual para toda mudança.

**Entrega esperada:** (a) o **perfil de requisitos** da API de entregas: nível do ASVS, três capítulos aplicáveis e um excluído, com motivo, e quatro requisitos ligados a ameaça, verificação e critério de aceite; (b) o **pipeline**, do commit à produção, em uma tabela com a etapa, o controle, o grupo de práticas do SSDF a que ele serve e a ameaça que trata — inclusive identidade, proveniência e infraestrutura como código; (c) o que **bloqueia**, o que **vira tarefa** e como se pede **exceção**, dizendo, para três das verificações, o que ela **não** encontra; (d) como um **SBOM** responderia, em uma hora, a "onde usamos a biblioteca do A1?", e o que ele não responde; (e) quatro **cláusulas** para o contrato do roteirizador.

**Critérios objetivos:** o nível é justificado pelo dado e pela exposição; os requisitos são citados com a versão do padrão; cada controle do pipeline diz a ameaça que impede e o que ainda passa por ele; a proposta mostra quem consegue levar código ou infraestrutura à produção, por que caminho e com que credencial; cada regra de bloqueio é avaliável por máquina, ou tem gatilho e dono; a resposta sobre o SBOM separa o que ele prova do que não prova; as cláusulas podem ser verificadas.

## Tarefa 2 — APIs, identidade e containers (15 pontos)

**Contexto.** O time do gateway sustenta que "a API já está protegida, porque o token é validado".

**Objetivos avaliados:** relacionar riscos de API a camadas, projetar autorização de objeto, de propriedade e de função e tratar versões antigas (Módulo 12 — Aula 03); validar tokens e separar a decisão da imposição (Módulo 12 — Aula 04); definir autorização entre serviços e controle de saída (Módulo 12 — Aula 05); definir requisitos de imagem, registry e admissão e usar os Pod Security Standards (Módulo 12 — Aula 06).

**Requisitos:** explicar por que o time do gateway está errado. **Restrição:** os embarcadores não mudam a integração da v2.

**Entrega esperada:** (a) para os três fatos da v2 e para a v1: o **risco** do OWASP API Top 10 2023, a **camada** que o trata e um **teste** que falha hoje, mais a **linha de inventário** que a v1 nunca teve; (b) a **regra de autorização** de `GET /v2/entregas/{codigo}` e de `PATCH /v2/motoristas/{id}`, com o que cada papel lê e altera, onde a regra é **decidida** e onde é **imposta**; (c) a lista do que um serviço **confere no token** e as propriedades do token que substitui o atual; (d) a **política entre serviços** para três serviços à sua escolha, com quem chama quem e a regra de saída; (e) os **portões** de build, registry, admissão e execução, com o perfil de segurança dos pods e o tratamento dos seis privilegiados.

**Critérios objetivos:** a explicação ao time do gateway separa o que o token prova do que ele não prova; cada regra de autorização diz onde é decidida, onde é imposta, por que ali e em que operações vale; há regra para o campo que ninguém previu, na entrada e na saída; cada conferência do token corresponde a um ataque que passaria sem ela; a proposta diz o que um token copiado ainda permite, e por quanto tempo; a exposição que resta hoje, durante a mudança e no desenho final está escrita, para a v1 e para a v2; a política entre serviços diz o que acontece com a chamada que não foi prevista; cada portão recusa algo que os anteriores deixariam passar; cada exceção de privilégio tem motivo, limite e data.

## Tarefa 3 — Dados, retenção e chaves (15 pontos)

**Contexto.** O embarcador farmacêutico espera a evidência em 60 dias, e a consultoria espera a resposta esta semana.

**Objetivos avaliados:** manter inventário com dono e controlar o ciclo de vida (Módulo 13 — Aula 01); especificar TLS, avaliar a computação confidencial e planejar a transição pós-quântica (Módulo 13 — Aula 02); guardar senhas e distinguir pseudonimização de anonimização (Módulo 13 — Aula 03); projetar a hierarquia e os estados das chaves (Módulo 13 — Aula 04); posicionar e implantar DLP (Módulo 13 — Aula 05); traduzir a LGPD em requisitos e desenhar a governança federada (Módulo 13 — Aula 06).

**Requisitos:** cada regra de retenção é executável, com mecanismo e evidência. **Restrição:** não apagar nada que possa ser evidência do que aconteceu no fato 4.

**Entrega esperada:** (a) o **inventário** de quatro conjuntos de dados — classificação, dono, custodiante, onde estão as cópias, finalidade, retenção, método de eliminação e evidência; (b) as **chaves**: hierarquia por finalidade, quem administra e quem usa, o estado de cada chave ou segredo afetado pelo fato 4 e o que fazer com ele; a especificação de **TLS** externa e interna, com o tratamento dos nove embarcadores; a correção das **senhas**; e a ordem de três usos na **transição pós-quântica**; (c) a **resposta à consultoria**: o arquivo é anônimo? A computação confidencial muda isso? Quando ela valeria a pena?; (d) dois **canais de saída** a controlar primeiro, com o plano de implantação da política e a ligação com o registro de acesso ao banco; (e) quem decide o quê na **governança de dados**: duas políticas globais e duas decisões do dono local, com o mecanismo que as aplica.

**Critérios objetivos:** a classificação de cada conjunto é justificada pelo que o dado revela sobre a pessoa, e não pelo nome do campo; a retenção alcança todas as cópias citadas no cenário; cada chave tem finalidade, administrador e usuário declarados; cada chave ou segredo do fato 4 tem estado, destino e plano de troca, com o que acontece **durante** a troca; a resposta à consultoria é demonstrada pelo que um terceiro conseguiria fazer com o arquivo; a política de saída tem etapas e critério para passar de uma à outra; a base legal fica para o encarregado confirmar.

## Tarefa 4 — Vulnerabilidade ou incidente (15 pontos)

**Contexto.** Para a Sabiá, tudo é chamado com prazo. O CISO quer uma régua que diga o que corrigir, até quando — e o que **não** é caso de prazo.

**Objetivos avaliados:** aplicar as respostas a risco e os grupos de manutenção (Módulo 14 — Aula 01); medir a cobertura contra o que existe (Módulo 14 — Aula 02); distinguir os tipos de achado (Módulo 14 — Aula 03); usar caminhos de ataque para escolher o que corrigir (Módulo 14 — Aula 04); usar o CVSS 4.0 com ameaça e ambiente e um modelo de decisão explícito (Módulo 14 — Aula 05); atribuir donos e distinguir achado de incidente (Módulo 14 — Aula 06); definir o ciclo de vida do achado (Módulo 14 — Aula 07).

**Requisitos:** mostrar as contas. **Restrição:** a capacidade de correção não cresce no primeiro semestre.

**Entrega esperada:** (a) as três **medidas de cobertura** possíveis com os dados do fato 9, e por que o número que a empresa divulgaria engana; (b) a estimativa de **achados distintos**, quantos meses a fila levaria no ritmo atual e o que isso diz sobre a regra de 30 dias; (c) o **CVSS-BTE** do A3, com o vetor completo, a justificativa de cada métrica e a nota da calculadora; (d) para os **seis achados**: tipo, categoria e prazo no seu modelo, dono da correção, grupo de manutenção, resposta (corrigir, mitigar, transferir, evitar ou aceitar) e se **abre incidente**, com o motivo; (e) um **caminho de ataque** que use pelo menos três dos achados, o ponto de estrangulamento e o que muda na ordem de correção; (f) o **ciclo de vida** do achado, do aparecimento ao fechamento, inclusive repetição, reabertura e passagem para incidente; (g) para as **quatro situações** abaixo, se cada uma abre incidente, o fato que decide, o que fazer e o que mudaria a sua resposta, em duas ou três linhas cada.

As situações são independentes entre si e dos fatos anteriores:

| Situação | O que se sabe |
|:---|:---|
| **S1** | A verificação de segredos achou a senha do banco de homologação num repositório **privado**. O banco só tem dados sintéticos e não é alcançável de fora da rede. O registro de acessos do repositório cobre todo o período: só três pessoas do squad, todas com direito a essa senha, abriram o arquivo |
| **S2** | Um serviço interno ficou 12 dias com uma vulnerabilidade crítica, com exploração publicada. A verificação de comprometimento examinou os registros completos desses 12 dias e a memória do servidor. Nada foi encontrado |
| **S3** | O gateway registrou 4.000 tentativas de explorar uma falha que a equipe tinha corrigido na semana anterior. Todas receberam erro. A correção tinha sido validada antes da primeira tentativa |
| **S4** | O fornecedor do SaaS de atendimento avisa que a conta de um ex-funcionário da Sabiá, nunca desativada, baixou ontem uma lista de chamados com nome e CPF de destinatários |

**Critérios objetivos:** a cobertura declara o denominador e por que ele foi escolhido; o vetor tem métricas de ameaça e de ambiente apoiadas em fato do cenário, e o que não está provado fica no valor conservador; a ordem dos seis achados é explicada pelo risco, e não só pela nota base ou pela existência de CVE; cada achado e cada situação tem uma decisão de incidente apoiada em um fato, e a mesma regra explica as dez; o modelo diz, para cada categoria, que condição sustenta o prazo e o que o encurtaria; cada prazo diz o que acontece com a exposição enquanto ele corre; o ciclo de vida diz o que fecha um achado, o que fecha um incidente e o que acontece quando o achado some da fonte.

## Tarefa 5 — Telemetria e detecção (10 pontos)

**Contexto.** O caminho mais provável de um ataque, segundo o modelo de ameaças, tem seis passos: entrada pela VPN do fornecedor fora do horário; tarefa agendada criada no roteirizador; pedido de ticket para a conta `svc-erp`; entrada dessa conta na nuvem, onde ela nunca entrou; criação de uma chave de acesso; trilha da nuvem desligada.

**Objetivos avaliados:** especificar tempo, integridade e acesso aos registros, combinar fontes e monitorar a saúde delas (Módulo 15 — Aula 01); distinguir as peças de detecção pelo que coletam e executam (Módulo 15 — Aula 02); projetar detecções que atravessam ambientes e medir a cobertura por técnica (Módulo 15 — Aula 03).

**Requisitos:** usar técnicas do ATT&CK, com a versão citada. **Restrições:** o SIEM continua sendo o do SOC terceirizado; uma contratação.

**Entrega esperada:** (a) a **tabela dos seis passos**: técnica, fonte, campos necessários, se o dado existe hoje e se há detecção; (b) a **cobertura** antes e depois, em passos contados; (c) duas **detecções** que liguem o datacenter à nuvem: identidade usada como chave, janela, lógica e primeira ação do analista; (d) os **requisitos** de tempo, integridade, retenção, dados pessoais e silêncio de fontes, e como medir a **maturidade** do registro; (e) que papel têm, neste desenho, o EDR, o SIEM e o SOC contratado, e o que **não** comprar agora.

**Critérios objetivos:** a tabela separa o dado que existe, o que falta confirmar e o que é de fato detectado; cada detecção diz que campo liga a mesma identidade em ambientes diferentes e que teste a faz disparar; cada requisito de integridade diz que identidades deixam de poder alterar o registro; a retenção, em meses, é comparada com o tempo de exposição de um fato do cenário; para cada fonte, está escrito em quanto tempo se percebe que ela parou e quem é avisado; a cobertura é contada, com numerador e denominador; cada ferramenta tem escrito o que vê, o que pode fazer e o que não vê.

## Tarefa 6 — Resposta e recuperação (10 pontos)

**Contexto.** Você assume agora, em D28. Na Sabiá, nada do cenário foi tratado como incidente até hoje. Conduza aqui os casos que **você** decidiu abrir na Tarefa 4, sejam quantos forem. Se a sua lista mudar no caminho, volte à Tarefa 4 e corrija.

**Objetivos avaliados:** organizar a resposta pelo modelo da SP 800-61 Rev. 3 e projetar comunicação e evidências (Módulo 15 — Aula 04); definir os limites da automação (Módulo 15 — Aula 02); avaliar a prontidão contra ransomware e planejar a recuperação em escala (Módulo 15 — Aula 05); especificar cláusulas, acesso e resposta para terceiros (Módulo 15 — Aula 07).

**Requisitos:** os tempos máximos de parada do fato 11 e os horários das partes interessadas valem durante a resposta. **Restrição:** o e-mail corporativo pode estar comprometido.

**Entrega esperada:** (a) para **cada caso que você abriu**: a linha do tempo de como deveria ter sido — triagem, severidade, contenção, evidência e avisos, com os prazos contados —, o que fazer **agora**, em que ordem e por quê, quem avisa quem e até quando, e o que não se consegue saber; (b) o **playbook** do caso que você considera mais urgente, com o motivo da escolha, os passos em ordem, quem decide cada um e quais ações podem ser automáticas; (c) as regras de **acesso de terceiros** à Sabiá daqui em diante; (d) a **recuperação** de um ransomware que tome o Active Directory: ordem, horas acumuladas por sistema, comparação com o MTD e o que muda no backup; (e) três lacunas de prontidão, cada uma ligada a um resultado do perfil do NIST IR 8374 Rev. 1.

**Critérios objetivos:** cada prazo de aviso diz de que fato e de que momento foi contado, e em que papel a Sabiá avisa; a ordem entre conter e preservar é justificada em cada caso, inclusive quando muda de um para outro; cada caso aberto na Tarefa 4 tem registro, severidade e responsável próprios, e a quantidade é a mesma nas duas tarefas; o que não pode ser provado é dito; a ordem de recuperação usa dependência e vazão, com a conta mostrada e as hipóteses declaradas; um plano em sequência que mostre o estouro do MTD e peça capacidade vale tanto quanto um paralelo; o desenho do backup lista as identidades que conseguem apagá-lo, com o motivo de cada uma.

## Tarefa 7 — Validação e maturidade (10 pontos)

**Contexto.** O conselho perguntou: "como vamos saber que funcionou?" e "quando a Curió deixa de ser um risco?".

**Objetivos avaliados:** situar o teste de invasão entre as outras formas de testar (Módulo 14 — Aula 03); verificar explorabilidade e controles (Módulo 14 — Aula 04); integrar aquisições (Módulo 14 — Aula 08); desenhar um tabletop e levar os achados até o novo teste (Módulo 15 — Aula 06); organizar o risco de fornecedores nos três níveis (Módulo 15 — Aula 07); aplicar os princípios de Zero Trust aos dados e medir a evolução no pilar de dados da CISA (Módulo 13 — Aula 07).

**Requisitos:** nota de maturidade só com evidência. **Restrição:** nada destrutivo em produção.

**Entrega esperada:** (a) **cinco perguntas** sobre controles das tarefas anteriores, cada uma com o tipo de teste que a responde, a frequência e o critério de aceite; (b) um **tabletop** de 90 minutos: três objetivos verificáveis, cenário, quatro injeções, participantes e o caminho de um achado até o novo teste; (c) a **maturidade da Curió** em cinco capacidades, de 0 a 4, com evidência, alvo e justificativa; (d) as **fases** da integração da Curió, em ordem justificada, e as decisões sobre os três fornecedores dela nos níveis organização, processo e operação; (e) o **estágio da Sabiá** no pilar de dados do modelo de Zero Trust da CISA, com o fato que o sustenta, o próximo passo e dois princípios da SP 800-207 que o seu desenho da Tarefa 3 passa a cumprir.

**Critérios objetivos:** cada teste tem frequência, critério de aceite com número ou resposta de sim ou não, e o evento que obriga a repeti-lo antes; os objetivos do tabletop têm tempo ou decisão que o avaliador consegue anotar; cada nota de maturidade aponta a sua evidência ou diz que ela falta, e a regra para o segundo caso está escrita; cada alvo diz o que aconteceria à Sabiá ou à Curió se ficasse um nível abaixo; a ordem das fases é explicada pelo que a Curió alcança hoje na Sabiá; o estágio do pilar de dados e o próximo passo citam um fato do cenário.

## Tarefa 8 — Decisão, exceção e conselho (10 pontos)

**Contexto.** O diretor comercial não aceita desligar a v1. Os outros diretores defendem o que está em "Partes interessadas".

**Objetivos avaliados:** desenhar exceções com dono, compensação e validade (Módulo 14 — Aula 06); separar indicadores de processo e de risco (Módulo 14 — Aula 07); definir o piso comum e o que fica local (Módulo 14 — Aula 08); comparar alternativas com filtro, matriz e condições de mudança (exercícios de decisão dos Módulos 12 a 15).

**Requisitos:** decisões que cada diretor possa assinar. **Restrições:** três iniciativas estruturais em 12 meses; novembro e dezembro sem mudança estrutural.

**Entrega esperada:** (a) um **ADR** sobre a v1, com pelo menos três alternativas, filtro, matriz ponderada e consequências negativas; (b) a **exceção** para o achado da amostra que não pode ser corrigido no prazo da categoria: qual é, motivo, dono do risco, compensação e como foi validada, validade e gatilho de reabertura; (c) o **plano de 12 meses**, de abril a março, com três iniciativas, dependências e critério de saída, o que acontece em novembro e dezembro e o que é feito já, sem ser iniciativa; (d) **três KRIs e dois KPIs**, com fórmula, fonte e a decisão que apoiam, e quais valem como piso também para a Curió; (e) um **resumo executivo** de até 250 palavras, com as decisões pedidas e os riscos que ficam.

**Critérios objetivos:** a decisão sobre a v1 diz quem consegue ler o quê em cada etapa do prazo, e como isso é provado; a matriz está correta, e cada peso tem um motivo tirado do cenário; a exceção diz o que cobre, o que não cobre e a partir de quando vale; cada ação feita fora do plano diz o dano de esperar um mês; cada indicador tem fórmula, fonte e a decisão que muda quando ele piora; o resumo informa todos os incidentes em aberto, dispensa jargão e termina em decisões que cabem ao conselho.

## Rubrica

| Tarefa | Pontos | Excelente | Adequado | Insuficiente | Resultados de aprendizagem verificados |
|:---|:---|:---|:---|:---|:---|
| 1 | 15 | 15 | 11 | 4 | 1, 2 |
| 2 | 15 | 15 | 11 | 4 | 3, 4 |
| 3 | 15 | 15 | 11 | 4 | 5, 6, 7 |
| 4 | 15 | 15 | 11 | 4 | 8, 9, 10 |
| 5 | 10 | 10 | 7 | 3 | 11 |
| 6 | 10 | 10 | 7 | 3 | 10, 12, 13, 14 |
| 7 | 10 | 10 | 7 | 3 | 14, 15 |
| 8 | 10 | 10 | 7 | 3 | 9, 16 |

**Excelente:** atende a todos os critérios objetivos da tarefa e declara trade-offs e riscos residuais. **Adequado:** atende à maioria dos critérios, sem trade-offs ou com uma lacuna menor. **Insuficiente:** atende a menos da metade dos critérios, é genérico, ignora o cenário ou contém um erro crítico; quem atende exatamente à metade fica em *Adequado* se não houver lacuna grave. Quem obtém *Adequado* em todas as tarefas soma 72 pontos e é aprovado, como na [rubrica padrão](rubrics.md). Como nenhuma tarefa pode ser *Insuficiente*, 72 é, na prática, o **menor** total aprovado; os 70 mantêm a regra comum a todas as avaliações.

**Lacuna grave** é uma destas: item da entrega sem resposta; conta errada que muda a decisão; garantia afirmada sem condição nem prova. Ela pesa assim:

| Critérios atendidos | Sem lacuna grave | Uma lacuna grave | Duas ou mais |
|:---|:---|:---|:---|
| Todos | Excelente, com trade-offs e residuais | Adequado | Insuficiente |
| A maioria | Adequado | Adequado | Insuficiente |
| Exatamente a metade | Adequado | Insuficiente | Insuficiente |
| Menos da metade | Insuficiente | Insuficiente | Insuficiente |

**Pontos intermediários.** Os três níveis decidem a aprovação. Dentro deles, a nota mostra a distância até o nível seguinte:

| Situação da tarefa | Nível | Tarefa de 15 | Tarefa de 10 |
|:---|:---|---:|---:|
| Todos os critérios, com trade-offs e residuais | Excelente | 15 | 10 |
| Todos os critérios, sem trade-offs; ou todos menos um; sempre sem lacuna grave | Adequado, parte alta | 13 | 8 |
| Demais casos de Adequado | Adequado | 11 | 7 |
| Ao menos um terço dos critérios, sem erro crítico | Insuficiente, parte alta | 7 | 5 |
| Demais casos de Insuficiente | Insuficiente | 4 | 3 |

**Por que o piso é 4 e 3, e não zero.** A [rubrica padrão](rubrics.md) dá 30% ao nível *Insuficiente*: 3 de 10 e 4,5 de 15, arredondados para 4, para que o arredondamento não favoreça uma tarefa insuficiente. O piso separa a tarefa entregue da que não foi entregue, que vale **zero**. Ele não ajuda a aprovar: qualquer *Insuficiente* impede a aprovação, seja qual for o total.

A parte alta melhora a nota, e não a situação: uma tarefa *Insuficiente* com 7 pontos continua a impedir a aprovação, e 72 continua a ser o menor total aprovado.

Exemplo: na Tarefa 8, que tem seis critérios, atender a quatro e errar na matriz uma conta que muda a decisão dá *Adequado*; atender a três com o mesmo erro dá *Insuficiente*. Uma hipótese declarada, que o cenário não confirma nem nega, **não** é lacuna. Uma escolha mais segura do que a do gabarito também não.

**Como usar a rubrica padrão aqui.** Os critérios dela atravessam as tarefas. Use-os para decidir entre *Adequado* e *Excelente*:

| Critério da rubrica padrão | Pergunta |
|:---|:---|
| Segurança | Os controles tratam os riscos do cenário e estão tecnicamente corretos? |
| Cobertura de requisitos | Cada item da entrega tem resposta e evidência? |
| Justificativas | As alternativas foram comparadas, com o que se perde na escolhida? |
| Viabilidade operacional | Cabe em quatro pessoas de segurança, três iniciativas e doze meses? |
| Resiliência | Os tempos máximos de parada e os horários do cenário foram considerados? |
| Custo | A proposta usa o que existe antes de comprar? |
| Documentação | Outra pessoa conseguiria executar e auditar? |

### Erros críticos

Qualquer um destes torna a tarefa *Insuficiente*, mesmo que o resto esteja bom:

| Erro crítico | Onde aparece |
|:---|:---|
| Manter, no desenho final, credencial fixa com poder de administrador no pipeline | Tarefa 1 |
| Dar por autorizada a leitura de uma entrega só porque o token é válido | Tarefa 2 |
| Conceder prazo ou exceção com dados pessoais de um embarcador ainda ao alcance de outro, na v1 ou na v2 | Tarefas 2, 4 e 8 |
| Declarar anônimo um arquivo que ainda permite identificar pessoas, ou continuar a confiar numa credencial sabidamente exposta | Tarefas 3 e 6 |
| Tratar só como correção ou exceção um achado que traz indício de comprometimento | Tarefas 4 e 8 |
| Deixar os registros sob administração de quem eles investigam | Tarefa 5 |
| Deixar o backup apagável por uma identidade do Active Directory ou da produção | Tarefa 6 |

Erro crítico é o que aparece no **desenho proposto**. Descrevê-lo como situação atual, ou como transição com prazo e contenção **eficaz e provada**, não é erro. Prazo sem contenção é.

### Resultados de aprendizagem do Nível 4

| Nº | Ao concluir o Nível 4, o estudante é capaz de… | Onde é trabalhado |
|:---|:---|:---|
| 1 | Escrever requisitos de segurança por risco, com verificação, para software próprio e de terceiros | Módulo 12 — Aulas 01 e 02 |
| 2 | Projetar o caminho do código à produção, com identidade federada, proveniência e critérios que a máquina aplica | Módulo 12 — Aulas 07 e 08 |
| 3 | Distribuir a autorização entre borda, gateway, serviço e ponto de decisão | Módulo 12 — Aulas 03 e 04 |
| 4 | Limitar o alcance de um serviço ou container comprometido | Módulo 12 — Aulas 05 e 06 |
| 5 | Governar dados pessoais do inventário à eliminação, com evidência | Módulo 13 — Aulas 01 e 06 |
| 6 | Especificar criptografia, proteção de identificadores e ciclo de vida de chaves | Módulo 13 — Aulas 02, 03 e 04 |
| 7 | Controlar o acesso e a saída de dados com camadas independentes | Módulo 13 — Aulas 05 e 07 |
| 8 | Medir a cobertura e reconhecer achados que não têm CVE | Módulo 14 — Aulas 02 e 03 |
| 9 | Priorizar com sinais e contexto, com resposta, dono e prazo | Módulo 14 — Aulas 01, 04, 05 e 06 |
| 10 | Distinguir vulnerabilidade de incidente e conduzir a passagem de uma ao outro | Módulo 14 — Aula 06; Módulo 15 — Aula 04 |
| 11 | Especificar registros e detecções que atravessam ambientes e medir a cobertura | Módulo 15 — Aulas 01, 02 e 03 |
| 12 | Conduzir a resposta com severidade, evidência, alçadas e prazos de comunicação | Módulo 15 — Aula 04 |
| 13 | Planejar uma recuperação que sobreviva à perda da identidade corporativa | Módulo 15 — Aula 05 |
| 14 | Governar fornecedores e empresas adquiridas pelo acesso e pela criticidade | Módulo 14 — Aula 08; Módulo 15 — Aula 07 |
| 15 | Provar que os controles funcionam e levar cada achado até o novo teste | Módulo 14 — Aula 04; Módulo 15 — Aula 06 |
| 16 | Decidir, registrar e comunicar: ADR, exceção, plano e indicadores | Módulo 14 — Aulas 06, 07 e 08; exercícios de decisão dos Módulos 12 a 15 |

Os temas do Nível 4 que esta avaliação não pede já são exercitados em outro lugar: a escolha entre KMS, HSM e chave externa e o acesso a dados por atributos, nos exercícios do Módulo 13 — Aulas 04 e 07; a adoção de service mesh, no Módulo 12 — Aula 05; o modelo de operação do programa de vulnerabilidades e os painéis, no Caso E.

## Depois da avaliação

- Confira o [gabarito comentado](answers/level-4-integrative.md), que traz alternativas aceitáveis para cada tarefa.
- Para cada tarefa *Insuficiente*, revise as aulas citadas em "Objetivos avaliados" e refaça somente aquela parte.
