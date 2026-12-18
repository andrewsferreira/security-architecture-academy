---
id: M15-L05
title: "Aula 05 — Resiliência contra ransomware, backup imutável e disaster recovery"
public_title: "Módulo 15 — Aula 05 — Resiliência contra ransomware, backup imutável e disaster recovery"
description: Resiliência contra ransomware como arquitetura de ponta a ponta — o perfil do NIST IR 8374 Rev. 1, dupla extorsão, limitação da propagação pela identidade, plano de controle de backup separado, cofres imutáveis na nuvem e seus modos, ambiente de recuperação limpo, capacidade de restauração em escala, ordem pela análise de impacto e a decisão sobre o resgate.
domain: security-operations
tier: architect
status: published
prerequisites: [M15-L04, M08-L04, M11-L08, M06-L09]
objectives:
  - Usar o perfil do NIST IR 8374 Rev. 1 para avaliar a prontidão contra ransomware.
  - Projetar um plano de controle de backup que sobreviva ao comprometimento da identidade corporativa.
  - Escolher entre os modos de imutabilidade dos cofres de backup na nuvem.
  - Planejar a recuperação em escala, na ordem da análise de impacto, com verificação de integridade.
minutes: 75
sources: [NIST-IR-8374-R1, CISA-STOPRANSOMWARE-GUIDE, AWS-BACKUP-VAULT-LOCK, AZURE-BACKUP-IMMUTABLE-VAULT, MS-AD-FOREST-RECOVERY, NIST-SP800-53, CIS-CONTROLS-V8-1, MITRE-ATTACK]
further_reading: [NIST-SP1800-11, NIST-SP800-34-R1, AWS-DR-WHITEPAPER]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M15
---

# Aula 05 — Resiliência contra ransomware, backup imutável e disaster recovery { #resiliencia-contra-ransomware-backup-imutavel-e-disaster-recovery }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 15 · Nível 4</span>
<span class="saa-tier saa-tier--architect">Architect</span>
<span class="saa-meta">75 min · ID técnico: M15-L05</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Os princípios de backup contra ransomware — identidade própria, imutabilidade, cópia isolada, ambiente limpo, reconstrução — foram vistos no [Módulo 8 — Aula 04](../08-onprem-legacy/04-backup-ransomware-resilience.md); as estratégias de recuperação entre datacenter e nuvem, no [Módulo 11 — Aula 08](../11-hybrid-multicloud/08-backup-dr.md); a recuperação da identidade, no [Módulo 6 — Aula 09](../06-iam/09-identity-recovery.md). Esta aula junta as peças numa **arquitetura de resiliência de ponta a ponta**, usando o perfil do NIST IR 8374 Rev. 1, de junho de 2026, que mapeia os resultados do CSF 2.0 relevantes para ransomware. Os temas novos: **dupla extorsão**, em que o backup não resolve o vazamento; o **plano de controle de backup separado**; os **modos de imutabilidade** dos cofres da AWS e do Azure e o que cada um protege; a **capacidade de restaurar em escala**; e a **decisão sobre o resgate**, que o perfil não recomenda nem condena.

