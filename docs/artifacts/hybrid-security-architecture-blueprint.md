---
id: ART-HSAB
title: "Modelo: Hybrid Security Architecture Blueprint"
description: Modelo editável de blueprint de arquitetura de segurança híbrida — ambientes e modelo de referência, fronteiras de confiança, o contrato de segurança entre ambientes por capacidade (conectividade, DNS, identidade, registro, chaves, postura, inventário, recuperação e comunicação entre workloads), requisitos lógicos com realização por ambiente, dependências compartilhadas, responsabilidades, exceções, ondas e riscos residuais —, com critérios de qualidade e exemplo preenchido.
status: published
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Modelo: Hybrid Security Architecture Blueprint

O blueprint de arquitetura híbrida descreve o **contrato de segurança entre ambientes**: o que cada ambiente — datacenter, unidades remotas e cada nuvem — anuncia, confia, registra, protege e recupera em relação aos outros. Ele não substitui as landing zones de cada nuvem; trata do que fica **entre** elas. Fundamentos no [Módulo 11](../modules/11-hybrid-multicloud/index.md), em especial na [Aula 11](../modules/11-hybrid-multicloud/11-hybrid-reference-models.md) (modelos de referência) e na [Aula 06 do Módulo 10](../modules/10-azure-gcp/06-cloud-equivalences.md) (requisitos lógicos com realização por ambiente).

## Quando usar

- Ao conectar um novo ambiente — uma nuvem, uma aquisição, um conjunto de unidades remotas — ao restante da organização.
- Para responder "a política vale em todos os ambientes?" com evidência por requisito, e não com um documento único sem verificação.
- Em revisões de arquitetura de soluções que atravessam ambientes, para conferir se usam as capacidades comuns em vez de criar caminhos próprios.
- Como base do plano de transição em ondas de uma arquitetura híbrida.

## Modelo

```markdown
# Hybrid Security Architecture Blueprint — <Organização>

**Versão:** <N> · **Data:** <AAAA-MM-DD> · **Responsável:** <papel> · **Aprovação:** <fórum>

## 1. Ambientes e modelo de referência

| Ambiente | Função | Dono | Dados mais sensíveis | Landing zone ou base de referência |
|:---|:---|:---|:---|:---|
| <datacenter / unidade / nuvem> | <o que roda ali> | <papel> | <classificação> | <referência e desvios registrados> |

**Modelo de referência:** <A — datacenter estendido / B — nuvem primária com borda / C — multicloud regulado>, porque <justificativa>.

## 2. Fronteiras de confiança

| Fronteira | Entre | O que atravessa | Mecanismo de controle | O que um lado comprometido alcança no outro |
|:---|:---|:---|:---|:---|
| TB-<NN> | <ambiente> ↔ <ambiente> | <identidades, rotas, nomes, dados> | <controle> | <raio de impacto> |

## 3. Contrato por capacidade

| Capacidade | Fonte autoritativa ou ponto central | Regra do contrato | Realização em <ambiente 1> | Realização em <ambiente 2> | Realização em <ambiente 3> | Teste |
|:---|:---|:---|:---|:---|:---|:---|
| Conectividade | <hub> | <redundância, cifragem, rotas mínimas> | | | | |
| DNS | <dono de cada namespace> | <resolução privada, encaminhamento> | | | | |
| Identidade | <fonte autoritativa e IdP> | <ciclo de vida, MFA, privilégio> | | | | |
| Registro e detecção | <SIEM e retenção> | <fontes mínimas, esquema, proteção> | | | | |
| Chaves, segredos e certificados | <inventário central> | <política única, separação, quem decifra em cada serviço> | | | | <critérios de aceite da tabela de chaves> |
| Postura e políticas | <ferramenta e referência> | <requisitos preventivos e detectivos> | | | | |
| Inventário | <fontes e reconciliação> | <cadência e dono> | | | | |
| Recuperação | <site e dependências> | <identidade, DNS e chaves do lado certo> | | | | |
| Comunicação entre workloads | <identidade de workload> | <mTLS, caminho privado, sem segredo fixo> | | | | |

**Chaves: quem decifra em cada serviço**

| Dado e serviço | Chave | Quem decifra | O que a chave barra | Corte geral: tempo medido | Efeito da chave indisponível e recuperação |
|:---|:---|:---|:---|:---|:---|
| <dado, serviço> | <cofre, escopo, administrador> | <o leitor / a identidade do serviço / a aplicação> | <quem, entre os que já têm acesso ao dado> | <tempo, data do teste> | <o que para, como volta, prazo> |

## 4. Requisitos lógicos

| ID | Requisito (resultado verificável) | Dono | Realização por ambiente | Teste | Último teste |
|:---|:---|:---|:---|:---|:---|
| HREQ-<NN> | <resultado> | <papel> | <ambiente: mecanismo> | <tentativa ou exame> | <AAAA-MM-DD> |

## 5. Dependências compartilhadas

| Dependência | Ambientes que dependem | Efeito da indisponibilidade | Efeito do comprometimento | Tratamento |
|:---|:---|:---|:---|:---|
| <IdP, DNS, hub, SIEM, PKI> | <lista> | <o que para> | <o que fica exposto> | <redundância, contingência, proteção> |

## 6. Responsabilidades

| Capacidade | Plataforma | Segurança | Times de workload | Provedor |
|:---|:---|:---|:---|:---|
| <capacidade> | <R/A/C/I> | <R/A/C/I> | <R/A/C/I> | <o que o provedor entrega e a evidência> |

## 7. Exceções

| ID | Requisito | Ambiente | Justificativa | Compensação | Dono | Validade |
|:---|:---|:---|:---|:---|:---|:---|

## 8. Transição em ondas

| Onda | Entregas | Requisitos | Critério de saída |
|:---|:---|:---|:---|

## 9. Riscos residuais e decisões pedidas

| Risco residual | Por que permanece | Dono | Revisão |
|:---|:---|:---|:---|

**Decisões pedidas à governança:** <lista>
```

