---
id: M11-L05
title: "Aula 05 — Segredos, certificados, criptografia e chaves distribuídos"
public_title: "Módulo 11 — Aula 05 — Segredos, certificados, criptografia e chaves distribuídos"
description: Gestão de chaves, segredos e certificados em datacenter e várias nuvens — política única de criptografia, serviços de chaves nativos com chaves gerenciadas pelo cliente, gerenciadores externos (AWS KMS XKS, Cloud EKM) e o custo de disponibilidade que trazem, automação de certificados diante da redução da validade TLS para 47 dias e inventário central.
domain: hybrid-multicloud
tier: professional
status: published
prerequisites: [M09-L05, M11-L03]
objectives:
  - Estabelecer uma política de criptografia única com realização por ambiente.
  - Decidir quando chaves gerenciadas pelo cliente bastam e quando um gerenciador externo se justifica.
  - Preparar a gestão de certificados para validades cada vez mais curtas.
  - Inventariar chaves, segredos e certificados com dono, uso e vencimento.
minutes: 75
sources: [AWS-KMS, AWS-KMS-XKS, GCP-CLOUD-EKM, AZURE-ER-ENCRYPTION, CABF-SC081, NIST-SP800-57-PT1-R5, NIST-SP800-53, CIS-CONTROLS-V8-1, GCP-BQ-CMEK, GCP-BQ-AUDIT-LOGS, GCP-AUDIT-LOGS, GCP-SA-AUDIT-EXAMPLES, GCP-KAJ]
further_reading: [AWS-SECRETS-MANAGER, MS-DEFENDER-FOR-CLOUD, GCP-ENTERPRISE-FOUNDATIONS, SPIFFE-CONCEPTS]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 05 — Segredos, certificados, criptografia e chaves distribuídos { #segredos-certificados-criptografia-e-chaves-distribuidos }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M11-L05</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Cada nuvem tem um serviço de chaves e um cofre de segredos; o datacenter tem uma PKI e, às vezes, HSMs. Sem uma política comum, cada ambiente escolhe algoritmos, rotação e donos à sua maneira, e ninguém sabe responder "quantos certificados vencem no mês que vem" ou "quem pode decifrar estes dados". Esta aula organiza a criptografia distribuída: **uma política, várias realizações**; **chaves gerenciadas pelo cliente** como padrão para dados classificados; **gerenciadores externos** apenas com requisito explícito, porque transferem ao cliente a responsabilidade pela disponibilidade; **certificados automatizados**, porque a validade máxima de certificados TLS públicos cairá para 47 dias até 2029; e **inventário central**.

**Pré-requisitos:** [KMS e Secrets Manager](../09-aws/05-kms-secrets-manager.md) e [Identidade e federação](03-identity-federation.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Estabelecer uma política de criptografia única com realização por ambiente.
- Decidir quando chaves gerenciadas pelo cliente bastam e quando um gerenciador externo se justifica.
- Preparar a gestão de certificados para validades cada vez mais curtas.
- Inventariar chaves, segredos e certificados com dono, uso e vencimento.

## Conceito

### Uma política, várias realizações

A política de criptografia define, de forma agnóstica: algoritmos e tamanhos aceitos; períodos de criptoperíodo e rotação; quem administra e quem usa chaves; onde segredos podem ser armazenados; requisitos de cifragem em trânsito e em repouso por classificação. A NIST SP 800-57 Parte 1, recomendação geral de gestão de chaves, é a referência conceitual para criptoperíodos e ciclo de vida (o Módulo 13 aprofunda). Cada ambiente documenta como cumpre a política:

| Elemento | AWS | Azure | Google Cloud | Datacenter |
|:---|:---|:---|:---|:---|
| Chaves de dados | KMS (chaves gerenciadas pelo cliente) | Key Vault | Cloud KMS | HSM ou KMS corporativo |
| Segredos | Secrets Manager | Key Vault | Secret Manager | Cofre corporativo |
| Certificados internos | PKI corporativa ou CA privada da nuvem | idem | idem | PKI corporativa |
| Chave fora do provedor | External key store (XKS) | (opções do provedor, avaliar caso a caso) | Cloud EKM | — |

### Gerenciadores externos: quando e a que custo

Alguns requisitos pedem que a chave **nunca** esteja com o provedor. As opções existem, e a documentação é franca sobre o custo:

- **AWS KMS external key store:** a chave fica em um gerenciador externo do cliente, acessado por um proxy; a cifragem é dupla, de modo que nem o KMS nem o dono da chave externa decifram sozinhos. O cliente passa a responder por **disponibilidade, durabilidade e latência** das operações; revogar o acesso torna o texto cifrado irrecuperável enquanto durar a revogação — permanentemente, se definitiva. A AWS afirma que, para a maioria dos clientes, **o risco maior de disponibilidade e latência supera o benefício percebido**, e recomenda latência de ida e volta de até 35 ms. Revogar também não apaga o que já foi aberto: serviços que guardam a chave de dados por um tempo continuam a usá-la até ela expirar.
- **Google Cloud EKM:** a chave fica no sistema externo e **nunca é enviada ao Google**; perdido o acesso à chave, os dados não podem ser recuperados; para melhor disponibilidade, o Google sugere Cloud EKM via VPC ou chaves do Cloud HSM; com **Key Access Justifications**, cada pedido ao parceiro traz um campo com o motivo, e o parceiro pode permitir ou negar conforme esse código. O recurso depende do Assured Workloads.

A pergunta de arquitetura é: **o requisito exige isso, ou chaves gerenciadas pelo cliente com política de chave bem desenhada e registro de uso atendem?**

### Certificados com validade curta

O CA/Browser Forum aprovou em abril de 2025 (*Ballot* SC-081v3) a redução gradual da validade máxima de certificados TLS públicos de **398 para 47 dias**, começando em março de 2026 e terminando em março de 2029; o reuso de validação de domínio também cai para 10 dias. As etapas intermediárias, registradas nos *Baseline Requirements* do próprio fórum, são 200 dias a partir de 15/03/2026 — já em vigor —, 100 dias a partir de 15/03/2027 e 47 dias a partir de 15/03/2029. Consequência direta: **emissão e renovação manuais deixam de ser viáveis**. Certificados públicos precisam de automação (protocolos como ACME ou integração com o serviço de certificados da nuvem), e certificados internos devem seguir o mesmo caminho — com validade curta como benefício de segurança, não como problema.

## Fundamentos técnicos

### A arquitetura

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l05-keys.mmd"
```

<figcaption>Figura 1 — Política de criptografia única aplicada a certificados (PKI corporativa e CA pública com emissão automatizada), serviços de chaves e segredos nativos de cada nuvem e, só com requisito explícito, gerenciador externo; inventário central com dono, vencimento e uso.</figcaption>
</figure>

### Decisões que precisam de ADR

| Decisão | Pergunta |
|:---|:---|
| Localização das chaves | Na conta do workload ou em conta central de chaves? Quem administra? |
| Acesso entre ambientes | Uma aplicação no datacenter precisa decifrar dados cifrados na nuvem? Com que identidade (Roles Anywhere, federação de workload)? |
| Chave externa | Qual requisito exige? Qual o plano de disponibilidade e de recuperação da chave? |
| Rotação | Qual criptoperíodo por tipo de chave? A rotação é automática? |
| Segredos compartilhados | Um mesmo segredo é usado em mais de um ambiente? Por quê? |

### Segredos em ambiente híbrido

- **Preferir identidade a segredo:** workloads entre ambientes usam federação de workload, Roles Anywhere ou certificados de curta duração (Aula 09), não senhas compartilhadas.
- **Um cofre por ambiente, uma política:** replicar segredos entre cofres multiplica a exposição; quando necessário, a replicação é automatizada e registrada.
- **Detecção de vazamento:** varredura de segredos em repositórios e pipelines (Módulo 12) e alerta para uso de segredo fora do ambiente esperado.

### Quem usa a chave e quem lê o dado

São duas identidades, e cada uma aparece em um registro diferente. No BigQuery com chave gerenciada pelo cliente:

| Pergunta | Identidade | Onde aparece |
|:---|:---|:---|
| Quem usa a chave? | A conta de serviço de cifragem do BigQuery. Quem consulta não precisa de permissão na chave | Registro de acesso a dados do Cloud KMS, que precisa ser ligado: mostra a conta de serviço, e não a pessoa |
| Quem consulta os dados? | O usuário ou a conta de serviço que faz a consulta | Registro de acesso a dados do BigQuery, ligado por padrão |

**O registro do BigQuery nem sempre chega à pessoa.** Ele mostra a identidade que se autenticou:

- **Usuário com a própria conta:** o registro traz o usuário.
- **Conta de serviço com credencial de curta duração, pedida por alguém:** em geral, aparecem as duas identidades, a conta e quem a assumiu. Alguns serviços não registram a segunda.
- **Painel, notebook ou pipeline com conta de serviço própria:** aparece a conta. Quem estava do outro lado da tela só existe no registro da ferramenta.
- **Chave de conta de serviço compartilhada:** aparece a conta e, em geral, qual chave foi usada. Ninguém sabe quem a usou.

Se cada leitura precisa ser atribuída a uma pessoa, exija consulta com identidade individual ou correlacione com o registro da ferramenta. Política e registro da chave não resolvem isso.

### Inventário criptográfico

O inventário central registra, para cada chave, segredo e certificado: ambiente, dono, classificação dos dados protegidos, algoritmo, data de criação, rotação, vencimento e consumidores. Ele responde perguntas que um auditor — e um incidente — fazem: o que vence, o que usa algoritmo fraco, o que é afetado se esta chave for desabilitada. É também a base para planejar a migração para criptografia resistente a computação quântica, tema do Módulo 13.

## Exemplo empresarial

!!! example "Aurora Pagamentos — o certificado que derrubou o parceiro"

    Um certificado interno usado na integração com um adquirente venceu numa sexta-feira à noite. A renovação era manual, feita pela pessoa que havia saído da empresa. A integração ficou fora por seis horas.

    Plano:

    - **Inventário** de certificados do datacenter, da AWS e do Azure: 312 encontrados, 41 sem dono, 9 com chaves RSA de 1.024 bits.
    - **Automação** da emissão e renovação: certificados públicos por protocolo automatizado; internos pela PKI corporativa com agentes de renovação; alertas a 30 e 7 dias.
    - **Política** com validade máxima de 90 dias para certificados internos de servidor, reduzindo progressivamente.
    - **Chaves:** KMS com chaves gerenciadas pelo cliente na AWS e Key Vault no Azure; a proposta de gerenciador externo para todos os dados foi recusada em ADR — o requisito PCI de proteção de chaves é atendido com separação de funções e registro de uso, e a chave externa acrescentaria risco de disponibilidade ao processamento de pagamentos.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Política | Uma por ambiente, implícita | Uma política, realizações documentadas |
| Chaves | Padrão do provedor sem decisão | Chaves gerenciadas pelo cliente para dados classificados; externa só com requisito |
| Certificados | Renovação manual, planilha | Emissão e renovação automatizadas, validade curta |
| Segredos | Copiados entre ambientes | Identidade em vez de segredo; cofre por ambiente |
| Visibilidade | Desconhecida | Inventário central com dono e vencimento |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na criptografia distribuída | Referência |
|:---|:---|:---|
| Gestão de chaves | Política única de chaves, com criptoperíodo, dono e rotação por ambiente | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Disponibilidade das chaves | Plano de disponibilidade e recuperação, decisivo para gerenciadores externos | SP 800-53: SC-12(1) (Availability) |
| Proteção criptográfica | Algoritmos e tamanhos aceitos pela política, verificados no inventário | SP 800-53: SC-13 (Cryptographic Protection) |
| Certificados de PKI | Emissão e renovação automatizadas, com validade curta | SP 800-53: SC-17 (Public Key Infrastructure Certificates); IA-5(2) (Public Key-based Authentication) |
| Inventário | Chaves, segredos e certificados com dono, uso e vencimento | SP 800-53: CM-8 (System Component Inventory) |
| Sem autenticadores embutidos | Identidade de workload em vez de segredos compartilhados | SP 800-53: IA-5(7) (No Embedded Unencrypted Static Authenticators) |
| Proteção de dados | Cifragem por classificação, em repouso e em trânsito | CIS v8.1: Controle 3 (Data Protection) |
| Referência de gestão de chaves | Ciclo de vida e criptoperíodos | NIST SP 800-57 Parte 1 Rev. 5 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a PKI corporativa costuma ser o elo mais frágil — CA raiz offline, CAs emissoras protegidas como ativos do plano de controle (Módulo 8 — Aula 03).
- **Cloud:** serviços nativos simplificam a operação; o controle está nas políticas de chave, nas permissões sobre o dado e nos dois registros, o da chave e o do acesso.
- **Híbrido:** acesso a chaves entre ambientes usa identidades de workload; chaves externas exigem conectividade de baixa latência e alta disponibilidade até o gerenciador.

## Como especificar e implementar

- "Existe uma política corporativa de criptografia; cada ambiente documenta sua realização e é revisado anualmente."
- "Dados classificados como confidenciais ou restritos usam chaves gerenciadas pelo cliente; gerenciadores externos exigem requisito explícito e plano de disponibilidade aprovados em ADR."
- "Certificados são emitidos e renovados automaticamente; certificados internos de servidor têm validade máxima definida pela política."
- "Workloads entre ambientes autenticam com identidade de workload; segredos compartilhados entre ambientes são exceção registrada."
- "Chaves, segredos e certificados constam de inventário central com dono, uso e vencimento."

## Trade-offs, limitações e antipadrões

- **Trade-off:** chaves externas dão à organização a guarda da chave e o poder de negar o uso dela, e transferem ao cliente disponibilidade e latência — para a maioria dos workloads, segundo a própria AWS, o risco supera o benefício.
- **Limitação:** o registro de uso da chave mostra quem a usou, e muitas vezes é o serviço. Para saber quem leu, use o registro do serviço de dados, com os limites das contas de serviço.
- **Limitação:** serviços diferentes têm modelos de política diferentes; a "mesma" separação de funções é implementada de formas distintas.
- **Antipadrão — renovação manual de certificados** em um mundo de 47 dias.
- **Antipadrão — chave externa por "soberania" sem requisito escrito.**
- **Antipadrão — mesma senha de serviço em três ambientes.**

## Como validar

- Consultar o inventário por certificados que vencem em 30 dias e por algoritmos abaixo da política.
- Forçar a renovação de um certificado de teste e conferir a substituição sem intervenção.
- Para chaves externas, simular indisponibilidade do gerenciador e medir o impacto.
- Fazer uma consulta com usuário próprio e outra por uma ferramenta com conta de serviço, e conferir que identidade aparece em cada registro.
- Procurar segredos idênticos em cofres de ambientes diferentes.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Nenhum certificado vence sem renovação automática prevista | Consulta do inventário pelos vencimentos dos próximos 30 dias |
| Renovação automática funciona sem intervenção | Teste com certificado de laboratório substituído no prazo |
| Nenhum algoritmo abaixo da política em uso | Consulta do inventário por algoritmo e tamanho de chave |
| Indisponibilidade do gerenciador externo tem impacto conhecido e aceito | Teste de indisponibilidade com o impacto medido e registrado em ADR |
| Leituras de dados classificados atribuíveis a uma pessoa, ou lacuna registrada | Registros das duas consultas de teste e lista das contas de serviço intermediárias |
| Nenhum segredo repetido entre ambientes sem exceção registrada | Varredura de cofres comparada ao registro de exceções |

## Como apresentar e justificar

- **Para a diretoria:** "Um certificado vencido parou um parceiro por seis horas. Com validade caindo para 47 dias, renovar à mão deixa de ser possível — automatizamos."
- **Para o comitê de riscos:** "Manter a chave fora do provedor parece mais seguro, mas transfere para nós a disponibilidade de cada transação. Só fazemos isso onde um requisito exige."

## Checklist de revisão arquitetural

- [ ] Política de criptografia com realização por ambiente.
- [ ] Chaves gerenciadas pelo cliente para dados classificados.
- [ ] Gerenciador externo apenas com requisito e plano de disponibilidade.
- [ ] Certificados automatizados.
- [ ] Identidade em vez de segredos entre ambientes.
- [ ] Inventário criptográfico central.

## Questões de compreensão

**1.** O que muda na responsabilidade quando se usa um external key store na AWS?

??? success "Resposta comentada"

    O cliente passa a responder pela disponibilidade, durabilidade e latência das operações de chave e pelo custo do gerenciador; revogar o acesso torna o texto cifrado irrecuperável enquanto a revogação durar.

**2.** Por que a redução da validade de certificados TLS exige mudança de arquitetura?

??? success "Resposta comentada"

    Porque, com validade máxima caindo para 47 dias até 2029 e reuso de validação de domínio de 10 dias, a renovação manual se torna inviável; emissão e renovação precisam ser automatizadas.

**3.** Por que preferir identidade de workload a segredos compartilhados entre ambientes?

??? success "Resposta comentada"

    Porque credenciais de curta duração obtidas por identidade não precisam ser guardadas nem distribuídas, reduzindo exposição e permitindo atribuir cada acesso ao workload que o fez.

## Exercício de tomada de decisão

!!! question "Cenário: chave externa para a pesquisa da Lumen"

    O parceiro acadêmico da Lumen pediu que os dados de pesquisa no Google Cloud sejam cifrados com chave "que o Google não possa acessar". O contrato não especifica, e a Lumen não identificou nenhum requisito legal nesse sentido. Os dados são anonimizados, e a análise roda em BigQuery. Compare **A — chaves gerenciadas pelo cliente no Cloud KMS, em projeto de chaves separado**, **B — Cloud EKM via VPC, com Key Access Justifications** e **C — a cifragem padrão do Google** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Decidir quando chaves gerenciadas pelo cliente bastam e quando um gerenciador externo se justifica.

**Entrega esperada:** Matriz ponderada preenchida, recomendação, a pergunta a devolver ao parceiro e o plano caso o requisito se confirme, em até uma página.

**Critérios de avaliação:**

- O pedido do parceiro é separado de um requisito escrito.
- O risco de disponibilidade da chave externa pesa na decisão.
- Há um plano para o caso de o requisito ser confirmado.

??? success "Resolução de referência"

    | Critério | Peso | A — Cloud KMS com chave do cliente | B — Cloud EKM via VPC | C — Cifragem padrão |
    |:---|:---|:---|:---|:---|
    | Risco de disponibilidade para a pesquisa | 3 | 3 | 1 | 3 |
    | Controle e registro de uso pela Lumen | 2 | 2 | 3 | 1 |
    | Atendimento ao pedido do parceiro | 2 | 1 | 3 | 1 |
    | Esforço e custo | 1 | 2 | 1 | 3 |
    | **Total ponderado** | | **17** | **16** | **16** |

    - **Pesos:** perder o acesso à chave externa torna os dados irrecuperáveis (peso 3); o controle da Lumen e o pedido do parceiro pesam 2, porque o pedido ainda não tem fundamento escrito; o esforço pesa 1.
    - **Recomendação: A**, enquanto o requisito não for confirmado. A margem é de 1 ponto e não é robusta: com o risco de disponibilidade em peso 2, B passa à frente (15 a 14); com o pedido do parceiro em peso 3, também (19 a 18). A decisão depende menos da soma do que da próxima pergunta: existe requisito escrito? Se existir, ele funciona como filtro e elimina A e C antes de qualquer soma.
    - **Esclarecer o requisito:** pedir ao parceiro o fundamento (política interna, exigência de financiador) e registrá-lo. Sem requisito escrito, não há base para aceitar o custo de disponibilidade.
    - **Padrão proposto:** chaves gerenciadas pelo cliente no Cloud KMS, em projeto de chaves separado, com política de acesso restrita, registro de uso da chave ligado e VPC Service Controls no projeto de dados. Quem lê é controlado nas permissões do dataset e aparece nos registros de acesso do BigQuery.
    - **Se o requisito for confirmado:** Cloud EKM com parceiro suportado, via VPC, Key Access Justifications habilitado — o que exige conferir antes se o projeto pode usar o Assured Workloads —, plano de disponibilidade do gerenciador e teste de indisponibilidade; documentar em ADR que a perda de acesso à chave pode tornar os dados irrecuperáveis.
    - **Comunicar ao parceiro** o trade-off: mais controle, mais risco operacional.
    - **Trade-off aceito e risco residual:** com A, o material da chave fica no serviço do provedor; o controle da Lumen sobre a chave está na política de acesso, no registro de uso e na possibilidade de desabilitá-la. Essa política governa a **conta de serviço do BigQuery**, e não cada pesquisador: quem tem leitura no dataset lê sem permissão na chave. Desabilitar a chave interrompe a pesquisa inteira, e em até cerca de uma hora. Se a pesquisa usa notebooks com conta de serviço, o registro mostra a conta, e a atribuição por pessoa precisa de credencial individual. O residual é aceito enquanto não houver requisito que exija controle exclusivo, e reavaliado a cada renovação do acordo com o parceiro.
    - **O que mudaria a decisão:** um requisito escrito do financiador ou do contrato que exija que o provedor não tenha acesso à chave levaria a B, com plano de disponibilidade do gerenciador e teste de indisponibilidade; se os dados deixassem de ser anonimizados, a análise de risco teria de ser refeita antes de qualquer escolha.

    **Erros comuns:**

    - Tratar o pedido como obrigação legal sem pedir o fundamento.
    - Adotar chave externa sem plano para a indisponibilidade do gerenciador.
    - Confundir chave gerenciada pelo cliente com chave fora do alcance do provedor.
    - Procurar no registro da chave quem leu a tabela.

## Pontos-chave

- Uma política de criptografia, realizações por ambiente.
- Chaves gerenciadas pelo cliente são o padrão para dados classificados.
- Quem usa a chave e quem lê o dado são identidades diferentes, em registros diferentes.
- Chave externa só com requisito — ela transfere a disponibilidade para você.
- Validade de 47 dias até 2029: automatize certificados.
- Inventário criptográfico central responde o que vence, o que é fraco e o que depende de cada chave.

## Referências

### Fundamentação principal

- AWS. *External key stores — AWS KMS*. *(Lido em 2026-10-23.)*
- Google Cloud. *Cloud External Key Manager*. Atualizado em 27/10/2026. *(Lido; Key Access Justifications e recomendação de disponibilidade reconferidas em 2026-11-04.)*
- AWS. *AWS KMS Developer Guide* — políticas de chave e rotação. *(Lido.)*
- CA/Browser Forum. *Ballot SC-081v3: Introduce Schedule of Reducing Validity and Data Reuse Periods*. 2025. *(Página oficial lida; etapas intermediárias conferidas nos Baseline Requirements, versão 2.2.6, em 2026-12-16.)*
- Microsoft. *About encryption for Azure ExpressRoute* — MACsec com chave do cliente no Key Vault. *(Lido.)*
- Google Cloud. *Customer-managed Cloud KMS keys* (BigQuery), *BigQuery audit logs overview*, *Cloud Audit Logs overview*, *Example logs for service accounts* e *Overview of Key Access Justifications*. *(Lidos em 2026-12-17. A verificação foi documental: nenhum serviço foi testado.)*
- NIST. *SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management*. *(Página oficial conferida; conteúdo interno não lido nesta revisão.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-12, SC-12(1), SC-13, SC-17, IA-5(2), CM-8 e IA-5(7) conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3.

### Leitura complementar

- AWS. *What is AWS Secrets Manager?*
- Microsoft. *What is Microsoft Defender for Cloud?* — plano para Key Vault.
- Google Cloud. *Enterprise foundations blueprint* — projetos centrais de chaves e segredos.
- SPIFFE. *Concepts*.

### Aplicação prática

- Monte o inventário criptográfico de um sistema real ou fictício (chaves, segredos, certificados), com dono, vencimento e consumidores, e identifique o que precisa de automação.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Correção posterior | v0.5.0, 2026-12-17 (horário de Brasília) — BigQuery: separa quem usa a chave de quem consulta os dados e diz até onde os registros identificam a pessoa |
| Última atualização | 2026-12-17 |