**Pré-requisitos:** [Incident response e gestão de crises](04-incident-response-crisis.md), [Backup, recuperação e resiliência contra ransomware](../08-onprem-legacy/04-backup-ransomware-resilience.md), [Backup, disaster recovery e continuidade em ambientes híbridos](../11-hybrid-multicloud/08-backup-dr.md) e [Recuperação de identidade em incidentes](../06-iam/09-identity-recovery.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Usar o perfil do NIST IR 8374 Rev. 1 para avaliar a prontidão contra ransomware.
- Projetar um plano de controle de backup que sobreviva ao comprometimento da identidade corporativa.
- Escolher entre os modos de imutabilidade dos cofres de backup na nuvem.
- Planejar a recuperação em escala, na ordem da análise de impacto, com verificação de integridade.

## Conceito

### O perfil do NIST IR 8374 Rev. 1

O perfil mapeia resultados do CSF 2.0 para o risco de ransomware e serve para medir a prontidão e montar um playbook. Alguns resultados que ele destaca:

| Resultado | O que significa para a arquitetura |
|:---|:---|
| **PR.DS-11** — backups mantidos, protegidos e testados | Cofre imutável, cópia offline, testes de restauração |
| **RC.RP-03** — integridade dos backups e ativos de restauração verificada antes de usá-los | Ambiente limpo e verificação antes de devolver à produção |
| **RS.MA-01** — execução imediata do plano | Contenção rápida, inclusive para interromper exfiltração |
| **RC.RP-01** — execução da parte de recuperação do plano | Ordem de recuperação ensaiada |
| **RC.CO-03, RC.CO-04, RS.CO-02, RS.CO-03** — comunicação | Partes interessadas, progresso e atualizações públicas (Aula 04) |
| **GV.SC-08** — fornecedores no planejamento | Contingência coordenada com fornecedores e provedores (Aula 07) |
| **DE.AE-04** — impacto estimado | Base para a análise de custo e benefício, inclusive na decisão sobre o resgate |

A Sec. 1.2 do perfil agrupa dicas em seis frentes: planejar, educar, evitar vulnerabilidades exploráveis, detectar e parar rápido, limitar a propagação — contas padrão, MFA, privilégio mínimo, dados imutáveis — e facilitar a recuperação — plano exercitado, backups protegidos e testados, listas de contato e avaliação de seguro.

### Dupla extorsão

O perfil lembra que o ransomware pode roubar dados antes de cifrar e exigir um segundo pagamento para não publicá-los. O backup resolve a disponibilidade, não o vazamento. Para a exfiltração, a arquitetura conta com:

- **Detecção de saída anômala** — volume, destino e ferramentas de transferência (Aula 03; Módulo 13 — Aula 05).
- **Dados que valem menos fora:** tokenização e cifragem no campo (Módulo 13 — Aula 03).
- **Contenção rápida:** o perfil associa a execução imediata do plano (RS.MA-01) a interromper a exfiltração em curso.
- **Comunicação:** vazamento de dados pessoais aciona o relógio da LGPD (Aula 04).

### Onde o ataque é decidido

Para cifrar a empresa inteira, o ransomware costuma depender antes da **identidade privilegiada**: com controle do domínio, o atacante distribui o binário, desliga a defesa (ATT&CK T1685) e destrói a recuperação (T1490, *Inhibit System Recovery*) antes de cifrar (T1486, *Data Encrypted for Impact*). Por isso a resiliência começa na separação administrativa por planos (Módulo 6 — Aula 03; Módulo 8 — Aula 03) e termina num backup que não confia nessa identidade.

## Fundamentos técnicos

### A arquitetura em camadas

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m15-l05-ransomware-layers.mmd"
```

<figcaption>Figura 1 — Quatro camadas: evitar a entrada (correção, MFA, allowlisting); limitar a propagação (camadas de administração, segmentação, isolamento pelo EDR); proteger a recuperação (plano de controle de backup separado, cofre imutável, cópia offline); recuperar (ambiente limpo, identidade primeiro, ordem pela análise de impacto, verificação de integridade); a detecção de exfiltração e a resposta atravessam todas.</figcaption>
</figure>

### O plano de controle de backup separado

O ponto fraco mais comum: o console de backup autentica no mesmo domínio que o atacante controla. A separação:

- **Conta ou assinatura própria** para os cofres, fora da organização de produção quando possível, com administração por identidades que não existem no domínio corporativo.
- **Autenticação resistente a phishing** e acesso sob demanda para os administradores do backup.
- **Credenciais de produção não apagam backups:** a política do cofre nega exclusão a qualquer identidade de produção.
- **Monitoração do próprio backup:** alertas para mudança de política, redução de retenção e tentativas de exclusão.

### Cofres imutáveis na nuvem

| Plataforma | Modo | O que protege | Atenção |
|:---|:---|:---|:---|
| AWS Backup Vault Lock | **Governança** | Restringe mudanças a quem tem permissão IAM específica | Quem tem a permissão — ou o atacante que a obtém — pode alterar ou remover o bloqueio |
| AWS Backup Vault Lock | **Conformidade** | Depois do período de carência — de **no mínimo 3 dias (72 horas)**, definido por quem cria o bloqueio —, nem os usuários, inclusive o root, nem a AWS alteram o bloqueio de um cofre **que tem pontos de recuperação** ou excluem um ponto **dentro da retenção** | Irreversível; retenção "Always" fica para sempre e gera custo. A proteção tem exceções: veja abaixo da tabela |
| Azure Backup — cofre imutável | **Habilitado** | Bloqueia operações que causariam perda de pontos de recuperação | Pode ser desabilitado |
| Azure Backup — cofre imutável | **Habilitado e bloqueado** | Imutabilidade que não pode mais ser desabilitada — com armazenamento WORM onde a região e a carga já têm suporte; nas demais, imposta pelo serviço de backup | O bloqueio da imutabilidade é irreversível; não é possível reduzir retenção nem excluir pontos antes do vencimento |

**O que o modo conformidade não impede.** A documentação da AWS descreve quatro limites, e o desenho precisa contar com eles:

- **Durante a carência** (3 dias ou mais), o bloqueio ainda pode ser removido ou alterado por quem tem a permissão.
- **Cofre vazio** pode ser excluído, mesmo bloqueado. O bloqueio protege os pontos de recuperação, e não o cofre em si.
- **Ponto com estado `EXPIRED`** — a retenção já acabou, mas o serviço não conseguiu apagá-lo — pode ser excluído por quem tem `backup:DeleteRecoveryPoint`.
- **Encerrar a conta** da AWS leva à exclusão do conteúdo depois de 90 dias de suspensão, com bloqueio ou sem. Por isso, o direito de encerrar a conta de backup fica fora do alcance de quem administra a produção.

O modo reversível serve para testar o impacto; o modo irreversível é o que resiste a um administrador comprometido. A escolha exige definir antes a retenção — erro de retenção num cofre irreversível vira custo permanente.

### Recuperar em escala

O teste de restauração de um servidor não prova que a empresa volta. Três números definem a recuperação real:

- **Vazão de restauração:** quantos terabytes por hora o ambiente consegue restaurar, considerando rede, armazenamento e licenças.
- **Paralelismo:** quantos sistemas podem ser restaurados ao mesmo tempo sem disputar o mesmo recurso.
- **Ordem:** a sequência da análise de impacto (Módulo 3 — Aula 05) — identidade e infraestrutura essenciais primeiro (recuperação da floresta do AD, DNS, chaves), depois os serviços que sustentam a operação mínima.

A Microsoft trata a recuperação da floresta do AD como último recurso, com recuperação inicial isolada de um controlador por domínio, limpeza e redefinição das contas privilegiadas — uma etapa que precisa caber no plano antes de qualquer aplicação.

### Verificar antes de devolver

O perfil pede verificar a integridade dos backups antes de restaurar (RC.RP-03). No ambiente limpo: varredura com assinaturas e comportamento, comparação com imagens de referência, conferência de contas e tarefas agendadas recém-criadas e verificação de que o ponto escolhido é anterior ao comprometimento — que pode ser semanas antes da cifragem.

### A decisão sobre o resgate

O perfil não recomenda pagar nem não pagar; descreve o dilema entre pagar e confiar no atacante ou restaurar por conta própria, e indica a estimativa de impacto (DE.AE-04) como base para a análise de custo e benefício. Para o arquiteto, o papel é técnico: dar ao comitê de crise uma estimativa confiável de quanto tempo a restauração própria leva. A decisão envolve jurídico, seguro e autoridades, e não é aconselhamento deste curso.

## Exemplo empresarial

!!! example "Vértice Seguros — o backup que o domínio apagava"

    Numa avaliação com o perfil do IR 8374 Rev. 1, a Vértice descobriu que o console de backup autenticava no AD, que os cofres do aplicativo de sinistros, na AWS, estavam na mesma conta de produção, com bloqueio em modo governança, e que o plano previa restaurar 140 servidores em 48 horas — mas a vazão medida permitia 30.

    O que mais apareceu na avaliação:

    - **Quem alcança o backup:** 19 contas do domínio conseguem apagar cópias; cinco delas conseguem também remover o bloqueio.
    - **Retenção:** nunca foi aprovada. Havia cópias de 30 dias e outras sem data de fim.
    - **Ordem de recuperação, já decidida:** pela análise de impacto — floresta do AD isolada, DNS, chaves, sistema de apólices, sinistros; os demais depois.
    - **Capacidade, já decidida:** o plano passou a prometer a operação mínima em 72 horas, compatível com a vazão medida, e a diretoria aprovou investimento para reduzir esse prazo.
    - **Exfiltração, já decidida:** alerta para volume de saída anômalo a partir dos servidores de dados de segurados.
    - **Em aberto:** como proteger as cópias de quem dominar o AD é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Avaliação | "Temos backup" | Perfil do IR 8374 Rev. 1 por resultado |
| Vazamento | Fora do plano | Detecção de exfiltração, dados de menor valor e relógio da LGPD |
| Plano de controle do backup | No domínio corporativo | Conta e identidades separadas, sem confiança no domínio |
| Imutabilidade | Modo reversível ou nenhum | Modo irreversível para o essencial, retenção definida antes |
| Capacidade | Teste de um servidor | Vazão, paralelismo e ordem medidos |
| Restauração | Direto em produção | Ambiente limpo e verificação de integridade |
| Resgate | Decidido no pânico | Estimativa confiável do tempo de restauração para o comitê |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0), dos CIS Controls v8.1 e do perfil do NIST, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo na resiliência contra ransomware | Referência |
|:---|:---|:---|
| Backup protegido e testado | Cofre imutável, cópia separada, testes | SP 800-53: CP-9 (System Backup); CP-9(1) (Testing for Reliability and Integrity); CP-9(3) (Separate Storage for Critical Information); CP-9(8) (Cryptographic Protection) |
| Recuperação | Recuperação e reconstituição na ordem definida | SP 800-53: CP-10 (System Recovery and Reconstitution); CP-2 (Contingency Plan) |
| Contas privilegiadas | Administração do backup separada e mínima | SP 800-53: AC-6(5) (Privileged Accounts) |
| Código malicioso | Prevenção e detecção | SP 800-53: SI-3 (Malicious Code Protection) |
| Recuperação de dados | Processo, cópias isoladas e testes | CIS v8.1: Controle 11 (Data Recovery) |
| Perfil de ransomware | Resultados do CSF 2.0 relevantes | NIST IR 8374 Rev. 1 — PR.DS-11, RC.RP-01, RC.RP-03, RS.MA-01, GV.SC-08, DE.AE-04 |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** a cópia offline e o ambiente limpo exigem hardware e rede reservados; a recuperação da floresta do AD é o caminho crítico.
- **Cloud:** os cofres imutáveis e as contas separadas resolvem a proteção; a recuperação depende de a identidade de administração da nuvem também ter sobrevivido (contas de emergência, Módulo 10).
- **Híbrido:** a replicação entre ambientes propaga a cifragem; o cofre imutável e a cópia offline são independentes da replicação (Módulo 11 — Aula 08).

## Como especificar e implementar

- "A prontidão contra ransomware é avaliada anualmente com o perfil do NIST IR 8374 Rev. 1, com plano para cada resultado abaixo do alvo."
- "Os cofres de backup ficam em conta ou assinatura dedicada, administrada por identidades fora do domínio corporativo, com autenticação resistente a phishing e acesso sob demanda; identidades de produção não podem excluir backups."
- "Os backups dos serviços da operação mínima usam imutabilidade irreversível, com retenção definida e aprovada antes do bloqueio, e cópia offline."
- "O plano de recuperação declara vazão, paralelismo e ordem pela análise de impacto, começando pela identidade, e é ensaiado em escala."
- "Toda restauração passa por ambiente limpo e verificação de integridade antes de voltar à produção."

## Trade-offs, limitações e antipadrões

- **Trade-off:** a imutabilidade irreversível protege contra o administrador comprometido e contra o próprio erro de retenção — que vira custo permanente; o modo reversível serve para ensaiar.
- **Limitação:** backup não resolve vazamento; a dupla extorsão exige controles de dados e de saída.
- **Antipadrão — console de backup no domínio corporativo.**
- **Antipadrão — prometer RTO sem medir vazão e paralelismo.**
- **Antipadrão — restaurar direto em produção** um ponto que talvez já esteja comprometido.

## Como validar

- Com uma identidade administrativa de produção, tentar excluir um backup e reduzir a retenção do cofre.
- Restaurar em escala no ambiente limpo um conjunto representativo da operação mínima e medir vazão e tempo.
- Ensaiar a recuperação isolada da floresta do AD.
- Avaliar o perfil do IR 8374 Rev. 1 com os donos dos resultados.
- Simular saída anômala de dados e conferir o alerta.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Plano de controle separado | Exclusão negada a identidade de produção |
| Imutabilidade | Configuração do modo e da retenção aprovada |
| Capacidade | Vazão e tempo medidos compatíveis com o plano |
| Identidade primeiro | Ensaio da floresta do AD registrado |
| Verificação | Relatório de integridade antes da devolução |
| Exfiltração | Alerta na simulação de saída |

## Como apresentar e justificar

- **Para a diretoria:** "O plano dizia 48 horas; a medição diz 72 para o mínimo. Agora o número é real — e só vale se as cópias sobreviverem ao ataque. Hoje, 19 contas do domínio conseguem apagá-las."
- **Para os times:** "Se a conta de vocês fosse roubada hoje, o que aconteceria com as cópias? E nenhuma restauração vai direto para produção."

## Checklist de revisão arquitetural

- [ ] Perfil do IR 8374 Rev. 1 avaliado.
- [ ] Controles contra exfiltração e relógio da LGPD.
- [ ] Plano de controle do backup separado da identidade corporativa.
- [ ] Imutabilidade irreversível para a operação mínima, com retenção aprovada.
- [ ] Cópia offline.
- [ ] Vazão, paralelismo e ordem medidos; identidade primeiro.
- [ ] Ambiente limpo e verificação de integridade.

## Questões de compreensão

**1.** Por que o backup não resolve a dupla extorsão?

??? success "Resposta comentada"

    Porque restaura a disponibilidade, mas os dados já saíram. A dupla extorsão exige detectar e conter a exfiltração, reduzir o valor dos dados fora — tokenização, cifragem no campo — e cumprir as obrigações de comunicação.

**2.** Qual a diferença prática entre os modos governança e conformidade do AWS Backup Vault Lock?

??? success "Resposta comentada"

    No modo governança, quem tem a permissão IAM adequada pode alterar ou remover o bloqueio — inclusive um atacante que a obtenha. No modo conformidade, depois da carência de no mínimo 3 dias, nem a AWS nem qualquer usuário, inclusive o root, altera o bloqueio ou exclui pontos de recuperação **que ainda estão na retenção**. Não é proteção absoluta: um cofre vazio pode ser excluído, um ponto já expirado (`EXPIRED`) pode ser apagado por quem tem a permissão, e o encerramento da conta apaga o conteúdo depois de 90 dias.

**3.** Por que a vazão de restauração é um requisito de arquitetura?

??? success "Resposta comentada"

    Porque o RTO prometido depende de quantos dados e sistemas o ambiente consegue restaurar por hora e em paralelo; sem medir, o plano promete um prazo que a infraestrutura não entrega.

## Exercício de tomada de decisão

!!! question "Cenário: a proteção dos backups da Vértice"

    A Vértice precisa decidir como proteger a recuperação do sistema de apólices e dos sinistros. A Vértice nunca aprovou um prazo de retenção, e um bloqueio irreversível com prazo errado não pode ser corrigido. Compare **A — conta de backup dedicada, com bloqueio irreversível**, **B — os cofres na conta de produção, com bloqueio em modo governança e a administração atual, pelo AD** e **C — replicação contínua para um segundo site ativo, no lugar dos backups de médio prazo** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Projetar um plano de controle de backup que sobreviva ao comprometimento da identidade corporativa; escolher o modo de imutabilidade.

**Entrega esperada:** O filtro aplicado e a sua justificativa, a matriz ponderada preenchida, quem administra o cofre e por qual identidade e a sequência do primeiro ensaio de restauração, em até uma página.

**Critérios de avaliação:**

- O filtro elimina o que um administrador do domínio consegue desfazer.
- A proposta diz o custo de um erro de retenção no modo de bloqueio escolhido.
- O ensaio mede tempo e verifica a integridade do que foi restaurado.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    **Filtro:** a recuperação precisa sobreviver a um atacante com controle do domínio. B — console e bloqueio reversível alcançáveis por quem tem permissão no AD — e C — que replica a cifragem para o segundo site — não cumprem o requisito e são eliminadas antes da soma, como no [Módulo 8 — Aula 04](../08-onprem-legacy/04-backup-ransomware-resilience.md). As duas aparecem na tabela só para mostrar que, sem o filtro, a soma quase empataria A e B.

    | Critério | Peso | A — Conta dedicada e irreversível | B — Produção e governança | C — Replicação ativa |
    |:---|:---|:---|:---|:---|
    | Sobrevive a um administrador comprometido | 3 | 3 | 1 | 1 |
    | Tempo de recuperação depois de um ransomware | 2 | 2 | 2 | 1 |
    | Custo | 2 | 2 | 3 | 1 |
    | Simplicidade operacional | 1 | 1 | 3 | 2 |
    | **Total ponderado** | | **18** | **16** | **9** |

    - **Pesos:** o cenário é ransomware com controle do domínio, e a recuperação só existe se o backup sobreviver a ele (peso 3, além do filtro); tempo e custo pesam 2; a simplicidade pesa 1. O tempo de C é avaliado no cenário de ransomware: a réplica chega cifrada, e a recuperação depende de outra cópia.
    - **Recomendação: A,** a única que passa pelo filtro. B é barata e simples, mas o atacante com permissão no AD alcança o console e o bloqueio reversível; C recupera rápido de um desastre físico, mas replica a cifragem e a corrupção. A margem pequena entre A e B na soma é o motivo do filtro: um requisito que define a solução não deve ser compensado por custo e simplicidade.
    - **Entrega de referência:** administram o cofre identidades fora do domínio, com acesso sob demanda, numa conta dedicada. Antes de tornar o bloqueio irreversível, o comitê aprova a retenção, e o direito de encerrar a conta dedicada fica com a administração da organização, sob aprovação dupla. Primeiro ensaio — floresta do AD em ambiente isolado, DNS, chaves e sistema de apólices, nesta ordem, com tempo medido e integridade verificada antes de devolver à produção.
    - **O dado a favor da outra opção:** é o argumento mais forte a favor de B, que permite voltar atrás. A resposta é de ordem, e não de escolha: primeiro o comitê aprova a retenção, depois o bloqueio roda em modo reversível por um ciclo, e só então se torna irreversível.
    - **Trade-off aceito e risco residual:** A custa mais, exige operar uma segunda identidade de administração e transforma erros de retenção em custo permanente. O residual é tratado com a retenção aprovada pelo comitê antes do fim da carência, com o ensaio semestral da restauração em escala e com C mantida apenas para desastre físico, não como backup.
    - **O que mudaria a decisão:** se a avaliação mostrasse que o AD já está isolado em camadas e que o console de backup não autentica nele, a distância entre A e B diminuiria; uma exigência regulatória de retenção que impeça a imutabilidade irreversível levaria ao modo reversível com cópia offline como camada principal.

    **Erros comuns:**

    - Tratar a replicação como backup.
    - Proteger o cofre com a mesma identidade que o ataque compromete.
    - Confiar em backup concluído sem restaurar.

## Pontos-chave

- O perfil do IR 8374 Rev. 1 mede a prontidão por resultado do CSF 2.0.
- Dupla extorsão: backup resolve a disponibilidade, não o vazamento.
- O plano de controle do backup não confia na identidade corporativa.
- Imutabilidade irreversível para o essencial, com retenção definida antes.
- Recuperação real é vazão, paralelismo e ordem — com a identidade primeiro.

## Referências

### Fundamentação principal

- NIST. *IR 8374 Rev. 1 — Ransomware Risk Management: A Cybersecurity Framework 2.0 Community Profile*. Junho de 2026. *(PDF lido em 2026-11-04: Sec. 1.1, 1.2 e Tabela 1.)*
- CISA. *#StopRansomware Guide*. Setembro de 2023.
- AWS. *AWS Backup Vault Lock*. <https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html> *(Relido em 2026-12-17: carência e exceções do modo conformidade.)*
- Microsoft. *Immutable vault for Azure Backup*. *(Lido em 2026-11-04.)*
- Microsoft. *Active Directory Forest Recovery Guide*.
- MITRE. *ATT&CK* v20 — T1685, T1490 e T1486.
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — CP-2, CP-9, CP-9(1), CP-9(3), CP-9(8), CP-10, AC-6(5) e SI-3 conferidos no catálogo OSCAL.
- CIS. *CIS Critical Security Controls v8.1* — Controle 11.

### Leitura complementar

- NIST. *SP 1800-11 — Data Integrity: Recovering from Ransomware and Other Destructive Events*.
- NIST. *SP 800-34 Rev. 1*; AWS. *Disaster Recovery of Workloads on AWS*.

### Aplicação prática

- Para uma organização que você conhece, meça ou estime a vazão de restauração e o paralelismo, liste a ordem da operação mínima e compare o tempo resultante com o RTO declarado.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