## Orientação por seção

| Seção | Pergunta que responde | Erro comum |
|:---|:---|:---|
| Ambientes e modelo | Que ambientes existem, quem responde por eles e com que modelo a organização se parece? | Omitir unidades remotas, aquisições ou projetos criados fora da organização |
| Fronteiras de confiança | O que um ambiente comprometido alcança no outro? | Tratar a conexão privada como confiável por ser privada |
| Contrato por capacidade | Onde fica a fonte autoritativa de cada capacidade e qual a regra comum? | Descrever a ferramenta de cada ambiente sem a regra que as une |
| Chaves | Quem decifra em cada serviço, e quem a chave barra? | Supor que toda chave gerenciada pela organização barra quem já tem acesso ao dado |
| Requisitos lógicos | O que precisa ser verdade em todos os ambientes, e como provar? | Escrever a política uma vez e não testar a realização em cada ambiente |
| Dependências compartilhadas | O que, se cair ou for comprometido, afeta vários ambientes ao mesmo tempo? | Esquecer que IdP, DNS e chaves precisam existir no site de recuperação |
| Responsabilidades | Quem opera, quem responde e o que fica com o provedor? | "Segurança" como dona de tudo; responsabilidade do provedor presumida sem evidência |
| Exceções | Onde o contrato não vale, por quê e até quando? | Exceções sem prazo nem compensação |
| Ondas | Em que ordem a organização chega ao To-Be? | Ondas sem critério de saída testável |
| Residuais | O que continua arriscado depois do To-Be, e quem aceita? | Declarar o To-Be sem residuais |

## Regras de construção

