---
id: M13-L05
title: "Aula 05 — Data Loss Prevention e segurança de bancos de dados"
public_title: "Módulo 13 — Aula 05 — Data Loss Prevention e segurança de bancos de dados"
description: Como impedir e detectar a saída indevida de dados e proteger os bancos onde eles vivem — canais e métodos de detecção de DLP, implantação em simulação antes do bloqueio, prevenção de exfiltração na rede, e segurança de bancos com contas de serviço mínimas, acesso administrativo separado, segurança por linha e coluna, rede privada e registro de acesso a dados sensíveis.
domain: data-security
tier: professional
status: published
prerequisites: [M13-L01, M13-L03, M06-L06]
objectives:
  - Posicionar controles de DLP nos canais por onde os dados saem.
  - Implantar políticas de DLP em simulação, ajustar e só então bloquear.
  - Projetar o acesso a bancos de dados com contas mínimas, administração separada e registro.
  - Combinar DLP, segurança de banco e monitoração num desenho único.
minutes: 75
sources: [CIS-CONTROLS-V8-1, MS-PURVIEW-DLP-SIMULATION, AWS-MACIE, MS-WHAT-IS-DSPM, NIST-SP800-53, CIS-BENCHMARKS]
further_reading: [LGPD-L13709, NIST-SP800-207]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
module: M13
---

# Aula 05 — Data Loss Prevention e segurança de bancos de dados { #data-loss-prevention-e-seguranca-de-bancos-de-dados }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Módulo 13 · Nível 4</span>
<span class="saa-tier saa-tier--professional">Professional</span>
<span class="saa-meta">75 min · ID técnico: M13-L05</span>
</div>

## Resumo

!!! abstract "Nesta aula"

    Os dados vazam por dois caminhos: **saem** por um canal — e-mail, navegador, compartilhamento em nuvem, dispositivo removível, API — ou são **lidos** diretamente onde estão — muitas vezes, num banco de dados. A **prevenção de perda de dados** (DLP) inspeciona os canais de saída e decide, por política, se registra, alerta ou bloqueia; implantada sem cuidado, gera ruído e é desligada. A **segurança de bancos de dados** reduz quem consegue ler em volume: contas de serviço com o mínimo, administração separada e nominal, segurança por linha e coluna, rede privada e registro do acesso a dados sensíveis. Os CIS Controls v8.1 tratam os dois temas no mesmo controle (*Data Protection*) — e o desenho funciona quando os dois se apoiam na classificação da Aula 01.

**Pré-requisitos:** [Classificação e ciclo de vida de dados](01-data-classification-lifecycle.md), [Tokenização, hashing e mascaramento](03-tokenization-hashing-masking.md) e [Contas privilegiadas e identidades de máquina](../06-iam/06-privileged-machine-identities.md).

**Objetivos de aprendizagem** — ao final, você será capaz de:

- Posicionar controles de DLP nos canais por onde os dados saem.
- Implantar políticas de DLP em simulação, ajustar e só então bloquear.
- Projetar o acesso a bancos de dados com contas mínimas, administração separada e registro.
- Combinar DLP, segurança de banco e monitoração num desenho único.

## Conceito

### DLP: canais, detecção e ação

| Canal | Onde o controle atua | Exemplos |
|:---|:---|:---|
| **Dispositivo** | Agente no endpoint | Cópia para mídia removível, impressão, upload pelo navegador |
| **E-mail e colaboração** | Serviço de e-mail e de colaboração | Anexo ou mensagem com dados Restritos para destinatário externo |
| **Web e SaaS** | Proxy, SSE ou API do SaaS (Módulo 5 — Aula 05) | Upload para armazenamento pessoal; compartilhamento público num SaaS |
| **Armazenamento em nuvem** | Descoberta e postura de dados (DSPM) | Bucket ou container com dados Restritos acessível de fora |
| **Rede e APIs** | Egress controlado, gateway | Exportação em volume por uma API ou por um servidor comprometido |

Métodos de detecção, do mais simples ao mais preciso: **padrões** (expressões que reconhecem CPF ou número de cartão, com validação de dígito), **impressão digital** de documentos ou de bases exatas (comparar com os valores reais de uma base) e **rótulos de classificação** aplicados na origem. Rótulos são os mais confiáveis quando a classificação funciona; padrões geram mais falsos positivos.

