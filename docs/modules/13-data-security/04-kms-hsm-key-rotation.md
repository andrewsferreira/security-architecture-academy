---
id: M13-L04
title: "Aula 04 — KMS, HSM e rotação de chaves"
public_title: "Módulo 13 — Aula 04 — KMS, HSM e rotação de chaves"
description: Como projetar a gestão de chaves que sustenta a criptografia — hierarquia de chaves e cifragem envelope, separação por finalidade e estados das chaves segundo o NIST SP 800-57, períodos criptográficos e rotação, serviços de KMS, HSMs dedicados e chaves externas, separação de funções, disponibilidade e eliminação de chaves.
domain: data-security
tier: professional
status: published
prerequisites: [M13-L02, M09-L05]
objectives:
  - Projetar uma hierarquia de chaves com separação por finalidade e cifragem envelope.
  - Aplicar os estados e o período criptográfico das chaves à rotação e à eliminação.
  - Escolher entre KMS gerenciado, HSM dedicado e chave externa conforme requisitos e riscos.
  - Separar administração e uso de chaves e garantir a disponibilidade sem perder o controle.
minutes: 75
sources: [NIST-SP800-57-PT1-R5, NIST-FIPS-140-3, AWS-KMS, AWS-KMS-XKS, AZURE-MANAGED-HSM, GCP-CLOUD-EKM, NIST-SP800-53, CIS-CONTROLS-V8-1, NIST-SP800-88-R2, AZURE-MHSM-ACCESS]
further_reading: [NIST-SP800-57-PT1-R6-IPD, NIST-IR-8547-FINAL, CABF-SC081]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 04 — KMS, HSM e rotação de chaves { #kms-hsm-e-rotacao-de-chaves }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M13-L04</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    A criptografia é tão forte quanto a gestão das chaves. Quem alcança o dado cifrado e pode usar a chave lê o dado; quem administra a chave pode dar a si mesmo o direito de usá-la; quem perde a chave perde o dado. O NIST SP 800-57 Parte 1 organiza os conceitos: **uma chave, uma finalidade**, **estados** ao longo da vida da chave e **período criptográfico** — o tempo em que a chave está autorizada para uso. Na arquitetura, as decisões são: a **hierarquia** (chaves que cifram chaves, cifragem envelope), **onde** as chaves ficam (KMS gerenciado, HSM dedicado ou sistema externo), **quem** administra e quem usa, **como** rotacionar sem recifrar tudo e **como** garantir disponibilidade sem multiplicar cópias.

**Pré-requisitos:** [Criptografia at rest, in transit e in use](02-encryption-rest-transit-use.md) e [Dados e segredos: AWS KMS e Secrets Manager](../09-aws/05-kms-secrets-manager.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Projetar uma hierarquia de chaves com separação por finalidade e cifragem envelope.
- Aplicar os estados e o período criptográfico das chaves à rotação e à eliminação.
- Escolher entre KMS gerenciado, HSM dedicado e chave externa conforme requisitos e riscos.
- Separar administração e uso de chaves e garantir a disponibilidade sem perder o controle.

## Conceito

### Uma chave, uma finalidade

O SP 800-57 Parte 1 Rev. 5 estabelece que, em geral, **uma chave deve ser usada para uma única finalidade** (Sec. 5.2): usar a mesma chave em processos criptográficos diferentes pode enfraquecer a segurança de um ou de ambos, e limitar o uso de uma chave limita o dano se ela for comprometida. Na prática: chaves diferentes para cifrar dados, para cifrar outras chaves, para assinar e para HMAC — e chaves diferentes por workload e por classificação.

!!! note "Revisão em andamento"

    A Rev. 5 é a versão final. O NIST publicou em dezembro de 2025 o rascunho da Rev. 6, que propõe incluir os algoritmos pós-quânticos dos FIPS 203, 204 e 205 e remeter os prazos dos algoritmos à SP 800-131A. Enquanto for rascunho, pode mudar (situação conferida em 2026-12-16).

### Estados e período criptográfico

O documento define o **período criptográfico** como o intervalo em que uma chave está autorizada para uso, com dois componentes: o **período de uso pelo originador**, em que a chave aplica proteção (cifra, assina), e o **período de uso pelo destinatário**, em que dados protegidos ainda podem ser processados (decifrados, verificados). E define estados:

| Estado | Significado | Consequência para a arquitetura |
|:---|:---|:---|
| Pré-ativação | Gerada, ainda não autorizada | Chaves criadas antes, ativadas na troca |
| Ativa | Pode proteger e processar | Única que cifra dados novos |
| Suspensa | Uso suspenso por um tempo | Bloqueio temporário, por exemplo durante investigação |
| Desativada | Não aplica mais proteção | Continua decifrando dados antigos durante o período do destinatário |
| Comprometida | Suspeita ou confirmação de comprometimento | Parar de usar; trocar conforme o tipo da chave (ver "Rotação"); investigar o uso |
| Destruída | Eliminada, com todas as cópias | O que só ela decifrava fica ilegível; o resto continua como estava |

A separação entre "proteger" e "processar" explica a rotação moderna: a chave nova cifra o que é novo; a antiga continua decifrando o que já existe.

### Hierarquia e cifragem envelope

A **cifragem envelope** (Módulo 9 — Aula 05) cifra os dados com uma **chave de dados** e a chave de dados com uma **chave de cifragem de chaves** (KEK), guardada no KMS ou no HSM. Benefícios: o dado não trafega até o KMS; cada objeto ou registro pode ter sua chave de dados; e rotacionar a KEK não exige recifrar os dados.

## Fundamentos técnicos

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l04-key-hierarchy.mmd"
```

<figcaption>Figura 1 — A KEK fica no KMS ou no HSM e cifra as chaves de dados, guardadas cifradas junto aos dados; administradores gerenciam a política e o ciclo de vida sem permissão de uso; workloads usam a chave só nas operações necessárias; a chave desativada só decifra, a comprometida exige troca e, conforme o caso, recifragem; a destruída deixa ilegível o que só ela decifrava.</figcaption>
</figure>

### Onde ficam as chaves

| Opção | Características | Quando faz sentido |
|:---|:---|:---|
| **KMS gerenciado** | Serviço multitenant do provedor, com HSMs validados — o AWS KMS, por exemplo, protege as chaves em HSMs validados pelo FIPS 140-3 nível 3; política de chave e integração nativa com os serviços | Padrão para a maioria dos workloads |
| **HSM dedicado gerenciado** | Instância de um único cliente — o Azure Key Vault Managed HSM usa HSMs validados pelo FIPS 140-3 nível 3, com domínio de segurança específico por cliente e um RBAC local que nem administradores do grupo de gerenciamento, da assinatura ou do grupo de recursos podem sobrepor. Eles ainda podem **excluir** o recurso, e o Administrador Global do Entra ID pode atribuir o papel de administrador do HSM | Exigência de isolamento de tenant ou de controle administrativo separado do provedor de nuvem |
| **Chave externa** | Chave num sistema fora do provedor — AWS KMS External Key Store, Google Cloud EKM, gerenciamento externo do Managed HSM | Requisito legal ou contratual explícito de que o provedor não tenha a chave. Não impede o provedor de alcançar o que o serviço já decifrou (Aula 02) |

As chaves externas têm custos explícitos nas próprias documentações. A AWS afirma que, para a maioria dos clientes, o risco de disponibilidade e de latência do External Key Store supera o benefício percebido, recomenda tempo de ida e volta de até 35 ms e lembra que a revogação torna o texto cifrado irrecuperável. O Google registra que, perdido o acesso à chave externa, os dados não podem ser recuperados. A Microsoft descreve o gerenciamento externo do Managed HSM como opção de último recurso, para exigências legais ou contratuais, sem cobertura de disponibilidade de ponta a ponta no SLA. A decisão de usá-las começa pelo requisito escrito (Módulo 11 — Aula 05).

### Rotação

- **Rotação da KEK no KMS:** no AWS KMS, a rotação automática existe para chaves simétricas com material gerado pelo KMS, com período padrão de 365 dias; chaves com material importado aceitam rotação sob demanda; o serviço guarda o material anterior e usa a versão certa para decifrar — nada é recifrado.
- **Rotação de chaves de dados:** acontece naturalmente quando cada objeto ou registro novo recebe uma chave nova.
- **Chave comprometida:** depende de qual. **Chave de dados:** recifrar com uma nova o que ela protegia. **KEK:** criar outra e proteger de novo as chaves de dados; se o atacante também pôde obter as chaves de dados cifradas, elas contam como comprometidas, e os dados são recifrados. Nada disso desfaz uma leitura que já aconteceu: avalie o que foi exposto.
- **Recifragem:** necessária quando uma chave de dados é **comprometida**, quando o algoritmo muda (transição pós-quântica, Aula 02) ou quando a política exige que dados antigos passem a uma chave nova.
- **Período:** o período criptográfico vem do risco — volume de dados protegidos, exposição, vida útil do dado — e de exigências contratuais, não de um número copiado.

**Como fixar um período.** A Tabela 1 do SP 800-57 Parte 1 Rev. 5 sugere faixas por tipo de chave, e a Sec. 5.3.1 lista os fatores que as encurtam ou alongam: força do algoritmo, ambiente e implementação, volume protegido, vida útil do dado, número de pessoas com acesso, custo da troca, entre outros. Para uma chave simétrica de cifragem de dados, a sugestão é de **até 2 anos** de uso pelo originador e **até 3 anos além disso** para o destinatário. É um ponto de partida, e não uma regra.

Exemplo com a chave que cifra os extratos mensais da Aurora, guardados por 5 anos:

| Decisão | Valor | Motivo |
|:---|:---|:---|
| Período do originador | 1 ano, abaixo dos 2 sugeridos | O volume é alto, e trocar a chave principal custa pouco, porque nada é recifrado |
| Período do destinatário | Até 6 anos depois da criação: 1 de uso e 5 de guarda | O último extrato do ano ainda precisa ser lido por 5 anos. Passa dos 3 anos sugeridos: a vida útil do dado manda, e o motivo fica registrado |
| Estado entre um e outro | Desativada | Só decifra; qualquer cifragem com ela gera alerta |
| Destruição | Depois do sexto ano, com a confirmação de que nada mais depende dela | Antes disso, destruir a chave é perder os extratos |

A Rev. 6 do documento está em rascunho público desde dezembro de 2025; até a versão final, vale a Rev. 5.

### Separação de funções

- **Administradores da chave** criam, alteram a política, agendam exclusão — sem permissão de uso.
- **Usuários da chave** são as identidades dos workloads, com permissão só para as operações necessárias.
- Atenção: em vários serviços, quem administra a política da chave pode conceder a si mesmo o uso (Módulo 9 — Aula 05). A separação real exige que a mudança de política seja monitorada, aprovada por mais de uma pessoa ou feita por papel distinto, conforme o mecanismo disponível.

### Disponibilidade e eliminação

- **Disponibilidade:** uma chave indisponível torna os dados indisponíveis. Réplicas de chave entre regiões, backup do material quando o mecanismo permite (por exemplo, o domínio de segurança do HSM) e teste de recuperação entram no plano de continuidade (Módulo 11 — Aula 08).
- **Exclusão de chave não é eliminação de dados.** Excluir a chave tira o acesso ao que só ela decifrava. Os bytes cifrados continuam lá, e o dado sobrevive em qualquer cópia em claro, cifrada com outra chave, exportada ou restaurável. Por engano, isso é indisponibilidade; por isso, exclusão com período de espera, aprovação e alerta.

#### Quando a eliminação criptográfica vale

A **eliminação criptográfica** é um método de sanitização, com condições. A SP 800-88 Rev. 2 (Sec. 3.2) pede que o dado sensível nunca tenha sido gravado em claro naquele meio, algoritmo com pelo menos 128 bits de segurança e chaves **zeradas de forma permanente**: as de dados, as que as protegem ou as que as derivam. Antes de usá-la como prova de eliminação:

1. **Mapeie as cópias** do dado: réplicas, backups, exportações, índices, caches e logs. A cópia que não dependia da chave continua legível.
2. **Mapeie as cópias da chave:** réplicas, backup do material, domínio de segurança do HSM, custódia de terceiros e chaves de dados em memória.
3. **Espere o fim do prazo de exclusão.** Enquanto a chave puder ser recuperada, nada foi eliminado.
4. **Confira retenção legal e investigação em curso.**
5. **Pese a vida útil do segredo.** Se o dado precisa continuar confidencial por décadas, uma fraqueza futura do algoritmo pode torná-lo legível, e o NIST admite que a eliminação criptográfica não baste (Sec. 3.2.2).
6. **Guarde a evidência:** que chave, que dados, que cópias, quem aprovou, quando a destruição se completou. Em nuvem, o contrato precisa permitir conferir a destruição da chave.

## Exemplo empresarial

!!! example "Aurora Pagamentos — a chave que todos administravam"

    Na conta de pagamentos da Aurora, a chave que cifrava o cofre de tokens (Aula 03) tinha seis administradores, todos também com permissão de uso, e ninguém sabia dizer qual era o plano se a chave fosse excluída por engano.

    O novo desenho:

    - **Hierarquia:** KEK do cofre num HSM dedicado; chaves de dados por registro; chave separada para o HMAC do antifraude.
    - **Funções:** dois administradores da equipe de segurança, sem uso; uso só pela identidade do serviço de tokenização.
    - **Mudanças de política:** alertadas no SIEM e aprovadas por um segundo administrador.
    - **Exclusão:** agendamento negado por política, exceto para um papel com aprovação dupla; período de espera máximo.
    - **Disponibilidade:** réplica da chave na região de recuperação e teste semestral de decifração no site de recuperação.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Finalidade | Uma chave para tudo | Uma chave por finalidade, workload e classificação |
| Hierarquia | Dados cifrados direto com a chave mestra | Cifragem envelope com chaves de dados |
| Rotação | Recifrar tudo uma vez por ano, ou nunca | Rotação da KEK sem recifrar; recifragem quando a chave é comprometida ou o algoritmo muda |
| Localização | Chave em arquivo de configuração | KMS, HSM dedicado ou chave externa, conforme requisito |
| Funções | Administradores também usam | Administração e uso separados, mudanças de política monitoradas |
| Exclusão | Imediata | Período de espera, aprovação e alerta |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na gestão de chaves | Referência |
|:---|:---|:---|
| Gestão de chaves | Geração, distribuição, guarda, acesso e destruição sob política | SP 800-53: SC-12 (Cryptographic Key Establishment and Management) |
| Disponibilidade das chaves | Chaves disponíveis mesmo com perda de credenciais ou de região | SP 800-53: SC-12(1) (Availability) |
| Chaves simétricas e assimétricas | Gestão por tipo de chave com tecnologia e processos aprovados | SP 800-53: SC-12(2) (Symmetric Keys); SC-12(3) (Asymmetric Keys) |
| Proteção criptográfica | Módulos e algoritmos aprovados | SP 800-53: SC-13 (Cryptographic Protection) |
| Separação de funções | Administração e uso de chaves em papéis distintos | SP 800-53: AC-5 (Separation of Duties) |
| Registro | Uso e mudanças de política de chaves registrados | SP 800-53: AU-2 (Event Logging) |
| Proteção de dados | Cifragem com chaves gerenciadas | CIS v8.1: Controle 3 (Data Protection) |
| Gestão de chaves | Finalidade, estados e período criptográfico | NIST SP 800-57 Parte 1 Rev. 5; FIPS 140-3 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** HSMs próprios dão controle total e cobram operação, alta disponibilidade e backup do material.
- **Cloud:** KMS gerenciado atende à maioria; HSM dedicado quando há exigência de isolamento ou de controle administrativo próprio.
- **Híbrido e multicloud:** uma política única de chaves e um inventário central (Módulo 11 — Aula 05), com cada nuvem usando seu KMS e chaves externas só onde o requisito exigir.

## Como especificar e implementar

- "Cada chave tem uma única finalidade e é dedicada a um workload e a uma classificação."
- "Dados são cifrados por envelope; a KEK fica no KMS ou HSM e é rotacionada sem recifragem; dados são recifrados quando a chave é comprometida ou o algoritmo muda."
- "Administradores de chaves não têm permissão de uso; mudanças de política são registradas, alertadas e aprovadas por segunda pessoa."
- "A exclusão de chaves exige período de espera, aprovação e alerta."
- "Chaves externas só são usadas com requisito legal ou contratual escrito, e o risco de disponibilidade é aceito formalmente."
- "Chaves de dados Restritos têm réplica ou backup no site de recuperação, com teste periódico de decifração."

## Trade-offs, limitações e antipadrões

- **Trade-off:** HSM dedicado e chave externa aumentam o controle e reduzem a dependência do provedor, ao custo de operação e de disponibilidade.
- **Limitação:** nenhum mecanismo de chave protege o dado de uma identidade que tem permissão legítima de uso.
- **Antipadrão — chave mestra em arquivo de configuração ou em variável de ambiente.**
- **Antipadrão — declarar dados eliminados porque a chave foi excluída**, sem mapear cópias nem esperar o prazo.
- **Antipadrão — administrador que também usa a chave**, sem monitoração de mudanças de política.
- **Antipadrão — chave externa "porque é mais seguro"**, sem requisito, que vira o ponto único de falha do sistema.

## Como validar

- Listar administradores e usuários de cada chave Restrita e conferir a separação.
- Alterar a política de uma chave em ambiente de teste e confirmar o alerta.
- Tentar agendar a exclusão de uma chave com papel comum.
- Decifrar dados no site de recuperação com a réplica da chave.
- Conferir a rotação configurada e a última data de rotação.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Uma finalidade por chave | Inventário de chaves com finalidade, workload e classificação |
| Separação de funções | Nenhum administrador com permissão de uso; mudança de política alertada |
| Exclusão protegida | Tentativa de exclusão com papel comum negada; período de espera configurado |
| Rotação | Configuração e histórico de rotação das KEKs |
| Disponibilidade | Teste de decifração no site de recuperação registrado |

## Como apresentar e justificar

- **Para a diretoria:** "A chave do cofre de cartões tinha seis donos e nenhum plano. Agora tem dois administradores que não usam a chave, um serviço que usa e não administra, e um teste que prova que a recuperamos se perdermos uma região."
- **Para os desenvolvedores:** "Peçam chaves por workload e usem cifragem envelope pela biblioteca; nunca guardem material de chave em configuração."

## Checklist de revisão arquitetural

- [ ] Uma chave por finalidade, workload e classificação.
- [ ] Cifragem envelope; rotação da KEK sem recifrar.
- [ ] Localização da chave justificada pelo requisito.
- [ ] Administração e uso separados; mudanças de política monitoradas.
- [ ] Exclusão com espera, aprovação e alerta.
- [ ] Disponibilidade testada no site de recuperação.

## Questões de compreensão

**1.** Por que a rotação de uma KEK no KMS não exige recifrar os dados?

??? success "Resposta comentada"

    Porque o KMS guarda o material anterior e o usa para decifrar o que foi cifrado com ele; só o que é cifrado depois usa o material novo. A recifragem é necessária quando a chave é comprometida ou o algoritmo muda.

**2.** Qual a diferença entre o período de uso pelo originador e pelo destinatário?

??? success "Resposta comentada"

    O do originador é o tempo em que a chave pode aplicar proteção — cifrar, assinar; o do destinatário é o tempo em que dados protegidos ainda podem ser processados — decifrados, verificados. Uma chave desativada não cifra mais, mas continua decifrando dados antigos.

**3.** Por que uma chave externa pode reduzir a disponibilidade?

??? success "Resposta comentada"

    Porque cada operação depende de um sistema fora do provedor, com latência e disponibilidade próprias; se ele falhar ou a chave for revogada, os dados cifrados ficam inacessíveis — ou irrecuperáveis.

## Exercício de tomada de decisão

!!! question "Cenário: onde guardar a chave do prontuário da Lumen"

    O prontuário da Lumen roda no Azure. O comitê de privacidade quer que administradores da assinatura e do grupo de gerenciamento não possam usar a chave do prontuário nem dar esse direito a alguém; não há requisito legal ou contratual de que o provedor não tenha acesso à chave. O prontuário tem MTD de 8 horas (Módulo 11 — Aula 08), e os registros são guardados por 20 anos. A equipe opera o Key Vault em outros 14 sistemas e nunca operou um HSM dedicado. Compare **A — chave externa num HSM no datacenter da Lumen**, **B — chave no Key Vault da assinatura do prontuário, com RBAC do Azure** e **C — chave em Managed HSM, com RBAC local e domínio de segurança guardado pela Lumen** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escolher entre KMS gerenciado, HSM dedicado e chave externa conforme requisitos e riscos; separar administração e uso de chaves sem perder a disponibilidade; aplicar os estados e o período criptográfico das chaves à rotação e à eliminação.

**Entrega esperada:** O filtro aplicado e a sua justificativa, a matriz ponderada preenchida, quem administra e quem usa a chave, o que o administrador da assinatura **ainda** consegue fazer contra o recurso e o plano contra a exclusão do HSM e a perda do domínio de segurança e os dois períodos da chave do prontuário (uso pelo originador e pelo destinatário), com o motivo e o estado dela entre um e outro, em até uma página.

**Critérios de avaliação:**

- O requisito de independência dos administradores é tratado como filtro.
- A disponibilidade da chave é comparada com o MTD de 8 horas do prontuário, com as premissas declaradas.
- O sigilo da chave e a disponibilidade do recurso são tratados como garantias diferentes.
- A guarda do material de recuperação envolve pessoas diferentes e é testada.
- Os dois períodos da chave são diferentes, partem da faixa do SP 800-57 ou explicam por que se afastam dela, e a destruição espera a vida útil do dado.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    **Filtro:** em B, quem administra a assinatura ou o grupo de gerenciamento pode alterar o RBAC do cofre e se dar acesso — o requisito do comitê elimina B antes da soma. A linha fica na tabela só para comparação.

    | Critério | Peso | A — Chave externa no datacenter | B — Key Vault com RBAC do Azure | C — Managed HSM com RBAC local |
    |:---|:---|:---|:---|:---|
    | Independência dos administradores da assinatura | 3 | 3 | 1 | 3 |
    | Disponibilidade diante do MTD de 8 horas | 3 | 1 | 3 | 3 |
    | Esforço de operação | 2 | 1 | 3 | 2 |
    | Custo | 1 | 1 | 3 | 1 |
    | **Total ponderado** | | **15** | **21** | **23** |

    - **Pesos:** o requisito do comitê é a independência dos administradores da assinatura (peso 3); a disponibilidade pesa 3, porque uma chave indisponível torna o prontuário indisponível, e o MTD do prontuário é de 8 horas; esforço pesa 2 e custo 1.
    - **Recomendação: C.** B soma quase o mesmo por ser simples e barata, mas foi eliminada pelo filtro; o RBAC local do Managed HSM não pode ser sobreposto pelos administradores da assinatura e do grupo de gerenciamento. O isolamento é dos **dados da chave**, e não do recurso: quem tem o papel Contributor na assinatura pode excluir o HSM. A também atende à independência, mas acrescenta o datacenter como ponto de falha do prontuário, sem requisito que o justifique.
    - **Premissas da nota de disponibilidade:** B e C ficam com 3 **se** a proteção contra eliminação definitiva estiver ligada — ela é opcional no Managed HSM, e sem ela o recurso excluído pode ser apagado de vez —, a exclusão for barrada por bloqueio ou política e restrita a um papel sob demanda, e a recuperação do HSM, com as permissões, couber no MTD num ensaio cronometrado. Sem o ensaio, C cai para 2 e soma 20: continua à frente de A, a outra que passa pelo filtro, mas o prazo de 8 horas fica como risco aberto, e não como garantia.
    - **Entrega de referência:** administram a chave dois papéis da segurança, sem permissão de uso; usa a chave só a identidade do serviço do prontuário. O domínio de segurança e as chaves de recuperação ficam fora do Azure, divididos entre pessoas diferentes, com teste anual de recuperação cujo tempo é comparado com o MTD. O Administrador Global do Entra ID entra no desenho: pode atribuir a si o papel de administrador do HSM, então é usado sob demanda, com alerta.
    - **Períodos da chave:** originador, 1 ano, com rotação automática — dentro dos 2 anos que o SP 800-57 sugere para cifragem de dados, encurtado porque o dado é de saúde e a troca não recifra nada. Destinatário, 1 ano de uso mais os 20 de guarda: bem além dos 3 sugeridos, porque a vida útil do dado manda. Entre um e outro, a versão antiga fica **desativada**: só decifra. A destruição só acontece quando nenhum registro depende dela. Como alternativa, recifrar as chaves de dados com a versão nova a cada poucos anos encurta o período do destinatário e o número de versões vivas.
    - **O dado a favor da outra opção:** a experiência favorece B e aumenta o risco de C no primeiro ano: um domínio de segurança mal guardado é perda de dado. O filtro não muda, mas o ensaio de recuperação vem **antes** de migrar o prontuário, e não depois.
    - **Trade-off aceito e risco residual:** o Managed HSM custa mais e tem operação própria — domínio de segurança, chaves de recuperação, administradores locais. A perda do domínio de segurança e das suas chaves de recuperação comprometeria a recuperação, e um administrador da assinatura ainda pode derrubar o prontuário excluindo o recurso. O residual é tratado com a proteção contra eliminação definitiva, o alerta de exclusão, guarda do domínio de segurança fora do Azure, por pessoas diferentes, e teste anual de recuperação.
    - **O que mudaria a decisão:** um requisito contratual de que o provedor não tenha acesso à chave tornaria A (ou o gerenciamento externo) obrigatório como filtro, com o risco de disponibilidade aceito formalmente; se o comitê aceitasse a monitoração e a aprovação dupla das mudanças de RBAC do Key Vault como compensação, B voltaria a ser competitiva pelo custo.

    **Erros comuns:**

    - Levar a chave para fora da nuvem sem requisito que o justifique e criar um ponto de falha.
    - Confundir quem administra o cofre com quem usa a chave.
    - Tratar a escolha do HSM como suficiente, sem procedimento de recuperação.
    - Concluir que, por não ler a chave, o administrador da assinatura não consegue causar dano.

## Pontos-chave

- Uma chave, uma finalidade.
- Estados e período criptográfico explicam rotação, desativação e destruição.
- Excluir a chave tira o acesso; só é eliminação com cópias mapeadas, chaves zeradas e evidência.
- Cifragem envelope permite rotacionar a KEK sem recifrar.
- KMS gerenciado por padrão; HSM dedicado para isolamento; chave externa só com requisito escrito.
- Administração e uso separados; exclusão protegida; disponibilidade testada.

## Referências

### Fundamentação principal

- NIST. *SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management: Part 1 – General*. Maio de 2020. *(PDF lido em 2026-11-04: glossário da Sec. 2.1 — período criptográfico, períodos de uso e estados — e Sec. 5.2. Em 2026-12-17: Sec. 5.3, a partir da p. 35, e Tabela 1, p. 46 a 48.)*
- NIST. *FIPS 140-3*. *(PDF lido em 2026-11-04.)*
- AWS. *AWS KMS Developer Guide* — concepts, key policies e *Rotate AWS KMS keys*. *(Lidos; rotação reconferida em 2026-11-04.)*
- AWS. *External key stores*. *(Lido.)*
- Microsoft. *What is Azure Key Vault Managed HSM?* *(Lido em 2026-11-04.)*; *Managed HSM access control* e *Managed HSM soft-delete overview*. *(Lidos em 2026-12-16: plano de controle, Administrador Global, exclusão reversível e proteção contra eliminação.)*
- NIST. *SP 800-88 Rev. 2 — Guidelines for Media Sanitization* e o FAQ oficial. *(PDF lido em 2026-12-17: Sec. 3.1.2 e 3.2, condições da eliminação criptográfica; Q5, Q9, Q12 e Q13 do FAQ lidas em 2026-12-16.)*
- Google Cloud. *Cloud External Key Manager*. *(Lido; reconferido em 2026-11-04.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-12, SC-12(1), SC-12(2), SC-12(3), SC-13, AC-5 e AU-2 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3.

### Leitura complementar

- NIST. *SP 800-57 Part 1 Rev. 6 (Initial Public Draft)*. Dezembro de 2025. *(Só a página de situação foi lida, em 2026-12-16.)*
- NIST. *IR 8547 — Transition to Post-Quantum Cryptography Standards*.
- CA/Browser Forum. *Ballot SC081v3* — redução da validade de certificados.

### Aplicação prática

- Faça o inventário das chaves de um sistema com dados Restritos: finalidade, localização, administradores, usuários, rotação, réplica e teste de recuperação.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
