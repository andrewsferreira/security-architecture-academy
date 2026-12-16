---
id: M11-L08
title: "Aula 08 — Backup, disaster recovery e continuidade em ambientes híbridos"
public_title: "Módulo 11 — Aula 08 — Backup, disaster recovery e continuidade em ambientes híbridos"
description: Continuidade quando datacenter e nuvens dependem uns dos outros — a nuvem como site de recuperação e como cofre de backups, estratégias de recuperação (backup e restauração, luz piloto, warm standby, ativo-ativo), dependências compartilhadas (identidade, DNS, chaves, conectividade), isolamento contra ransomware e testes que medem RTO e RPO reais.
domain: hybrid-multicloud
tier: architect
status: published
prerequisites: [M03-L05, M08-L04, M11-L03, M11-L05]
objectives:
  - Escolher a estratégia de recuperação por sistema com base em RTO, RPO e custo.
  - Usar a nuvem como site de recuperação e como cofre isolado de backups.
  - Mapear e proteger as dependências compartilhadas que impedem a recuperação.
  - Planejar testes que meçam RTO e RPO reais e retroalimentem a BIA.
minutes: 75
sources: [AWS-DR-WHITEPAPER, NIST-SP800-34-R1, CISA-STOPRANSOMWARE-GUIDE, NIST-SP1800-11, AWS-KMS-XKS, NIST-SP800-53, CIS-CONTROLS-V8-1]
further_reading: [AWS-WA-RELIABILITY, MS-AD-FOREST-RECOVERY, AZURE-EXPRESSROUTE]
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M11
---

# Aula 08 — Backup, disaster recovery e continuidade em ambientes híbridos { #backup-disaster-recovery-e-continuidade-em-ambientes-hibridos }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 11 · Nível 3</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">75 min · ID técnico: M11-L08</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Ambientes híbridos oferecem uma oportunidade e uma armadilha para a continuidade. A oportunidade: a nuvem pode ser o **site de recuperação** e o **cofre isolado** de backups que o datacenter nunca teve. A armadilha: sistemas na nuvem passam a depender de **identidade, DNS, chaves e conectividade** que vivem no datacenter — e vice-versa. Se o AD estiver cifrado por ransomware, a réplica perfeita na nuvem não sobe. Esta aula retoma BIA, RTO e RPO (Módulo 3 — Aula 05) e backup resistente a ransomware (Módulo 8 — Aula 04) no contexto híbrido.