Ações, da menos à mais intrusiva: **registrar**, **alertar**, **avisar o usuário** e permitir com justificativa, **bloquear**. Bloquear tudo no primeiro dia é a forma mais rápida de fazer a DLP ser desligada.

### Implantação em simulação

Plataformas de DLP permitem rodar políticas em modo de simulação. A documentação do Microsoft Purview, por exemplo, descreve o modo de simulação como a forma de ver o impacto da política antes de aplicá-la e de ajustá-la para reduzir falsos positivos sem afetar usuários; recomenda usá-lo na implantação de políticas novas e para testar mudanças antes de aplicá-las, e mostra itens e alertas que teriam sido gerados. O ciclo é: simular, medir falsos positivos, ajustar, aplicar a um grupo piloto e então ampliar.

### Bancos de dados: onde a leitura em volume acontece

| Risco | Controle |
|:---|:---|
| Aplicação com conta de banco de privilégio total | Conta de serviço por aplicação, com permissão só nas tabelas e operações necessárias |
| Administradores com acesso permanente aos dados | Contas administrativas nominais, acesso sob demanda (PIM/PAM), sessões registradas |
| Qualquer usuário do banco lê colunas sensíveis | Segurança por coluna e por linha; cifragem no campo (Aula 02); mascaramento dinâmico como complemento (Aula 03) |
| Banco alcançável de qualquer rede | Endpoint privado, acesso só a partir dos workloads e de bastion para administração (Módulo 5 — Aula 04) |
| Leitura em volume sem registro | Registro do acesso a dados sensíveis, com alertas de volume e de consultas fora do padrão |
| Backups e cópias fora do controle | Backups cifrados, com acesso separado; cópias para teste mascaradas |

## Fundamentos técnicos

