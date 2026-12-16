---
title: "Gabarito — Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud"
description: Solução de referência comentada da avaliação integradora do Nível 3 (Cabo Branco Logística) — diagnóstico e responsabilidades, decisão sobre a terceira nuvem, rede privada, identidade sem chaves, chaves e certificados, DNS híbrido, governança e detecção, com alternativas aceitáveis, erros comuns, riscos residuais e condições que mudariam cada decisão.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Gabarito — Avaliação Integradora — Arquitetura Cloud, Híbrida e Multicloud

!!! warning "Responda primeiro"

    Este é o gabarito da [avaliação integradora do Nível 3](../level-3-integrative.md). Faça a avaliação antes de ler. A solução abaixo é **uma** resposta de referência; respostas diferentes podem ser corretas se atenderem aos critérios objetivos e estiverem justificadas.

Cada tarefa traz a solução de referência e quatro blocos: alternativas aceitáveis, erros comuns, riscos residuais e o que mudaria a decisão. A resposta do estudante não precisa ter o mesmo tamanho.

## Tarefa 1 — Diagnóstico, inventário e responsabilidades

**(a) Classificação.** A Cabo Branco é um **Modelo B em formação**: o Azure é a nuvem principal, com identidade, portal e SIEM, e os centros de distribuição dependem do datacenter. Não se encaixam no modelo: o WMS e o TMS, que continuam no datacenter como no **Modelo A**; e a AWS e o Google Cloud, que vieram de uma compra e de uma contratação, não de uma decisão. Não é o Modelo C: há várias nuvens, mas nenhuma estratégia multicloud nem escopo regulado que a explique.

Riscos que os modelos concentram e que o cenário confirma: a conexão virar atalho para o datacenter (VPN que anuncia `10.0.0.0/8`) e ambientes fora da governança central (contas da Rastro e projeto do consultor).

| Tipo | Exemplo |
|:---|:---|
| Fato | A trilha da AWS pode ser alterada pelo time que ela registra |
| Hipótese | Outras pessoas usaram a chave de conta de serviço, além da consultoria |
| Lacuna | Nenhum centro de distribuição foi descrito; não se sabe o que há nas suas redes |

**(b) Por que o inventário vem antes.** Um risco é descrito sobre um ativo, com dono, exposição e impacto. O que não está no inventário não recebe varredura, correção, registro nem dono — e, por isso, não entra no registro de riscos, que passa a medir só o que já se conhecia. É a ordem dos CIS Controls: 1 (ativos) e 2 (software) vêm antes dos demais porque os outros se aplicam **ao que foi inventariado**. A BOD 23-01 dá a cadência: descoberta a cada 7 dias e enumeração de vulnerabilidades a cada 14. Ela obriga agências federais civis dos EUA; para a Cabo Branco, é referência voluntária.

Três ativos que nenhum inventário atual mostraria: o **projeto do Google Cloud**, criado com conta pessoal; as **chaves IAM** e a chave de conta de serviço nos notebooks; e os **certificados sem dono** — inclusive o que parou embarques.

**(c) Matriz de responsabilidades.**

| Serviço em uso | Provedor opera | Cabo Branco opera | Nunca muda de lado |
|:---|:---|:---|:---|
| WMS e TMS (datacenter contratado) | Prédio, energia e refrigeração, conforme o contrato | Sistema operacional, patches, rede interna, aplicação, backup | Dados, identidades e configuração são da Cabo Branco em **todas** as linhas |
| Microsoft 365 (SaaS) | Aplicação e infraestrutura | Compartilhamento, retenção, acesso condicional | idem |
| Entra ID (identidade como serviço) | Plataforma e disponibilidade | Papéis, MFA, aplicações, federação, contas emergenciais | idem |
| Banco do portal (PaaS, Azure) | Sistema, motor e correção | Acesso de rede, usuários do banco, classificação, cópias | idem |
| Servidores do rastreamento (IaaS, AWS) | Hardware e virtualização | Sistema convidado, patches, security groups, aplicação | idem |
| S3 da telemetria (serviço gerenciado, AWS) | Serviço e durabilidade | Políticas, acesso público, chave, retenção | idem |
| BigQuery da prova de conceito (Google Cloud) | Serviço | Concessões, localização, exclusão ao fim | idem |
| SOC terceirizado | Triagem 24×7, conforme o contrato | Fontes, regras de negócio, decisão de resposta | Responder à ANPD e aos clientes |

**(d) Achados da AWS pelas sete áreas.**

| Área | Achado |
|:---|:---|
| Fundação | Duas contas avulsas, sem organização nem guardrails |
| Identidade e acesso | 17 usuários IAM, nove com chaves; pipeline com `AdministratorAccess` |
| Detecção | Trilha alterável pelo próprio time; nada chega ao SIEM |
| Proteção de infraestrutura | Tudo em sub-rede pública; porta do banco aberta a `10.0.0.0/8` |
| Proteção de dados | Identificador do motorista em 40 TB; chave de dados gravada em claro |
| Resposta a incidentes | **Lacuna:** nenhum procedimento citado; o exercício só foi descoberto pelo relatório |
| Segurança de aplicações | Workflow alterado sem barreira; **lacuna:** não se sabe se há revisão obrigatória |

**Alternativas aceitáveis.** Classificar como "Modelo A em transição para B", pelo peso do WMS e do TMS, se o estudante disser o que o Azure já faz. Declarar que nenhum modelo serve e descrever os riscos diretamente.

