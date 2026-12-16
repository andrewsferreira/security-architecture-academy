---
id: M09-L07
title: "Aula 07 — AWS Security Reference Architecture e integração com on-premises"
public_title: "Módulo 9 — Aula 07 — AWS Security Reference Architecture e integração com on-premises"
description: Aplicação integrada do módulo — a AWS Security Reference Architecture como referência a adaptar, os pontos de integração com o datacenter (conectividade com VPN e Direct Connect, DNS híbrido com Route 53 Resolver, identidade com IAM Identity Center e IAM Roles Anywhere, logs e SOC) e um caso As-Is/To-Be com roteiro por ondas.
domain: cloud-security
tier: architect
status: published
prerequisites: [M09-L02, M09-L03, M09-L04, M09-L05, M09-L06]
objectives:
  - Usar a AWS SRA como referência adaptável, justificando desvios.
  - Projetar os pontos de integração entre a organização AWS e o ambiente on-premises.
  - Avaliar opções de conectividade e de proteção do tráfego em trânsito.
  - Construir As-Is, To-Be e roteiro por ondas para uma organização real de porte médio.
minutes: 90
sources: [AWS-SRA, AWS-SITE-TO-SITE-VPN, AWS-DX-ENCRYPTION, AWS-DX-MACSEC, AWS-ROUTE53-RESOLVER, AWS-IAM-ROLES-ANYWHERE, AWS-IAM-IDENTITY-CENTER, AWS-TRANSIT-GATEWAY, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-SECURITY-LAKE, AWS-DATA-PERIMETER, AWS-MIGRATION-7RS]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 07 — AWS Security Reference Architecture e integração com on-premises { #aws-security-reference-architecture-e-integracao-com-on-premises }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">90 min · ID técnico: M09-L07</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    As aulas anteriores trataram cada área isoladamente. Na prática, elas se encontram em dois lugares: na **estrutura da organização AWS**, que a AWS Security Reference Architecture (SRA) ajuda a desenhar, e nos **pontos de contato com o datacenter** — rede, DNS, identidade, logs e chaves —, onde boa parte dos riscos de um ambiente híbrido se concentra. Esta aula usa a SRA como referência a adaptar, detalha cada ponto de integração com os serviços que o implementam e fecha com o caso da Aurora Pagamentos: situação atual, arquitetura-alvo e roteiro em ondas.

**Pré-requisitos:** as aulas [Aula 02](02-organizations-landing-zones.md), [Aula 03](03-iam-identity-center.md), [Aula 04](04-vpc-network-security.md), [Aula 05](05-kms-secrets-manager.md) e [Aula 06](06-detection-governance.md) deste módulo.

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Usar a AWS SRA como referência adaptável, justificando desvios.
- Projetar os pontos de integração entre a organização AWS e o ambiente on-premises.
- Avaliar opções de conectividade e de proteção do tráfego em trânsito.
- Construir As-Is, To-Be e roteiro por ondas para uma organização real de porte médio.

## Conceito

### A SRA como referência, não como receita

A própria AWS apresenta a SRA como **referência** — um conjunto de diretrizes para implantar serviços de segurança em um ambiente multi-conta — a ser **adaptada** às necessidades de cada organização, e como **documento vivo**, atualizado com o tempo. Seus elementos centrais, vistos nas aulas anteriores:

| Elemento | Onde aparece |
|:---|:---|
| Conta de gerenciamento sem workloads; OUs de segurança, infraestrutura e workloads | Aula 02 |
| Security Tooling como administradora delegada dos serviços de segurança | Aula 02, Aula 06 |
| Log Archive com trilha da organização e Security Lake | Aula 06 |
| Network com conectividade e inspeção | Aula 04 |
| Shared Services com IAM Identity Center delegado | Aula 03 |

Como qualquer arquitetura de referência (Módulo 2 — Aula 05), o valor está em **comparar** a sua proposta com ela e **registrar os desvios** com justificativa — por exemplo, "não teremos conta de Shared Services no primeiro ano; o Identity Center fica delegado à Security Tooling até lá".

### Os cinco pontos de integração com o datacenter

| Ponto | Pergunta | Mecanismos AWS |
|:---|:---|:---|
| **Conectividade** | Por onde o tráfego passa e como é protegido? | Site-to-Site VPN, Direct Connect (com MACsec ou VPN sobre Direct Connect), Transit Gateway |
| **DNS** | Como cada lado resolve os nomes do outro, sem expor tudo? | Route 53 Resolver: endpoints de entrada e saída, regras de encaminhamento por domínio |
| **Identidade** | Como pessoas e servidores do datacenter se autenticam na AWS? | IAM Identity Center federado ao IdP; IAM Roles Anywhere para workloads com certificados |
| **Logs e SOC** | Como o SOC vê tudo em uma visão? | Achados do Security Hub e logs (Security Lake ou bucket central) integrados ao SIEM |
| **Chaves e segredos** | Quem controla chaves usadas pelos dois lados? | KMS, Secrets Manager, acesso por conexão privada (Aula 05) |

## Fundamentos técnicos

### Conectividade

Fatos da documentação que orientam o desenho:

- Cada conexão **Site-to-Site VPN** tem **dois túneis IPsec**, que podem ser usados simultaneamente para alta disponibilidade; termina em um *virtual private gateway* (uma VPC) ou em um **Transit Gateway** (várias VPCs e redes on-premises). A AWS recomenda **CIDRs não sobrepostos**.
- O **AWS Direct Connect não cifra o tráfego por padrão.** Para cifrar, há duas opções documentadas: **MACsec**, nas conexões que o suportam, cifrando na camada 2 **só o enlace entre o roteador do cliente e o equipamento do Direct Connect** (conexões dedicadas de 10, 100 ou 400 Gbps em pontos de presença selecionados; não existe em conexões hospedadas) — o MACsec não é cifragem fim a fim, e o trecho entre o local do Direct Connect e a região fica com a cifragem na camada física que a AWS declara aplicar, fora do controle do cliente; ou **Site-to-Site VPN sobre Direct Connect**, que fornece conexão privada cifrada com IPsec entre o equipamento do cliente e o terminador da VPN na AWS.
- No **Transit Gateway**, rotas de VPN são propagadas por BGP e prefixos permitidos de Direct Connect gateway são anunciados ao roteador on-premises; tabelas de rota separadas segmentam o que cada lado alcança.

Duas regras de arquitetura derivam daí: **o link privado não é, por si só, cifrado**, e **a conexão híbrida é uma fronteira de confiança** — o tráfego que chega do datacenter deve passar pela VPC de inspeção e alcançar apenas as VPCs necessárias, não toda a organização.

### DNS híbrido

O **Route 53 VPC Resolver** (novo nome do Route 53 Resolver) responde, em cada VPC, por nomes públicos, nomes da VPC e zonas hospedadas privadas. Para integrar com o DNS corporativo:

- **Endpoints de saída** e **regras de encaminhamento** enviam consultas de domínios corporativos (por exemplo, `corp.example.com`) para os resolvedores on-premises.
- **Endpoints de entrada** recebem consultas do datacenter para domínios da AWS (por exemplo, `aws.example.com`), com encaminhamento condicional configurado no DNS corporativo.
- As regras podem ser **compartilhadas entre contas** — na SRA, ficam na conta Network.

Como cada direção exige regra explícita por domínio, só os nomes encaminhados atravessam a fronteira — o que também é um controle.

### Identidade dos dois lados

- **Pessoas:** IAM Identity Center federado ao IdP corporativo (Aula 03). O IdP passa a ser dependência crítica do acesso à AWS; o acesso emergencial precisa existir.
- **Servidores e aplicações on-premises:** **IAM Roles Anywhere** emite credenciais temporárias para workloads que apresentam certificado X.509 emitido por uma CA registrada como *trust anchor* (AWS Private CA ou CA externa). Atenção à fronteira documentada: certificados de qualquer trust anchor da conta podem assumir qualquer papel da conta que confie no serviço, **salvo condições na política de confiança**. A página do modelo de confiança recomenda fortemente usar `aws:SourceArn` (o ARN do trust anchor usado na sessão), `aws:SourceAccount` ou `sts:SourceIdentity`, e condições sobre atributos do certificado — Subject, Issuer e SAN, que o serviço expõe como *principal tags*:

  ```json
  {
    "Version": "2012-10-17",
    "Statement": [
      {
        "Effect": "Allow",
        "Principal": { "Service": "rolesanywhere.amazonaws.com" },
        "Action": ["sts:AssumeRole", "sts:TagSession", "sts:SetSourceIdentity"],
        "Condition": {
          "StringEquals": { "aws:PrincipalTag/x509Subject/CN": "conciliacao01.corp.example.com" },
          "ArnEquals": {
            "aws:SourceArn": "arn:aws:rolesanywhere:sa-east-1:111122223333:trust-anchor/EXEMPLO"
          }
        }
      }
    ]
  }
  ```

- **Diretório:** quando workloads na AWS precisam de Active Directory, a decisão entre estender o domínio, criar floresta de recursos ou usar serviço gerenciado envolve os riscos vistos em Módulo 6 — Aula 05 e Módulo 8 — Aula 03.

### Logs e SOC

O SOC corporativo precisa correlacionar eventos do IdP, do datacenter e da AWS. Duas opções comuns: o SIEM consome achados do Security Hub e logs do bucket central da Log Archive; ou o Security Lake normaliza os dados em OCSF e o SIEM é assinante. Em ambos, os eventos de conectividade (túneis, BGP) e de DNS entram no mesmo caso.

## Exemplo empresarial: Aurora Pagamentos

### Situação atual (As-Is)

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l07-as-is.mmd"
```

<figcaption>Figura 1 — As-Is da Aurora: duas contas fora de uma organização, pagamentos e testes juntos, trilha alterável, usuários IAM com chaves, pipeline com chave fixa, VPN com túnel único e rotas amplas, detecção parcial.</figcaption>
</figure>

| Problema | Risco | Princípio violado |
|:---|:---|:---|
| Pagamentos e testes na mesma conta | Credencial de teste alcança produção; escopo PCI ampliado | Isolamento por conta |
| Trilha local alterável | Investigação impossível após comprometimento | Rastreabilidade |
| Usuários IAM e chave fixa no pipeline | Vazamento de credencial com acesso direto | Identidade forte |
| VPN com túnel único e rotas para toda a rede | Indisponibilidade; movimento lateral do datacenter para a AWS e vice-versa | Segurança em todas as camadas |
| DNS por arquivos de hosts | Erros e desvios não detectados | Automação |
| GuardDuty em uma região | Atividade em outras regiões invisível | Preparação para eventos |
| Bucket de analytics com acesso amplo | Exposição de dados pessoais | Proteger dados; pessoas longe dos dados |

### Arquitetura-alvo (To-Be)

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l07-to-be.mmd"
```

<figcaption>Figura 2 — To-Be da Aurora, baseado na SRA: organização com OUs e guardrails, Identity Center federado, pipeline com OIDC, conta Network com Transit Gateway, inspeção, VPNs redundantes e Resolver endpoints, Roles Anywhere para servidores on-premises, logs e achados centralizados e enviados ao SIEM.</figcaption>
</figure>

Desvios em relação à SRA, registrados em ADR:

- **OU PCI** dentro de Workloads, com SCPs adicionais — a SRA não prescreve OUs por regulação, mas a separação reduz o escopo de avaliação.
- **Conta de borda** para entrada da internet, em vez de entrada por VPC de workload, por exigência do time de rede.
- **Direct Connect só na fase 2**; na fase 1, duas VPNs IPsec redundantes.

### Roteiro em ondas

| Onda | Entregas | Critério de saída |
|:---|:---|:---|
| 0 — Fundação (mês 1–2) | Organização, OUs, Security Tooling e Log Archive, trilha da organização, SCPs base, Identity Center federado | Nenhum acesso humano por usuário IAM; trilha protegida testada |
| 1 — Detecção e rede (mês 2–4) | GuardDuty, Config, Security Hub CSPM, Inspector em todas as contas; conta Network com Transit Gateway, inspeção e VPNs redundantes; Resolver endpoints | Achados no SIEM; teste de segmentação datacenter ↔ AWS |
| 2 — Migração do CDE (mês 4–7) | Conta pagamentos-prod na OU PCI; chaves e segredos (Aula 05); pipeline com OIDC; Roles Anywhere para o job de conciliação on-premises | Avaliação interna PCI sem achados de segmentação, chaves ou acesso |
| 3 — Desativação (mês 7–9) | Contas antigas esvaziadas e movidas para a OU Suspended; Macie nos buckets de dados pessoais | Zero chaves de longa duração; contas antigas encerradas |

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Ponto de partida | Contas criadas por projeto | Organização desenhada a partir de uma referência, com desvios registrados |
| Link com o datacenter | "É privado, então é seguro" | Cifrado (VPN ou MACsec), redundante, inspecionado e segmentado |
| DNS | Arquivos de hosts, zonas duplicadas | Resolver endpoints com encaminhamento por domínio |
| Identidade de servidores on-premises | Chaves de acesso em arquivos | IAM Roles Anywhere com PKI corporativa e condições |
| SOC | Visões separadas | Uma visão correlacionada no SIEM |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos da AWS que os implementam:

| Controle ou padrão | Objetivo na integração com o datacenter | Referência |
|:---|:---|:---|
| Arquitetura de segurança | Organização comparada à SRA, com desvios registrados em ADR | SP 800-53: PL-8 (Security and Privacy Architectures) |
| Confidencialidade e integridade em trânsito | Link híbrido cifrado (VPN IPsec, VPN sobre Direct Connect ou MACsec, conforme o trecho a proteger) | SP 800-53: SC-8 (Transmission Confidentiality and Integrity); SC-8(1) (Cryptographic Protection) |
| Proteção de fronteira | Conexão híbrida tratada como fronteira, com inspeção e rotas mínimas | SP 800-53: SC-7 (Boundary Protection) |
| Serviços de telecomunicações sem ponto único | VPNs sobre provedores de internet ou circuitos distintos, em equipamentos distintos (dois túneis na mesma conexão não bastam); na fase 2, Direct Connect com VPN de contingência | SP 800-53: CP-8 (Telecommunications Services); CP-8(2) (Single Points of Failure) |
| Resolução de nomes | DNS híbrido com encaminhamento explícito por domínio | SP 800-53: SC-22 (Architecture and Provisioning for Name/Address Resolution Service) |
| Identificação de dispositivos e serviços | Servidores on-premises autenticados por certificado da PKI corporativa, com condições na confiança | SP 800-53: IA-3 (Device Identification and Authentication); IA-9 (Service Identification and Authentication) |
| Correlação | Eventos da AWS, do IdP e do datacenter no mesmo caso | SP 800-53: AU-6(3) (Correlate Audit Record Repositories) |
| Infraestrutura e monitoração de rede | Rede híbrida documentada, gerida e monitorada | CIS v8.1: Controles 12 (Network Infrastructure Management) e 13 (Network Monitoring and Defense) |
| Arquitetura de referência do provedor | Estrutura de contas e serviços de segurança | AWS Security Reference Architecture |

## Aplicabilidade: on-premises, cloud e híbrido

Esta aula é, por definição, híbrida. O mesmo raciocínio — referência do provedor, cinco pontos de integração, As-Is/To-Be e ondas — se aplica ao Azure (Azure Landing Zones, ExpressRoute, Private DNS Resolver) e ao Google Cloud (Módulo 10), e é generalizado para ambientes multicloud no Módulo 11.

## Como especificar e implementar

- "A organização AWS segue a estrutura da AWS SRA; desvios são registrados em ADR com justificativa."
- "A conectividade com o datacenter usa no mínimo duas conexões cifradas e redundantes; Direct Connect sem MACsec carrega VPN IPsec."
- "O tráfego do datacenter para a AWS passa pela VPC de inspeção e alcança apenas as VPCs autorizadas na tabela de rota."
- "A resolução de nomes entre datacenter e AWS usa Resolver endpoints e regras por domínio, mantidas na conta Network."
- "Workloads on-premises que chamam APIs da AWS usam IAM Roles Anywhere com condições que restringem trust anchor e certificado."
- "Achados e logs da AWS são correlacionados no SIEM com eventos do IdP e do datacenter."

## Trade-offs, limitações e antipadrões

- **Trade-off:** seguir a SRA à risca dá previsibilidade e pode trazer contas e serviços que a organização ainda não consegue operar; adaptar exige registrar e revisar os desvios.
- **Trade-off:** Direct Connect traz desempenho consistente e prazos e custos maiores; VPN sobre internet é rápida de implantar e menos previsível.
- **Limitação:** a SRA descreve serviços AWS; a integração com o datacenter depende da maturidade on-premises (PKI, DNS, IdP, SIEM).
- **Antipadrão — rotas para "toda a rede corporativa"** na conexão híbrida.
- **Antipadrão — Direct Connect sem cifragem para dados de cartão** por ser "link dedicado".
- **Antipadrão — trust anchor do Roles Anywhere sem condições** nas políticas de confiança.

## Como validar

- Teste de segmentação a partir do datacenter: alcançar apenas as VPCs e portas autorizadas.
- Derrubar um túnel ou uma conexão e medir o tempo de convergência.
- Resolver nomes nos dois sentidos e confirmar que domínios não encaminhados não atravessam.
- Tentar assumir um papel com certificado de outra CA ou de outro servidor: deve falhar.
- Executar um cenário de ponta a ponta (credencial comprometida no datacenter usada na AWS) e verificar a correlação no SIEM.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Do datacenter, só as VPCs e portas autorizadas são alcançáveis | Relatório do teste de segmentação comparado à matriz de fluxos |
| Queda de um túnel ou conexão não interrompe o serviço além do tempo aceito | Tempo de convergência medido no teste de falha |
| Domínios não encaminhados não atravessam a fronteira | Consultas de teste nos dois sentidos, com as respostas registradas |
| Certificado de outra CA ou de outro servidor não assume o papel | Tentativa negada, com o evento no CloudTrail |
| Cenário híbrido de ponta a ponta aparece como um caso no SIEM | Caso com eventos do IdP, do datacenter e da AWS correlacionados |
| Desvios em relação à SRA registrados | ADRs com justificativa e data de revisão |

## Como apresentar e justificar

- **Para a diretoria:** "Em nove meses, saímos de duas contas sem controle central para uma organização em que produção, logs e segurança são separados, a conexão com o datacenter é cifrada e redundante, e o SOC vê tudo em um lugar."
- **Para o avaliador PCI:** "O ambiente de cartão tem conta e OU próprias, segmentação demonstrável a partir do datacenter, chaves com separação de funções e trilha protegida."
- **Para os times:** "Cada onda tem um critério de saída mensurável; não avançamos sem cumpri-lo."

## Checklist de revisão arquitetural

- [ ] Estrutura comparada com a SRA e desvios registrados.
- [ ] Conectividade cifrada, redundante e segmentada.
- [ ] DNS híbrido com encaminhamento por domínio.
- [ ] Identidade de pessoas federada; de servidores on-premises sem chaves fixas.
- [ ] Logs e achados correlacionados no SIEM.
- [ ] Roteiro em ondas com critérios de saída.

## Questões de compreensão

**1.** Um link Direct Connect dedicado é suficiente para proteger dados de cartão em trânsito?

??? success "Resposta comentada"

    Não. A documentação afirma que o Direct Connect não cifra o tráfego por padrão. É preciso MACsec, nas conexões que o suportam, ou VPN IPsec sobre o Direct Connect — além da cifragem na camada de aplicação, quando exigida.

**2.** Por que o DNS híbrido com regras por domínio também é um controle de segurança?

??? success "Resposta comentada"

    Porque só os domínios explicitamente encaminhados atravessam a fronteira em cada direção, o que limita o que cada lado descobre e resolve do outro e torna o fluxo auditável.

**3.** Qual o principal cuidado ao configurar o IAM Roles Anywhere?

??? success "Resposta comentada"

    Restringir as políticas de confiança dos papéis com condições sobre o trust anchor e atributos do certificado, porque, sem condições, certificados de qualquer trust anchor da conta podem assumir qualquer papel da conta que confie no serviço.

**4.** Por que registrar desvios em relação à SRA?

??? success "Resposta comentada"

    Porque a SRA é referência a adaptar; registrar o desvio e a justificativa permite revisá-lo quando o contexto mudar e explica a decisão a auditores e a novos membros da equipe.

## Exercício de tomada de decisão

!!! question "Cenário: conectividade da fase 1 da Aurora"

    A Aurora precisa conectar o datacenter à organização AWS em até dois meses, com tráfego de dados de cartão entre o job de conciliação on-premises e a conta de pagamentos. Volume inicial baixo, crescimento previsto em um ano. Alternativas: **A — Direct Connect com MACsec**, **B — VPN IPsec sobre Direct Connect** e **C — duas VPNs IPsec pela internet, terminadas no Transit Gateway**. Compare as três com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério), recomende uma para a fase 1 e proponha a evolução.

