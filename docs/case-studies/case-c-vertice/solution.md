---
title: "Caso C — Solução de referência"
description: Solução de referência do Caso C (Vértice Seguros) — análise do As-Is, riscos, requisitos lógicos com realização por ambiente, alternativas para identidade, políticas comuns e integração com o legado, arquitetura To-Be, controles, plano em ondas, indicadores, riscos residuais e resumo executivo.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Caso C — Solução de referência

!!! warning "Faça o caso antes de ler"

    Esta página contém a solução de referência do [Caso C](index.md). Ela é **uma** solução defensável, não a única: propostas diferentes podem ser igualmente boas se estiverem bem justificadas. Use-a para comparar raciocínios, não para conferir respostas literais.

## Análise do As-Is

Classificação pelo método do [Módulo 11 — Aula 11](../../modules/11-hybrid-multicloud/11-hybrid-reference-models.md): a Vértice é um **Modelo A** (datacenter ainda no centro, Azure como extensão) que a aquisição transformou em **multicloud com dois planos de identidade** — a característica que mais pesa nos riscos.

| Domínio | Situação | Resultado | Evidência e método |
|:---|:---|:---|:---|
| Identidade | Dois IdPs; MFA por SMS para administradores da AWS | Não atende | Configuração dos dois IdPs (examinar); desligamento de teste não propagado à AWS (testar) |
| Privilégios | 14 contas com privilégio de domínio; PIM só para Global Administrator | Parcial | Lista de grupos (examinar) |
| Políticas | Política escrita para datacenter e Azure; SCPs da Rumo sem documentação | Não atende | Documentos e SCPs (examinar); entrevista com o time da Rumo |
| Integração com o legado | Arquivo noturno por SFTP pela internet, credencial fixa | Não atende | Configuração do SFTP (examinar) |
| Conectividade | ExpressRoute sem cifragem | Parcial | Configuração do circuito (examinar) |
| Registro | Logs da AWS administrados pelo time do aplicativo | Não atende | Permissões da conta de logs (examinar) |
| Detecção | SIEM sem AWS e sem o IdP da Rumo | Não atende | Fontes do SIEM (examinar) |
| Postura | Defender for Cloud no nível gratuito; nada na AWS além do que a Rumo configurou | Parcial | Configuração (examinar) |

### Cinco achados mais graves

| ID | Achado | Por que é grave |
|:---|:---|:---|
| SAA-01 | Transferência noturna de 1,4 milhão de apólices por SFTP na internet, com credencial fixa conhecida por três pessoas | Uma credencial vazada entrega a base de segurados; a auditoria já apontou |
| SAA-02 | Dois IdPs, dois ciclos de vida, MFA por SMS para administradores da AWS | Acesso residual de desligados e credenciais administrativas vulneráveis a phishing |
| SAA-03 | SOC sem eventos da AWS e do IdP da Rumo | Um ataque pelo IdP da Rumo até os dados de sinistros não gera alerta |
| SAA-04 | Logs da AWS administrados pelo mesmo time do aplicativo | Quem é investigado controla a evidência |
| SAA-05 | Política só para metade dos ambientes; regras da Rumo sem documentação | O conselho pediu uma política verificável; hoje ninguém sabe o que vale na AWS |

## Análise de riscos

| ID | Risco (linguagem de negócio) | Probabilidade | Impacto | Achados |
|:---|:---|:---|:---|:---|
| R1 | Vazamento da base de segurados a partir da credencial do SFTP | Média | Alto | SAA-01 |
| R2 | Ex-funcionário ou administrador com credencial roubada acessa o aplicativo de sinistros e os laudos médicos | Média | Alto | SAA-02 |
| R3 | Um ataque na AWS só é percebido por clientes ou pela imprensa | Média | Alto | SAA-03, SAA-04 |
| R4 | Falha na evidência anual exigida pelos contratos de resseguro | Alta | Médio | SAA-05 |
| R5 | Interrupção do aplicativo de sinistros durante a integração, afetando o atendimento a clientes com sinistro | Média | Médio | Plano de transição |

## Requisitos lógicos com realização por ambiente

Cada requisito é escrito uma vez, como resultado verificável, e realizado em cada ambiente (Módulo 10 — Aula 06).

