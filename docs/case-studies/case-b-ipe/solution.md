---
title: "Caso B — Solução de referência"
description: Solução de referência do Caso B (Ipê Educação) — análise do As-Is, tratamento do incidente do bucket, riscos, requisitos, estratégia de migração por sistema, alternativas, arquitetura To-Be com organização AWS, controles, plano em ondas até o mês 12, indicadores, riscos residuais e resumo executivo.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Caso B — Solução de referência

!!! warning "Faça o caso antes de ler"

    Esta página contém a solução de referência do [Caso B](index.md). Ela é **uma** solução defensável, não a única: propostas diferentes podem ser igualmente boas se estiverem bem justificadas. Use-a para comparar raciocínios, não para conferir respostas literais.

## Análise do As-Is

Avaliação por domínio, no formato do [modelo de Security Architecture Assessment](../../artifacts/security-architecture-assessment.md):

| Domínio | Situação | Resultado | Evidência e método |
|:---|:---|:---|:---|
| Estrutura de contas e guardrails | Três contas avulsas, fora de organização | Não atende | Lista de contas e faturas de cartão (examinar) |
| Identidade de pessoas | Doze usuários IAM, sete com chaves; alunos e professores sem MFA | Não atende | Relatório de credenciais das contas; configuração do Entra ID (examinar) |
| Identidade do pipeline | Chave de acesso com `AdministratorAccess` em segredo do repositório | Não atende | Configuração do repositório e política do usuário (examinar) |
| Proteção de dados | Bucket de documentos público por cinco semanas; sem registro de acesso aos objetos | Não atende | Configuração do bucket e histórico de mudanças (examinar) |
| Conectividade | VPN de túnel único, rotas para toda a rede do colocation | Não atende | Tabelas de rota e configuração da VPN (examinar); alcance do AD a partir do piloto (testar) |
| Integração com o ERP | Portal lê o banco Oracle com conta ampla | Não atende | Permissões da conta de banco (examinar) |
| Disponibilidade | Sessões em disco local; duas quedas na última semana de provas | Não atende | Relatório dos incidentes (examinar) |
| Registro e detecção | Logs locais por 15 dias; trilhas padrão por conta, sem destino; sem SIEM | Não atende | Configuração das trilhas e dos servidores (examinar) |
| Backup e recuperação | Backup diário do MySQL no próprio colocation; restauração não testada | Parcial | Rotina de backup (examinar); entrevista com a equipe |

### Cinco achados mais graves

| ID | Achado | Por que é grave |
|:---|:---|:---|
| SAA-01 | Pipeline com chave de longa duração e privilégio total | Quem obtiver o segredo do repositório — ou um workflow modificado — controla a conta inteira |
| SAA-02 | Contas fora de organização, sem guardrails nem trilha protegida | Nada impede repetir a exposição; um administrador da conta pode apagar o registro do que fez |
| SAA-03 | Documentos de alunos expostos publicamente, sem registro de acesso | Incidente com dados pessoais que não pode ser investigado; a mesma configuração pode se repetir com os laudos |
| SAA-04 | VPN com rotas para toda a rede e portal com conta de banco ampla no ERP | O piloto e o portal são atalhos para o ERP e para o AD |
| SAA-05 | Alunos e professores sem MFA | Roubo de credenciais permite fraudar provas e alterar entregas; o volume de contas torna o phishing provável |

### O incidente do bucket

A exposição não é só uma correção técnica: é um **incidente de segurança com dados pessoais**. Antes de qualquer desenho, a solução recomenda que o encarregado e o jurídico avaliem se o incidente pode acarretar risco ou dano relevante — a Resolução CD/ANPD nº 15/2024 lista critérios como dados sensíveis, dados de autenticação, dados financeiros e larga escala (art. 5º) — e, se for o caso, comuniquem a ANPD e os titulares no prazo de três dias úteis contados do conhecimento de que o incidente afetou dados pessoais (arts. 6º e 9º). Comunicado ou não, o incidente é registrado e o registro mantido por no mínimo cinco anos (art. 10). A falta de registro de acesso aos objetos impede saber se houve download; a avaliação precisa partir dessa incerteza, não da suposição de que ninguém acessou.

## Análise de riscos