**Objetivos avaliados:** Avaliar opções de conectividade e de proteção do tráfego em trânsito; planejar a integração com o ambiente on-premises por ondas.

**Entrega esperada:** Matriz ponderada preenchida, recomendação para a fase 1, evolução proposta e o gatilho que a dispara, em até uma página.

**Critérios de avaliação:**

- A análise diz em que trecho cada mecanismo cifra o tráfego.
- A recomendação cabe no prazo de dois meses.
- A evolução tem gatilho mensurável, como volume ou latência.

??? success "Resolução de referência"

    | Critério | Peso | A — Direct Connect + MACsec | B — VPN sobre Direct Connect | C — Duas VPNs pela internet |
    |:---|:---|:---|:---|:---|
    | Confidencialidade em trânsito até a AWS | 3 | 2 | 3 | 3 |
    | Desempenho e consistência | 2 | 3 | 2 | 1 |
    | Prazo de implantação (dois meses) | 2 | 1 | 1 | 3 |
    | Custo | 1 | 1 | 1 | 3 |
    | **Total ponderado** | | **15** | **16** | **20** |

    - **Pesos:** dados de cartão em trânsito tornam a confidencialidade o critério dominante (peso 3); o prazo de dois meses e o desempenho pesam 2; o custo pesa 1, porque o volume inicial é baixo. A nota 2 de A em confidencialidade reflete o trecho documentado: o MACsec cifra só o enlace até o local do Direct Connect; dali até a região vale a cifragem na camada física declarada pela AWS, sem chave nem evidência sob controle da Aurora.
    - **Recomendação: C na fase 1**, com dois túneis por conexão, duas conexões em equipamentos distintos e sobre provedores de internet distintos (CP-8(2)), rotas mínimas e passagem pela VPC de inspeção. **Fase 2:** quando o volume justificar, VPN IPsec sobre Direct Connect (B), que mantém a cifragem de ponta a ponta até o terminador da VPN na AWS; MACsec só entra se a análise do trecho entre o local do Direct Connect e a região for aceita pela avaliação PCI, ou se for combinado a cifragem na aplicação. A VPN pela internet permanece como contingência. Registrar a decisão e o gatilho de revisão (volume ou latência) em ADR.
    - **Trade-off aceito e risco residual:** na fase 1, o desempenho depende da internet — latência e perda variáveis podem atrasar o job de conciliação. O residual é tratado com monitoração dos túneis, janela do job com folga e o gatilho de revisão no ADR.
    - **O que mudaria a decisão:** um volume já alto no início, ou um requisito de latência estável para o job, justificaria contratar o Direct Connect desde já e usar C só até a entrega do circuito; um prazo maior que o tempo de provisionamento do circuito tornaria B viável já na fase 1.

    **Erros comuns:**

    - Tratar o Direct Connect como cifrado por ser privado.
    - Supor que o MACsec protege o caminho inteiro até a região.
    - Recomendar o circuito dedicado sem considerar o prazo de provisionamento.