**Erros comuns.** Chamar de "multicloud" só por contar provedores; escrever a matriz por provedor ("a AWS cuida de…"), o que esconde a diferença entre IaaS e PaaS; tratar a BOD 23-01 como obrigação; omitir a área sem fatos em vez de marcá-la como lacuna.

**Riscos residuais.** O diagnóstico parte do que foi contado: os centros de distribuição e outras contratações fora da TI seguem desconhecidos até a primeira descoberta. Dono: gerente de plataforma.

**O que mudaria a decisão.** Um requisito de clientes que exigisse workload em duas nuvens, ou a saída do datacenter antes dos 30 meses, mudaria o modelo de referência e a ordem do trabalho.

## Tarefa 2 — A terceira nuvem

**(a) Decisão.** O problema é **errar menos a previsão de demanda**, não ter ou não ter Google Cloud. Pesos e notas de 1 a 3; nota maior é melhor.

| Critério | Peso | A — Google Cloud como terceira nuvem corporativa | B — Modelo na AWS, junto da telemetria | C — Google Cloud limitado a um serviço |
|:---|:---|:---|:---|:---|
| Qualidade da previsão | 3 | 3 | 2 | 3 |
| Operável com a equipe atual | 3 | 1 | 2 | 2 |
| Exposição dos dados de motoristas | 3 | 2 | 3 | 2 |
| Pronto em 90 dias | 2 | 1 | 2 | 2 |
| Custo e contratos | 1 | 1 | 3 | 2 |
| **Total** | | **21** | **28** | **27** |

**Filtro antes da soma.** A governança exige caso de negócio, dono e plano de saída para um provedor novo. **A** não tem dono que a opere nem plano de saída: está fora, e a nota fica só como registro. **C** só passa se o diretor comercial assumir como dono e o plano de saída for aprovado. **B** não traz provedor novo.

**Pesos.** Previsão, operação e exposição valem 3 porque são, nesta ordem, o motivo do pedido, a restrição mais dura (ninguém opera Google Cloud) e a regra do conselho sobre localização. Prazo vale 2 porque há renovação possível; custo vale 1 porque as três cabem no orçamento, segundo o que se sabe.

**Decisão:** **B, condicionada a um teste.** Rejeita-se a terceira nuvem corporativa. A diferença de um ponto entre B e C diz que a matriz não decide sozinha: os 12% na AWS são **estimativa**. Teste: mesmo conjunto de dados, mesma janela, em até 45 dias, sem o identificador do motorista. **Aceite: erro de até 13%** — dois terços ou mais do ganho obtido, limite a confirmar com o diretor comercial. Se o resultado passar disso, a nota de B em previsão cai para 1, o total vai a 25 e **C** passa à frente, se cumprir o filtro.

**(b) Prova de conceito até a decisão** — contenção em dez dias, com encerramento no fim do contrato:

| Controle | Princípio do pilar de segurança do Google Cloud | Área de foco |
|:---|:---|:---|
| Levar o projeto para uma organização da empresa (Cloud Identity no domínio corporativo, com login pelo Entra ID), retirar a conta pessoal e trocar a forma de pagamento | Segurança desde o projeto (*security by design*) | Governança, risco e conformidade |
| Revogar a chave dos notebooks; consultores entram com identidade própria, com MFA, e papel de leitura só no conjunto de dados | *Zero trust* | IAM |
| Recriar a tabela **sem o identificador do motorista** e apagar a cópia anterior, com registro da finalidade pelo encarregado de dados | Atender a requisitos regulatórios, de conformidade e de privacidade | Segurança de dados |
| Verificar, antes de o modelo ir para produção, a origem dos dados de treino e quem pode alterá-lo | Usar IA de forma segura e responsável | Segurança de IA e ML |
| Levar os registros de auditoria ao SIEM | Defesa cibernética preventiva | Logs, auditoria e monitoração |

Criar a organização para **conter** um projeto que já existe não é adotar o provedor: a exceção é registrada com data de fim. O encerramento inclui exclusão do projeto e termo de eliminação assinado pela consultoria.

**(c) As três hierarquias.**

| Aspecto | AWS | Azure | Google Cloud |
|:---|:---|:---|:---|
| Unidade de isolamento | Conta | Assinatura | Projeto |
| Agrupamento | Unidade organizacional (OU) | Management group | Pasta |
| Guardrails | SCP e RCP: limitam o máximo e não concedem | Azure Policy: avalia configurações | Organization Policy: limita configurações; políticas de negação limitam permissões |
| Como o acesso é herdado | **Não é**: permissões são concedidas em cada conta; só os limites descem | RBAC concedido acima vale abaixo | Concessões acima valem abaixo e **se somam**; retirar exige remover a origem ou negar |
| Ambientes | OUs e contas por ambiente | Assinaturas, não management groups | Pastas por ambiente, no blueprint |

**Consequência para o caso:** copiar o desenho de uma nuvem para outra erra. No Azure e no Google Cloud, um papel dado no alto alcança tudo; na AWS, a Cabo Branco precisa atribuir o acesso conta a conta pelo Identity Center, e o risco se concentra na conta de gerenciamento, que as SCPs não limitam.

**(d) Referencial certo.** **Well-Architected** para revisar o portal: é um workload. **Cloud Adoption Framework** para conduzir a absorção da Rastro: é jornada, com pessoas, papéis e fases. **Landing zone** para o ambiente onde o rastreamento vai viver: é fundação — na AWS, a organização multi-conta cumpre esse papel.

