---
id: M09-L04
title: "Aula 04 — Rede: VPC, Security Groups, NACLs, roteamento e endpoints"
public_title: "Módulo 9 — Aula 04 — Rede: VPC, Security Groups, NACLs, roteamento e endpoints"
description: Segurança de rede na AWS — desenho de VPCs em camadas, security groups como mecanismo principal e NACLs como defesa em profundidade, roteamento e Transit Gateway, inspeção centralizada com AWS Network Firewall, VPC endpoints e PrivateLink com políticas de endpoint, e VPC Flow Logs.
domain: cloud-security
tier: professional
status: published
prerequisites: [M09-L02, M05-L01, M05-L03]
objectives:
  - Desenhar uma VPC em camadas com security groups referenciando security groups.
  - Diferenciar security groups e NACLs e usar cada um no papel adequado.
  - Projetar roteamento e inspeção com Transit Gateway e AWS Network Firewall.
  - Manter o tráfego para serviços AWS na rede privada com VPC endpoints e políticas de endpoint.
minutes: 75
sources: [AWS-VPC-INFRA-SECURITY, AWS-SG-RULES, AWS-VPC-ENDPOINT-POLICIES, AWS-S3-CLOUDTRAIL-LOGGING, AWS-NETWORK-FIREWALL, AWS-NFW-BEST-PRACTICES, AWS-TRANSIT-GATEWAY, AWS-SRA, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-DATA-PERIMETER, NIST-SP800-41-R1, AWS-SITE-TO-SITE-VPN]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M09
---

# Aula 04 — Rede: VPC, Security Groups, NACLs, roteamento e endpoints { #rede-vpc-security-groups-nacls-roteamento-e-endpoints }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 9 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M09-L04</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A rede na AWS é definida por software: uma **VPC** é uma rede privada virtual com sub-redes, tabelas de rota e gateways que você descreve em código. Os princípios do Módulo 5 continuam valendo — zonas, fluxos mínimos, inspeção onde faz sentido —, mas os mecanismos mudam. O controle principal é o **security group**, stateful e associado a cada recurso; as **NACLs** são uma camada adicional na sub-rede. O **Transit Gateway** conecta VPCs e o datacenter, e o **AWS Network Firewall** inspeciona o que precisa ser inspecionado. Os **VPC endpoints** mantêm o acesso a serviços AWS longe da internet e permitem aplicar políticas no ponto de rede.