| ID | Requisito lógico | Datacenter | Azure | AWS | Teste |
|:---|:---|:---|:---|:---|:---|
| REQ-01 | Pessoas acessam os ambientes por um IdP corporativo único, alimentado pelo RH | AD como fonte | Entra ID | IAM Identity Center federado ao Entra ID (SAML e SCIM) | Desligamento de teste remove o acesso nos três |
| REQ-02 | Acesso privilegiado só sob demanda, com MFA resistente a phishing | Contas de domínio separadas e reduzidas | PIM para papéis do Entra ID e do Azure | Permission sets privilegiados com sessão curta e aprovação | Lista de atribuições permanentes |
| REQ-03 | Ninguém fora da plataforma altera ou desliga o registro de atividade | Logs encaminhados ao SIEM, administração separada | RBAC mínimo nas configurações de diagnóstico; `deployIfNotExists` e `denyAction` contra exclusão | Trilha da organização na Log Archive administrada pela segurança; SCP para trilhas locais | Tentativas negadas em cada ambiente |
| REQ-04 | Eventos de identidade, plano de controle e rede de todos os ambientes chegam ao SIEM em esquema comum | AD, firewalls, servidores | Entra ID, logs de atividade, Defender | Trilha, achados, flow logs | Fonte por fonte no SIEM |
| REQ-05 | Dados de segurados não trafegam sem cifragem entre ambientes | — | IPsec sobre o ExpressRoute | VPN IPsec redundante | Captura no trecho; estado dos túneis |
| REQ-06 | Integrações entre sistemas usam identidade de workload e credenciais temporárias, sem senhas fixas | API do legado com mTLS | Identidades gerenciadas | Papéis; certificado para o mTLS | Inventário de credenciais por integração |
| REQ-07 | Dados ficam apenas em regiões aprovadas | — | Azure Policy `deny` de localização | SCP com condição de região | Criação em região proibida negada |
| REQ-08 | Armazenamento com dados de segurados não é acessível publicamente | — | Azure Policy `deny` | Guardrail e postura | Tentativa negada; achado de postura |
| REQ-09 | Laudos médicos ficam em armazenamento separado, com chave gerenciada pela empresa e acesso restrito ao papel da regulação de sinistros | — | — | Bucket separado, chave da Vértice, eventos de dados | Leitura por outro papel negada |
| REQ-10 | A postura dos dois ambientes de nuvem é avaliada contra a mesma referência | — | Defender for Cloud | Conector do Defender for Cloud para a AWS | Relatório único de postura |
| REQ-11 | A comunicação entre ambientes anuncia só os prefixos necessários | Rotas mínimas no datacenter | Rotas mínimas no hub | Rotas mínimas no Transit Gateway | Prefixos anunciados comparados aos aprovados |
| REQ-12 | Cada requisito tem dono e é testado ao menos uma vez por ano, com evidência guardada | — | — | — | Matriz de requisitos com a data do último teste |

## Alternativas e trade-offs

**Provedor de identidade** ([ADR-001](adr-001-identity.md)) — pesos: ciclo de vida único 3, concentração de risco 2, esforço de migração 2, maturidade dos controles para administradores 1.

| Alternativa | Total |
|:---|:---|
| A — Entra ID como IdP único, federado com o IAM Identity Center | **21** |
| B — Manter os dois IdPs, federados entre si | 18 |
| C — Contratar um terceiro IdP para todos | 16 |

**Mecanismo das políticas comuns** ([ADR-002](adr-002-common-policies.md)) — pesos: consistência verificável 3, uso dos controles nativos 2, esforço para a equipe 2, custo 1.

| Alternativa | Total |
|:---|:---|
| A — Requisitos lógicos com realização nativa e testes | **22** |
| B — Ferramenta de política como código de terceiro, multicloud | 16 |
| C — Cada time define as próprias regras | 18 |

**Integração com o sistema de apólices** ([ADR-003](adr-003-legacy-integration.md)) — pesos: raio de impacto 3, atualidade dos dados para o sinistro 3, esforço 2, dependência do legado 1.

| Alternativa | Total |
|:---|:---|
| A — API de consulta no datacenter, com mTLS, pela conexão híbrida | **24** |
| B — SFTP endurecido (chave por par, rede privada) | 18 |
| C — Replicação das apólices para um banco na AWS | 17 |

## Arquitetura To-Be

### Visão conceitual

- **Uma identidade, um ciclo de vida:** o Entra ID é o IdP de todos os ambientes; o RH é a fonte.
- **Uma política, três realizações:** requisitos lógicos com dono e teste; Azure Policy, SCPs e AWS Config como mecanismos.
- **Integração sem arquivos:** o legado expõe uma API; o aplicativo de sinistros consulta o que precisa, quando precisa.
- **Nada em claro entre ambientes**, e só os prefixos necessários anunciados.
- **O SOC vê tudo**, com a identidade como chave de correlação.

