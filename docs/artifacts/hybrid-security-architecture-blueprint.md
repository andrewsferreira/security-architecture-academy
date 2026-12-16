---
id: ART-HSAB
title: "Modelo: Hybrid Security Architecture Blueprint"
description: Modelo editável de blueprint de arquitetura de segurança híbrida — ambientes e modelo de referência, fronteiras de confiança, o contrato de segurança entre ambientes por capacidade (conectividade, DNS, identidade, registro, chaves, postura, inventário, recuperação e comunicação entre workloads), requisitos lógicos com realização por ambiente, dependências compartilhadas, responsabilidades, exceções, ondas e riscos residuais —, com critérios de qualidade e exemplo preenchido.
status: published
last_updated: 2026-12-16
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
| Chaves, segredos e certificados | <inventário central> | <política única, separação> | | | | |
| Postura e políticas | <ferramenta e referência> | <requisitos preventivos e detectivos> | | | | |
| Inventário | <fontes e reconciliação> | <cadência e dono> | | | | |
| Recuperação | <site e dependências> | <identidade, DNS e chaves do lado certo> | | | | |
| Comunicação entre workloads | <identidade de workload> | <mTLS, caminho privado, sem segredo fixo> | | | | |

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
- Desvios das arquiteturas de referência dos provedores são registrados em [ADR](architecture-decision-record.md).
- Obrigações legais, como a LGPD, aparecem nos requisitos com a fonte; catálogos como a SP 800-53 e os CIS Controls entram como mapeamento, na [matriz de controles](security-control-matrix.md).

## Critérios de qualidade

- [ ] Todos os ambientes estão listados com dono, inclusive unidades remotas e ambientes adquiridos.
- [ ] O modelo de referência está declarado e justificado.
- [ ] Cada fronteira de confiança tem mecanismo de controle e raio de impacto.
- [ ] Cada capacidade tem fonte autoritativa, regra e realização em todos os ambientes a que se aplica — ou exceção registrada.
- [ ] Cada requisito lógico tem dono, teste e data do último teste.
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
| Chaves | Inventário central de chaves | Chaves dos dados de saúde gerenciadas pela Lumen, em escopo separado | PKI interna | Key Vault por workload | Chaves gerenciadas pelo cliente em projeto de chaves separado | Leitura sem permissão na chave é negada |
| Recuperação | Site de recuperação do prontuário em outra região | Identidade, DNS e chaves disponíveis no site de recuperação | — (as clínicas seguem o procedimento de contingência local, seção 9) | Luz piloto com backups imutáveis em cofre separado | — | Failover anual com tempo medido contra o MTD |

**4. Requisitos lógicos (trecho)**

| ID | Requisito | Dono | Realização por ambiente | Teste | Último teste |
|:---|:---|:---|:---|:---|:---|
| HREQ-01 | Nenhum servidor de clínica aceita a chave SSH compartilhada | Gerente de infraestrutura | Clínicas: Azure Arc com a iniciativa de política da baseline; chave antiga revogada | Tentativa de login com a chave antiga em uma amostra de servidores | Pendente — critério de saída da Onda 2 |
| HREQ-02 | Ninguém fora da plataforma desliga o registro de atividade | Gerente de segurança | Azure: RBAC mínimo nas configurações de diagnóstico, `denyAction` contra a exclusão e `deployIfNotExists` para restaurar; Google Cloud: política de negação para alterar *sinks*, exceto o grupo de plataforma; datacenter: encaminhamento ao SIEM com administração separada | Tentativa de excluir a configuração com um papel de workload em cada ambiente | Pendente — Onda 1 |
| HREQ-03 | Dados de pesquisa não saem do perímetro do Google Cloud | Coordenador de pesquisa | Google Cloud: perímetro de serviço na pasta de pesquisa | Tentativa de cópia para projeto fora do perímetro | Pendente — Onda 4 |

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

**Decisões pedidas:** aprovar o procedimento de contingência local nas clínicas e aceitar o residual da dependência do Azure como nuvem primária.