**Alternativas aceitáveis.** **C**, com dono, plano de saída, projeto isolado sem conexão de rede e dado sem identificador, se o estudante der mais peso à qualidade da previsão. **Azure**, com a equipe que já existe, desde que calcule o custo de copiar a telemetria. Manter a prova por mais 90 dias, contida, para decidir com dados.

**Erros comuns.** Aceitar a terceira nuvem porque "já está funcionando"; rejeitá-la por gosto, sem resolver a previsão; tratar 12% como fato; propor conectar o projeto à rede corporativa; dizer que a SCP "dá acesso".

**Riscos residuais.** A previsão pode ficar um ou dois pontos pior; cópias da telemetria podem ter saído dos notebooks antes da contenção. Donos: diretor comercial e encarregado de dados.

**O que mudaria a decisão.** Erro acima de 13% no teste; contratação de alguém que opere Google Cloud; um segundo uso, com dono, que justificasse a fundação; ou preço de saída de dados que tornasse B mais cara.

## Tarefa 3 — Rede privada do rastreamento

**(a) VPC em camadas.** Bloco `10.80.0.0/20`, reservado no plano de endereços da empresa, em duas zonas de disponibilidade (A e B):

| Camada | Sub-redes | Rota padrão | O que fica |
|:---|:---|:---|:---|
| Pública | `10.80.0.0/26`, `10.80.0.64/26` | Internet gateway | Só o balanceador de entrada, com WAF |
| Aplicação | `10.80.4.0/24`, `10.80.5.0/24` | Saída inspecionada na conta de rede | API, recepção de posições, previsão, balanceador interno |
| Dados | `10.80.8.0/25`, `10.80.8.128/25` | **Nenhuma** | Banco |
| Endpoints e trânsito | `10.80.12.0/26`, `10.80.12.64/26` | Nenhuma | Endpoints de interface e conexão ao Transit Gateway |

**(b) Security groups e NACLs.**

| Security group | Entrada permitida | Origem |
|:---|:---|:---|
| `sg-entrada` | 443 | Internet (veículos e portal), depois do WAF |
| `sg-interno` | 443 | Endereços dos servidores do TMS — exceção: o datacenter não tem security group para referenciar |
| `sg-app` | 8443 | `sg-entrada` e `sg-interno` |
| `sg-banco` | 5432 | `sg-app` |
| `sg-endpoints` | 443 | `sg-app` |

| NACL da sub-rede de dados | Regra |
|:---|:---|
| Entrada | Permitir 5432 de `10.80.4.0/23` e, se a réplica entre zonas passar pela sub-rede, da outra sub-rede de dados; negar o resto |
| Saída | Permitir 1024–65535 para `10.80.4.0/23` (retorno); negar o resto |

O **security group** age na interface do recurso, guarda estado (a resposta volta sem regra), só permite, e aceita **outro security group** como origem: a regra acompanha o recurso, sem depender de IP. A **NACL** age na fronteira da sub-rede, não guarda estado — por isso as portas de retorno — e **pode negar**. Não filtra o tráfego dentro da mesma sub-rede. Uso: security group para a regra de negócio; NACL como segunda barreira, com poucas regras, para o caso de um security group ser aberto por engano.

**(c) Endpoints.** Gateway para o S3 — entra na tabela de rotas, sem security group. Interface para chaves, segredos, registros e tokens temporários. A **política padrão do endpoint permite tudo**; sem política, o caminho privado também serviria para levar dados a um bucket de terceiros:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SomenteTelemetria",
      "Effect": "Allow",
      "Principal": "*",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:ListBucket"],
      "Resource": [
        "arn:aws:s3:::exemplo-telemetria",
        "arn:aws:s3:::exemplo-telemetria/*"
      ],
      "Condition": {
        "StringEquals": { "aws:ResourceOrgID": "o-exemplo1234" }
      }
    }
  ]
}
```

A política do endpoint não concede acesso: o papel da aplicação ainda precisa da permissão. Do lado do bucket, acesso público bloqueado. O endpoint de gateway não atende o datacenter; se o TMS precisar ler o S3, será por endpoint de interface.

**(d) Conexão.** Duas conexões VPN, em equipamentos diferentes no datacenter, até o Transit Gateway da conta de rede. O datacenter anuncia só as redes do TMS, do DNS e da administração; a AWS anuncia só `10.80.0.0/20`.

**(e) Testes**, com um acesso permitido como controle positivo:

| Teste | Resultado esperado |
|:---|:---|
| Da sub-rede pública, abrir a porta 5432 do banco | Negado, com registro no Flow Log |
| De um servidor do datacenter que não é do TMS, chamar a API interna | Negado |
| Da aplicação, gravar em um bucket de outra conta pelo endpoint | Negado pela política |
| Da internet, acessar o banco e o bucket | Sem rota e negado |

**(f) Corte em 30 minutos.** Construir em paralelo, na conta nova; replicar o banco continuamente e copiar a telemetria antes; baixar o TTL do DNS dias antes; ensaiar duas vezes. No dia: parar a gravação, esperar a réplica zerar, trocar o nome, testar. **Ponto de decisão aos 15 minutos**; sem sucesso, volta-se ao ambiente antigo, que fica intacto. As posições recebidas durante o corte ficam em fila e são reprocessadas. Não fazer em novembro nem em dezembro.

**Alternativas aceitáveis.** Bloco e tamanhos diferentes; VPC compartilhada pela conta de rede; serviço gerenciado de ingestão para os veículos; Direct Connect, se o volume justificar o custo; sem inspeção central no primeiro momento, com saída restrita e prazo.

**Erros comuns.** "Só fechar a porta do banco", que deixa tudo em sub-rede pública; trocar `10.0.0.0/8` por outra faixa larga; esquecer o retorno na NACL; achar que o endpoint dispensa política; testar só o que deve funcionar.

**Riscos residuais.** A entrada dos veículos continua na internet — mitigada por WAF, limite de taxa e autenticação por dispositivo; a VPN depende da internet. Dono: líder da Rastro.

**O que mudaria a decisão.** Rastreadores que só falam com IP fixo, o que exigiria manter o endereço; tempo de réplica maior do que o corte; volume que levasse a Direct Connect.

## Tarefa 4 — Identidade e fim das chaves

**(a) De → para.**

| Ordem | Credencial | Substituto | Escopo | Retirada |
|:---|:---|:---|:---|:---|
| 1 | Chave dos notebooks da consultoria | Identidade própria do consultor, com MFA; conta de serviço só anexada ao processamento | Leitura de um conjunto de dados | 10 dias |
| 2 | Chave do pipeline, `AdministratorAccess` | Federação OIDC do GitHub com papel por ambiente | Publicar o rastreamento, sem IAM | 30 dias |
| 3 | Segredo do portal → notas fiscais | Identidade gerenciada | Leitura no contêiner de armazenamento das notas | 45 dias |
| 4 | Chave fixa do portal → API | O token da identidade gerenciada é trocado por credencial temporária da AWS | Invocar só a API de consulta | 90 dias |
| 5 | 17 usuários IAM | Identity Center com SAML e SCIM do Entra ID | Conjuntos de permissões por função, com sessão curta | 120 dias |

Cada chave é **desativada** por sete dias antes de ser excluída: se algo parar, reativa-se enquanto se corrige. O uso recente de cada uma é conferido antes.

**(b) Confiança do papel do pipeline.**

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::111122223333:oidc-provider/token.actions.githubusercontent.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
          "token.actions.githubusercontent.com:sub": "repo:exemplo-org/rastreamento:environment:producao"
        }
      }
    }
  ]
}
```