| ID | Risco (linguagem de negócio) | Probabilidade | Impacto | Achados |
|:---|:---|:---|:---|:---|
| R1 | Um invasor assume o controle do ambiente na AWS a partir do segredo do pipeline e apaga ou sequestra a plataforma de ensino | Média | Alto | SAA-01, SAA-02 |
| R2 | Documentos e laudos médicos de alunos voltam a ficar expostos, com novo incidente comunicável e perda de confiança | Média | Alto | SAA-02, SAA-03 |
| R3 | A plataforma cai na semana de provas e dezenas de milhares de provas precisam ser remarcadas | Alta | Alto | Disponibilidade |
| R4 | Um comprometimento do portal ou do piloto chega ao ERP acadêmico e altera notas ou dados financeiros | Média | Alto | SAA-04 |
| R5 | Contas de alunos ou professores são tomadas e usadas para fraudar provas ou divulgar avaliações | Alta | Médio | SAA-05 |

## Requisitos de segurança

| ID | Requisito | Tipo | Risco | Verificação |
|:---|:---|:---|:---|:---|
| REQ-01 | Toda conta AWS pertence a uma organização com Security OU (Security Tooling e Log Archive), Infrastructure OU e Workloads OU com produção e não produção separadas | Estrutural | R1, R2 | Lista de contas e OUs |
| REQ-02 | A trilha da organização registra todas as contas e regiões, com logs na Log Archive, fora do alcance dos administradores de workload | Detecção | R1 | Tentativa de alterar a trilha a partir de conta de workload |
| REQ-03 | Pessoas acessam a AWS só pelo IAM Identity Center federado ao Entra ID, com MFA resistente a phishing para papéis privilegiados; usuários IAM só como exceção registrada | Identidade | R1 | Relatório de credenciais |
| REQ-04 | O pipeline obtém credenciais temporárias por federação OIDC, com `sub` restrito a repositório e ambiente do GitHub (produção) ou a repositório e ramo (homologação), e papel por ambiente com permissões mínimas | Identidade | R1 | Tentativa de assumir o papel a partir de outro repositório, de outro ambiente ou de outro ramo |
| REQ-05 | Buckets são privados por padrão; acesso público bloqueado por guardrail e detectado por controle de postura | Dados | R2 | Tentativa de tornar um bucket público; achado de postura |
| REQ-06 | Laudos médicos ficam em armazenamento separado, cifrado com chave gerenciada pela Ipê, com eventos de dados registrados e acesso restrito ao papel do atendimento especializado | Dados | R2 | Política da chave; eventos de dados; tentativa de leitura por outro papel |
| REQ-07 | Buckets e bancos com dados de alunos são avaliados por descoberta de dados sensíveis | Detecção | R2 | Relatório de descoberta |
| REQ-08 | A conexão com o colocation tem dois caminhos, cifrados, terminados no hub da conta Network, com rotas mínimas e inspeção | Rede | R4 | Teste de falha de um túnel; teste de alcance |
| REQ-09 | O portal acessa o ERP só por API de integração com permissões mínimas; nenhuma conexão direta ao banco do ERP a partir da AWS | Aplicação | R4 | Teste de alcance à porta do banco; permissões da API |
| REQ-10 | MFA obrigatório para alunos, professores e funcionários; métodos resistentes a phishing para administradores | Identidade | R5 | Relatório de métodos de autenticação |
| REQ-11 | O AVA suporta 12 vezes o acesso médio sem indisponibilidade, com sessões fora da instância e capacidade em mais de uma zona de disponibilidade | Disponibilidade | R3 | Teste de carga antes de cada semana de provas |
| REQ-12 | Na semana de provas, o AVA se recupera em até 2 horas de uma falha de zona (operação em várias zonas); fora dela, em até 8 horas de uma perda regional ou de uma corrupção lógica (backup e restauração em outra região, com a infraestrutura recriada por código) | Recuperação | R3 | Teste de failover de zona e de restauração em outra região, com tempos medidos |
| REQ-13 | Backups ficam em conta separada, com cópia imutável em outra região e administração distinta da produção | Recuperação | R1, R3 | Tentativa de apagar a cópia com papel de produção; restauração a partir da cópia na outra região |
| REQ-14 | Trilha, flow logs, achados de detecção e logs do Entra ID chegam ao SIEM, com retenção definida pelos requisitos aplicáveis | Detecção | R1, R5 | Consulta no SIEM por fonte |