### Visão lógica

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/case-c-to-be.mmd"
```

<figcaption>Figura 1 — Arquitetura To-Be da Vértice Seguros.</figcaption>
</figure>

### Comparação As-Is × To-Be

| Aspecto | As-Is | To-Be |
|:---|:---|:---|
| Identidade | Dois IdPs, MFA por SMS na AWS | Entra ID único, MFA resistente a phishing, PIM e permission sets elegíveis |
| Políticas | Metade documentada, metade implícita | Requisitos lógicos com realização e teste por ambiente |
| Integração | Arquivo noturno por SFTP na internet | API de consulta com mTLS pela conexão híbrida |
| Conectividade | ExpressRoute em claro; nada privado com a AWS | ExpressRoute com IPsec; duas VPNs com a AWS, rotas mínimas |
| Registro | Logs da AWS com o time do aplicativo | Log Archive administrada pela segurança |
| SOC | Sem AWS e sem o IdP da Rumo | Todas as fontes em esquema comum, correlação por identidade |
| Postura | Ferramentas separadas, parcial | Defender for Cloud nos dois ambientes |

## Controles recomendados

| Camada | Controle | Requisitos | CIS Controls v8.1 | NIST SP 800-53 Rev. 5 |
|:---|:---|:---|:---|:---|
| Identidade | IdP único com provisionamento | REQ-01 | 5, 6 | AC-2, AC-2(1), IA-4 |
| Identidade | Privilégio sob demanda e MFA resistente a phishing | REQ-02 | 5, 6 | AC-2(6), AC-6(5), IA-2(1) |
| Registro | Proteção do registro em todos os ambientes | REQ-03 | 8 | AU-9, AU-9(4) |
| Detecção | SIEM com fontes de todos os ambientes, esquema comum | REQ-04 | 8, 13 | AU-6(3), SI-4 |
| Rede | Cifragem entre ambientes e rotas mínimas | REQ-05, REQ-11 | 12, 13 | SC-8(1), AC-4 |
| Integração | API com mTLS e identidade de workload | REQ-06 | 16 | IA-9, IA-3(1), IA-5(7) |
| Configuração | Restrições de região e de acesso público | REQ-07, REQ-08 | 3, 4 | SA-9(5), CM-6 |
| Dados | Laudos separados com chave da empresa | REQ-09 | 3 | SC-12, SC-28(1) |
| Postura | Avaliação contínua nas duas nuvens | REQ-10 | 4, 7 | CA-7, RA-5 |
| Governança | Matriz de requisitos com dono e teste anual | REQ-12 | — | CA-2, PL-8 |

## Plano de implementação

### Onda 1 — meses 1 a 3: fechar o vazamento provável e enxergar

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| SFTP restrito a endereços de origem e com credencial trocada, como medida de transição; registro de acessos | REQ-06 (transição) | Credencial antiga revogada; acessos registrados no SIEM |
| Log Archive da AWS sob administração da segurança | REQ-03 | Time do aplicativo sem permissão de alteração na conta de logs |
| SIEM recebendo trilha, achados e flow logs da AWS e eventos do IdP da Rumo | REQ-04 | Cenário de teste pelo IdP da Rumo gera caso no SIEM |
| IPsec sobre o ExpressRoute | REQ-05 | Túneis ativos; tráfego de dados de segurados pelo túnel |

### Onda 2 — meses 3 a 9: uma identidade e uma política

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| IAM Identity Center federado ao Entra ID; usuários da Rumo no Entra ID; IdP da Rumo desativado antes do fim do contrato (mês 9); as 14 contas com privilégio de domínio reduzidas e separadas | REQ-01, REQ-02 | Desligamento de teste remove o acesso à AWS; nenhum login pelo IdP antigo; nenhuma conta de uso diário com privilégio de domínio |
| Matriz de requisitos lógicos com realização nos três ambientes; SCPs da Rumo documentadas e revisadas | REQ-07, REQ-08, REQ-12 | Testes de cada requisito executados e registrados |
| Defender for Cloud com conector para a AWS | REQ-10 | Relatório de postura único |
| Duas VPNs entre o datacenter e a AWS, rotas mínimas | REQ-05, REQ-11 | Queda de um túnel sem impacto; prefixos conferidos |

### Onda 3 — meses 6 a 12: integração sem arquivos

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| API de consulta do legado (fornecedor, até o mês 6), com mTLS | REQ-06 | Aplicativo de sinistros em homologação consultando a API |
| Migração do aplicativo para a API, carteira da Vértice incluída por lotes | REQ-06 | Toda a carteira atendida; SFTP desligado |
| Laudos em armazenamento separado, chave da Vértice | REQ-09 | Leitura por outro papel negada |

### Orçamento ilustrativo

| Item | Valor estimado no ano 1 (R$) |
|:---|:---|
| API do sistema de apólices (fornecedor) | 900.000 |
| Integração de identidade e migração de usuários da Rumo | 420.000 |
| SIEM: ingestão das novas fontes e casos de uso | 680.000 |
| Defender for Cloud nos dois ambientes | 380.000 |
| Conectividade (IPsec no ExpressRoute, VPNs com a AWS) | 260.000 |
| Matriz de requisitos e testes (serviços) | 300.000 |
| Contratação de um engenheiro de segurança para a Rumo | 240.000 |
| **Total** | **3.180.000** |

Valores fictícios, apenas para exercitar a priorização dentro do orçamento.

## Indicadores de sucesso

| Indicador | Meta | Objetivo atendido |
|:---|:---|:---|
| Requisitos lógicos com realização e teste nos três ambientes | 100% até o mês 9, exceto REQ-06 e REQ-09, registrados como exceções até a Onda 3; 100% até o mês 12 | Uma política |
| Integrações por arquivo com credencial fixa | Zero até o mês 12 | Fim das integrações por arquivo |
| Fontes de log da AWS e do IdP no SIEM | 100% até o mês 3 | Visão única do SOC |
| Tempo entre desligamento no RH e perda de acesso em todos os ambientes | Até 4 horas | Integrar a Rumo |
| Administradores com MFA resistente a phishing | 100% até o mês 6 | Uma política |
| Carteira atendida pelo aplicativo de sinistros | 100% até o mês 12 | Integrar a Rumo |

## Decisões

- [ADR-001 — Entra ID como provedor de identidade único](adr-001-identity.md)
- [ADR-002 — Políticas comuns como requisitos lógicos com realização nativa](adr-002-common-policies.md)
- [ADR-003 — Integração com o sistema de apólices por API de consulta](adr-003-legacy-integration.md)

## Riscos residuais

| Risco residual | Por que permanece | Dono proposto | Revisão |
|:---|:---|:---|:---|
| SFTP em uso até toda a carteira ser atendida pela API (mês 12) | Prazo do fornecedor do legado e migração da carteira em lotes | Diretor de TI | Mensal até o desligamento |
| Concentração de risco no Entra ID e no AD | IdP único para todos os ambientes | Gerente de identidade | Trimestral: privilégios e contas de emergência |
| Sistema de apólices legado como dependência do aplicativo | Substituição fora do escopo | Diretor de produtos | Anual |
| Cobertura da AWS pelo conector do Defender menos profunda que a nativa | Escolha por uma visão única | Gerente de segurança | Semestral, com casos de uso nativos da AWS no SIEM |
| O conector do Defender para a organização AWS é implantado a partir da conta de gerenciamento | Requisito do conector de organização | Gerente de plataforma | Trimestral: papel do conector com permissões mínimas, uso monitorado no SIEM |
| Time da Rumo sem segurança dedicada até a contratação | Mercado | Diretor de TI | Até a contratação |

## Resumo executivo

!!! abstract "Para o conselho da Vértice — uma página"

    **Situação.** A base de 1,4 milhão de apólices viaja todas as noites pela internet com uma senha que três pessoas conhecem. A Rumo tem outro sistema de login: quem sai da empresa pode continuar com acesso ao aplicativo de sinistros. O monitoramento de segurança não vê o que acontece no ambiente da Rumo. E "a política de segurança" vale, na prática, para metade dos ambientes.

    **Proposta.** Em 12 meses, dentro do orçamento:

    1. **Fechar o vazamento provável** nos primeiros três meses e acabar com a transferência por arquivo até o mês 12.
    2. **Um login para toda a empresa**, com um único processo de desligamento.
    3. **Uma política com teste**: cada regra escrita uma vez, aplicada em cada ambiente e testada pelo menos uma vez por ano.
    4. **Um monitoramento para tudo**, inclusive o ambiente da Rumo.

    **Resultado esperado.** Aplicativo de sinistros atendendo toda a carteira; evidência dos controles nos três ambientes para os contratos de resseguro.

    **Decisões necessárias do conselho.** Aprovar o desligamento do IdP da Rumo até o mês 9; aceitar os riscos residuais com os donos indicados; autorizar a contratação para a Rumo.

## Autoavaliação desta solução pela rubrica

| Critério | Nível | Justificativa |
|:---|:---|:---|
| Segurança | Excelente | Identidade como plano de controle, fim da credencial fixa, registro protegido |
| Cobertura de requisitos | Excelente | Doze requisitos lógicos com realização e teste por ambiente |
| Justificativas | Excelente | Três ADRs com matrizes e consequências negativas |
| Viabilidade operacional | Adequado | Depende do prazo do fornecedor do legado; as ondas 2 e 3 se sobrepõem |
| Detecção | Excelente | Fontes da AWS e do IdP no mês 3, cenário de ataque testado |
| Proteção de dados | Excelente | Cifragem entre ambientes; laudos separados com chave da empresa |
| Documentação | Excelente | Visões, ADRs, residuais e resumo executivo |

A solução não é perfeita: a medida de transição do SFTP reduz, mas não elimina, o risco R1 até o desligamento, previsto para o mês 12. Uma alternativa defensável seria antecipar uma integração intermediária por fila de mensagens com credenciais temporárias, se o fornecedor atrasar a API.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