O **emissor** é o provedor cadastrado; a **audiência** impede usar um token feito para outro serviço; o **assunto** prende o papel a um repositório e a um ambiente — no formato que o repositório de fato emite, porque os criados no GitHub depois de 15 de julho de 2026 usam, por padrão, um formato com identificadores imutáveis (Módulo 9 — Aula 03). A federação elimina a chave, **não** o ataque do exercício: quem altera o workflow ainda publica. Por isso o ambiente `producao` exige aprovação de outra pessoa, e mudanças no workflow passam por revisão obrigatória.

Para o portal, a mesma lógica: a AWS confia no emissor do locatário do Entra ID, com a audiência da API e o assunto igual ao identificador da identidade gerenciada do portal.

**(c) Conta de serviço da prova de conceito.** Uma conta dedicada, **anexada** ao processamento, sem chave. **Quem pode agir como ela:** um grupo com duas pessoas, com o papel de gerar tokens concedido **na própria conta de serviço**, não no projeto — no projeto, valeria para todas. **Limites:** papel de leitura no conjunto de dados (*permissão*); *negação* de criação de chaves para todos, junto com a restrição organizacional que a desabilita; e *principal access boundary* que torna a conta elegível só ao projeto da prova, mesmo que alguém lhe dê um papel em outro lugar.