**Pré-requisitos:** [BIA, RTO e RPO](../03-governance-risk/05-bia-rto-rpo.md), [Backup e resiliência contra ransomware](../08-onprem-legacy/04-backup-ransomware-resilience.md), [Identidade e federação](03-identity-federation.md) e [Segredos, certificados e chaves](05-secrets-certs-keys.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Escolher a estratégia de recuperação por sistema com base em RTO, RPO e custo.
- Usar a nuvem como site de recuperação e como cofre isolado de backups.
- Mapear e proteger as dependências compartilhadas que impedem a recuperação.
- Planejar testes que meçam RTO e RPO reais e retroalimentem a BIA.

## Conceito

### Estratégias de recuperação

O whitepaper de recuperação de desastres da AWS descreve quatro estratégias, com RTO e RPO decrescentes e custo crescente: **backup e restauração**, **luz piloto** (*pilot light*), **warm standby** e **ativo-ativo multi-site**. Duas observações do documento são essenciais para segurança:

- **Replicação contínua pode não proteger contra corrupção ou exclusão maliciosa** — o dado corrompido é replicado; é preciso backup pontual ou versionamento.
- A recuperação de corrupção de dados **sempre tem RPO maior que zero**.

O NIST SP 800-34 Rev. 1 lembra que o RTO normalmente precisa ser menor que o tempo máximo tolerável de indisponibilidade (MTD), e que o RPO não faz parte do MTD (Módulo 3 — Aula 05).

### A nuvem como cofre

O #StopRansomware Guide recomenda backups **offline, cifrados e testados**, *golden images* e infraestrutura como código versionada; o NIST SP 1800-11 trata da recuperação de integridade de dados após ransomware e acrescenta um cuidado: um backup feito depois do ataque contém os dados já corrompidos, e são os registros que permitem achar a última versão íntegra a restaurar. Em ambiente híbrido, uma conta, assinatura ou projeto **dedicado** a backups, com:

- **administração distinta** da produção e da plataforma (outro grupo, sem herança de privilégios);
- **imutabilidade** (bloqueio de objetos, cofres com retenção protegida);
- **chaves próprias** — e atenção: se a chave estiver em um gerenciador externo indisponível ou revogado, o backup é irrecuperável (Aula 05);
- **acesso de restauração** testado a partir de um ambiente limpo.

O mesmo guia pede cautela com o armazenamento imutável, porque ele não atende a critérios de conformidade de certas regulações e erros de configuração podem gerar custo significativo. Antes de definir a retenção imutável, confira o que os requisitos aplicáveis exigem quanto a prazos e à eliminação de dados — por exemplo, dados pessoais cuja eliminação possa ser solicitada.

### Dependências compartilhadas

| Dependência | Pergunta de recuperação |
|:---|:---|
| Identidade | Se o AD e o IdP estiverem indisponíveis ou comprometidos, como os administradores entram? (Módulo 6 — Aula 09, contas de emergência por nuvem — Aula 03) |
| DNS | Os nomes do site de recuperação resolvem sem o DNS corporativo? |
| Chaves e certificados | As chaves que decifram os backups e as réplicas estão disponíveis no site de recuperação? |
| Conectividade | Usuários e parceiros alcançam o site de recuperação sem o datacenter? |
| Ferramentas | Backup, EDR, SIEM e PAM funcionam sem o datacenter? |

A ordem de recuperação começa pelas dependências — identidade, DNS, chaves —, não pelos sistemas de negócio.

## Fundamentos técnicos

### A arquitetura

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m11-l08-dr.mmd"
```

<figcaption>Figura 1 — Site primário no datacenter com backup local; cópias imutáveis em cofre isolado na nuvem, com administração distinta; região de recuperação com luz piloto; dependências compartilhadas com plano próprio; testes medindo RTO e RPO.</figcaption>
</figure>

### Cenários de desastre diferentes, respostas diferentes

| Cenário | O que falha | Recuperação |
|:---|:---|:---|
| Perda física do datacenter | Infraestrutura | Failover para a região de recuperação; dependências na nuvem já prontas |
| Ransomware no datacenter | Integridade de sistemas e possivelmente do AD | Restauração a partir de cópias imutáveis em ambiente limpo; reconstrução da identidade antes |
| Comprometimento de conta de nuvem | Plano de controle de nuvem | Recuperação a partir do cofre em conta separada, com credenciais que o atacante não alcança |
| Falha regional do provedor | Região de nuvem | Outra região ou retorno ao datacenter, conforme o desenho |
| Corrupção lógica replicada | Dados | Backup pontual ou versionamento — a réplica não ajuda |

### Testes

- **Restauração de arquivos e bancos** a partir do cofre, em ambiente isolado — medindo o tempo real.
- **Failover de um sistema** completo, incluindo DNS, identidade e acesso de usuários.
- **Exercício de mesa** para ransomware: quem decide, em que ordem se recupera, como se garante que o ambiente restaurado está limpo.
- **Retroalimentação:** o RTO e o RPO medidos substituem os declarados na BIA.

## Exemplo empresarial

!!! example "Meridiana — o plano que dependia do datacenter"

    O plano de continuidade da Meridiana previa recuperar o portal B2B na AWS em quatro horas. No primeiro teste, a réplica subiu em 40 minutos — e ninguém conseguiu entrar: o login administrativo dependia do AD do datacenter (simulado como indisponível), o DNS do portal era resolvido pelo DNS corporativo e a chave de decifragem do banco estava em um cofre on-premises.

    Correções:

    - Contas de emergência nativas da AWS para a recuperação, guardadas e monitoradas.
    - Zona DNS do portal hospedada na nuvem, com registros de failover.
    - Chaves do banco no KMS da conta de recuperação, com política de chave que não depende do datacenter.
    - Backups do ERP e do WMS copiados para conta AWS dedicada a backups, com bloqueio de objetos e administradores distintos.
    - Novo teste: portal recuperado e acessível em 2 h 10 min — o valor medido foi registrado na BIA.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Site de recuperação | Segundo datacenter caro ou inexistente | Região de nuvem com estratégia por sistema |
| Backup | Integrado ao domínio, alterável pelos administradores | Cofre isolado, imutável, administração distinta |
| Dependências | Implícitas | Mapeadas e com plano próprio |
| Corrupção | Confiança na replicação | Backup pontual e versionamento |
| RTO e RPO | Declarados | Medidos em teste |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na continuidade híbrida | Referência |
|:---|:---|:---|
| Ativos críticos no plano | Dependências compartilhadas (identidade, DNS, chaves, conectividade) identificadas no plano | SP 800-53: CP-2(8) (Identify Critical Assets) |
| Teste do plano | Restauração e failover com o site primário simulado como indisponível | SP 800-53: CP-4 (Contingency Plan Testing) |
| Locais alternativos | Cofre de backups e região de recuperação separados do primário | SP 800-53: CP-6 (Alternate Storage Site); CP-7 (Alternate Processing Site) |
| Backup, teste e proteção | Cópias pontuais imutáveis, testadas e cifradas | SP 800-53: CP-9 (System Backup); CP-9(1) (Testing for Reliability and Integrity); CP-9(8) (Cryptographic Protection) |
| Recuperação | Ordem de recuperação começando pelas dependências | SP 800-53: CP-10 (System Recovery and Reconstitution) |
| Recuperação de dados | Processo de recuperação de dados testado | CIS v8.1: Controle 11 (Data Recovery) |
| Estratégias de recuperação | Backup e restauração, luz piloto, warm standby, ativo-ativo | AWS, *Disaster Recovery of Workloads on AWS* |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** o backup local continua útil para restaurações rápidas; não é proteção contra ransomware se estiver no mesmo domínio administrativo.
- **Cloud:** sistemas nativos de nuvem também precisam de backup — replicação entre zonas não protege contra exclusão maliciosa.
- **Híbrido:** a nuvem pode recuperar o datacenter, e o datacenter pode recuperar a nuvem — desde que as dependências estejam do lado certo.

## Como especificar e implementar

- "Cada sistema crítico tem estratégia de recuperação escolhida pela BIA (RTO, RPO, MTD) e registrada em ADR."
- "Backups de sistemas críticos têm cópia imutável em conta, assinatura ou projeto dedicado, com administração distinta da produção."
- "A recuperação não depende de identidade, DNS, chaves ou ferramentas que estejam apenas no site primário."
- "Testes de restauração ocorrem trimestralmente e de failover anualmente; os tempos medidos atualizam a BIA."

## Trade-offs, limitações e antipadrões

- **Trade-off:** estratégias mais rápidas custam mais; nem todo sistema precisa de warm standby.
- **Limitação:** a nuvem como site de recuperação depende de conectividade e de capacidade disponível na hora do desastre.
- **Antipadrão — replicação como backup.**
- **Antipadrão — cofre de backup administrado pelas mesmas contas da produção.**
- **Antipadrão — plano de DR nunca testado com o datacenter "desligado".**

## Como validar

- Restaurar um backup a partir do cofre, com credenciais que não sejam da produção.
- Tentar apagar ou alterar uma cópia imutável com uma conta administrativa da produção: deve falhar.
- Executar o failover com AD, DNS e cofre corporativos simulados como indisponíveis.
- Comparar RTO e RPO medidos com os declarados.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Restauração a partir do cofre com credenciais que não são da produção | Registro do teste com o tempo medido |
| Cópia imutável não pode ser apagada pela administração da produção | Tentativa negada, com o registro |
| Failover funciona com AD, DNS e cofre corporativos indisponíveis | Roteiro executado, com o tempo até o acesso dos usuários |
| RTO e RPO medidos registrados na BIA | BIA atualizada com a data do teste |
| Backup pontual protege contra corrupção replicada | Restauração de um ponto anterior a uma corrupção simulada |

## Como apresentar e justificar

- **Para a diretoria:** "A réplica subiu em 40 minutos, mas ninguém conseguia entrar. Agora testamos com o datacenter desligado, e o tempo real é 2 h 10 min."
- **Para o comitê de riscos:** "Se o ransomware cifrar o datacenter, a cópia na nuvem está em outra conta, com outros administradores, e não pode ser apagada."

## Checklist de revisão arquitetural

- [ ] Estratégia de recuperação por sistema, a partir da BIA.
- [ ] Cofre isolado, imutável, administração distinta.
- [ ] Dependências compartilhadas com plano próprio.
- [ ] Proteção contra corrupção lógica (backup pontual, versionamento).
- [ ] Testes com tempos medidos e BIA atualizada.

## Questões de compreensão

**1.** Por que a replicação contínua não substitui o backup?

??? success "Resposta comentada"

    Porque replica também a corrupção e a exclusão maliciosa; a AWS observa que a recuperação de corrupção exige backup pontual ou versionamento e sempre tem RPO maior que zero.

**2.** Qual a primeira coisa a recuperar após ransomware no datacenter?

??? success "Resposta comentada"

    As dependências — identidade (com garantia de que está limpa), DNS e acesso às chaves —, antes dos sistemas de negócio, em ambiente que se sabe não comprometido.

**3.** O que torna um cofre de backup "isolado"?

??? success "Resposta comentada"

    Estar em conta, assinatura ou projeto separado, com administração distinta da produção, imutabilidade e chaves próprias, de modo que comprometer a produção não permita alterar ou apagar as cópias.

## Exercício de tomada de decisão

!!! question "Cenário: estratégia para o prontuário da Lumen"

    O prontuário da Lumen (no Azure) tem, pela BIA, MTD de 8 horas e RPO de 15 minutos. Compare **A — backup e restauração em outra região**, **B — luz piloto em outra região** e **C — warm standby em outra região**. Aplique primeiro os objetivos da BIA como filtro, use uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Escolher a estratégia de recuperação com base em RTO, RPO e custo; proteger as dependências da recuperação.

**Entrega esperada:** Filtro pelos objetivos da BIA, matriz ponderada preenchida e recomendação com dependências e plano de teste, em até uma página.

**Critérios de avaliação:**

- Os objetivos da BIA eliminam opções antes da soma.
- Replicação e backup imutável aparecem com funções diferentes.
- Identidade, DNS e chaves existem no site de recuperação.

??? success "Resolução de referência"

    **Filtro dos objetivos da BIA (antes da soma):** backup e restauração não atende ao RPO de 15 minutos nem a um RTO folgado diante do MTD de 8 horas, e é eliminada. A linha de A aparece na tabela só para mostrar o tamanho da diferença.

    | Critério | Peso | A — Backup e restauração (eliminada) | B — Luz piloto | C — Warm standby |
    |:---|:---|:---|:---|:---|
    | Atende RTO bem abaixo do MTD de 8 h | 3 | 1 | 3 | 3 |
    | Atende RPO de 15 min | 3 | 1 | 3 | 3 |
    | Custo contínuo | 2 | 3 | 2 | 1 |
    | Esforço de operação e teste | 1 | 3 | 2 | 2 |
    | **Total ponderado** | | **15** | **24** | **22** |

    - **Pesos:** os objetivos da BIA são a razão do exercício (peso 3); o custo contínuo pesa 2; o esforço de operação e teste pesa 1.
    - **Recomendação: B**, com replicação contínua do banco para o RPO e **backups pontuais imutáveis** em cofre separado para corrupção ou ransomware (cujo RPO será maior que zero — registrar na BIA). Identidade, DNS e chaves no site de recuperação; failover testado anualmente. C atende com custo maior, sem ganho necessário diante do MTD.
    - **Sensibilidade:** B e C atendem à BIA com as mesmas notas; o que as separa é só o custo contínuo, e a margem de 2 pontos é o peso dele. Se o custo deixasse de ser critério, as duas empatariam, e a decisão passaria a ser o RTO medido no teste.
    - **Trade-off aceito e risco residual:** na luz piloto, a capacidade de aplicação só sobe no failover; se a região de recuperação não tiver capacidade disponível na hora, o RTO cresce. O residual é tratado com teste anual de failover e com a reserva de capacidade avaliada no ADR.
    - **O que mudaria a decisão:** um MTD reduzido para uma ou duas horas, ou um failover medido acima da meta no teste, levaria a C; um RPO relaxado para 24 horas, junto com um MTD de alguns dias, tornaria A viável para o prontuário.

    **Erros comuns:**

    - Tratar a replicação como backup e propagar a corrupção para a cópia.
    - Confundir MTD com RTO e não deixar folga.
    - Testar a restauração dos dados sem testar a entrada dos usuários.

## Pontos-chave

- Escolha a estratégia por sistema, a partir da BIA.
- Replicação não é backup: corrupção também é replicada.
- A nuvem é um bom cofre — se for isolado, imutável e administrado por outros.
- Recupere primeiro as dependências: identidade, DNS, chaves, conectividade.
- RTO e RPO valem quando medidos em teste.

## Referências

### Fundamentação principal

- AWS. *Disaster Recovery of Workloads on AWS: Recovery in the Cloud* — seção de opções de recuperação. *(Lido.)*
- NIST. *SP 800-34 Rev. 1 — Contingency Planning Guide for Federal Information Systems*. 2010. *(Cap. 2–3 lidos.)*
- CISA, FBI, NSA, MS-ISAC. *#StopRansomware Guide*. 2023. *(Lido.)*
- NIST NCCoE. *SP 1800-11 — Data Integrity: Recovering from Ransomware and Other Destructive Events*. Setembro de 2020. *(Volume B, trechos conferidos em 2026-12-16: armazenamento protegido contra escrita, Sec. 5, p. 19; restauração a partir de uma versão anterior ao ataque, Sec. 5.1.1.3, p. 21; identificação da última versão íntegra pelos registros, Sec. 5.1.2.2, p. 22. O guia completo não foi lido.)*
- AWS. *External key stores* — irrecuperabilidade quando a chave externa é revogada. *(Lido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CP-2(8), CP-4, CP-6, CP-7, CP-9, CP-9(1), CP-9(8) e CP-10 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 11.

### Leitura complementar

- AWS. *Reliability Pillar — Well-Architected Framework*.
- Microsoft. *Active Directory Forest Recovery Guide*.
- Microsoft. *What is Azure ExpressRoute?* — resiliência de circuitos.

### Aplicação prática

- Para três sistemas de uma organização real ou fictícia, escolha a estratégia de recuperação, liste as dependências compartilhadas e escreva o roteiro do teste com o site primário indisponível.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-16 |