## Pontos-chave

- A SRA é referência a adaptar; registre os desvios.
- Cinco pontos de integração: conectividade, DNS, identidade, logs e chaves.
- Direct Connect não cifra por padrão; VPN tem dois túneis por conexão.
- DNS híbrido por domínio e Roles Anywhere com condições são controles, não só conveniências.
- As-Is, To-Be e ondas com critérios de saída tornam a migração governável.

<!-- next-steps:start -->

!!! tip "Próximos passos"

    Você concluiu a última aula do **Módulo 9** — [voltar ao módulo](index.md).

    Atividades integradoras:

    - [Caso B — Migração para AWS (Ipê Educação)](../../case-studies/case-b-ipe/index.md)

    Em seguida: [Módulo 10 — Azure e Google Cloud](../../modules/10-azure-gcp/index.md).

<!-- next-steps:end -->

## Referências

### Fundamentação principal

- AWS. *AWS Security Reference Architecture*. <https://docs.aws.amazon.com/prescriptive-guidance/latest/security-reference-architecture/welcome.html>. *(Páginas de boas-vindas, arquitetura e Security Tooling lidas em 2026-10-23.)*
- AWS. *What is AWS Site-to-Site VPN?* *(Lido.)*
- AWS. *Encryption in AWS Direct Connect*. *(Lido; trecho cifrado pelo MACsec reconferido em 2026-10-29.)*
- AWS. *MAC Security in Direct Connect*. <https://docs.aws.amazon.com/directconnect/latest/UserGuide/MACsec.html>. *(Lido em 2026-11-04.)*
- AWS. *What is Route 53 VPC Resolver?* *(Lido.)*
- AWS. *What is IAM Roles Anywhere?* e *The IAM Roles Anywhere trust model*. *(Lidos; condições recomendadas conferidas em 2026-10-29.)*
- AWS. *What is IAM Identity Center?* *(Lido.)*
- AWS. *What is AWS Transit Gateway?* *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — PL-8, SC-7, SC-8, SC-8(1), CP-8, CP-8(2), SC-22, IA-3, IA-9 e AU-6(3) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 12 e 13.

### Leitura complementar

- AWS. *What is Amazon Security Lake?*
- AWS. *Building a Data Perimeter on AWS*. 2023.
- AWS. *Migration strategies (7 Rs)*.

### Aplicação prática

- Para uma organização fictícia com datacenter e dois workloads a migrar, produza o As-Is, o To-Be comparado à SRA (com desvios registrados) e o roteiro em ondas com critérios de saída. O [Caso A — Meridiana](../../case-studies/case-a-meridiana/index.md) oferece o contexto on-premises.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