- O blueprint trata do que fica **entre** os ambientes. O que é interno a uma nuvem fica na landing zone daquela nuvem, e o blueprint aponta para ela.
- Cada capacidade tem **uma fonte autoritativa** ou um ponto central declarado — um namespace de DNS tem um dono; a identidade de pessoas tem uma fonte.
- Requisitos são escritos uma vez, como resultado, e **realizados com o mecanismo nativo** de cada ambiente; o teste tenta a ação proibida, em vez de só ler a configuração (Módulo 10 — Aula 06).
- Toda fronteira de confiança registra o **raio de impacto**: o que um lado comprometido alcança no outro, mesmo por um caminho privado.
- Dependências compartilhadas aparecem com o efeito da **indisponibilidade** e do **comprometimento** — são duas perguntas diferentes.
- Para chaves, separe o **corte geral** (desativar a chave, com efeito sobre todos) da **autorização individual** (negar a decifração a um leitor). O segundo só existe quando o serviço confere o leitor na chave ou quando o dado é cifrado antes de chegar ao serviço.
- Desvios das arquiteturas de referência dos provedores são registrados em [ADR](architecture-decision-record.md).
- Obrigações legais, como a LGPD, aparecem nos requisitos com a fonte; catálogos como a SP 800-53 e os CIS Controls entram como mapeamento, na [matriz de controles](security-control-matrix.md).

## Critérios de qualidade

- [ ] Todos os ambientes estão listados com dono, inclusive unidades remotas e ambientes adquiridos.
- [ ] O modelo de referência está declarado e justificado.
- [ ] Cada fronteira de confiança tem mecanismo de controle e raio de impacto.
- [ ] Cada capacidade tem fonte autoritativa, regra e realização em todos os ambientes a que se aplica — ou exceção registrada.
- [ ] Cada requisito lógico tem dono, teste e data do último teste.
- [ ] Cada serviço com chave da organização declara quem decifra, o que a chave barra, o tempo de corte medido e a recuperação; o que o projeto ainda não definiu aparece como pendente.
- [ ] As dependências compartilhadas mostram efeito de indisponibilidade e de comprometimento, com tratamento.
- [ ] Cada onda tem critério de saída testável.
- [ ] Riscos residuais têm dono e data de revisão.

## Exemplo preenchido