## Estratégia de migração

Os 7 Rs da AWS (Módulo 8 — Aula 07) aplicados por sistema:

| Sistema | Estratégia | Justificativa |
|:---|:---|:---|
| AVA | **Replatform** — containers, banco gerenciado, sessões em serviço de cache; recuperação por operação em várias zonas e por backup e restauração em outra região | Rehost manteria as sessões em disco, que impedem escalar na semana de provas; refactor não cabe em doze meses com uma equipe sem experiência em AWS |
| Portal do aluno | **Replatform**, com a leitura do ERP substituída por API | A mudança de integração é exigência de segurança (REQ-09), não só de migração |
| MySQL compartilhado | **Replatform** para banco gerenciado, **separado** por sistema | Separar AVA e portal limita o raio de impacto e permite chaves e acessos distintos |
| ERP acadêmico | **Retain** por 24 meses | Contrato; a decisão de destino fica para a revisão do mês 18 |
| Contas do piloto | **Retire** depois da migração do que for útil | Convidadas para a organização, movidas para a OU de contas suspensas e encerradas |
| Active Directory e servidor de sincronização com o Entra ID | **Retain** no espaço residual, por aditivo ao contrato do ERP | O AD autentica as estações dos campi e alimenta o Entra ID, que autentica todos no AVA; migrá-lo junto com o AVA concentraria dois riscos de autenticação no mesmo ano. O aditivo precisa ser contratado na Onda 0, porque a renovação negociada cobre só o ERP; o destino do AD é decidido no mês 18, com o do ERP |

## Alternativas e trade-offs

As três decisões estruturais, com matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério). Os detalhes estão nos ADRs.

**Fundação da landing zone** ([ADR-001](adr-001-landing-zone.md)) — pesos: prazo até guardrails mínimos 3, aderência a requisitos específicos 2, esforço contínuo para a equipe 2, governança e evidência centralizadas 3.

| Alternativa | Total |
|:---|:---|
| A — AWS Control Tower com SCPs próprias | **28** |
| B — Landing zone própria com Organizations e IaC | 23 |
| C — Manter as contas avulsas e endurecê-las | 12 |

**Identidade do pipeline** ([ADR-002](adr-002-pipeline-identity.md)) — pesos: credencial de longa duração a proteger 3, raio de impacto 2, esforço 2, rastreabilidade 1.

| Alternativa | Total |
|:---|:---|
| A — Chave com rotação e permissões mínimas | 15 |
| B — Federação OIDC com `sub` restrito e papel por ambiente | **22** |
| C — Runners próprios em EC2 com perfil de instância | 12 |

**Integração com o ERP** ([ADR-003](adr-003-erp-integration.md)) — pesos: raio de impacto de um portal comprometido 3, integridade dos dados do ERP 3, esforço e prazo 2, desempenho 1.

| Alternativa | Total |
|:---|:---|
| A — Conexão direta ao banco, com a VPN atual | 18 |
| B — API de integração no colocation, por VPN redundante com rotas mínimas e mTLS | **24** |
| C — Réplica de leitura do ERP em banco gerenciado na AWS | 16 |

## Arquitetura To-Be

### Visão conceitual

- **Fundação antes dos workloads:** organização, guardrails, trilha protegida e identidade federada são a primeira entrega.
- **Ninguém com chave fixa:** pessoas pelo Identity Center; pipeline por OIDC; workloads por papéis.
- **Dados de alunos privados por padrão**, com os laudos em armazenamento separado e chave da Ipê.
- **O ERP continua fora**, alcançado só por uma API e por um caminho redundante com rotas mínimas.
- **A semana de provas como requisito de arquitetura**, com escala e recuperação testadas antes de cada uma.