**Pré-requisitos:** [Organizations e landing zones](02-organizations-landing-zones.md), [Zonas e segmentação](../05-network-security/01-zones-segmentation.md) e [Tráfego norte-sul e leste-oeste](../05-network-security/03-north-south-east-west.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Desenhar uma VPC em camadas com security groups referenciando security groups.
- Diferenciar security groups e NACLs e usar cada um no papel adequado.
- Projetar roteamento e inspeção com Transit Gateway e AWS Network Firewall.
- Manter o tráfego para serviços AWS na rede privada com VPC endpoints e políticas de endpoint.

## Conceito

### Security groups e NACLs

A documentação da Amazon VPC compara os dois mecanismos:

| Característica | Security group | Network ACL |
|:---|:---|:---|
| Nível | Instância (interface de rede) | Sub-rede |
| Regras | Somente permissão | Permissão e negação |
| Avaliação | Todas as regras antes de decidir | Em ordem, da menor numeração para a maior |
| Estado | **Stateful** — o retorno é permitido automaticamente | **Stateless** — o retorno precisa de regra explícita |
| Papel | **Mecanismo principal** de controle | Camada adicional de defesa |

Uma propriedade torna o security group especialmente útil para microsegmentação: uma regra pode ter como origem **outro security group**, em vez de endereços IP. "O banco aceita a porta 5432 apenas de instâncias com o security group da aplicação" continua correto quando instâncias são criadas e destruídas.

Dois padrões da documentação que o desenho precisa considerar: um security group recém-criado **não tem regras de entrada** (nada entra até que se adicione uma regra), mas **tem uma regra de saída que permite todo o tráfego**; e, quando vários security groups estão associados ao mesmo recurso, suas regras são **agregadas** em um único conjunto. Restringir a saída é, portanto, uma decisão explícita — sem ela, uma instância comprometida fala com qualquer destino que a rota alcançar. A AWS também recomenda não usar o security group padrão da VPC e criar security groups específicos.

### Roteamento e Transit Gateway

Cada sub-rede tem uma **tabela de rota**. Uma sub-rede é "pública" porque sua tabela tem rota para um **internet gateway**; sem essa rota, ela é privada. O **Transit Gateway** é um hub que interconecta VPCs e redes on-premises:

- **Anexos** ligam VPCs, conexões VPN, Direct Connect gateways e outros transit gateways (peering).
- Cada anexo é **associado a exatamente uma tabela de rota** do Transit Gateway; uma tabela pode ter vários anexos.
- Rotas podem ser **propagadas** dinamicamente a partir de VPN e Direct Connect (BGP) ou criadas estaticamente.

Múltiplas tabelas de rota no Transit Gateway são o mecanismo para **segmentar** — por exemplo, impedir que VPCs de não produção alcancem VPCs de produção, ou forçar que todo tráfego entre zonas passe por uma VPC de inspeção.

### AWS Network Firewall

O **AWS Network Firewall** é um firewall gerenciado, stateful, com detecção e prevenção de intrusão para VPCs. Segundo a documentação:

- Filtra tráfego de e para internet gateway, NAT gateway, VPN e Direct Connect.
- Tem regras **stateless** (pacote a pacote) e **stateful** (no contexto do fluxo), estas com motor **compatível com regras Suricata**.
- Permite **filtrar por domínio** — por exemplo, permitir saída apenas para domínios conhecidos.
- O tráfego é direcionado ao firewall pelas **tabelas de rota da VPC**. O endpoint do firewall não filtra o tráfego que entra ou sai da própria sub-rede em que está — por isso a documentação manda reservar sub-redes dedicadas, uma por zona de disponibilidade em que houver endpoint.

### VPC endpoints e PrivateLink

Os **VPC endpoints** permitem acessar serviços AWS (e serviços de terceiros via **AWS PrivateLink**) por endereços privados, sem passar pela internet. Cada endpoint pode ter uma **política de endpoint**, que:

- é uma política baseada em recurso que controla quais principais e ações podem usar o endpoint;
- **não substitui** as políticas de identidade e de recurso — ela se soma como mais uma camada;
- tem, por padrão, **acesso total** — ou seja, sem uma política explícita, o endpoint não restringe nada.

## Fundamentos técnicos

### Uma VPC de workload em camadas

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m09-l04-vpc.mmd"
```

<figcaption>Figura 1 — VPC de workload em camadas: balanceador com WAF na sub-rede pública, aplicação e dados em sub-redes privadas, security groups encadeados, endpoints para serviços AWS e saída pelo Transit Gateway até a VPC de inspeção da conta Network.</figcaption>
</figure>

Os security groups da figura, como especificação:

| Security group | Entrada | Origem | Saída |
|:---|:---|:---|:---|
| `sg-alb` | TCP 443 | Internet (ou faixas de parceiros) | TCP 8443 para `sg-app` |
| `sg-app` | TCP 8443 | `sg-alb` | TCP 5432 para `sg-db`; TCP 443 para `sg-endpoints`; TCP 443 para a saída inspecionada |
| `sg-db` | TCP 5432 | `sg-app` | Nenhuma (regra padrão de saída removida) |
| `sg-endpoints` | TCP 443 | `sg-app` | Nenhuma |

A NACL das sub-redes de dados, como defesa adicional, nega qualquer tráfego vindo das sub-redes públicas — se alguém errar um security group, a NACL ainda impede o caminho direto do balanceador ao banco.

### Inspeção: o que, onde e por quê

Inspecionar tudo é caro e cria gargalos; não inspecionar nada perde visibilidade. Uma divisão comum:

| Fluxo | Controle típico |
|:---|:---|
| Internet → aplicação | WAF no balanceador ou na CDN; security group |
| Aplicação → internet (saída) | VPC de inspeção com Network Firewall e filtragem por domínio; NAT centralizado |
| VPC ↔ datacenter | Transit Gateway com rota pela VPC de inspeção |
| VPC ↔ VPC (zonas diferentes) | Tabelas do Transit Gateway separadas; inspeção quando há fronteira de confiança |
| Dentro do workload | Security groups referenciando security groups |
| Aplicação → serviços AWS | VPC endpoints com política de endpoint |

O guia de boas práticas do Network Firewall mantido pela AWS descreve dois modelos principais e um combinado:

| Modelo | Como funciona | A favor | Contra |
|:---|:---|:---|:---|
| **Centralizado** | VPC de inspeção (ou anexo nativo do firewall) alcançada pelo Transit Gateway, na conta Network | Descrito pelo guia como o mais comum e recomendado em ambientes multi-conta; menos endpoints e gestão concentrada | Na VPC de inspeção própria, a equipe gerencia sub-redes, endpoints e rotas, e precisa habilitar o *appliance mode* no anexo do Transit Gateway — esquecê-lo causa roteamento assimétrico, que degrada a inspeção sem alarde |
| **Distribuído** | Endpoints do firewall em cada VPC que precisa de inspeção | Tráfego fica local; domínios de falha e políticas independentes por VPC | Custo e gestão crescem com o número de VPCs — o guia cita 10 VPCs em 3 zonas exigindo 30 endpoints |
| **Combinado** | Centralizado para saída e leste-oeste; distribuído para a entrada de algumas VPCs | Inspeção dedicada onde é necessária | Dois conjuntos de endpoints e mais trabalho de coerência; o guia não o recomenda como ponto de partida |

Em qualquer modelo, cada zona de disponibilidade deve ter seu endpoint, com rotas para o endpoint **local**: segundo o mesmo guia, rotear entre zonas dobra o custo de transferência e acrescenta latência.

### Políticas de endpoint como parte do perímetro de dados

Uma política no endpoint de S3 pode permitir somente o acesso a buckets da própria organização, impedindo que uma credencial válida seja usada para copiar dados para um bucket externo pela rede da empresa:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SomenteRecursosDaOrganizacao",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": "*",
      "Condition": {
        "StringEquals": { "aws:ResourceOrgID": "o-exemplo1234" }
      }
    }
  ]
}
```

O exemplo é ilustrativo: serviços que dependem de buckets da própria AWS (repositórios de pacotes, por exemplo) podem precisar de exceções, que devem ser testadas antes da aplicação.

### Visibilidade

**VPC Flow Logs** registram metadados dos fluxos aceitos e rejeitados e são uma das fontes fundamentais do GuardDuty (Aula 06). Logs do Network Firewall e consultas DNS do resolvedor completam a visão.

## Exemplo empresarial

!!! example "Aurora Pagamentos — a VPC do ambiente de cartão"

    Na conta pagamentos-prod, a VPC tem três camadas em duas zonas de disponibilidade, sem internet gateway: a entrada de clientes chega por um balanceador publicado na conta de borda, e a saída para adquirentes passa pela VPC de inspeção na conta Network, com filtragem por domínio que permite apenas os domínios dos adquirentes contratados. O acesso a S3, KMS e Secrets Manager é feito por endpoints com política que restringe recursos à organização. A tabela do Transit Gateway associada à VPC de pagamentos só tem rotas para a VPC de inspeção — nenhuma VPC de não produção alcança o ambiente de cartão. Os flow logs vão para a conta Log Archive.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Segmentação | Faixas de IP e regras por endereço | Security groups referenciando security groups |
| Sub-redes | Tudo em sub-redes públicas | Somente pontos de entrada em sub-redes públicas |
| Saída à internet | NAT por VPC sem filtro | Saída centralizada com inspeção e filtragem por domínio |
| Serviços AWS | Pela internet via NAT | VPC endpoints com políticas |
| Conectividade entre VPCs | Peering em malha | Transit Gateway com tabelas de rota por zona |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos da AWS que os implementam:

| Controle ou padrão | Objetivo na rede da AWS | Referência |
|:---|:---|:---|
| Proteção de fronteira | Pontos de entrada e saída definidos, inspecionados e monitorados | SP 800-53: SC-7 (Boundary Protection) |
| Negar por padrão | Security groups e NACLs só com os fluxos necessários; saída padrão removida onde não é preciso | SP 800-53: SC-7(5) (Deny by Default — Allow by Exception) |
| Imposição de fluxos | Tabelas do Transit Gateway e security groups impõem a matriz de fluxos entre zonas | SP 800-53: AC-4 (Information Flow Enforcement) |
| Separação lógica de fluxos | Produção, não produção e ambiente de cartão em tabelas de rota separadas | SP 800-53: AC-4(21) (Physical or Logical Separation of Information Flows) |
| Monitoração de tráfego | Flow logs, logs do firewall e consultas DNS centralizados e analisados | SP 800-53: SI-4(4) (Inbound and Outbound Communications Traffic) |
| Gestão da infraestrutura de rede | Rede descrita em código, revisada e documentada | CIS v8.1: Controle 12 (Network Infrastructure Management) |
| Monitoração e defesa de rede | Inspeção e filtragem na saída; coleta de flow logs | CIS v8.1: Controle 13 (Network Monitoring and Defense) |
| Mecanismos da AWS | Segmentação, inspeção e acesso privado a serviços | Security groups, NACLs, Transit Gateway, AWS Network Firewall, VPC endpoints |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** zonas, firewalls e ACLs do Módulo 5 têm equivalentes diretos; a diferença é o security group por recurso, mais granular que a VLAN.
- **Cloud:** Azure usa VNets, NSGs e Azure Firewall; Google Cloud, VPCs globais com regras de firewall e políticas hierárquicas (Módulo 10).
- **Híbrido:** o Transit Gateway termina VPN e Direct Connect; CIDRs não sobrepostos entre datacenter e VPCs evitam NAT e ambiguidades (Módulo 11 — Aula 01).

## Como especificar e implementar

- "Somente balanceadores e pontos de entrada ficam em sub-redes com rota para internet gateway."
- "Regras de security group entre camadas referenciam security groups, não faixas de IP."
- "A saída para a internet passa pela VPC de inspeção com filtragem por domínio; NAT por VPC é exceção registrada."
- "Acesso a S3, KMS e Secrets Manager é feito por VPC endpoints com política de endpoint explícita."
- "Tabelas de rota do Transit Gateway impedem rotas entre não produção e produção."
- "VPC Flow Logs habilitados em todas as VPCs, com destino na conta Log Archive."

## Trade-offs, limitações e antipadrões

- **Trade-off:** inspeção centralizada simplifica a gestão e cria dependência e custo de tráfego; distribuída é mais resiliente e mais cara de operar.
- **Limitação:** security groups não registram por si só o conteúdo do tráfego; inspeção de conteúdo exige WAF ou firewall.
- **Antipadrão — `0.0.0.0/0` em security group de banco "temporariamente".**
- **Antipadrão — endpoint com política padrão** acreditando que ele restringe acesso.
- **Antipadrão — NACLs complexas como controle principal**, difíceis de manter por serem stateless e ordenadas.
- **Antipadrão — CIDRs sobrepostos** entre VPCs e datacenter.
- **Antipadrão — manter a regra de saída padrão** ("permitir tudo") em security groups de dados e de serviços internos.

## Como validar

- Analisar a acessibilidade de rede (por exemplo, com o Reachability Analyzer ou consultas de configuração) entre balanceador e banco: deve não haver caminho direto.
- Testar a saída para um domínio não permitido a partir da aplicação.
- A partir de uma instância de não produção, tentar alcançar a VPC de pagamentos.
- Tentar gravar em um bucket de outra conta fora da organização através do endpoint de S3.
- Conferir flow logs de rejeições após os testes.
- Conferir, por consulta de configuração, que nenhum security group de dados tem a regra de saída padrão e que o anexo da VPC de inspeção tem *appliance mode* habilitado.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Não há caminho de rede do balanceador ao banco | Resultado do Reachability Analyzer (ou consulta equivalente) sem caminho |
| Saída para domínio não permitido é bloqueada | Tentativa registrada e evento de bloqueio no log do Network Firewall |
| Não produção não alcança a VPC de pagamentos | Teste a partir de instância de não produção, com rejeição nos flow logs |
| Endpoint de S3 não permite gravar em bucket fora da organização | Tentativa negada; o evento só aparece no CloudTrail se a trilha registrar eventos de dados do S3, que não são registrados por padrão e têm custo adicional |
| Flow logs ativos em todas as VPCs, com destino na Log Archive | Inventário de VPCs comparado à configuração de flow logs |

## Como apresentar e justificar

- **Para a diretoria:** "O banco de pagamentos não tem caminho para a internet e só conversa com a aplicação. A saída para os adquirentes passa por um único ponto inspecionado."
- **Para o time de rede:** "Mantemos zonas e fluxos mínimos; a diferença é que a regra acompanha a instância, não o endereço."
- **Para o auditor PCI:** "A segmentação do ambiente de cartão está nas tabelas de rota do Transit Gateway e nos security groups; aqui estão os testes de segmentação."

## Checklist de revisão arquitetural

- [ ] Sub-redes públicas só para pontos de entrada.
- [ ] Security groups encadeados por referência.
- [ ] NACLs como defesa adicional, simples.
- [ ] Saída inspecionada e filtrada por domínio.
- [ ] VPC endpoints com política explícita.
- [ ] Tabelas do Transit Gateway separando zonas.
- [ ] Flow logs centralizados.

## Questões de compreensão

**1.** Por que o retorno de uma conexão permitida por security group não precisa de regra, mas na NACL precisa?

??? success "Resposta comentada"

    Porque o security group é stateful — rastreia a conexão e permite o retorno automaticamente — e a NACL é stateless, avaliando cada pacote isoladamente.

**2.** Uma VPC endpoint com a política padrão restringe o acesso?

??? success "Resposta comentada"

    Não. A política padrão concede acesso total; a restrição depende de uma política explícita, que se soma — sem substituir — às políticas de identidade e de recurso.

**3.** Como impedir que VPCs de não produção alcancem a produção quando todas estão no mesmo Transit Gateway?

??? success "Resposta comentada"

    Associando os anexos a tabelas de rota diferentes no Transit Gateway, sem rotas entre os grupos, ou com rota apenas para a VPC de inspeção.

**4.** O que a filtragem por domínio do Network Firewall acrescenta em relação ao security group?

??? success "Resposta comentada"

    Controle da saída por nome de destino, útil quando os destinos legítimos são poucos domínios com IPs variáveis — algo que o security group, baseado em endereços e portas, não expressa.

## Exercício de tomada de decisão

!!! question "Cenário: modelo de inspeção da Aurora"

    A Aurora terá 12 VPCs no primeiro ano, em duas regiões, e precisa — por requisito do ambiente de cartão e da política interna — inspecionar a saída para a internet e o tráfego com o datacenter. A equipe de rede tem quatro pessoas. As alternativas são **A — inspeção centralizada** (VPC de inspeção na conta Network, alcançada pelo Transit Gateway), **B — inspeção distribuída** (firewall em cada VPC) e **C — só security groups e NAT por VPC**. Aplique primeiro os requisitos obrigatórios como filtro, compare as alternativas com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Projetar roteamento e inspeção com Transit Gateway e AWS Network Firewall; usar requisitos obrigatórios como filtro.

**Entrega esperada:** Filtro de requisitos, matriz ponderada preenchida e recomendação com o desenho da inspeção por zona de disponibilidade, em até uma página.

**Critérios de avaliação:**

- A alternativa que não cumpre a inspeção obrigatória sai antes da soma, e não por pontuação baixa.
- O desenho prevê endpoint por zona, rota para o endpoint local e simetria do tráfego (*appliance mode*).
- O risco residual trata a concentração da inspeção em um ponto por região.

??? success "Resolução de referência"

    **Filtro de requisitos obrigatórios (antes da soma):** C não inspeciona a saída nem o tráfego com o datacenter e é eliminada — um requisito obrigatório funciona como filtro, não como critério ponderado. Ela aparece na tabela só para mostrar por que a soma, sozinha, enganaria: C supera B no total.

    | Critério | Peso | A — Centralizada | B — Distribuída | C — Só security groups (eliminada) |
    |:---|:---|:---|:---|:---|
    | Visibilidade e controle da saída | 3 | 3 | 3 | 1 |
    | Esforço de operação para quatro pessoas | 3 | 3 | 1 | 3 |
    | Resiliência a falha de um ponto | 2 | 2 | 3 | 3 |
    | Custo | 1 | 2 | 1 | 3 |
    | **Total ponderado** | | **24** | **19** | **21** |

    - **Pesos:** visibilidade da saída é o objetivo do requisito, e a equipe de quatro pessoas é a restrição mais dura (peso 3); resiliência pesa 2, porque pode ser tratada no desenho com endpoints em várias zonas; custo pesa 1, porque nenhuma restrição orçamentária foi declarada.
    - **Recomendação: A**, com um endpoint do firewall em cada zona de disponibilidade usada, rotas para o endpoint local e *appliance mode* no anexo da VPC de inspeção. B pode ser adotada depois para VPCs com requisitos próprios, registrada em ADR.
    - **Trade-off aceito e risco residual:** a inspeção passa a depender da VPC de inspeção e do Transit Gateway de cada região; uma falha ou um erro de rota ali afeta todas as VPCs da região. O residual é tratado com endpoints em várias zonas, mudanças de rota por pipeline com revisão e alarme para queda do tráfego inspecionado.
    - **O que mudaria a decisão:** uma VPC com requisito de domínio de falha próprio ou política de inspeção muito diferente — por exemplo, a entrada da internet de um workload específico — justificaria o modelo combinado para ela; um aumento grande da equipe de rede tornaria B menos penalizada no esforço.

    **Erros comuns:**

    - Deixar a soma decidir entre opções que não cumprem o mesmo requisito obrigatório.
    - Centralizar a inspeção com um único endpoint, sem tratar a falha de zona.
    - Confundir security groups com inspeção da saída para a internet.

## Pontos-chave

- Security groups são o controle principal: stateful, por recurso, encadeáveis.
- NACLs são stateless e ordenadas — defesa adicional, não principal.
- Transit Gateway com tabelas separadas segmenta VPCs e datacenter.
- Network Firewall inspeciona saída e fronteiras, inclusive por domínio.
- VPC endpoints com política explícita mantêm o acesso a serviços AWS privado e restrito.

## Referências

### Fundamentação principal

- AWS. *Infrastructure security in Amazon VPC*. <https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html>. *(Lido em 2026-10-23.)*
- AWS. *Control access to VPC endpoints using endpoint policies*. *(Lido.)*
- AWS. *Logging Amazon S3 API calls using AWS CloudTrail* e *Troubleshoot access denied (403 Forbidden) errors* — Amazon S3 User Guide. <https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html>. *(Lidos em 2026-11-04.)*
- AWS. *What is AWS Network Firewall?* e *VPC subnet configuration for AWS Network Firewall*. *(Lidos; sub-redes dedicadas reconferidas em 2026-10-29.)*
- AWS. *AWS Security Services Best Practices — AWS Network Firewall*: *Deployment architecture* e *Cost considerations*. <https://aws.github.io/aws-security-services-best-practices/guides/network-firewall/deployment-architecture/docs/>. *(Lidos em 2026-10-29.)*
- AWS. *Security group rules* e *Default security groups for your VPCs* — Amazon VPC User Guide. *(Lidos em 2026-10-29.)*
- AWS. *What is AWS Transit Gateway?* *(Lido.)*
- AWS. *AWS Security Reference Architecture* — conta Network. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-7, SC-7(5), AC-4, AC-4(21) e SI-4(4) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controles 12 e 13.

### Leitura complementar

- AWS. *Building a Data Perimeter on AWS*. 2023.
- NIST. *SP 800-41 Rev. 1 — Guidelines on Firewalls and Firewall Policy*.
- AWS. *What is AWS Site-to-Site VPN?*

### Aplicação prática

- Escreva, em infraestrutura como código ou em tabela, os security groups, as NACLs e as tabelas de rota de uma VPC de três camadas, e liste os testes que provam a segmentação.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