Trecho do blueprint da **Lumen Saúde** (organização fictícia do [Módulo 11](../modules/11-hybrid-multicloud/index.md)), no To-Be do [Modelo B](../modules/11-hybrid-multicloud/11-hybrid-reference-models.md#modelo-b-lumen-nuvem-primaria-com-borda-distribuida): 20 clínicas, datacenter com AD e o arquivo de laudos, portal do paciente e prontuário no Azure, pesquisa no Google Cloud e o portal de laudos para parceiros na AWS.

**1. Ambientes e modelo de referência**

| Ambiente | Função | Dono | Dados mais sensíveis | Base de referência |
|:---|:---|:---|:---|:---|
| Datacenter | AD, sistema de laudos | Gerente de infraestrutura | Laudos (dados de saúde) | Baseline interna |
| Clínicas (20) | Atendimento, servidores locais, equipamentos de imagem | Coordenador de operações clínicas | Imagens de exames | Baseline por Azure Arc |
| Azure | Prontuário, portal do paciente | Gerente de plataforma | Prontuário (dados de saúde) | Azure landing zone, Corp e Online |
| Google Cloud | Pesquisa com dados anonimizados | Coordenador de pesquisa | Dados de pesquisa | Pasta própria na organização; perímetro de serviço |
| AWS | Portal de laudos para hospitais parceiros | Gerente de plataforma | Cópias de laudos (dados de saúde) | Organização AWS com Control Tower e SCPs próprias (Módulo 9 — Aula 02) |

**Modelo de referência:** B — nuvem primária com borda distribuída, porque o prontuário e o portal estão no Azure e as clínicas passam a se ligar diretamente ao hub do Azure; o datacenter mantém o AD e os laudos.

**2. Fronteiras de confiança (trecho)**

| Fronteira | Entre | O que atravessa | Mecanismo de controle | Raio de impacto |
|:---|:---|:---|:---|:---|
| TB-01 | Datacenter ↔ Azure | Identidades (sincronização), laudos, rotas | ExpressRoute por provedor com IPsec, um circuito no primeiro ano e VPN pela internet como contingência; rotas mínimas; identidade gerenciada do servidor de laudos pelo Azure Arc | Um AD comprometido alcança o Entra ID pela sincronização — tratado como plano de controle |
| TB-02 | Clínicas ↔ Azure | Acesso ao prontuário, eventos, gestão dos servidores | SD-WAN ao hub; NAC no segmento de equipamentos | Uma clínica comprometida alcança só os fluxos aprovados do hub |
| TB-03 | Azure ↔ Google Cloud | Conjuntos anonimizados para pesquisa | Perímetro de serviço; transferência por identidade de workload | Uma cópia para fora do perímetro é bloqueada |

**3. Contrato por capacidade (trecho)**

| Capacidade | Ponto central | Regra do contrato | Datacenter | Azure | Google Cloud | Teste |
|:---|:---|:---|:---|:---|:---|:---|
| DNS | AD para `lumen.example.com`; resolvedores gerenciados para as zonas privadas de cada nuvem | Cada namespace tem um dono; resolução privada nos dois sentidos | DNS do AD encaminha as zonas das nuvens | Resolvedor privado com encaminhamento | Encaminhamento para o AD | Resolução de nomes privados em cada ambiente, sem consulta pela internet |
| Identidade | Entra ID, alimentado pelo AD | Uma identidade por pessoa; privilégio sob demanda | AD com contas privilegiadas separadas | Acesso condicional e PIM | Federação com o Entra ID | Desligamento de teste remove o acesso nos três |
| Registro e detecção | SIEM com consulta quente e retenção longa imutável | Fontes mínimas de todos os ambientes; filtragem na coleta | DCs, firewall, servidor de laudos | Logs de atividade, Entra ID, Defender | Logs de auditoria, achados | Cenário de ataque por identidade gera caso no SIEM |
| Chaves | Inventário central de chaves | Chaves dos dados de saúde gerenciadas pela Lumen, em escopo separado; cada serviço declara quem decifra | PKI interna | Key Vault por workload | Chaves gerenciadas pelo cliente em projeto de chaves separado | Critérios de aceite de chaves, a seguir |
| Recuperação | Site de recuperação do prontuário em outra região | Identidade, DNS e chaves disponíveis no site de recuperação | — (as clínicas seguem o procedimento de contingência local, seção 9) | Luz piloto com backups imutáveis em cofre separado | — | Failover anual com tempo medido contra o MTD |

**Chaves: quem decifra em cada serviço**

Uma chave da Lumen não barra, por si só, quem já tem permissão no dado. Isso depende de **qual identidade** pede a decifração. A tabela traz só o que o cenário estabelece e aponta o que falta definir.

| Dado e serviço no cenário | Chave | Quem decifra | O que a chave barra |
|:---|:---|:---|:---|
| Prontuário e portal do paciente, no Azure | Key Vault por workload | **A definir:** o cenário não diz qual serviço guarda os dados | Não declarado; registrar quando o serviço for escolhido |
| Arquivos gravados pelo sistema de laudos em conta de armazenamento do Azure ([Módulo 11 — Aula 09](../modules/11-hybrid-multicloud/09-workload-communication.md)) | Pela regra do contrato, chave da Lumen no Key Vault; a configuração da conta **ainda precisa ser registrada** | A identidade gerenciada da conta de armazenamento | Nada, para quem tem papel de leitura no container |
| Dados anonimizados de pesquisa, no BigQuery ([Módulo 11 — Aula 05](../modules/11-hybrid-multicloud/05-secrets-certs-keys.md)) | Cloud KMS, em projeto de chaves separado | A conta de serviço do BigQuery | Nada, para quem tem permissão na tabela |
| Cópias de laudos para parceiros, no Amazon S3 ([Módulo 9 — Aula 05](../modules/09-aws/05-kms-secrets-manager.md)) | AWS KMS, uma chave e um bucket por parceiro | O papel de quem lê, que precisa de `kms:Decrypt` | A leitura por um papel com acesso ao bucket e sem permissão na chave |
| Cadastro dos parceiros, em banco gerenciado na AWS (mesma aula) | AWS KMS, chave da Lumen | O serviço de banco de dados | Nada, para quem entra no banco |
| Arquivo de laudos, no datacenter | **Nenhuma definida:** a PKI interna emite certificados e não cifra o arquivo | — | Lacuna a decidir |

Este blueprint **não estabelece** cifragem na aplicação, no campo ou na coluna em nenhum serviço. Onde for preciso barrar quem já lê o armazenamento ou a tabela no modelo em que o serviço decifra, ela é o mecanismo a avaliar.

**Chaves: critérios de aceite**

| Critério | Teste | Aceito quando | Onde se aplica |
|:---|:---|:---|:---|
| **Corte geral**, pela desativação da chave | Em ambiente de teste, desabilitar a chave, tentar ler e gravar com uma identidade autorizada e reabilitar | Leitura e gravação falham para **todos** e voltam depois da reabilitação | Conta de armazenamento, BigQuery e S3. No banco gerenciado, só em instância descartável |
| **Autorização individual** de decifração | Tentar ler com um papel que tem acesso ao dado e não tem permissão na chave | Leitura negada | **Só o S3.** Nos demais, o leitor não usa a chave, e esse teste não serve de critério |
| **Cifragem na aplicação, no campo ou na coluna** | Ler com uma identidade que tem acesso ao dado e não tem permissão na chave | Só texto cifrado ou erro | Nenhum serviço hoje; passa a valer onde for adotada |
| **Identidade que decifra** | Listar quem usa e quem administra cada chave e comparar com quem administra o dado | Identidade nomeada por serviço; ninguém administra a chave e o dado | Todos |
| **Propagação e cache** | Medir o tempo entre o comando e a primeira falha, em cada serviço | Tempo registrado e aceito pela resposta a incidentes; no incidente, o acesso ao recurso é retirado junto | Todos |
| **Disponibilidade e recuperação** | Ler no site de recuperação com a chave de lá; recuperar uma chave de teste excluída, dentro do prazo do serviço | Leitura no tempo do plano; chave recuperada; alerta de desativação e de exclusão recebido | Prontuário, para o site de recuperação; todos, para exclusão e alerta |

**Situação:** nenhum desses testes foi executado.

**Desativar a chave: o que cada serviço documenta** (páginas oficiais conferidas em 2026-12-17)

| Serviço | Tempo até o corte | Efeito e recuperação |
|:---|:---|:---|
| [AWS KMS](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html) e [S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html) | No KMS, em geral poucos segundos, às vezes minutos. Com *Bucket Key*, os pedidos que reaproveitam a chave guardada no S3 não conferem a política do KMS, e a AWS não informa por quanto tempo | Reabilitar a chave devolve o acesso |
| [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html), se for o banco gerenciado escolhido | Não é imediato: com backup ligado, a instância muda de estado duas horas depois da detecção | A instância para e pode voltar em até sete dias. Depois disso, ou desde o início se tiver réplica de leitura, só restaurando de backup com a chave reabilitada |
| [BigQuery](https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption) | Até uma hora depois que o serviço perde o acesso; consultas em curso podem terminar | Consultas mais lentas por dias depois da volta. Com 60 dias seguidos sem a chave, a tabela pode ser apagada |
| [Cloud KMS](https://docs.cloud.google.com/kms/docs/consistency) | Em geral até um minuto; em casos excepcionais, horas | Reabilitar a versão tem efeito imediato no KMS |
| [Azure Storage](https://learn.microsoft.com/en-us/azure/storage/common/customer-managed-keys-overview) | A página não informa: medir | Leitura e gravação falham com erro 403 para todos. O cofre precisa de exclusão reversível e de proteção contra eliminação |

**4. Requisitos lógicos (trecho)**

| ID | Requisito | Dono | Realização por ambiente | Teste | Último teste |
|:---|:---|:---|:---|:---|:---|
| HREQ-01 | Nenhum servidor de clínica aceita a chave SSH compartilhada | Gerente de infraestrutura | Clínicas: Azure Arc com a iniciativa de política da baseline; chave antiga revogada | Tentativa de login com a chave antiga em uma amostra de servidores | Pendente — critério de saída da Onda 2 |
| HREQ-02 | Ninguém fora da plataforma desliga o registro de atividade | Gerente de segurança | Azure: RBAC mínimo nas configurações de diagnóstico, `denyAction` contra a exclusão e `deployIfNotExists` para restaurar; Google Cloud: política de negação para alterar *sinks*, exceto o grupo de plataforma; datacenter: encaminhamento ao SIEM com administração separada | Tentativa de excluir a configuração com um papel de workload em cada ambiente | Pendente — Onda 1 |
| HREQ-03 | Dados de pesquisa não são copiados, pelos serviços protegidos, para projetos fora do perímetro do Google Cloud | Coordenador de pesquisa | Google Cloud: perímetro de serviço na pasta de pesquisa | Tentativa de cópia para projeto fora do perímetro | Pendente — Onda 4 |

**5. Dependências compartilhadas (trecho)**

| Dependência | Ambientes | Indisponibilidade | Comprometimento | Tratamento |
|:---|:---|:---|:---|:---|
| Entra ID | Todos | Clínicas sem acesso ao prontuário | Acesso a todos os ambientes | Contas de emergência testadas; procedimento de contingência local nas clínicas; PIM |
| Hub de conectividade no Azure | Clínicas, datacenter | Clínicas sem prontuário | Rotas para todos os ambientes | Hub redundante; rotas mínimas por fronteira |
| Circuito do ExpressRoute | Datacenter | Laudos e sincronização pela VPN de contingência, com vazão menor | — | Segundo circuito em outro local de peering quando o prontuário entrar em produção |

**8. Transição em ondas**

| Onda | Entregas | Requisitos | Critério de saída |
|:---|:---|:---|:---|
| 1 | Landing zone, PIM e acesso condicional; Owners só na plataforma | HREQ-02 | Nenhuma atribuição permanente de Owner fora da plataforma; contas de emergência testadas |
| 2 | Azure Arc e baseline nos servidores das clínicas; fim da chave SSH compartilhada | HREQ-01 | Todos os servidores com a mesma iniciativa de política; nenhuma chave compartilhada |
| 3 | SD-WAN das clínicas ao hub; segmento dos equipamentos com NAC; ExpressRoute com IPsec do datacenter | — | Clínica opera com o datacenter indisponível; equipamentos inalcançáveis a partir de estações |
| 4 | Projeto de pesquisa na organização Google Cloud, pasta própria, perímetro de serviço | HREQ-03 | Projeto na organização; tentativa de cópia para fora do perímetro bloqueada |

**9. Riscos residuais e decisões pedidas**

| Risco residual | Por que permanece | Dono | Revisão |
|:---|:---|:---|:---|
| Uma indisponibilidade regional do Azure ou do Entra ID afeta todas as clínicas | Escolha pelo Azure como nuvem primária | Diretor de TI | Anual, com o teste de recuperação |
| Circuito único de ExpressRoute no primeiro ano: a VPN de contingência compartilha a dependência da internet e tem vazão menor para os laudos | Prazo e custo do segundo circuito | Coordenador de redes | Quando o prontuário entrar em produção |
| Um pesquisador autorizado ainda recebe o resultado das consultas, e o perímetro não controla o que ele faz com esse resultado | O HREQ-03 cobre a cópia pelos serviços protegidos, e não o resultado da consulta | Coordenador de pesquisa | Na Onda 4, com a decisão sobre ambiente controlado e aprovação de saída |

**Decisões pedidas:** aprovar o procedimento de contingência local nas clínicas e aceitar o residual da dependência do Azure como nuvem primária.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — Chaves: critérios de aceite por tipo de controle e por serviço, com quem decifra, propagação e recuperação |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — HREQ-03: o requisito deixa de dizer que os dados de pesquisa não saem do perímetro e passa a cobrir a cópia pelos serviços protegidos; o resultado da consulta entra como risco residual |
| Última atualização | 2026-12-17 |