### Visão lógica

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/case-b-to-be.mmd"
```

<figcaption>Figura 1 — Arquitetura To-Be da Ipê Educação.</figcaption>
</figure>

| OU | Contas | Observação |
|:---|:---|:---|
| Security | security-tooling, log-archive, backup | A conta de backup na Security OU é um desvio da AWS SRA, registrado em ADR: separa a administração dos backups da produção |
| Infrastructure | network | Transit Gateway, inspeção, VPNs para o colocation |
| Workloads/Prod | ava-prod, portal-prod | Chaves e acessos separados por sistema |
| Workloads/NonProd | ava-hml, portal-hml | Sem dados reais de alunos |
| Sandbox | sandbox-01 a 04 | Sem conectividade com o colocation |
| Suspended | contas do piloto | Até o encerramento |

### Comparação As-Is × To-Be

| Aspecto | As-Is | To-Be |
|:---|:---|:---|
| Contas | Três avulsas, sem guardrails | Organização com OUs, Control Tower e SCPs próprias |
| Pessoas | Usuários IAM com chaves | Identity Center federado, MFA, permission sets por função |
| Pipeline | Chave com `AdministratorAccess` | OIDC com `sub` restrito e papel mínimo por ambiente |
| Dados | Bucket público, sem registro | Privados por padrão, laudos separados com chave da Ipê, eventos de dados e descoberta de dados sensíveis |
| ERP | Banco acessado diretamente, VPN com rotas amplas | API de integração, duas VPNs com rotas mínimas e inspeção |
| Disponibilidade | Sessões em disco, sem escala | Containers em várias zonas, sessões externas, teste de carga |
| Detecção | Logs locais | Trilha da organização, detecção nativa e SIEM |
| Backup | No próprio colocation | Conta separada, cópia imutável |

## Controles recomendados

| Camada | Controle | Requisitos | CIS Controls v8.1 | NIST SP 800-53 Rev. 5 |
|:---|:---|:---|:---|:---|
| Estrutura | Organização com OUs e guardrails | REQ-01 | 4 | SC-32, CM-2 |
| Registro | Trilha da organização protegida | REQ-02, REQ-14 | 8 | AU-2, AU-9 |
| Identidade | Identity Center federado, MFA resistente a phishing | REQ-03, REQ-10 | 5, 6 | IA-2(1), IA-2(2), AC-2 |
| Identidade | Pipeline por OIDC com condições estritas | REQ-04 | 5, 16 | IA-9, IA-5(7) |
| Dados | Guardrail e postura contra acesso público | REQ-05 | 3 | AC-3, CM-6 |
| Dados | Laudos com chave da Ipê e eventos de dados | REQ-06 | 3 | SC-12, SC-28(1), AU-2 |
| Dados | Descoberta de dados sensíveis | REQ-07 | 3 | CM-12, CM-12(1), SI-4 |
| Rede | Duas VPNs, rotas mínimas, inspeção | REQ-08 | 12, 13 | SC-7, SC-8(1), CP-8(2) |
| Aplicação | API de integração com o ERP | REQ-09 | 16 | AC-4, AC-6 |
| Disponibilidade | Escala multi-zona e teste de carga | REQ-11, REQ-12 | — | CP-2, CP-4 |
| Recuperação | Backup em conta separada, cópia imutável | REQ-13 | 11 | CP-9, CP-9(1) |
| Detecção | Detecção nativa e SIEM | REQ-14 | 8, 13 | SI-4, AU-6(3) |
| Processo | Resposta a incidentes com dados pessoais | — | 17 | IR-4, IR-6 |

## Plano de implementação

As semanas de provas caem nos meses 1, 4, 7 e 10. Nenhuma mudança relevante nelas nem nas duas semanas anteriores.

### Onda 0 — meses 1 e 2: conter e fundar

A Onda 0 só altera o piloto e a nova organização AWS — nada que o AVA em produção, ainda no colocation, use. Fechar o bucket e revogar a chave do pipeline são imediatos; as demais entregas começam depois da semana de provas do mês 1.

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| Bucket fechado, avaliação e registro do incidente com o encarregado | REQ-05 | Bucket privado; registro do incidente; decisão sobre comunicação documentada |
| Chave do pipeline revogada; OIDC no repositório do piloto | REQ-04 | Nenhuma chave de acesso no repositório; tentativa de outro ramo negada |
| Organização com Control Tower; Security Tooling e Log Archive; trilha da organização | REQ-01, REQ-02 | Contas do piloto na organização; trilha protegida testada |
| Aditivo do espaço residual para o AD e o servidor de sincronização | — | Aditivo assinado até o mês 3 |
| Identity Center federado ao Entra ID; usuários IAM de pessoas desativados; sincronização de hash de senha habilitada no Entra ID | REQ-03 | Nenhum acesso humano por usuário IAM; login no Entra ID testado com o colocation simulado como indisponível |

### Onda 1 — meses 2 a 5: rede, detecção e identidade dos alunos

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| Conta Network, Transit Gateway, duas VPNs com rotas mínimas e inspeção | REQ-08 | Queda de um túnel sem impacto; do piloto, o AD não é alcançável |
| API de integração do ERP no colocation | REQ-09 | Portal de homologação lendo o ERP só pela API |
| Detecção nativa nas contas e regiões, descoberta de dados sensíveis, SIEM | REQ-07, REQ-14 | Achado de teste chega ao SIEM |
| MFA para professores (até o início do congelamento que antecede a prova do mês 4) e alunos (depois dela) | REQ-10 | Percentual de contas com MFA por grupo |

### Onda 2 — meses 5 a 9: migração dos sistemas

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| AVA replatformado em ava-prod; teste de carga a 12 vezes o acesso médio | REQ-11 | Teste de carga aprovado antes do mês 7 |
| Corte do AVA logo depois da semana de provas do mês 7 | — | AVA em produção na AWS, colocation em espera |
| Portal replatformado, laudos em armazenamento separado | REQ-06, REQ-09 | Laudos acessíveis só pelo papel do atendimento especializado |
| Backup em conta separada com cópia imutável em outra região | REQ-13 | Tentativa de apagar a cópia com papel de produção negada |

### Onda 3 — meses 9 a 12: provar e desligar

| Entrega | Requisitos | Critério de saída |
|:---|:---|:---|
| Teste de failover de zona antes da prova do mês 10 e teste de restauração regional | REQ-12 | Tempos medidos dentro das metas |
| Desligamento do AVA e do portal no colocation; contas do piloto encerradas | — | Só o ERP, o AD e o servidor de sincronização no espaço residual |

### Orçamento ilustrativo

| Item | Valor estimado no ano 1 (R$) |
|:---|:---|
| Consumo de nuvem no ano 1 (fundação, AVA, portal, rede, backup) | 1.100.000 |
| Serviços de migração e de apoio à fundação | 520.000 |
| Detecção nativa, descoberta de dados e SIEM contratado | 360.000 |
| Testes de carga e de recuperação | 90.000 |
| Treinamento da equipe em AWS | 80.000 |
| Contratação de um engenheiro de plataforma | 210.000 |
| Aditivo do espaço residual para o AD e a sincronização | 30.000 |
| **Total** | **2.390.000** |

Valores fictícios, apenas para exercitar a priorização dentro do orçamento. Em um caso real, use estimativas de consumo por serviço e separe investimento de custo recorrente.

## Indicadores de sucesso

| Indicador | Meta | Objetivo atendido |
|:---|:---|:---|
| Credenciais de longa duração ativas (pessoas e pipeline) | Zero, salvo exceção registrada, até o mês 2 | Autonomia com segurança |
| Buckets públicos com dados de alunos | Zero, com detecção em até 1 hora | Não repetir a exposição |
| Contas de alunos e professores com MFA | 100% dos professores até o congelamento que antecede a prova do mês 4; 95% dos alunos no mês 6 | Fraude de provas |
| Indisponibilidade na semana de provas | Nenhuma interrupção acima de 15 minutos | Semana de provas |
| Restauração e failover testados | Dentro das metas do REQ-12, antes de cada semana de provas | Semana de provas |
| Publicações por semana sem aprovação manual de segurança | Pelo menos três, com o pipeline dentro dos guardrails | Autonomia dos desenvolvedores |
| Saída do colocation | AVA e portal desligados até o mês 12 | Sair do colocation |

## Decisões

- [ADR-001 — Landing zone com AWS Control Tower e guardrails próprios](adr-001-landing-zone.md)
- [ADR-002 — Pipeline com federação OIDC e papel por ambiente](adr-002-pipeline-identity.md)
- [ADR-003 — Integração com o ERP por API, sem acesso direto ao banco](adr-003-erp-integration.md)

## Riscos residuais

| Risco residual | Por que permanece | Dono proposto | Revisão |
|:---|:---|:---|:---|
| Incerteza sobre o acesso aos documentos expostos | Não havia registro de acesso aos objetos | Encarregado de dados | Encerrada com a decisão documentada sobre comunicação |
| ERP no colocation por 24 meses | Contrato | Diretor de TI | Mês 18, decisão de destino |
| AD e sincronização no espaço residual: o ciclo de vida de todas as identidades da Ipê depende do colocation | Destino decidido junto com o do ERP; a sincronização de hash de senha, habilitada na Onda 0, deixa o login em nuvem independente do colocation, mas mudanças de conta e de senha feitas no AD param de chegar | Gerente de infraestrutura | Mês 18, com o ERP; teste semestral de recuperação do AD |
| Perda regional ou corrupção lógica durante a semana de provas: a recuperação em até 8 horas passa da tolerância de 2 horas | Uma segunda região ativa não cabe no orçamento do ano 1 | Diretor de TI | Antes de cada semana de provas; reavaliar luz piloto em outra região no ano 2 |
| Conta de gerenciamento fora do alcance das SCPs | Característica do serviço | Gerente de plataforma | Trimestral: acessos e alertas |
| Alunos sem MFA até o mês 6 | Implantação gradual para não afetar a prova do mês 4 | Coordenação acadêmica | Mensal até a meta |
| Dependência do provedor de SIEM | Não há SOC próprio | Gerente de segurança | Anual, com indicadores de resposta |
| Equipe com pouca experiência em AWS no primeiro ano | Formação em curso | Diretor de TI | Semestral |

## Resumo executivo

!!! abstract "Para a diretoria da Ipê — uma página"

    **Situação.** O piloto na AWS foi criado sem as proteções básicas: uma senha técnica guardada no repositório de código dá controle total do ambiente, e documentos de alunos ficaram expostos por cinco semanas sem que se saiba se alguém os baixou. A plataforma de ensino caiu duas vezes na última semana de provas.

    **Proposta.** Em doze meses e dentro do orçamento de R$ 2,4 milhões:

    1. **Fechar a exposição e tratá-la como incidente**, com a avaliação do encarregado sobre a comunicação à ANPD e aos alunos.
    2. **Construir a base antes da mudança:** contas organizadas, regras que impedem as exposições mais comuns e registro fora do alcance de quem administra os sistemas.
    3. **Acabar com as senhas técnicas e exigir MFA** de professores e alunos.
    4. **Levar a plataforma de ensino para uma arquitetura que aguenta a semana de provas**, com testes de carga e de recuperação antes de cada uma.
    5. **Manter o ERP e o Active Directory onde estão por enquanto**, com o ERP acessado por uma porta única e controlada.

    **Resultado esperado.** Saída do colocation no mês 12; nenhuma queda relevante na semana de provas; nenhuma exposição pública de dados de alunos.

    **Decisões necessárias da diretoria.** Aprovar o plano de comunicação do incidente proposto pelo encarregado; aprovar o aditivo do espaço residual para o Active Directory; aceitar os riscos residuais com os donos indicados; autorizar a contratação do engenheiro de plataforma.

## Autoavaliação desta solução pela rubrica

| Critério | Nível | Justificativa |
|:---|:---|:---|
| Segurança | Excelente | Fundação, identidade sem chaves fixas, dados privados por padrão e integração controlada |
| Cobertura de requisitos | Excelente | Requisitos rastreados aos quatro objetivos |
| Justificativas | Excelente | Três ADRs com matrizes e consequências negativas |
| Viabilidade operacional | Adequado | Depende de serviços de migração e de uma contratação; a onda 2 é apertada entre as provas dos meses 7 e 10 |
| Resiliência | Adequado | Metas por período, testes antes de cada semana de provas, cópia imutável em outra região; a perda regional na semana de provas fica como residual aceito, não resolvido |
| Proteção de dados | Excelente | Incidente tratado, laudos separados com chave da Ipê, descoberta de dados sensíveis |
| Documentação | Excelente | Visões, ADRs, residuais e resumo executivo |

A solução não é perfeita: a migração do portal na onda 2 concentra risco perto da prova do mês 10. Uma alternativa defensável seria manter o portal no colocation até o mês 11, aceitando dois meses a mais de dependência.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