### Desenho combinado

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-l05-dlp-database.mmd"
```

<figcaption>Figura 1 — O banco com dados Restritos fica atrás de endpoint privado; a aplicação usa conta de serviço mínima; administradores acessam por bastion e acesso sob demanda; o banco registra o acesso a colunas sensíveis no SIEM; na saída, políticas de DLP no e-mail, nos dispositivos e no SSE, alimentadas pelos rótulos de classificação, e egress controlado para o tráfego dos servidores; a descoberta de dados confere armazenamentos em nuvem.</figcaption>
</figure>

### Registro do acesso a dados sensíveis

O CIS Control 3 inclui uma salvaguarda para registrar o acesso a dados sensíveis. No banco, isso significa auditoria nas tabelas e colunas Restritas — quem leu, quanto, a partir de qual aplicação ou conta —, enviada ao SIEM com casos de uso:

- **Volume:** uma conta que lê muito mais linhas que o padrão.
- **Origem:** consulta direta a partir de uma conta administrativa, fora de uma mudança aprovada.
- **Horário e caminho:** acesso a partir de rede ou horário incomuns.

O registro precisa ser protegido contra quem é registrado (Módulo 11 — Aula 04): o administrador do banco não pode desligar a auditoria.

### DLP e privacidade dos empregados

A DLP inspeciona o que pessoas enviam. Políticas, retenção dos eventos e quem vê o conteúdo inspecionado precisam ser definidos com o jurídico e o encarregado de dados, porque a monitoração também trata dados pessoais dos empregados. O desenho registra a finalidade, minimiza o que é guardado e restringe quem revisa.

## Exemplo empresarial

!!! example "Lumen Saúde — a planilha de pacientes no e-mail pessoal"

    Um funcionário administrativo da Lumen enviou para o e-mail pessoal uma planilha com 3 mil pacientes, exportada do banco do prontuário por uma consulta direta feita com uma conta de suporte compartilhada.

    O que a investigação mostrou:

    - **Duas portas:** a conta lia todas as tabelas, sem registro de quem a usava, e o e-mail saiu sem nenhuma verificação.
    - **Escala:** outras 11 exportações acima de 500 linhas tinham sido feitas no mesmo mês, por pessoas que não dá para identificar. Para o trabalho delas, bastavam totais por convênio.
    - **Conta compartilhada, já decidido:** extinta.
    - **Rótulos, já decidido:** relatórios exportados do prontuário recebem o rótulo Restrito automaticamente, o que torna a detecção de uma DLP mais precisa.
    - **Governança, já decidido:** finalidade e retenção dos eventos de monitoração definidas com o encarregado.
    - **Em aberto:** qual das portas fechar primeiro, com orçamento para uma frente, é o exercício desta aula.

## Arquitetura tradicional versus recomendada

| Aspecto | Prática tradicional | Prática recomendada |
|:---|:---|:---|
| Conta da aplicação | Proprietário do banco | Conta de serviço com permissões mínimas |
| Administração | Contas compartilhadas e permanentes | Nominais, sob demanda, com sessões registradas |
| Colunas sensíveis | Visíveis a qualquer usuário do banco | Segurança por coluna e cifragem no campo |
| Rede | Banco alcançável da rede corporativa | Endpoint privado e bastion |
| Registro | Desligado por desempenho | Acesso a dados sensíveis registrado, com alertas de volume |
| DLP | Bloqueio por padrão no primeiro dia, ou nada | Simulação, ajuste, piloto e ampliação; detecção por rótulos |

## Controles e padrões relevantes

Controles do catálogo da NIST SP 800-53 Rev. 5 (Release 5.2.0) e dos CIS Controls v8.1, referências voluntárias, com os mecanismos que os implementam:

| Controle ou padrão | Objetivo em DLP e bancos de dados | Referência |
|:---|:---|:---|
| Prevenção de exfiltração | Saídas inspecionadas e bloqueadas por política | SP 800-53: SC-7(10) (Prevent Exfiltration) |
| Controle de fluxos | Dados Restritos só por canais aprovados | SP 800-53: AC-4 (Information Flow Enforcement) |
| Monitoração de divulgação | Detecção de dados da organização expostos | SP 800-53: AU-13 (Monitoring for Information Disclosure) |
| Menor privilégio | Contas de serviço e administrativas mínimas | SP 800-53: AC-6 (Least Privilege); AC-6(9) (Log Use of Privileged Functions) |
| Registro | Acesso a dados sensíveis registrado e analisado | SP 800-53: AU-2 (Event Logging); AU-6 (Audit Record Review, Analysis, and Reporting) |
| Proteção do registro | Auditoria fora do alcance de quem é auditado | SP 800-53: AU-9 (Protection of Audit Information) |
| Proteção de dados | Listas de acesso, segmentação por sensibilidade, DLP e registro de acesso a dados sensíveis | CIS v8.1: Controle 3 (Data Protection); CIS Benchmarks para os bancos |

## Aplicabilidade: on-premises, cloud e híbrido

- **On-premises:** bancos antigos com contas compartilhadas e auditoria desligada são o caso mais comum; comece pelas contas.
- **Cloud:** bancos gerenciados oferecem endpoint privado, autenticação pelo provedor de identidade e auditoria nativa; DSPM e descoberta de dados complementam a DLP nos armazenamentos.
- **Híbrido e SaaS:** a DLP precisa cobrir SaaS por API ou SSE; dados replicados entre ambientes levam as mesmas regras de banco.

## Como especificar e implementar

- "Cada aplicação usa conta de serviço própria no banco, com permissões só nas tabelas e operações necessárias."
- "Acesso administrativo a bancos com dados Restritos é nominal, sob demanda, aprovado e com sessão registrada."
- "Colunas Restritas têm segurança por coluna ou cifragem no campo; acesso a elas é registrado no SIEM com alertas de volume."
- "Bancos com dados Restritos só são alcançáveis por endpoint privado a partir dos workloads e do bastion."
- "Políticas de DLP são implantadas em simulação, ajustadas com base nos falsos positivos e aplicadas primeiro a um piloto."
- "Finalidade, retenção e acesso aos eventos de DLP são definidos com o jurídico e o encarregado."

## Trade-offs, limitações e antipadrões

- **Trade-off:** auditoria detalhada no banco custa desempenho e armazenamento; restringe-se às tabelas e colunas Restritas.
- **Limitação:** a DLP não vê o que sai cifrado por canais que ela não inspeciona, nem o que é fotografado na tela.
- **Antipadrão — conta compartilhada de suporte** com leitura total.
- **Antipadrão — DLP em modo de bloqueio sem simulação**, que vira exceção para todo mundo.
- **Antipadrão — auditoria do banco controlada pelo próprio DBA.**

## Como validar

- Tentar, com a conta da aplicação, ler uma tabela que ela não usa.
- Exportar, em teste, mais linhas que o limite e conferir o alerta.
- Enviar, em teste, um documento rotulado como Restrito para um endereço externo.
- Conferir quem pode desligar a auditoria do banco.
- Medir a taxa de falsos positivos das políticas de DLP depois da simulação.

Critérios de aceite:

| Critério | Evidência |
|:---|:---|
| Conta de aplicação mínima | Leitura fora do escopo negada |
| Administração nominal e sob demanda | Nenhuma conta administrativa compartilhada ou permanente nos bancos Restritos |
| Acesso a dados sensíveis registrado | Exportação de teste acima do limite gerando alerta no SIEM |
| DLP aplicada | Envio de teste bloqueado ou alertado conforme a política, com registro |
| Auditoria protegida | Administrador do banco sem permissão para desligar a auditoria |

## Como apresentar e justificar

- **Para a diretoria:** "A planilha saiu por dois caminhos: uma conta que lia tudo e um e-mail que ninguém olhava. Só cabe uma frente neste trimestre. A proposta diz qual, o que ela não cobre e quando a outra entra."
- **Para os times:** "Nenhum bloqueio começa sem um período de simulação. Se o seu fluxo legítimo for afetado, há um caminho de exceção com justificativa."

## Checklist de revisão arquitetural

- [ ] Contas de serviço mínimas e administração nominal sob demanda.
- [ ] Segurança por coluna ou cifragem no campo para dados Restritos.
- [ ] Endpoint privado e bastion.
- [ ] Registro do acesso a dados sensíveis, protegido, com alertas.
- [ ] DLP nos canais relevantes, com simulação antes do bloqueio.
- [ ] Governança dos eventos de DLP com o encarregado.

## Questões de compreensão

**1.** Por que rótulos de classificação tornam a DLP mais precisa que padrões?

??? success "Resposta comentada"

    Porque o rótulo carrega a decisão de quem conhece o dado; padrões reconhecem formatos — e qualquer número com o formato de um CPF ou cartão dispara, gerando falsos positivos.

**2.** O que a simulação de uma política de DLP permite?

??? success "Resposta comentada"

    Ver o impacto da política — itens e alertas que ela teria gerado — antes de aplicá-la, e ajustá-la para reduzir falsos positivos sem afetar usuários.

**3.** Por que a auditoria do banco não pode ficar sob controle do DBA?

??? success "Resposta comentada"

    Porque o DBA é um dos atores cujo acesso ela registra; quem pode desligar ou apagar o registro do próprio acesso anula a evidência.

## Exercício de tomada de decisão

!!! question "Cenário: conter a exportação de dados de pacientes na Lumen"

    Depois do incidente da planilha, a Lumen quer reduzir o risco de exportação indevida de dados de pacientes nos próximos três meses, com orçamento para uma frente. O prontuário tem 40 usuários com acesso direto ao banco para relatórios. Os 40 usuários fazem cerca de 25 consultas diferentes por mês, e cada relatório novo no serviço pede três dias de desenvolvimento. Compare **A — DLP de e-mail e dispositivos, com três semanas de simulação e bloqueio depois**, **B — eliminar o acesso direto ao banco e servir os relatórios por um serviço** e **C — mascaramento dinâmico das colunas sensíveis para os 40 usuários** com uma matriz ponderada (notas de 1 a 3; 3 = melhor desempenho no critério) e recomende uma.

**Objetivos avaliados:** Projetar o acesso a bancos de dados com contas mínimas, administração separada e registro; posicionar controles de DLP nos canais de saída.

**Entrega esperada:** Matriz ponderada preenchida, a frente escolhida para os três meses, quem passa a ter que acesso ao banco e o que fica registrado, o que ela não cobre e quando a lacuna será tratada, em até uma página.

**Critérios de avaliação:**

- A análise diz quanto uma pessoa ainda consegue extrair, e por quais canais, em cada opção.
- Os 40 usuários continuam a ter os relatórios de que precisam.
- Há alerta de volume e evidência de quem consultou o quê.
- A resposta diz o que a opção recomendada faz pior do que a segunda colocada e que fato do cenário inverteria a ordem.

??? success "Resolução de referência"

    | Critério | Peso | A — DLP com simulação e bloqueio | B — Fim do acesso direto | C — Mascaramento dinâmico |
    |:---|:---|:---|:---|:---|
    | Redução do volume que pode ser exportado | 3 | 2 | 3 | 2 |
    | Detecção e evidência | 2 | 2 | 3 | 1 |
    | Impacto na operação | 2 | 2 | 2 | 3 |
    | Prazo de três meses | 1 | 2 | 2 | 3 |
    | **Total ponderado** | | **16** | **21** | **17** |

    - **Pesos:** o risco está na quantidade de dados que uma pessoa consegue tirar (peso 3); detecção e impacto pesam 2; prazo pesa 1, porque as três cabem com esforços diferentes.
    - **Recomendação: B.** A ataca o canal de saída, e a simulação reduz os falsos positivos, mas ela cobre só e-mail e dispositivos, e a conta que lê tudo continua a existir; C esconde colunas na consulta, mas não impede exportar o resto nem registra melhor. B tira a capacidade de ler em volume e dá a evidência.
    - **Entrega de referência:** frente — fim do acesso direto, com contas nominais sob demanda, relatórios por serviço e alerta de volume. Não cobre — o envio por e-mail, mídia e navegador feito por quem tem acesso legítimo. Lacuna — DLP em simulação no trimestre seguinte e bloqueio depois do ajuste.
    - **O dado a favor da outra opção:** cobrir as 25 consultas toma 75 dias de trabalho, e o trimestre tem cerca de 60 por pessoa. B só cabe com mais de um desenvolvedor, ou começando pelas consultas mais usadas, com C nas demais até o fim da fila.
    - **Trade-off aceito e risco residual:** usuários de relatório passam a depender de um serviço com dados minimizados; pedidos ad hoc demoram mais. O residual — vazamento pelos canais de saída por quem ainda tem acesso legítimo — é tratado no trimestre seguinte com DLP em simulação e depois em bloqueio.
    - **O que mudaria a decisão:** se o incidente tivesse vindo de um canal de saída sem relação com o banco (por exemplo, arquivos em compartilhamento), A seria prioridade; se os relatórios não pudessem mudar no prazo, C seria a contenção provisória enquanto B avança.

    **Erros comuns:**

    - Bloquear por DLP no primeiro dia, sem simulação.
    - Esconder colunas e manter a extração em massa.
    - Deixar a auditoria do banco sob controle de quem o administra.

## Pontos-chave

- Dados vazam por canais de saída e por leitura em volume no banco.
- DLP por canal, com detecção por rótulos e implantação em simulação.
- Banco com contas mínimas, administração nominal sob demanda, segurança por coluna e rede privada.
- Registro do acesso a dados sensíveis, protegido de quem é registrado.
- A monitoração da DLP também trata dados de empregados — governança com o encarregado.

## Referências

### Fundamentação principal

- CIS. *CIS Critical Security Controls v8.1* — Controle 3. *(Salvaguardas conferidas na especificação de avaliação da v8.)*
- Microsoft. *Learn about data loss prevention simulation mode*. *(Lido em 2026-11-04.)*
- AWS. *What is Amazon Macie?* *(Lido.)*
- Microsoft. *What is data security posture management (DSPM)?* *(Lido; texto de fornecedor.)*
- CIS. *CIS Benchmarks*. *(Catálogo conferido.)*
- NIST. *SP 800-53 Rev. 5* (Release 5.2.0) — SC-7(10), AC-4, AU-13, AC-6, AC-6(9), AU-2, AU-6 e AU-9 conferidos no catálogo OSCAL.

### Leitura complementar

- Brasil. *Lei nº 13.709/2018 (LGPD)*.
- NIST. *SP 800-207 — Zero Trust Architecture*.

### Aplicação prática

- Para um banco com dados Restritos que você conhece, liste as contas com acesso de leitura às colunas sensíveis, quem é dono de cada uma e se o acesso é registrado — e proponha o que mudar primeiro.

## Revisão

| Campo | Valor |
|:---|:---|
| Autor | Security Architecture Academy |
| Aprovação da release | Andrews Ferreira — v0.5.0, 2026-12-17 |
| Processo de revisão | Revisão manual do mantenedor pelo percurso essencial da release, complementada por auditorias técnicas e validações automatizadas. [Entenda o processo](../../about/editorial-process.md) |
| Última atualização | 2026-12-17 |