**(d) SCP contra a volta das chaves.**

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SemCredencialDeLongaDuracao",
      "Effect": "Deny",
      "Action": [
        "iam:CreateUser",
        "iam:CreateAccessKey",
        "iam:CreateLoginProfile"
      ],
      "Resource": "*",
      "Condition": {
        "ArnNotLike": {
          "aws:PrincipalArn": "arn:aws:iam::*:role/plataforma-seguranca-admin"
        }
      }
    }
  ]
}
```

**Teste:** em uma OU de não produção, um papel com `iam:CreateAccessKey` tenta criar a chave e recebe negação explícita; o pipeline continua a publicar. Só depois, produção. **Limites:** não apaga as chaves que existem — a retirada é a tabela acima; não alcança a conta de gerenciamento, que fica sem workloads; não concede nada; e a exceção precisa de alerta a cada uso.

**(e) Emergência.** Um usuário em conta dedicada a isso, fora das contas de workload, com senha guardada em dois envelopes e chave física de MFA, **sem chave de acesso**. Assume um papel de recuperação nas outras contas. Alerta ao SOC e ao gerente de plataforma a cada uso; teste semestral com o Entra ID considerado fora. É uma exceção registrada à regra dos seis meses.

**Alternativas aceitáveis.** A API validar diretamente o token do Entra ID (emissor, audiência e assunto), sem credencial da AWS; confiança por ramo em vez de por ambiente, com proteção do ramo; IAM Roles Anywhere para cargas do datacenter; *permissions boundary* no papel do pipeline, além da SCP.

**Erros comuns.** Guardar a chave em um cofre e chamar isso de eliminação; `repo:exemplo-org/*` na confiança; conceder a geração de tokens no projeto inteiro; aplicar a SCP em produção antes de retirar dependências; esquecer o acesso emergencial.

**Riscos residuais.** O Entra ID passa a ser dependência de tudo, e quem aprova no GitHub passa a ter poder de produção. Donos: gerente de plataforma e líder da Rastro.

**O que mudaria a decisão.** Um sistema sem suporte a federação — caso em que a chave fica em cofre, com rotação curta, escopo mínimo e data de fim.

## Tarefa 5 — Chaves, segredos e certificados

**(a) Cifragem envelope.** Cifra-se o dado com uma **chave de dados** e cifra-se a chave de dados com uma **chave principal**, que não sai do serviço de chaves. Na exportação da telemetria:

1. O processo pede ao KMS uma chave de dados e recebe duas cópias: em claro e cifrada.
2. Cifra o arquivo com a cópia em claro, **só em memória**.
3. Descarta a cópia em claro.
4. Grava a cópia **cifrada** junto do arquivo.
5. Quem precisar ler pede ao KMS que decifre a chave; só consegue com permissão na chave principal, e o uso fica registrado.

Guardar a chave de dados **cifrada** com o dado é correto: sozinha, não abre nada. O erro atual é gravar a cópia **em claro**. As chaves já gravadas são tratadas como expostas: os arquivos são recifrados com chaves novas.

O **backup do TMS** é outro problema: não há envelope. Há uma chave só, ao lado do que ela protege, e quem copia a pasta leva os dois. A correção é de **custódia**: chave no cofre corporativo, administrada por quem não opera o backup, com cópia de recuperação em outro local — sem a chave, o backup também se perde — e restauração testada.

**(b) Inventário.**

| Item | Tipo | Ambiente | Dono | Protege | Quem consome | Vencimento ou rotação |
|:---|:---|:---|:---|:---|:---|:---|
| Certificado TMS–terminal portuário | Certificado | Datacenter | Diretora de operações | Integração de embarques | TMS | Venceu em agosto; renovação automática |
| Demais certificados internos (139) | Certificado | Datacenter | **Lacuna — 30 dias** | Serviços internos | A descobrir | A descobrir |
| Chave do backup do TMS | Chave simétrica | Datacenter | Gerente de plataforma | Cópias do TMS | Sistema de backup | Trocar já; anual |
| Chave principal da telemetria | Chave gerenciada pelo cliente | AWS | Líder da Rastro | 40 TB de posições | Exportação e leitura | Rotação anual |
| Chaves de dados da exportação | Chave de dados | AWS | Líder da Rastro | Cada arquivo | Exportação | Por arquivo; recifrar as expostas |
| Chave do pipeline | Credencial, não criptográfica | GitHub → AWS | Líder da Rastro | Toda a conta | Pipeline | Eliminar em 30 dias |
| Nove chaves IAM | Credencial | AWS | Cada pessoa, pelo líder da Rastro | Acesso à conta | Pessoas e scripts | Eliminar em 120 dias |
| Segredo do portal | Segredo de aplicação | Azure | Gerente de plataforma | Notas fiscais | Portal | Eliminar em 45 dias |
| Chave de conta de serviço | Credencial | Google Cloud | Diretor comercial | Cópia da telemetria | Notebooks | Revogar em 10 dias |
| Certificado público do portal | Certificado | Azure | Gerente de plataforma | Portal do cliente | Clientes | **Lacuna:** confirmar a data; renovação automática |

**(c) Política única.**

| Regra | Datacenter | Azure | AWS |
|:---|:---|:---|:---|
| 1. Toda chave, segredo e certificado tem dono e vencimento | Inventário único | Inventário único | Inventário único |
| 2. Chave em claro não é gravada em disco | Cofre corporativo | Key Vault | KMS |
| 3. Quem administra a chave não a usa | Papéis separados no cofre | RBAC separado | Política de chave |
| 4. Primeiro eliminar a credencial; se não der, cofre e rotação | Contas de serviço gerenciadas pelo AD | Identidade gerenciada | Papéis e federação |
| 5. Certificado se renova sozinho | PKI interna com emissão automática | Renovação integrada ao Key Vault | Serviço de certificados do provedor |
| 6. Todo uso de chave de dados sensíveis é registrado | Registro do cofre no SIEM | Diagnóstico no SIEM | Trilha no SIEM |

A política é uma; o mecanismo é de cada ambiente. Chave externa ao provedor fica fora: ninguém a exige, e ela acrescentaria uma dependência capaz de parar o rastreamento.

**(d) Os 140 certificados.** Semana 1: varredura para saber o que está em uso, e alertas a 60, 30 e 7 dias. Trinta dias: dono para cada um; o que não tiver dono nem uso entra em lista de desativação. Noventa dias: renovação automática, começando pela integração portuária e pelas que param embarques. A redução da validade máxima até **47 dias, em 2029**, vale para certificados TLS **públicos**; os internos não são obrigados a segui-la, mas o mesmo processo serve aos dois.

**Alternativas aceitáveis.** Cifragem feita pelo próprio S3 com chave gerenciada pelo cliente, que dispensa o código de exportação; inventário em ferramenta de CMDB já existente; validade interna de um ano no início.

**Erros comuns.** Dizer que a chave de dados cifrada não pode ficar com o dado; apagar a chave antiga antes de recifrar; inventariar só certificados; contratar gerenciador externo sem requisito; aplicar os 47 dias aos internos como obrigação.

**Riscos residuais.** Cópias antigas da telemetria continuam legíveis para quem tiver guardado a chave exposta; certificados em equipamentos dos centros de distribuição podem não aparecer na varredura. Donos: líder da Rastro e gerente de plataforma.

**O que mudaria a decisão.** Contrato que exija chave fora do provedor; exigência de módulo de hardware dedicado.

## Tarefa 6 — DNS híbrido

**(a) Diagnóstico.**

| Sintoma | Causa provável | Teste que confirma | O que ele descarta | Correção |
|:---|:---|:---|:---|:---|
| S1 — endereço público para o armazenamento | O DNS corporativo encaminha só `azure.cabobranco.example`; a zona privada do serviço não é consultada | Do integrador, consultar o nome pelo DNS corporativo e, depois, direto no endpoint de entrada do Azure: só o segundo devolve o endereço privado | Firewall: o erro está no nome, antes da conexão | Encaminhar o domínio do serviço (`blob.core.windows.net`) ao endpoint de entrada |
| S2 — resolve em uma VNet e não em outra | Conjunto de regras de encaminhamento não vinculado à segunda VNet; a ligação ao hub não o transmite | Na segunda VNet, consultar o DNS corporativo diretamente: responde | Rota e firewall, que falhariam também na consulta direta | Vincular o conjunto de regras; vínculo obrigatório no modelo de VNet |
| S3 — AWS sem resposta | Os endpoints recriados têm endereços novos, que o firewall do datacenter bloqueia | Registro de bloqueio com as origens novas, na porta 53 | Regra ausente no resolvedor, que daria "nome inexistente", não silêncio | Liberar as sub-redes dos endpoints, não os endereços; conferir a rota de volta |
| S4 — dois endereços para a API | Nome definido em dois lugares: no DNS corporativo e em uma zona privada `api.cabobranco.example` criada na AWS, mais específica do que a regra de encaminhamento | Comparar o servidor autoritativo de cada resposta | Cache antigo, que sumiria ao fim do TTL | Um dono: `api.aws.cabobranco.example`; retirar a zona duplicada e redirecionar os clientes |

**(b) Namespaces.**

| Nome | Dono | Quem encaminha para ele |
|:---|:---|:---|
| `cabobranco.example` | DNS corporativo (plataforma) | Azure e AWS |
| `azure.cabobranco.example` | Zonas privadas do Azure (plataforma) | Datacenter e AWS |
| `aws.cabobranco.example` | Zonas privadas da conta de rede (plataforma, com a Rastro) | Datacenter e Azure |
| Domínios de serviço com endpoint privado | Zonas privadas da nuvem onde está o endpoint | Datacenter, um a um |

**(c) Controle e detecção.** **Controle:** só atravessam a fronteira os domínios encaminhados; nas sub-redes do rastreamento, o resolvedor usa **lista de permitidos**. O limite: quem usa IP direto ou DNS cifrado não passa pelo resolvedor — por isso a saída também é filtrada no firewall.

| Detecção | Fontes | Sinal |
|:---|:---|:---|
| Túnel ou exfiltração por DNS | Registros de consultas do datacenter, do Azure **e da AWS**; inventário | Um ativo com muitos subdomínios longos e únicos do mesmo domínio, acima do seu padrão |
| Armazenamento ou nuvem não aprovados | Os mesmos registros e a lista de destinos aprovados | Servidor de produção que consulta, pela primeira vez, domínio de armazenamento externo — como teria ocorrido na cópia da telemetria |

**(d) Teste de implantação.** Uma matriz nome × origem, executada do datacenter, de cada VNet e da VPC: compara o endereço obtido com o esperado e falha se um nome privado devolver endereço público. Roda em toda mudança de endpoint, zona ou regra.

**Alternativas aceitáveis.** Resolução direta entre Azure e AWS, sem passar pelo datacenter, com cuidado para não criar ciclo; para S2, servidores DNS personalizados na VNet como causa, se o teste a separar da principal.

**Erros comuns.** Resolver S1 reabrindo o acesso público; corrigir com arquivo de hosts; encaminhar ao Azure só a zona `privatelink`, quando o recomendado é encaminhar o domínio público do serviço; liberar os endereços novos um a um e repetir S3 na próxima troca.

**Riscos residuais.** O DNS corporativo continua a ser o ponto de encontro: se ele cai, a resolução entre ambientes cai junto. Encaminhar `blob.core.windows.net` faz **todo** armazenamento do Azure depender do endpoint de entrada. Dono: gerente de plataforma.

**O que mudaria a decisão.** A saída do datacenter, em 30 meses, que pede levar a autoridade de `cabobranco.example` para a nuvem.

## Tarefa 7 — Governança de servidores e revisão de workloads

**(a) Azure Arc nos 60 servidores.** Cada servidor passa a ser um recurso no Azure Resource Manager: entra no inventário, recebe as mesmas políticas, RBAC e etiquetas, e aparece no mesmo relatório de conformidade.

| Política | Efeito | Por quê |
|:---|:---|:---|
| Baseline de sistema operacional, Windows e Linux | `auditIfNotExists` | Mede sem tocar no WMS; a correção segue a janela de cada sistema |
| Agente de monitoração presente | `deployIfNotExists`, depois de um mês em auditoria | Instala o que falta, quando já se sabe onde |
| Etiquetas de dono e criticidade | `modify` | Corrige metadado; não muda o servidor |

**Ordem:** cinco servidores de teste; TMS; por fim, WMS, fora do pico, com volta ensaiada. Nada em novembro e dezembro.

**Quem administra.** Quem pode instalar extensões ou executar comandos pelo Arc **manda no servidor**. Esses papéis são privilegiados: ativação temporária com aprovação, e lista de extensões permitidas no agente. Os controladores de domínio ficam fora desta fase; se entrarem, o acesso ao Arc deles vale como acesso ao domínio.

**O que o Arc não resolve.** Não segmenta rede, não faz backup, não corrige sistema sem suporte e não melhora o MTD. Exige saída de rede para o Azure.

**(b) Portal do cliente.**

| Item | Situação | Lacuna e ação | Evidência |
|:---|:---|:---|:---|
| SE:01 — baseline | Landing zone com políticas | Aplicar a iniciativa de segurança à assinatura do portal | Relatório de conformidade |
| SE:04 — segmentação | Workload em Online, separado de Corp | Nenhuma no nível da assinatura; registrar os fluxos até a AWS | Diagrama de fluxos |
| SE:05 — identidade | Segredo de aplicação para ler notas | Identidade gerenciada | Lista de segredos da aplicação, vazia |
| SE:06 — rede | Banco com acesso público e lista de IPs | Endpoint privado e acesso público desabilitado | Conexão externa recusada |
| SE:09 — segredos | Segredo na configuração; chave fixa da API | Eliminar os dois (Tarefa 4) | Varredura do repositório e da configuração |
| SE:10 — monitoração | WAF e diagnóstico no SIEM | Alerta para leitura anormal de notas | Alerta gerado em teste |
| SE:12 — incidentes | Sem runbook | Escrever e exercitar, com o SOC | Ata do exercício |

SE:02, SE:03, SE:07, SE:08 e SE:11 ficam como **lacuna de informação**: o cenário não traz fatos.

**(c) Endurecer ou reconstruir?**

| Princípio | Endurecer a conta atual | Reconstruir em contas novas |
|:---|:---|:---|
| Base de identidade forte | Convive com usuários e chaves até o fim | Nasce só com federação |
| Rastreabilidade | Trilha refeita em conta com histórico duvidoso | Trilha da organização desde o primeiro dia |
| Segurança em todas as camadas | Trocar sub-redes com o sistema no ar | Camadas prontas antes do corte |
| Automatizar | Parte manual, difícil de reproduzir | Tudo em código |
| Proteger dados | Recifrar e limpar no lugar | Copiar já sem a chave exposta |
| Manter pessoas longe dos dados | Acessos herdados a rever um a um | Acesso concedido do zero |
| Preparar-se para eventos | Não se sabe o que mais foi alterado no exercício | Ambiente conhecido; o antigo vira evidência |

**Recomendação:** reconstruir. Perde-se prazo e paga-se por dois ambientes durante a transição; em troca, o corte é um só e tem volta. Até lá, a conta atual entra na organização e recebe as contenções: banco fechado para a internet e para `10.0.0.0/8`, trilha protegida e chave do pipeline retirada.

**Alternativas aceitáveis.** Ferramenta de configuração já dominada pela equipe no lugar do Arc, se gerar a mesma evidência; endurecer no lugar, se o estudante mostrar como cumpre o corte de 30 minutos e trata o passado da conta.

**Erros comuns.** Começar com `deny` ou correção automática no WMS; tratar o Arc como inventário sem risco; preencher a checklist sem evidência; citar os sete princípios em lista, sem comparar.

**Riscos residuais.** Baselines diferentes até o fim da onda do WMS; dependência do agente e da saída para o Azure. Donos: gerente de plataforma e diretora de operações.

**O que mudaria a decisão.** Antecipação da saída do datacenter, que reduziria o valor do Arc; prova de que a conta da Rastro é pequena o bastante para ser refeita no lugar.

## Tarefa 8 — Detecção, evidências e conselho

**(a) Correlações.** Técnicas conferidas no ATT&CK v20. A chave comum é a **pessoa**: conta do Entra ID, usuário do GitHub ligado a ela e nome da sessão na AWS.

| Correlação | Fontes | Janela | Técnica | Primeira ação do analista |
|:---|:---|:---|:---|:---|
| Entrada de risco ou de país novo → alteração de workflow pela mesma pessoa | Entra ID; auditoria do GitHub | 2 horas | T1078.004 — Cloud Accounts | Revogar as sessões e suspender o ambiente de produção no GitHub |
| Sessão do pipeline → tentativa de criar usuário ou chave, **permitida ou negada** | GitHub; trilha da AWS | 1 hora | T1098.001 — Additional Cloud Credentials | Desativar a chave, se criada, e isolar o papel |
| Identidade nova ou rara → leitura de telemetria muito acima do padrão | Trilha e eventos de dados do S3; inventário | 24 horas | T1530 — Data from Cloud Storage | Bloquear a identidade e preservar os registros |

**(b) Fontes e custódia.** Faltam: trilha da organização AWS, eventos de dados do bucket da telemetria, GuardDuty e Security Hub, auditoria do GitHub, registros de consultas DNS e, enquanto existir, os registros e o Security Command Center do Google Cloud. A **conta de segurança** é administradora delegada dos serviços de detecção da AWS. Os registros ficam em **conta de logs separada**, imutáveis, por 12 meses: o time da Rastro lê os seus, mas não altera. Fonte que para de enviar gera alerta.

**(c) Cobertura do exercício.**

| Passo | Antes | Depois |
|:---|:---|:---|
| Phishing da credencial | Sem fonte | Sem detecção direta; MFA resistente a phishing reduz o efeito |
| Entrada a partir de outro país | Fonte existia, sem regra | Detectado |
| Alteração do workflow | Sem fonte | Detectado |
| Criação de chave na AWS | Sem fonte | Impedido pela SCP e detectado |
| Leitura de 300 GB | Sem fonte | Detectado |
| **Passos detectados** | **0 de 5** | **4 de 5** |

O "depois" é o resultado **esperado** do desenho. Só vira fato quando o exercício for repetido.

**(d) Testes de efetividade.**

| Controle | Teste | Critério de aceite |
|:---|:---|:---|
| SCP contra chaves | O papel do pipeline tenta criar uma chave | Negado, e alerta no SIEM em até 15 minutos |
| Registros imutáveis | O administrador da conta do rastreamento tenta apagar um registro | Negado, com o evento gravado |
| Segmentação do banco | Conexão à porta 5432 a partir do datacenter e da sub-rede pública | Negada nos dois casos; a aplicação continua a conectar |

**(e) Três iniciativas e residuais.** A contenção do Google Cloud e da conta atual da AWS é ação imediata, não iniciativa.

| Iniciativa | Meses | Critério de saída |
|:---|:---|:---|
| 1. Identidade sem chaves | 1 a 6 | Nenhuma credencial de longa duração em produção, salvo a exceção emergencial registrada |
| 2. Fundação AWS e rastreamento novo | 2 a 9 | Corte em até 30 minutos, fora de novembro e dezembro; conta antiga sem workload |
| 3. Visibilidade e evidência — registros, DNS, certificados e Arc | 3 a 12 | Exercício repetido com quatro de cinco passos detectados; relatório anual aceito pelos dois clientes |

A contratação autorizada vai para AWS: hoje são duas pessoas.

| Risco residual | Nível | Dono |
|:---|:---|:---|
| Telemetria copiada antes da contenção, por consultores ou no período da chave exposta | Médio | Encarregado de dados |
| Entra ID como dependência única de acesso | Médio | Gerente de plataforma |
| Previsão pior do que os 11% atuais | Baixo | Diretor comercial |
| Centros de distribuição não avaliados | Desconhecido — avaliar em seis meses | Diretora de operações |

**Resumo executivo (até 200 palavras):**

> Há quatro meses, uma equipe contratada entrou com a senha de um desenvolvedor, chegou aos dados de localização dos nossos veículos e copiou parte deles. Levamos seis dias para saber, e só porque ela nos contou. Hoje o resultado seria o mesmo: não enxergamos o que acontece na nuvem que veio com a Rastro.
>
> Propomos três frentes em doze meses: trocar chaves fixas por acessos temporários; reconstruir o rastreamento em ambiente protegido, com parada de até 30 minutos; e reunir os registros em um lugar só, com a prova anual que dois clientes exigem.
>
> Não recomendamos uma terceira nuvem corporativa. A previsão de demanda é boa e deve continuar, mas ao lado dos dados que já temos, se um teste de 45 dias confirmar a qualidade. Nesse período, o projeto atual fica sob nosso controle e sem dados que identifiquem motoristas.
>
> Continuaremos expostos a senhas roubadas e dependentes de um único sistema de acesso; os dois riscos têm dono e teste marcado.
>
> **Decisões pedidas:** aprovar as três frentes e a contratação para AWS; recusar a terceira nuvem, com o teste; e autorizar a repetição do exercício em doze meses.

**Alternativas aceitáveis.** Outras correlações para a mesma sequência, se usarem a identidade; Google Cloud mantido com escopo limitado, se for essa a decisão da Tarefa 2 — nesse caso, com os seus registros no SIEM de forma permanente; ordem diferente das iniciativas, com a identidade no início.

**Erros comuns.** Correlacionar só por IP; guardar os registros na conta da Rastro; declarar cobertura de 100%; chamar de testado o que foi só desenhado; resumo com siglas e sem pedido.

**Riscos residuais.** Os da tabela acima. O SOC terceirizado só responde bem às regras que conhece: cada uma precisa de runbook.

**O que mudaria a decisão.** Um incidente real na AWS antes do corte, que anteciparia a iniciativa 2; a perda de um dos contratos que exigem evidência, que reduziria o prazo de retenção, não a necessidade de registros.

## To-Be de referência

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/as-n3-to-be.mmd"
```

<figcaption>Figura 1 — To-Be de referência da Cabo Branco Logística, com a decisão B da Tarefa 2.</figcaption>
</figure>

## Orientações de correção

- **Corrija pelos critérios, não pela semelhança com o gabarito.** Nomes, faixas de endereço, prazos e pesos diferentes valem o mesmo se forem coerentes com o cenário.
- **A decisão da Tarefa 2 não tem resposta única.** Aceitar, limitar ou rejeitar o Google Cloud pode chegar a *Excelente*. Aceitar como terceira nuvem corporativa exige mostrar como cumprir o filtro da governança com a equipe que existe; sem isso, fica no máximo em *Adequado*.
- **Coerência entre tarefas.** Quem decide por C na Tarefa 2 precisa levar o Google Cloud às Tarefas 4, 5 e 8. A incoerência desconta na tarefa em que aparece, uma vez só.
- **Erro crítico** torna a tarefa *Insuficiente*. Antes de aplicá-lo, confirme que está no desenho proposto, e não na descrição do estado atual ou em transição com prazo e contenção. Explique ao estudante qual foi e como corrigi-lo.
- **Sintaxe não é o objetivo.** Na Tarefa 4, uma política descrita campo a campo, sem JSON válido, pode ser *Excelente*. Um JSON válido com curinga amplo no assunto é erro crítico.
- **Autocorreção:** peça a outra pessoa que leia a Tarefa 2 e o resumo executivo. São as partes em que é mais fácil concordar consigo mesmo.
- Esta avaliação mede o que foi escrito. Ela não comprova, sozinha, capacidade de operar esses ambientes nem substitui a prática em laboratório.
