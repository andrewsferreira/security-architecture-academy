---
id: M09-L03
title: "Aula 03 — IAM e IAM Identity Center"
public_title: "Módulo 9 — Aula 03 — IAM e IAM Identity Center"
description: Identidade na AWS para pessoas e workloads — acesso da força de trabalho com IAM Identity Center federado ao IdP corporativo e permission sets, papéis com credenciais temporárias para workloads e pipelines, lógica de avaliação de políticas, permissions boundaries, proteção do usuário root e as boas práticas de IAM documentadas pela AWS.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L02, M06-L04, M06-L07]
objectives:
  - Projetar o acesso da força de trabalho com IAM Identity Center, IdP corporativo e permission sets.
  - Eliminar credenciais de longa duração usando papéis e federação para workloads e pipelines.
  - Explicar a avaliação de políticas — identidade, recurso, boundaries, SCPs e RCPs — inclusive entre contas.
  - Aplicar as boas práticas de IAM da AWS como critérios de revisão.
minutes: 90
sources: [AWS-IAM-BEST-PRACTICES, AWS-IAM-IDENTITY-CENTER, AWS-IAM-POLICY-EVALUATION, AWS-IAM-OIDC-ROLE, AWS-IAM-PERMISSIONS-BOUNDARIES, AWS-IAM-THIRD-PARTY, GITHUB-ACTIONS-OIDC, AWS-SRA, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-ORG-SCP, AWS-IAM-ROLES-ANYWHERE, NIST-SP800-63-4]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 03 — IAM e IAM Identity Center { #iam-e-iam-identity-center }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">90 min · ID técnico: M09-L03</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Na AWS, quase toda ação é uma chamada de API autorizada por uma política. Isso torna a identidade o plano de controle principal — e um vetor central de incidentes, por credenciais de longa duração vazadas ou permissões excessivas. Esta aula separa os dois mundos: **pessoas** acessam por IAM Identity Center federado ao IdP corporativo, com permission sets por função; **workloads e pipelines** usam papéis com credenciais temporárias. Depois, mostra como a AWS decide se uma requisição é permitida e como permissions boundaries, SCPs e RCPs limitam o que as políticas concedem.

**Pré-requisitos:** [Organizations e landing zones](02-organizations-landing-zones.md), [Federação: SAML, OAuth e OIDC](../06-iam/04-federation-saml-oauth-oidc.md) e [Workload identity federation](../06-iam/07-workload-identity-federation.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Projetar o acesso da força de trabalho com IAM Identity Center, IdP corporativo e permission sets.
- Eliminar credenciais de longa duração usando papéis e federação para workloads e pipelines.
- Explicar a avaliação de políticas — identidade, recurso, boundaries, SCPs e RCPs — inclusive entre contas.
- Aplicar as boas práticas de IAM da AWS como critérios de revisão.

## Conceito

### Principais e credenciais

| Principal | Credencial | Uso recomendado |
|:---|:---|:---|
| **Usuário root** da conta | E-mail e senha, MFA | Apenas tarefas que exigem root; protegido e monitorado |
| **Usuário IAM** | Senha e/ou chaves de acesso de longa duração | Casos limitados em que não há alternativa |
| **Papel IAM** (*role*) | Credenciais temporárias obtidas ao assumir o papel | Workloads, acesso entre contas, federação |
| **Usuário do IAM Identity Center** | Sessão federada que assume papéis nas contas | Acesso da força de trabalho |

### As boas práticas da AWS

A página *Security best practices in IAM* lista, entre outras práticas:

- Exigir **federação com um provedor de identidade** para que pessoas usem **credenciais temporárias**.
- Exigir que **workloads usem credenciais temporárias com papéis IAM**.
- Exigir **MFA** — a página recomenda MFA resistente a phishing, como passkeys e chaves de segurança, sempre que possível.
- **Atualizar chaves de acesso** quando credenciais de longa duração forem inevitáveis.
- **Proteger as credenciais do usuário root** e não usá-lo em tarefas do dia a dia.
- Aplicar **privilégio mínimo**, começando por políticas gerenciadas pela AWS e evoluindo para políticas específicas.
- Usar o **IAM Access Analyzer** para gerar políticas a partir da atividade, validar políticas e verificar acesso público e entre contas.
- **Remover usuários, papéis, permissões, políticas e credenciais não usados**.
- Usar **condições** para restringir ainda mais o acesso.
- Estabelecer **guardrails** em várias contas com SCPs e RCPs e usar **permissions boundaries** para delegar a gestão de permissões dentro de uma conta.

### IAM Identity Center

O **IAM Identity Center** é o serviço recomendado para o acesso da força de trabalho a contas e aplicações. Pontos centrais da documentação:

- Pode **conectar o provedor de identidade existente** (SAML para autenticação, SCIM para sincronizar usuários e grupos) ou manter usuários no próprio serviço.
- Usa **permission sets** — conjuntos de permissões para funções comuns — **atribuídos a grupos em contas específicas**; em cada conta de destino, o serviço cria o papel correspondente.
- A **instância de organização**, habilitada na conta de gerenciamento, é a recomendada e a única que gerencia acesso a contas AWS; instâncias de conta servem a cenários simples, de uma só conta, e não têm permissões multi-conta. Desde agosto de 2026, a gestão de acesso a contas é opcional na configuração inicial de uma nova instância de organização — quando desligada, o serviço não instala seu papel nas contas-membro; para o acesso da força de trabalho às contas, ela precisa estar habilitada.
- Na SRA, a administração é **delegada à conta Shared Services**.

## Fundamentos técnicos

### Acesso da força de trabalho

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l03-identity-center.mmd"
```

<figcaption>Figura 1 — Acesso da força de trabalho: o IdP corporativo autentica com MFA resistente a phishing e federa com o IAM Identity Center; grupos recebem permission sets por conta; o usuário assume um papel com credenciais temporárias.</figcaption>
</figure>

Decisões de desenho:

- **Grupos vêm do IdP**, e o ciclo de vida (admissão, mudança, desligamento — Módulo 6 — Aula 08) acontece lá; a remoção do grupo retira o acesso a todas as contas.
- **Permission sets por função**, não por pessoa: `ReadOnly`, `AppOperator`, `NetworkAdmin`, `SecurityAudit`, `BreakGlass`.
- **Sessões curtas** para permission sets privilegiados, e acesso elevado sob demanda com aprovação quando o risco justificar (Módulo 6 — Aula 06).
- **Acesso emergencial** (*break-glass*) com credenciais guardadas, MFA e alerta a cada uso — para quando o IdP estiver indisponível (Módulo 6 — Aula 09).

### Workloads e pipelines sem chaves fixas

| Onde roda | Mecanismo | Credencial |
|:---|:---|:---|
| EC2 | Perfil de instância com papel | Temporária, renovada automaticamente |
| Lambda, ECS, EKS | Papel de execução ou de tarefa; identidade de pod | Temporária |
| Pipeline externo (GitHub Actions, GitLab) | Federação OIDC com papel | Temporária, por execução |
| Servidor on-premises | IAM Roles Anywhere com certificado X.509 (Aula 07) | Temporária |
| Outra conta da organização | Papel entre contas com política de confiança | Temporária |

Na federação OIDC de pipelines, a política de confiança precisa restringir **audiência** e **sujeito**. A documentação da AWS alerta que, sem limitar o `sub`, ações do GitHub de organizações ou repositórios fora do controle da conta podem assumir o papel. O IAM rejeita, para o provedor do GitHub, políticas com `sub` ausente, nulo ou formado só por curinga — mas aceita valores como `repo:organizacao/*`, que ainda admitem qualquer repositório da organização; restringir a repositório e branch é responsabilidade de quem escreve a política ([Módulo 6 — Aula 07](../06-iam/07-workload-identity-federation.md)):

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
          "token.actions.githubusercontent.com:sub": "repo:exemplo-org/pagamentos-api:ref:refs/heads/main"
        }
      }
    }
  ]
}
```

O valor de `sub` do exemplo vale para um repositório que emite o formato clássico, num job sem ambiente disparado por um ramo. Segundo a referência de OIDC do GitHub Actions, jobs que referenciam um ambiente emitem `repo:ORG/REPO:environment:NOME`, e repositórios criados no GitHub depois de 15 de julho de 2026 usam por padrão um formato imutável, com os identificadores do dono e do repositório (`repo:ORG@ID/REPO@ID:ref:refs/heads/main`); a condição precisa usar o formato que o repositório de fato emite (Módulo 6 — Aula 07).

### Como a AWS decide

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l03-policy-evaluation.mmd"
```

<figcaption>Figura 2 — Avaliação simplificada: negação explícita prevalece; SCPs e RCPs definem o teto; identidade ou recurso precisam conceder; boundary e session policy limitam; entre contas, as duas contas precisam permitir.</figcaption>
</figure>

As regras documentadas pela AWS, de forma resumida:

- **Identidade + recurso, na mesma conta:** vale a **união** — se uma ou outra permitir, a ação é permitida, salvo negação explícita.
- **Identidade + permissions boundary:** vale a **interseção** — a ação precisa estar nas duas.
- **Identidade + SCPs + RCPs:** vale a **interseção** — as três precisam permitir.
- **Negação explícita** em qualquer política prevalece sobre qualquer permissão.
- **Entre contas:** a AWS avalia na conta do principal (política de identidade e o que a limita) e na conta do recurso (política de recurso e o que a limita); a requisição só é permitida se **as duas** avaliações permitirem.

A figura é uma simplificação didática; casos específicos (por exemplo, a interação entre boundaries e políticas de recurso) estão detalhados na documentação de avaliação.

### Permissions boundaries: delegar sem escalar

Uma **permissions boundary** é uma política gerenciada — da AWS ou do cliente — que define o máximo que um papel ou usuário pode ter; a permissão efetiva é a interseção com a política de identidade. O uso típico é **delegar** a criação de papéis a times de produto: eles podem criar papéis para suas funções, desde que todo papel criado tenha a boundary padrão. A delegação só é segura com três peças, que o exemplo da documentação da AWS mostra:

1. a permissão de criar ou alterar papéis tem a condição `iam:PermissionsBoundary` apontando para a boundary padrão — sem ela, a criação é negada;
2. uma negação explícita impede alterar ou excluir as políticas usadas como boundary (criar versão, definir versão padrão, excluir);
3. uma negação explícita impede remover a boundary de um papel ou usuário.

Sem a segunda e a terceira peças, o time pode criar um papel com a boundary e, em seguida, afrouxá-la. Um detalhe da avaliação: uma política de recurso que nomeia o ARN do **papel** é limitada pela boundary; uma que nomeia o ARN da **sessão** do papel, na mesma conta, não é.

## Exemplo empresarial

!!! example "Aurora Pagamentos — fim das chaves de acesso"

    O inventário mostrou 47 usuários IAM na conta "producao", 31 com chaves de acesso, 9 sem uso há mais de 90 dias e um usado pelo pipeline de deploy, com política `AdministratorAccess`.

    O plano, em quatro ondas:

    1. **Pessoas:** IAM Identity Center federado ao IdP corporativo, grupos sincronizados por SCIM, permission sets `ReadOnly`, `PagamentosOperador`, `RedeAdmin`, `SegurancaAuditoria` e `BreakGlass`; desativação dos usuários IAM de pessoas.
    2. **Pipeline:** federação OIDC com papel por repositório e branch, política gerada a partir da atividade com Access Analyzer e revisada.
    3. **Workloads:** perfis de instância e papéis de tarefa; remoção de chaves embutidas em variáveis de ambiente.
    4. **Guardrails:** SCP negando a criação de chaves de acesso nas OUs de workloads, com exceção registrada para um integrador legado até sua substituição.

    Indicador acompanhado pela diretoria: número de credenciais de longa duração ativas — de 31 para 1 em seis meses.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Pessoas | Usuários IAM por conta | IAM Identity Center federado, permission sets por grupo |
| Workloads | Chaves de acesso em arquivos e variáveis | Papéis com credenciais temporárias |
| Pipelines | Chave fixa com permissões amplas | Federação OIDC com `sub` restrito e política mínima |
| Root | Usado eventualmente, sem MFA | MFA, sem chaves, monitorado, uso excepcional |
| Delegação | Times pedem tudo ao time central | Permissions boundaries permitem autonomia segura |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com o mecanismo da AWS que os implementa:

| Controle ou padrão | Objetivo em IAM na AWS | Referência |
|:---|:---|:---|
| Gestão de contas | Ciclo de vida das identidades no IdP; usuários IAM só como exceção registrada | SP 800-53: AC-2 (Account Management); AC-2(3) (Disable Accounts) |
| Controle de acesso por papel | Permission sets por função, atribuídos a grupos | SP 800-53: AC-3(7) (Role-based Access Control) |
| Privilégio mínimo e revisão | Políticas mínimas, boundaries na delegação e remoção do que não é usado | SP 800-53: AC-6 (Least Privilege); AC-6(7) (Review of User Privileges) |
| MFA | MFA resistente a phishing para todo acesso humano, privilegiado ou não | SP 800-53: IA-2(1) e IA-2(2) (Multi-factor Authentication to Privileged / Non-privileged Accounts) |
| Gestão de autenticadores | Credenciais temporárias no lugar de chaves; chaves remanescentes com rotação e prazo | SP 800-53: IA-5 (Authenticator Management) |
| Identificação de serviços | Workloads e pipelines autenticados por papel ou federação | SP 800-53: IA-9 (Service Identification and Authentication) |
| Gestão de contas e de acessos | Inventário de contas, revisão e revogação | CIS v8.1: Controle 5 (Account Management); Controle 6 (Access Control Management) |
| Boas práticas do provedor | Catorze práticas usadas como critérios de revisão | AWS, *Security best practices in IAM* |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o IdP corporativo e o diretório continuam sendo a fonte das identidades de pessoas (Módulo 6 — Aula 05).
- **Cloud:** os mesmos princípios valem no Azure (Entra ID, identidades gerenciadas) e no Google Cloud (IAM, workload identity federation), com nomes diferentes (Módulo 10).
- **Híbrido:** servidores on-premises que chamam APIs da AWS usam IAM Roles Anywhere em vez de chaves fixas; o IdP é dependência crítica, com plano de acesso emergencial (Módulo 11 — Aula 03).

## Como especificar e implementar

- "Pessoas acessam contas AWS exclusivamente via IAM Identity Center federado ao IdP corporativo, com MFA resistente a phishing."
- "Workloads e pipelines usam papéis com credenciais temporárias; a criação de chaves de acesso é negada por SCP nas OUs de workloads, salvo exceção registrada."
- "Políticas de confiança de federação OIDC restringem audiência e sujeito ao repositório e ao branch."
- "Papéis criados por times de produto têm a permissions boundary padrão."
- "O usuário root tem MFA, não tem chaves de acesso e cada uso gera alerta."
- "Permissões não usadas são removidas em revisão trimestral apoiada pelo IAM Access Analyzer."

## Trade-offs, limitações e antipadrões

- **Trade-off:** permission sets muito granulares aumentam a precisão e o custo de gestão; poucos e amplos simplificam e ampliam o raio de impacto.
- **Limitação:** o IdP passa a ser dependência para todo acesso humano — o acesso emergencial precisa existir e ser testado.
- **Antipadrão — `AdministratorAccess` em pipeline.**
- **Antipadrão — política de confiança OIDC com curinga no sujeito.**
- **Antipadrão — usuário IAM "de serviço" compartilhado entre sistemas.**
- **Antipadrão — confiar só em SCP** para limitar um papel com política ampla.

## Como validar

- Relatório de credenciais: nenhuma chave de acesso ativa sem exceção registrada; root sem chaves e com MFA.
- Tentar assumir o papel do pipeline a partir de outro repositório ou branch: deve falhar.
- Remover um usuário do grupo no IdP e conferir a perda de acesso em todas as contas.
- Usar o IAM Access Analyzer para listar acesso externo e permissões não usadas.
- Testar o acesso emergencial com o IdP simulado como indisponível.
- Com o papel de um time de produto, tentar criar um papel sem a boundary padrão e tentar alterar a política de boundary: as duas ações devem ser negadas.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhuma pessoa acessa contas por usuário IAM | Relatório de credenciais sem usuários IAM de pessoas, salvo acesso emergencial registrado |
| Nenhuma chave de acesso ativa sem exceção com dono e prazo | Relatório de credenciais comparado ao registro de exceções |
| Papel do pipeline só é assumido pelo repositório e branch previstos | Tentativa a partir de outro repositório ou branch negada, com o evento no CloudTrail |
| Desligamento no IdP remove o acesso a todas as contas | Teste com usuário de laboratório removido do grupo |
| Delegação não permite escalada | Criação de papel sem boundary e alteração da boundary negadas |
| Acesso emergencial funciona e gera alerta | Registro do teste com o alerta recebido |

## Como apresentar e justificar

- **Para a diretoria:** "Hoje temos 31 chaves que, se vazarem, dão acesso direto à produção. A meta é chegar a zero; cada acesso passa a durar horas, não anos."
- **Para os desenvolvedores:** "Vocês continuam fazendo deploy sem pedir permissão a ninguém; só não existe mais uma chave para vazar."
- **Para o auditor:** "Acesso humano federado com MFA resistente a phishing; revisão de acesso feita no IdP; nenhuma credencial de longa duração sem exceção registrada."

## Checklist de revisão arquitetural

- [ ] IAM Identity Center (instância de organização) federado ao IdP.
- [ ] Permission sets por função; sessões curtas para os privilegiados.
- [ ] Workloads e pipelines sem chaves fixas.
- [ ] Políticas de confiança OIDC com audiência e sujeito restritos.
- [ ] Root protegido, sem chaves, monitorado.
- [ ] Permissions boundaries na delegação.
- [ ] Acesso emergencial testado.

## Questões de compreensão

**1.** Na mesma conta, a política de identidade não concede `s3:GetObject`, mas a política do bucket concede ao papel. A requisição é permitida?

??? success "Resposta comentada"

    Sim, se não houver negação explícita nem bloqueio por SCP, RCP ou boundary aplicáveis: na mesma conta, políticas de identidade e de recurso formam união.

**2.** E se o papel estiver em outra conta?

??? success "Resposta comentada"

    Então as duas contas precisam permitir: a política de identidade do papel, na conta de origem, precisa conceder a ação, e a política do bucket, na conta de destino, precisa conceder ao principal (ou à conta dele). Se o bucket usar chave KMS do cliente, a política da chave também precisa permitir.

**3.** Para que serve uma permissions boundary?

??? success "Resposta comentada"

    Define o máximo que um usuário ou papel pode ter; a permissão efetiva é a interseção com a política de identidade. É usada para delegar a criação de papéis sem permitir escalada.

**4.** Por que restringir o `sub` na federação com o GitHub?

??? success "Resposta comentada"

    Sem a restrição, workflows de repositórios fora do controle da organização poderiam obter tokens válidos e assumir o papel. A AWS alerta para isso e rejeita, para esse provedor, políticas com `sub` ausente, nulo ou só curinga; um valor como `repo:organizacao/*` é aceito, mas ainda deixa qualquer repositório da organização assumir o papel — por isso a restrição a repositório e branch.

## Exercício de tomada de decisão

!!! question "Cenário: integração do parceiro de antecipação"

    Um parceiro da Aurora precisa ler, uma vez por hora, arquivos de conciliação gravados em um bucket S3 na conta pagamentos-prod, cifrado com chave KMS do cliente. O parceiro tem conta AWS própria e atende outros clientes com a mesma integração. A organização tem uma SCP que nega a criação de chaves de acesso nas OUs de workloads e uma RCP que nega acesso de principais externos aos recursos. O time propõe criar um usuário IAM com chave para o parceiro. Compare **A — usuário IAM com chave de acesso**, **B — papel na pagamentos-prod assumido pelo papel do parceiro** e **C — política de bucket concedendo leitura diretamente ao papel do parceiro** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma e defina os controles.

**Objetivos avaliados:** Eliminar credenciais de longa duração; explicar a avaliação de políticas entre contas, incluindo SCPs e RCPs.

**Entrega esperada:** Matriz ponderada preenchida, recomendação com os controles de confiança, permissão, detecção e ciclo de vida, e o risco residual, em até uma página.

**Critérios de avaliação:**

- A recomendação elimina a chave de longa duração e restringe a confiança ao papel exato do parceiro, com o external ID.
- As permissões cobrem o prefixo do bucket e a chave KMS, nas políticas dos dois lados.
- As exceções aos guardrails da organização são mínimas, registradas e têm data de revisão.

??? success "Resolução de referência"

    | Critério | Peso | A — Usuário IAM com chave | B — Papel assumido pelo parceiro | C — Política de bucket para o papel do parceiro |
    |:---|:---|:---|:---|:---|
    | Credencial de longa duração a proteger | 3 | 1 | 3 | 3 |
    | Simplicidade para o parceiro e para a Aurora | 1 | 3 | 2 | 3 |
    | Exceções a guardrails da organização | 2 | 1 | 2 | 2 |
    | Controle das permissões e revogação pela Aurora | 2 | 2 | 3 | 2 |
    | Rastreabilidade na conta da Aurora | 2 | 2 | 3 | 2 |
    | **Total ponderado** | | **16** | **27** | **24** |

    - **Pesos:** a chave de longa duração é o risco central desta aula e contraria a SCP da organização (peso 3). Exceções, controle e rastreabilidade pesam 2; a simplicidade pesa 1, porque as três opções são operáveis por equipes que já usam AWS.
    - **Recomendação: B.** O papel na pagamentos-prod tem política de confiança que só aceita o papel exato do parceiro, com a condição `sts:ExternalId` com o valor que o parceiro gerou para a Aurora — o parceiro atende vários clientes, e o external ID trata o problema do *confused deputy* (a AWS não o trata como segredo). A política de permissão do papel se limita a `s3:GetObject` no prefixo de conciliação e a `kms:Decrypt` na chave do bucket, que também precisa permitir o papel (Aula 05). Como quem lê o bucket é um papel da própria organização, a exceção na RCP fica restrita a `sts:AssumeRole` nesse papel, pelo principal do parceiro. C é próxima: dispensa o papel, mas exige exceções na RCP para o S3 e para o KMS e deixa a rastreabilidade só nos eventos de dados. A exige exceção à SCP e cria exatamente a credencial que a organização eliminou.
    - **Detecção:** o IAM Access Analyzer reporta o acesso externo ao papel, que deve aparecer como esperado; CloudTrail registra cada `AssumeRole` e, com eventos de dados no bucket, cada leitura; alerta para `AssumeRole` vindo de outro principal ou fora do horário da rotina.
    - **Ciclo de vida:** exceção registrada com dono e data de revisão ligada ao contrato; remoção do papel e da exceção ao término.
    - **Sensibilidade:** acrescentar o privilégio mínimo no prefixo de conciliação como critério próprio (peso 3; nota 2 para A e 3 para B e C) afasta ainda mais A, mas mantém os 3 pontos entre B e C: o que decide entre as duas é o papel único na conta da Aurora, mais fácil de auditar, de revogar e de citar na política de chave e na exceção da RCP.
    - **Trade-off aceito e risco residual:** a Aurora depende de o parceiro proteger o papel que assume o seu; uma credencial comprometida do lado do parceiro lê os arquivos de conciliação até a revogação. O residual é limitado pelo escopo do papel (um prefixo, só leitura) e pela detecção de uso fora do padrão.
    - **O que mudaria a decisão:** se o parceiro não tivesse conta AWS, nenhuma das opções baseadas em papel se aplicaria, e a comparação passaria a ser entre canais de transferência com autenticação própria — não um usuário IAM; se a integração fosse só da Aurora com um parceiro exclusivo, o external ID perderia função, sem mudar a escolha.

    **Erros comuns:**

    - Esquecer a política da chave KMS e concluir que a permissão no bucket basta.
    - Tratar o external ID como segredo, em vez de proteção contra o problema do *confused deputy*.
    - Confiar na conta inteira do parceiro, e não no papel que precisa do acesso.

## Pontos-chave

- Pessoas: IAM Identity Center federado, permission sets, MFA resistente a phishing.
- Workloads e pipelines: papéis e credenciais temporárias; chaves fixas são exceção registrada.
- Negação explícita prevalece; SCPs, RCPs e boundaries limitam; identidade ou recurso concedem.
- Entre contas, as duas partes precisam permitir.
- Federação OIDC exige restrição de sujeito.

## Referências

### Fundamentação principal

- AWS. *Security best practices in IAM*. <https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html>. *(Lido em 2026-10-23; reconferido em 2026-10-29.)*
- AWS. *What is IAM Identity Center?* e *Organization and account instances of IAM Identity Center*. *(Lidos; tipos de instância reconferidos em 2026-10-29, com o anúncio de 05/08/2026 que torna opcional a gestão de acesso a contas em novas instâncias de organização.)*
- AWS. *Policy evaluation logic* e *Cross-account policy evaluation logic*. *(Lidos.)*
- AWS. *Create a role for OpenID Connect federation*. *(Lido; regra de rejeição do `sub` reconferida em 2026-10-29.)*
- GitHub. *OpenID Connect reference — GitHub Actions*. <https://docs.github.com/en/actions/reference/security/oidc>. *(Lido em 2026-11-04; formatos do `sub` com ambiente, com ramo e imutável reconferidos em 2026-11-13.)*
- AWS. *Permissions boundaries for IAM entities* — IAM User Guide. *(Lido em 2026-10-29.)*
- AWS. *Access to AWS accounts owned by third parties* — IAM User Guide. *(Lido em 2026-10-29.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — AC-2, AC-2(3), AC-3(7), AC-6, AC-6(7), IA-2(1), IA-2(2), IA-5 e IA-9 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 5 e 6.
- AWS. *AWS Security Reference Architecture* — delegação do Identity Center à Shared Services. *(Lido.)*

### Leitura complementar

- AWS. *Service control policies (SCPs)*.
- AWS. *What is IAM Roles Anywhere?*
- NIST. *SP 800-63-4 — Digital Identity Guidelines*. 2025.

### Aplicação prática

- Gere o relatório de credenciais de uma conta de laboratório (sem custo) e classifique cada credencial: manter com exceção, substituir por papel, remover.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
