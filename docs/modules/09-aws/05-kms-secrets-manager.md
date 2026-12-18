---
id: M09-L05
title: "Aula 05 — Dados e segredos: AWS KMS e Secrets Manager"
public_title: "Módulo 9 — Aula 05 — Dados e segredos: AWS KMS e Secrets Manager"
description: Proteção de dados e segredos na AWS — tipos de chave KMS, políticas de chave como controle principal, cifragem envelope com chaves de dados, separação entre quem administra e quem usa chaves, segredos obtidos em tempo de execução e rotacionados pelo Secrets Manager, e o perímetro de dados como camada adicional.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L03, M09-L04]
objectives:
  - Escolher entre chaves gerenciadas pelo cliente, gerenciadas pela AWS e de propriedade da AWS.
  - Escrever uma política de chave que separe administração e uso, entendendo sua relação com as políticas IAM.
  - Explicar a cifragem envelope e onde guardar a chave de dados cifrada.
  - Eliminar credenciais embutidas usando Secrets Manager com rotação.
minutes: 60
sources: [AWS-KMS, AWS-SECRETS-MANAGER, AWS-DATA-PERIMETER, AWS-WA-SECURITY-DESIGN, AWS-ORG-RCP, AWS-IAM-DISABLE-TEMP-PERMS, NIST-SP800-53, CIS-CONTROLS-V8-1, AWS-S3-SSE-KMS, AWS-S3-BUCKET-KEY, AWS-KMS-CONSISTENCY, AWS-KMS-DISABLE, AWS-RDS-ENCRYPTION]
further_reading: [AWS-MACIE, NIST-SP800-57-PT1-R5]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 05 — Dados e segredos: AWS KMS e Secrets Manager { #dados-e-segredos-aws-kms-e-secrets-manager }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">60 min · ID técnico: M09-L05</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Cifrar dados na AWS é fácil — muitos serviços cifram por padrão. A decisão de arquitetura está em **quem controla a chave**: quem pode usá-la, quem pode administrá-la, quem pode desabilitá-la e onde isso é registrado. O **AWS KMS** concentra essas decisões na **política de chave**, sem a qual nenhuma política IAM dá acesso à chave. A **cifragem envelope** permite cifrar volumes grandes sem enviar dados ao KMS. E o **Secrets Manager** tira senhas e tokens do código, entregando-os em tempo de execução e rotacionando-os. Juntos, implementam dois princípios do pilar de segurança: proteger dados em trânsito e em repouso e manter pessoas longe dos dados.

**Pré-requisitos:** [IAM e IAM Identity Center](03-iam-identity-center.md) e [Rede na AWS](04-vpc-network-security.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher entre chaves gerenciadas pelo cliente, gerenciadas pela AWS e de propriedade da AWS.
- Escrever uma política de chave que separe administração e uso, entendendo sua relação com as políticas IAM.
- Explicar a cifragem envelope e onde guardar a chave de dados cifrada.
- Eliminar credenciais embutidas usando Secrets Manager com rotação.

## Conceito

### Chaves KMS

As chaves do AWS KMS são protegidas por módulos de hardware validados pelo **FIPS 140-3 nível 3** e, segundo a documentação, **nunca saem do KMS sem estar cifradas**; para usar uma chave, chama-se o KMS. Há três tipos, que diferem em controle e visibilidade:

| Tipo | Quem controla a política | Rotação | Quando usar |
|:---|:---|:---|:---|
| **Gerenciada pelo cliente** | O cliente (política exclusiva) | Opcional, configurável | Dados classificados, separação de funções, acesso entre contas, possibilidade de desabilitar |
| **Gerenciada pela AWS** | A AWS, em nome do cliente, para um serviço | Anual, automática | Cifragem padrão sem requisitos de controle |
| **De propriedade da AWS** | A AWS, fora da conta do cliente | Pela AWS | Cifragem transparente de serviços; sem visibilidade de uso |

### A política de chave manda

A documentação do KMS é explícita:

- A **política de chave** é a forma **principal** de controlar acesso a uma chave KMS, e **toda chave tem exatamente uma**.
- **Nenhum principal** — nem o root da conta, nem quem criou a chave — tem permissão sobre uma chave sem que ela seja explicitamente concedida, e não negada, em política de chave, política IAM ou *grant*.
- **Políticas IAM sozinhas não bastam:** sem permissão na política de chave, políticas IAM que permitem acesso **não têm efeito**. A política de chave padrão inclui uma declaração que **habilita** as políticas IAM da conta.
- Políticas de chave são **regionais**.

Isso tem duas consequências arquiteturais:

- **Com a declaração que habilita IAM** (o padrão), qualquer papel da conta cuja política IAM conceda `kms:Decrypt` na chave consegue usá-la. A separação de funções passa a depender também das políticas IAM da conta — uma política ampla anula a política de chave mais cuidadosa.
- **Sem essa declaração**, o controle se concentra na própria política de chave — útil para chaves muito sensíveis, mas arriscado, porque um erro pode tornar a chave inutilizável.

E um limite que a própria documentação registra: **administradores da chave** não têm permissão de uso, mas, como podem alterar a política de chave (e criar *grants*, quando a política lhes dá essa permissão), **podem conceder a si mesmos ou a outros permissões que a política não previa**. A separação entre administrar e usar é, portanto, preventiva contra o uso casual e **detectiva** contra o administrador mal-intencionado: toda alteração de política de chave e todo *grant* precisam gerar alerta para alguém fora do grupo de administradores.

### Cifragem envelope

**Cifragem envelope** é cifrar os dados com uma **chave de dados** e cifrar a chave de dados com outra chave. No KMS, a chamada `GenerateDataKey` devolve uma **cópia em claro** e uma **cópia cifrada** da chave de dados. A aplicação usa a cópia em claro para cifrar localmente, **apaga-a da memória** e guarda a cópia cifrada **junto com os dados**. Para decifrar, envia a cópia cifrada ao KMS, que a decifra se a política permitir. Vantagens: os dados não trafegam até o KMS; rotacionar a chave do KMS não exige recifrar nada, porque o KMS retém o material anterior e só as chaves de dados novas usam o material novo; e cada uso fica registrado no CloudTrail.

### Secrets Manager

O **AWS Secrets Manager** substitui credenciais embutidas no código por uma **chamada em tempo de execução**. Os segredos são cifrados com KMS e podem ser **rotacionados**: a maioria dos segredos gerenciados usa **rotação gerenciada**, sem função Lambda; segredos de parceiros usam rotação externa gerenciada; os demais, rotação por **função Lambda** que atualiza o segredo e o serviço.

## Fundamentos técnicos

### O fluxo em tempo de execução

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l05-envelope.mmd"
```

<figcaption>Figura 1 — A aplicação obtém a credencial do banco no Secrets Manager, que usa a chave KMS do cliente; para arquivos grandes, pede uma chave de dados ao KMS e cifra localmente. Todas as chamadas são registradas pelo CloudTrail.</figcaption>
</figure>

### Separação de funções na política de chave

Uma política de chave para os dados do ambiente de cartão, separando administradores da chave (que não usam a chave) de usuários (que não a administram):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "HabilitarPoliticasIAMDaConta",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:root" },
      "Action": "kms:*",
      "Resource": "*"
    },
    {
      "Sid": "AdministradoresDaChaveSemUso",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/kms-administradores" },
      "Action": [
        "kms:Describe*", "kms:List*", "kms:Get*", "kms:Put*",
        "kms:Enable*", "kms:Disable*", "kms:Update*", "kms:TagResource",
        "kms:ScheduleKeyDeletion", "kms:CancelKeyDeletion"
      ],
      "Resource": "*"
    },
    {
      "Sid": "UsoPelaAplicacao",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/pagamentos-app" },
      "Action": ["kms:Encrypt", "kms:Decrypt", "kms:GenerateDataKey*"],
      "Resource": "*"
    }
  ]
}
```

O exemplo mantém a declaração que habilita IAM (padrão) — por isso a separação vale só se nenhuma política IAM da conta conceder uso amplo da chave. Os administradores não recebem `kms:CreateGrant`, mas `kms:Put*` inclui `kms:PutKeyPolicy`: o alerta sobre mudanças de política é parte do controle, não um acessório. Em chaves de máxima sensibilidade, a equipe pode remover a declaração que habilita IAM e listar todos os principais na própria política — trocando flexibilidade por controle concentrado, com teste cuidadoso antes.

### O que a chave controla, e quando

A política de chave decide quem usa a chave **quando o KMS é chamado**. Quem é conferido nessa chamada, e com que frequência, depende do serviço:

| Ponto | Amazon S3 com SSE-KMS | Amazon RDS |
|:---|:---|:---|
| **Autorização de leitura** | Duas permissões de quem baixa: no objeto (IAM e política do bucket) e na chave (`kms:Decrypt`) | Quem entra no banco com um usuário válido lê. O RDS decifra de forma transparente, sem pedir nada ao leitor na chave |
| **Política da chave** | É uma camada sobre o leitor | Vale para o uso da chave pelo serviço. Retirar a permissão de uma pessoa na chave não afeta um banco em execução |
| **S3 Bucket Key** | Com ela, o S3 guarda por tempo limitado uma chave do bucket. Os pedidos que a reaproveitam **não chamam o KMS nem conferem a política da chave**, e os eventos do CloudTrail trazem o bucket, e não o objeto | Não se aplica |
| **Chave desativada** | O objeto deixa de ser lido quando a chave volta a ser necessária | A instância para. Com backups ativos, pode ser recuperada por sete dias; **com réplica de leitura, vai direto a um estado do qual só sai por restauração** |

**Nenhuma revogação pela chave é instantânea:**

- **Propagação:** uma mudança no KMS costuma valer em poucos segundos, mas pode levar alguns minutos.
- **Chave de dados já entregue:** o que foi aberto com ela continua aberto até a chave do KMS ser necessária de novo.
- **Bucket Key:** a AWS não informa por quanto tempo ela fica guardada. Meça.
- **Impacto:** desativar a chave atinge tudo o que ela protege, inclusive os seus próprios sistemas. Restaurar o banco também exige reativar a chave.

Para cortar uma pessoa ou um parceiro, comece pela **permissão no recurso**. Deixe a chave como segunda medida, com o impacto já conhecido.

### Estratégia de chaves

Decisões que precisam ser registradas em ADR:

| Decisão | Opções | Critério |
|:---|:---|:---|
| Granularidade | Uma chave por workload, por classificação ou por tenant | Raio de impacto de uma política errada; necessidade de revogar por cliente |
| Localização | Chave na conta do workload ou em conta central | Quem administra; acesso entre contas exige política de chave e IAM nos dois lados |
| Rotação | Automática (padrão de 365 dias, configurável entre 90 e 2560), sob demanda ou manual | Requisitos normativos; o KMS retém o material anterior e escolhe a versão correta ao decifrar, então dados antigos continuam legíveis; rotação automática só existe para chaves simétricas com material gerado pelo KMS; chaves simétricas com material importado aceitam rotação sob demanda; chaves assimétricas, HMAC e em *custom key stores* só giram manualmente |
| Exclusão | Agendamento com período de espera | Excluir uma chave torna os dados irrecuperáveis — exige aprovação e alerta |
| Unidade de corte | Chave por parceiro ou tenant, com recurso próprio | No S3, a cifragem padrão é configurada por bucket; prefixos com chaves diferentes exigem que quem grava indique a chave em cada objeto — um bucket por unidade de corte é mais simples de garantir |

### Segredos: o que vai para o Secrets Manager

| Tipo | Melhor mecanismo |
|:---|:---|
| Credencial de banco usada pela aplicação | Usuário de aplicação com privilégio mínimo — nunca o usuário mestre —, com segredo no Secrets Manager e rotação por função Lambda (estratégia de usuários alternados, para não interromper a aplicação); ou autenticação IAM no banco, quando suportada. A rotação gerenciada do Secrets Manager vale para o usuário mestre do RDS, do Aurora e do DocumentDB e para a senha de administrador do Redshift — credenciais que a aplicação não deve usar |
| Chave de API de terceiro | Secrets Manager; rotação por Lambda se o terceiro oferecer API |
| Credencial AWS para workload | **Nenhum segredo** — papel IAM (Aula 03) |
| Certificado TLS de serviço | Serviço de certificados gerenciado, não segredo manual |
| Parâmetro não sensível | Configuração comum, fora do cofre |

### Perímetro de dados

O whitepaper *Building a Data Perimeter on AWS* (2023) resume o objetivo em uma frase: o acesso só deve ser permitido se a **identidade for confiável**, o **recurso for confiável** e a **rede for esperada**. Na prática, combina SCPs (Aula 02), RCPs, políticas de recurso e políticas de endpoint (Aula 04) para impedir, por exemplo, que dados sejam copiados para contas fora da organização com credenciais válidas.

## Exemplo empresarial

!!! example "Aurora Pagamentos — chaves e segredos do ambiente de cartão"

    A Aurora definiu:

    - **Chave gerenciada pelo cliente por classificação** na conta pagamentos-prod: uma para dados de cartão, outra para logs da aplicação; rotação automática anual.
    - **Administradores da chave** em um grupo da equipe de segurança, sem permissão de uso; **usuários** limitados aos papéis da aplicação e do job de conciliação.
    - **Agendamento de exclusão** negado por SCP na OU PCI, exceto para um papel de plataforma com aprovação dupla.
    - **Credencial do banco:** usuário de aplicação com privilégio mínimo, segredo no Secrets Manager com rotação por Lambda (usuários alternados); o usuário mestre fica com rotação gerenciada e fora do uso da aplicação; a aplicação lê o segredo pelo VPC endpoint.
    - **Alertas** no SIEM para desabilitação de chave, mudança de política de chave e acesso ao segredo por principal fora da lista.

    Na revisão PCI, a Aurora demonstrou a separação de funções com a política de chave e os eventos do CloudTrail.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Cifragem | Padrão do serviço, sem decisão | Tipo de chave escolhido por classificação |
| Controle da chave | Políticas IAM amplas | Política de chave com separação entre administração e uso |
| Segredos | No código, em variáveis ou arquivos | Secrets Manager em tempo de execução, com rotação |
| Credenciais AWS | Chaves de acesso em segredos | Papéis, sem segredo |
| Exfiltração | Confiança na credencial | Perímetro de dados com SCPs, RCPs e políticas de endpoint |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos da AWS que os implementam:

| Controle ou padrão | Objetivo em dados e segredos | Referência |
|:---|:---|:---|
| Gestão de chaves criptográficas | Tipo, dono, rotação, exclusão e localização de cada chave definidos e registrados | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Proteção de dados em repouso | Dados classificados cifrados com chave gerenciada pelo cliente | SP 800-53: SC-28 (Protection of Information at Rest); SC-28(1) (Cryptographic Protection) |
| Separação de funções | Administradores da chave sem uso; usuários sem administração; alterações monitoradas por terceiros | SP 800-53: AC-5 (Separation of Duties) |
| Sem autenticadores embutidos | Nenhuma senha ou token em código, imagem ou variável de ambiente persistida | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Revisão de registros | Uso de chaves, mudanças de política e leituras de segredos revisados e alertados | SP 800-53: AU-6 (Audit Record Review, Analysis, and Reporting) |
| Proteção de dados | Classificação, cifragem e controle de acesso a dados sensíveis | CIS v8.1: Controle 3 (Data Protection) |
| Mecanismos da AWS | Chaves, segredos e perímetro de dados | AWS KMS; AWS Secrets Manager; RCPs, SCPs e políticas de endpoint |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** HSMs e cofres corporativos cumprem papel semelhante; o princípio de separar administração e uso é o mesmo (Módulo 13).
- **Cloud:** Azure Key Vault e Google Cloud KMS e Secret Manager oferecem modelos equivalentes, com diferenças de política (Módulo 10 — Aula 06).
- **Híbrido:** aplicações on-premises que precisam de segredos na AWS obtêm credenciais com IAM Roles Anywhere e chamam o Secrets Manager pela conexão privada; requisitos de controle exclusivo da chave podem levar a opções de chave externa, a avaliar caso a caso (Módulo 11 — Aula 05).

## Como especificar e implementar

- "Dados classificados como confidenciais ou restritos usam chave KMS gerenciada pelo cliente, uma por workload e classificação."
- "Políticas de chave separam administradores e usuários; nenhum principal tem as duas funções."
- "A exclusão de chaves é negada por SCP, salvo papel de plataforma com aprovação dupla."
- "Credenciais de aplicação ficam no Secrets Manager, com rotação; credenciais AWS de workloads não são armazenadas como segredo."
- "Mudanças de política de chave, desabilitação e agendamento de exclusão geram alerta no SIEM."

## Trade-offs, limitações e antipadrões

- **Trade-off:** chaves granulares reduzem o raio de impacto e aumentam o número de políticas a manter.
- **Limitação:** cifragem em repouso não protege contra quem tem permissão legítima de decifrar — o controle real é a política: do objeto e da chave, no S3; do acesso ao banco, no RDS.
- **Limitação:** o corte pela chave não é instantâneo e pode derrubar sistemas próprios. Num RDS com réplica de leitura, desativar a chave leva a uma restauração.
- **Limitação:** RCPs não se aplicam a chaves KMS gerenciadas pela AWS.
- **Antipadrão — `kms:*` para todos os papéis da conta.**
- **Antipadrão — segredo copiado para variável de ambiente no deploy**, anulando a rotação.
- **Antipadrão — remover a declaração que habilita IAM sem plano de recuperação.**
- **Antipadrão — tratar a separação entre administradores e usuários como suficiente sem alertar sobre mudanças de política de chave.**

## Como validar

- A partir do papel administrador da chave, tentar decifrar: deve falhar.
- A partir de um papel não listado, tentar ler o segredo: deve falhar e gerar alerta.
- Forçar uma rotação do segredo e conferir que a aplicação continua funcionando.
- Procurar credenciais no código e nas configurações com ferramenta de varredura de segredos.
- Conferir no CloudTrail os eventos de uso da chave por principal.
- Em ambiente de teste, retirar o acesso de um papel, primeiro no recurso e depois na chave, e medir em quanto tempo a leitura para em cada caso, com e sem *Bucket Key*.
- Alterar a política de chave em ambiente de teste e conferir que o alerta chega a quem não é administrador da chave.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Administrador da chave não decifra | Tentativa de `Decrypt` negada, com o evento no CloudTrail |
| Nenhuma política IAM concede uso amplo das chaves de dados classificados | Consulta das políticas da conta (por exemplo, com o IAM Access Analyzer) sem `kms:Decrypt` em `*` fora dos papéis previstos |
| Mudança de política de chave e agendamento de exclusão geram alerta fora do grupo de administradores | Registro do teste com o alerta recebido |
| Tempo de corte conhecido, pelo recurso e pela chave | Medição registrada por serviço, com o impacto da chave desativada |
| Rotação do segredo não interrompe a aplicação | Rotação forçada com a aplicação monitorada |
| Nenhuma credencial em código ou configuração | Resultado da varredura de segredos sem achados abertos |

## Como apresentar e justificar

- **Para a diretoria:** "Os dados de cartão estão cifrados com uma chave que só a aplicação usa. Quem administra a chave não lê os dados, e quem lê não muda as regras."
- **Para os desenvolvedores:** "Vocês não precisam mais guardar senha em lugar nenhum: a aplicação pede ao cofre quando precisa."
- **Para o auditor:** "Separação de funções na política de chave, rotação automática e trilha de cada uso."

## Checklist de revisão arquitetural

- [ ] Tipo de chave escolhido por classificação.
- [ ] Política de chave com separação entre administração e uso.
- [ ] Exclusão de chave protegida.
- [ ] Segredos no Secrets Manager, com rotação.
- [ ] Nenhuma credencial AWS de longa duração armazenada como segredo.
- [ ] Alertas para mudanças em chaves e acessos a segredos.

## Questões de compreensão

**1.** Uma política IAM concede `kms:Decrypt` em uma chave, mas a política da chave não habilita IAM nem cita o papel. O papel consegue decifrar?

??? success "Resposta comentada"

    Não. Sem permissão na política de chave, políticas IAM que permitem acesso não têm efeito. A política de chave é o controle principal.

**2.** Por que a chave de dados cifrada pode ficar junto com os dados?

??? success "Resposta comentada"

    Porque ela só pode ser decifrada pelo KMS, mediante permissão na política da chave KMS. Sem essa permissão, quem obtém os dados e a chave cifrada não consegue decifrar.

**3.** Quando um workload não deve usar o Secrets Manager para credenciais AWS?

??? success "Resposta comentada"

    Sempre que puder usar um papel IAM — o que é o caso de workloads na AWS e, com IAM Roles Anywhere, de muitos workloads fora dela. Papéis fornecem credenciais temporárias sem nada para guardar.

## Exercício de tomada de decisão

!!! question "Cenário: chaves do portal de laudos para parceiros da Lumen"

    O portal de laudos para parceiros da Lumen, na AWS, guardará em S3 cópias dos laudos publicadas a partir do prontuário e dados cadastrais dos parceiros em banco gerenciado. Três hospitais parceiros vão consumir laudos de seus pacientes, cada um com conta AWS própria, assumindo um papel na conta da Lumen. A diretoria quer poder "cortar" o acesso de um parceiro imediatamente em caso de incidente, sem afetar os demais. Compare três estratégias para os laudos — **A — uma chave gerenciada pelo cliente para todos os laudos**, **B — uma chave gerenciada pelo cliente e um bucket por parceiro** e **C — a chave gerenciada pela AWS para o S3** — com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e complete a estratégia de chaves e segredos.

**Objetivos avaliados:** Escolher entre chaves gerenciadas pelo cliente e pela AWS; escrever políticas de chave que separem administração e uso.

**Entrega esperada:** Matriz ponderada preenchida, estratégia de chaves e segredos e o procedimento de corte de um parceiro, em até uma página.

**Critérios de avaliação:**

- O procedimento de corte diz o que muda para credenciais temporárias já emitidas.
- A separação entre administrar a chave e usá-la aparece no desenho.
- Os segredos do banco têm rotação e não são compartilhados com os parceiros.

??? success "Resolução de referência"

    | Critério | Peso | A — Uma chave para todos | B — Chave e bucket por parceiro | C — Chave gerenciada pela AWS |
    |:---|:---|:---|:---|:---|
    | Corte de um parceiro sem afetar os demais | 3 | 2 | 3 | 2 |
    | Raio de impacto de um erro de política | 3 | 1 | 3 | 1 |
    | Esforço de gestão | 2 | 3 | 2 | 3 |
    | Separação de funções e controle da política de chave | 2 | 3 | 3 | 1 |
    | **Total ponderado** | | **21** | **28** | **17** |

    - **Pesos:** o corte isolado é o requisito da diretoria, e um erro de política em dados de saúde expõe pacientes de todos os parceiros (peso 3); gestão e controle da política pesam 2.
    - **Recomendação: B.** Uma chave gerenciada pelo cliente por parceiro, cada uma cifrando por padrão o bucket daquele parceiro (a cifragem padrão do S3 é por bucket; prefixos com chaves diferentes dependeriam de quem grava indicar a chave em cada objeto). Em A e C, o corte também é possível pela política do papel; o que B acrescenta é uma segunda camada — a política de chave, que o S3 exige de quem baixa — e o confinamento de um erro de política a um parceiro. C não permite controlar a política da chave nem separar administração e uso.
    - **Acesso e corte:** cada parceiro assume um papel na conta da Lumen, com permissão restrita ao seu bucket e à sua chave. Para o corte: anexar uma negação ao papel do parceiro e retirá-lo da política da chave correspondente. Segundo a documentação do IAM, as permissões das credenciais temporárias são avaliadas a cada requisição, e a mudança na política do papel afeta inclusive credenciais emitidas antes dela — com a ressalva de que a atualização pode levar alguns minutos. Mudar só a política de confiança não basta: ela impede novas sessões, mas credenciais temporárias valem até expirar enquanto as permissões continuarem as mesmas. A retirada na chave vem em seguida, como reforço: ela também se propaga e, se o bucket usa *Bucket Key*, os pedidos que reaproveitam a chave guardada não conferem a política do KMS. Desabilitar a chave do parceiro é a medida mais ampla, e não a mais rápida: interrompe também o uso pela própria Lumen daqueles laudos.
    - **O que dizer à diretoria:** "imediatamente" vira um prazo medido. A negação no papel pode levar alguns minutos, e esse é o tempo a testar e a prometer.
    - **Banco e segredos:** chave gerenciada pelo cliente para o banco, separada das chaves dos laudos. Ela protege o armazenamento, e não decide quem lê: o corte no banco é feito no usuário do banco, e desativar a chave pararia a instância. Além disso, usuário de aplicação com privilégio mínimo e segredo no Secrets Manager com rotação por Lambda (o usuário mestre, com rotação gerenciada, fica fora do uso da aplicação); nenhum segredo compartilhado com parceiros.
    - **Perímetro:** RCP impedindo o acesso aos buckets por principais externos à organização — como os parceiros assumem papéis da Lumen, o acesso aos dados é de principais internos e a exceção se restringe a `sts:AssumeRole` nos três papéis; endpoints de S3 com política restrita à organização.
    - **Detecção:** alertas para mudanças nas políticas de chave, *grants* e acessos fora do padrão; Macie avaliando os buckets de laudos (Aula 06).
    - **Sensibilidade:** acrescentar o custo das chaves como critério (peso 1; nota 2 para B e 3 para A e C) reduz a vantagem de B sobre A de 7 para 6 pontos e não muda a escolha — com três parceiros, o custo é pequeno diante do requisito da diretoria.
    - **Trade-off aceito e risco residual:** três chaves e três buckets a mais para manter, e a dependência de que o processo de cadastro de um novo parceiro crie o par chave-bucket corretamente. Um administrador da chave pode alterar a política de chave a seu favor; o residual é tratado com alerta fora do grupo de administradores e revisão das mudanças.
    - **O que mudaria a decisão:** dezenas de parceiros tornariam B cara de operar sem automação — o cadastro passaria a ser por código, ou a granularidade mudaria para grupos de parceiros com o mesmo nível de risco; uma exigência de controle exclusivo do material da chave pelo parceiro levaria a avaliar chaves com material importado ou armazenamento externo, que não têm rotação automática.

    **Erros comuns:**

    - Mudar só a política de confiança do papel e supor que as sessões ativas param na hora.
    - Usar a chave gerenciada pela AWS e esperar controlar a política dela.
    - Resolver o corte desabilitando uma chave usada por todos os parceiros.
    - Prometer corte instantâneo pela chave, sem contar a propagação e a *Bucket Key*.
    - Desativar a chave do banco para tirar o acesso de uma pessoa.

## Pontos-chave

- A decisão de cifragem é sobre **quem controla a chave**.
- A política de chave é o controle principal da chave; IAM só vale se ela permitir. Quem lê o dado depende também do serviço.
- Cortar pela chave leva tempo e tem impacto: comece pela permissão no recurso.
- Cifragem envelope: chave de dados em claro só na memória; cifrada junto com os dados.
- Separe quem administra a chave de quem a usa.
- Segredos em tempo de execução, com rotação; credenciais AWS, por papel.

## Referências

### Fundamentação principal

- AWS. *AWS Key Management Service Developer Guide* — overview, concepts, key policies e cryptography essentials. <https://docs.aws.amazon.com/kms/latest/developerguide/overview.html>. *(Lidos em 2026-10-23.)* *Default key policy* e *Enable automatic key rotation*. *(Lidos em 2026-10-29.)*
- AWS. *GenerateDataKey* — AWS KMS API Reference; *Rotate AWS KMS keys*. *(Lidos; tipos de rotação reconferidos em 2026-11-04.)*
- AWS. *What is AWS Secrets Manager?* e *Rotate AWS Secrets Manager secrets*. *(Lidos; tipos de segredo com rotação gerenciada e recomendação de usuário de aplicação reconferidos em 2026-11-04.)*
- AWS. *Building a Data Perimeter on AWS*. 2023. *(Introdução lida.)*
- AWS. *Well-Architected — Security pillar: design principles*. *(Lido.)*
- AWS. *Resource control policies (RCPs)* — exceção para chaves gerenciadas pela AWS. *(Lido.)*
- AWS. *Disabling permissions for temporary security credentials* — IAM User Guide. *(Lido em 2026-10-29.)*
- AWS. *Using server-side encryption with AWS KMS keys (SSE-KMS)*, *Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys*, *AWS KMS eventual consistency*, *Enable and disable keys* e *Encrypting Amazon RDS resources*. *(Lidos em 2026-12-17. A verificação foi documental: nenhum serviço foi testado.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-12, SC-28, SC-28(1), AC-5, IA-5(7) e AU-6 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3.

### Leitura complementar

- AWS. *What is Amazon Macie?*
- NIST. *SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management*.

### Aplicação prática

- Escreva a política de chave e a matriz de acesso (quem administra, quem usa, quem audita) de um workload com dados confidenciais e liste os testes que comprovam a separação.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — Chaves: leitura, política da chave, *Bucket Key*, propagação e efeito da chave desativada no S3 e no RDS; o corte deixa de ser descrito pela chave |
| Última atualização | 2026-12-17 |
