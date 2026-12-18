---
title: "Business-Driven Security Architecture — Andrews Ferreira"
description: "Arquitetura de Segurança Orientada ao Negócio: como Andrews Ferreira transforma criticidade de negócio, riscos e restrições operacionais em decisões de arquitetura justificáveis e verificáveis, com casos documentados na Security Architecture Academy."
template: executive.html
status: published
---

<section class="hero" id="inicio" aria-labelledby="titulo">
<div class="wrap">
<p class="eyebrow">Arquitetura de Segurança da Informação</p>
<h1 id="titulo">Business-Driven Security Architecture</h1>
<p class="subtitle">Arquitetura de Segurança Orientada ao Negócio</p>
<p class="thesis">Transformar criticidade de negócio, riscos e restrições operacionais em decisões de arquitetura de segurança sustentáveis, justificáveis e verificáveis.</p>
<p class="byline"><strong>Andrews Ferreira</strong> — autor e mantenedor da Security Architecture Academy, uma formação aberta em português que leva da criticidade do negócio à decisão de arquitetura, com estudos de caso, ADRs e modelos de avaliação publicados.</p>
<div class="actions">
<a class="btn btn-primary" href="#caso">Ver o caso executivo</a>
<a class="btn btn-ghost" href="https://www.linkedin.com/in/andrewslferreira/">LinkedIn</a>
</div>
<div class="caps" role="list" aria-label="Capacidades demonstradas">
<div class="cap" role="listitem"><h3>Risco em linguagem de negócio</h3><p>Receita, continuidade, dados e obrigações regulatórias antes da tecnologia.</p></div>
<div class="cap" role="listitem"><h3>Decisões comparadas e registradas</h3><p>Alternativas com filtro, matriz ponderada, ADR e consequências negativas declaradas.</p></div>
<div class="cap" role="listitem"><h3>Restrições reais no desenho</h3><p>Orçamento, janela de manutenção, contrato de fornecedor, equipe pequena e aquisição.</p></div>
<div class="cap" role="listitem"><h3>Requisitos com dono e teste</h3><p>Cada controle diz o que impede, quem responde e como se prova que funciona.</p></div>
<div class="cap" role="listitem"><h3>Indicadores que levam a decisões</h3><p>KRIs e KPIs com fórmula e denominador, sem apresentar o que não é visto como risco zero.</p></div>
<div class="cap" role="listitem"><h3>Comunicação em dois níveis</h3><p>Resumo executivo para o conselho; requisitos, ondas e critérios de aceite para a engenharia.</p></div>
</div>
</div>
</section>

<section class="block" id="cadeia" aria-labelledby="t-cadeia">
<div class="wrap">
<div class="head">
<p class="eyebrow">O negócio como ponto de partida</p>
<h2 id="t-cadeia">Do objetivo de negócio à evidência</h2>
<p>A arquitetura começa pelo que a empresa precisa proteger e pelo que ela não pode perder. Cada etapa tem uma saída que a seguinte usa. Os exemplos vêm do caso da Jatobá Varejo, apresentado adiante.</p>
</div>
<ol class="chain">
<li><h3>Objetivos de negócio</h3><p>O que a diretoria precisa conseguir e responder.</p><span class="ex">Saber em 24 h se a empresa está exposta a uma falha explorada</span></li>
<li><h3>Processos críticos</h3><p>O que gera receita e o que não pode parar.</p><span class="ex">Vendas em 140 lojas, e-commerce e expedição de 3 centros</span></li>
<li><h3>Riscos e ameaças</h3><p>O que pode dar errado, dito para quem decide.</p><span class="ex">Nova invasão por serviço exposto que a empresa não sabe que tem</span></li>
<li><h3>Requisitos de segurança</h3><p>O que precisa ser verdade, com dono e teste.</p><span class="ex">Superfície externa descoberta toda semana e reconciliada com o inventário</span></li>
<li><h3>Decisões de arquitetura</h3><p>Alternativas comparadas e a escolha registrada.</p><span class="ex">Prioridade por exploração, exposição e criticidade, e não só pelo CVSS</span></li>
<li><h3>Implementação</h3><p>Ondas com critério de saída, dentro das restrições.</p><span class="ex">Onda 1, meses 1 a 3: o que explica o incidente</span></li>
<li><h3>Evidências</h3><p>Como se prova que o controle funciona.</p><span class="ex">Inclusão simulada no catálogo KEV gera achado em até 24 h</span></li>
<li><h3>Valor para o negócio</h3><p>O que a liderança passa a saber e a decidir.</p><span class="ex">Cinco números trimestrais ao conselho, cada um com dono</span></li>
</ol>
<p class="chain-note">A cadeia também anda para trás: um indicador que piora reabre o requisito, e uma restrição nova reabre a decisão.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Tabela com rolagem horizontal: dimensões do negócio"><table class="dims">
<caption>Como a cadeia muda a decisão, por dimensão de negócio</caption>
<thead><tr><th scope="col">Dimensão</th><th scope="col">Pergunta de negócio</th><th scope="col">Decisão que ela orienta</th><th scope="col">Caso</th></tr></thead>
<tbody>
<tr><th scope="row">Receita</th><td>Qual processo traz o dinheiro, e qual falha o interrompe?</td><td>Autorização de objeto no serviço, testada a cada liberação, antes de abrir a API a doze times</td><td>Aurora Pagamentos</td></tr>
<tr><th scope="row">Disponibilidade</th><td>Quanto tempo a operação aguenta parada, e em que momento?</td><td>Correções nas lojas só entre 23h e 6h, com agente que não disputa o link do PDV</td><td>Jatobá Varejo</td></tr>
<tr><th scope="row">Dados</th><td>Que dado sai se este componente for comprometido?</td><td>API de consulta com mTLS no lugar de arquivo com credencial fixa: o aplicativo vê a apólice consultada, não a base</td><td>Vértice Seguros</td></tr>
<tr><th scope="row">Reputação</th><td>O que já aconteceu e não pode se repetir?</td><td>Fundação na nuvem antes de migrar, depois que um piloto expôs documentos de alunos</td><td>Ipê Educação</td></tr>
<tr><th scope="row">Obrigação regulatória</th><td>O que precisa ser provado, e a quem?</td><td>Requisitos lógicos com dono, mecanismo e teste por ambiente, como evidência para auditoria e resseguro</td><td>Vértice Seguros</td></tr>
<tr><th scope="row">Continuidade</th><td>Qual dependência derruba tudo?</td><td>Recuperação regional de 8 h aceita como risco residual com dono, por exceder a tolerância de 2 h na semana de provas</td><td>Ipê Educação</td></tr>
</tbody>
</table></div>
</div>
</section>

<section class="block alt" id="caso" aria-labelledby="t-caso">
<div class="wrap">
<div class="head">
<p class="eyebrow">Demonstração executiva de capacidade</p>
<h2 id="t-caso">Jatobá Varejo: um programa de vulnerabilidades que o conselho consegue cobrar</h2>
<span class="scenario-tag">Cenário fictício documentado na Academy — Caso E. Não é experiência em empresa real.</span>
<p>Uma rede varejista foi invadida por um equipamento de VPN de um centro de distribuição que não constava do inventário, com uma falha que estava no catálogo de exploração conhecida havia três semanas. A contenção levou seis horas. O conselho perguntou por que a falha não tinha sido corrigida, e ninguém conseguiu responder com números.</p>
</div>
<div class="facts">
<div class="fact"><span class="n">140</span><span class="l">lojas, com PDVs no escopo do PCI DSS, mais 3 centros de distribuição e um marketplace adquirido</span></div>
<div class="fact"><span class="n">37</span><span class="l">serviços expostos à internet fora do inventário, 9 deles do marketplace</span></div>
<div class="fact"><span class="n">9%</span><span class="l">dos prazos de correção cumpridos, com 7.800 falhas classificadas como "críticas"</span></div>
<div class="fact"><span class="n">R$ 2,4 mi</span><span class="l">de orçamento para 12 meses, com duas vagas — valor ilustrativo do cenário</span></div>
</div>
<div class="grid2">
<div class="panel"><h3>Processos críticos afetados</h3><ul>
<li><strong>Vendas nas lojas:</strong> PDVs e servidor de loja; manutenção só das 23h às 6h, link de 20 Mbps compartilhado com o PDV.</li>
<li><strong>E-commerce:</strong> na AWS, no escopo do PCI DSS.</li>
<li><strong>Expedição:</strong> WMS e esteiras dos centros, atualizados só pelo fornecedor, por VPN própria.</li>
<li><strong>Marketplace Prumo:</strong> no Google Cloud, sem verificação, independente até o mês 9.</li>
</ul></div>
<div class="panel"><h3>Restrições que o desenho respeita</h3><ul>
<li>Orçamento de R$ 2,4 milhões em 12 meses, incluindo duas vagas.</li>
<li>30 lojas com servidor sem suporte, com troca prevista para 18 meses.</li>
<li>Contrato do fornecedor dos centros renova no mês 7.</li>
<li>Uma pessoa dedicada a vulnerabilidades, em meio período.</li>
<li>Dados de cartão sob PCI DSS e dados pessoais sob a LGPD.</li>
</ul></div>
</div>
<h3 class="sub">Riscos prioritários, em linguagem de negócio</h3>
<div class="tbl" tabindex="0" role="region" aria-label="Tabela com rolagem horizontal"><table class="t">
<thead><tr><th scope="col">Risco</th><th scope="col">Probabilidade</th><th scope="col">Impacto</th></tr></thead>
<tbody>
<tr><td>Nova invasão por serviço exposto que a empresa não sabe que tem</td><td><span class="lvl lvl-h">Alta</span></td><td><span class="lvl lvl-h">Alto</span></td></tr>
<tr><td>Ransomware nas lojas ou nos centros, paralisando vendas e expedição</td><td><span class="lvl lvl-m">Média</span></td><td><span class="lvl lvl-h">Alto</span></td></tr>
<tr><td>Vazamento de dados de cartão a partir do PDV ou do e-commerce, com consequências contratuais com bandeiras e adquirente</td><td><span class="lvl lvl-m">Média</span></td><td><span class="lvl lvl-h">Alto</span></td></tr>
<tr><td>O conselho não consegue saber se a empresa está exposta nem cobrar quem responde</td><td><span class="lvl lvl-h">Alta</span></td><td><span class="lvl lvl-m">Médio</span></td></tr>
<tr><td>Correção emergencial em horário comercial derrubando o PDV</td><td><span class="lvl lvl-m">Média</span></td><td><span class="lvl lvl-m">Médio</span></td></tr>
</tbody></table></div>
<h3 class="sub">Alternativas avaliadas e decisões</h3>
<p class="muted small">Matrizes ponderadas com notas de 1 a 3. A opção vencedora e o motivo estão em cada ADR, com as consequências negativas.</p>
<div class="grid3">
<div class="decision"><h3>Modelo de operação</h3><p class="w">Pesos: responsabilização 3, visão única 3, esforço 2, custo 1</p>
<div class="opt"><span>A — Segurança opera tudo</span><span>16</span><div class="bar"><span style="width:66.7%"></span></div></div>
<div class="opt win"><span>B — Programa central, donos por domínio</span><span>24</span><div class="bar"><span style="width:100%"></span></div></div>
<div class="opt"><span>C — Cada área com sua ferramenta</span><span>17</span><div class="bar"><span style="width:70.8%"></span></div></div>
<p class="why">A falha chega a quem consegue corrigi-la; a segurança mantém a visão única.</p></div>
<div class="decision"><h3>Priorização</h3><p class="w">Pesos: risco real 3, explicação 2, carga cumprível 2, manutenção 1</p>
<div class="opt"><span>A — CVSS base ≥ 9,5 em 30 dias</span><span>14</span><div class="bar"><span style="width:60.9%"></span></div></div>
<div class="opt win"><span>B — Modelo com KEV, EPSS, exposição, criticidade e PCI</span><span>23</span><div class="bar"><span style="width:100%"></span></div></div>
<div class="opt"><span>C — Árvore SSVC sem adaptação</span><span>17</span><div class="bar"><span style="width:73.9%"></span></div></div>
<p class="why">Exploração confirmada em ativo exposto vem antes de qualquer nota base.</p></div>
<div class="decision"><h3>Cobertura das lojas</h3><p class="w">Pesos: profundidade 3, impacto na loja 2, custo 2, terceiros 1</p>
<div class="opt"><span>A — Varredura autenticada pelos links</span><span>17</span><div class="bar"><span style="width:81%"></span></div></div>
<div class="opt win"><span>B — Agente leve, coleta na janela noturna</span><span>21</span><div class="bar"><span style="width:100%"></span></div></div>
<div class="opt"><span>C — Fornecedor do PDV relata, sob contrato</span><span>15</span><div class="bar"><span style="width:71.4%"></span></div></div>
<p class="why">Profundidade sem disputar o link do PDV no horário de venda.</p></div>
</div>
<h3 class="sub">Implementação em ondas, com critério de saída</h3>
<div class="waves">
<div class="wave"><span class="when">Meses 1 a 3</span><h3>O que explica o incidente</h3><ul><li>Descoberta externa semanal; 37 serviços com dono, correção ou desligamento</li><li>VPN dos centros corrigida ou bloqueada, com verificação de comprometimento</li><li>Priorização com KEV diário; 410 exceções revistas</li></ul><p class="exit"><strong>Sai quando:</strong> nenhum serviço exposto sem dono por mais de 7 dias.</p></div>
<div class="wave"><span class="when">Meses 3 a 7</span><h3>Cobertura e donos</h3><ul><li>Plataforma única com fechamento só por validação</li><li>Varredura autenticada no datacenter; postura nas três nuvens</li><li>Agente em 10 lojas piloto, depois nas 140; prazos no contrato do fornecedor</li></ul><p class="exit"><strong>Sai quando:</strong> 140 lojas reportando e contrato assinado com prazos por categoria.</p></div>
<div class="wave"><span class="when">Meses 6 a 12</span><h3>Centros, marketplace e medição</h3><ul><li>Monitoração passiva nos centros; acesso do fornecedor sob demanda</li><li>Marketplace nas filas da Jatobá no mês 9</li><li>Primeiro relatório trimestral; purple team nas técnicas de entrada pela borda</li></ul><p class="exit"><strong>Sai quando:</strong> relatório aprovado e técnica testada detectada.</p></div>
</div>
<div class="grid2" style="margin-top:2.6rem">
<div><h3 class="sub" style="margin-top:0">Prioridade do orçamento no ano 1</h3>
<div class="budget" role="list" aria-label="Orçamento ilustrativo do ano 1">
<div class="brow" role="listitem"><span>Duas vagas aprovadas</span><span class="track"><span style="width:100%"></span></span><span class="v">R$ 600 mil</span></div>
<div class="brow" role="listitem"><span>Plataforma e integrações</span><span class="track"><span style="width:86.7%"></span></span><span class="v">R$ 520 mil</span></div>
<div class="brow" role="listitem"><span>Agente das lojas e licenças</span><span class="track"><span style="width:68.3%"></span></span><span class="v">R$ 410 mil</span></div>
<div class="brow" role="listitem"><span>Monitoração passiva nos centros</span><span class="track"><span style="width:58.3%"></span></span><span class="v">R$ 350 mil</span></div>
<div class="brow" role="listitem"><span>Integração e reconciliação do inventário</span><span class="track"><span style="width:40%"></span></span><span class="v">R$ 240 mil</span></div>
<div class="brow" role="listitem"><span>Descoberta da superfície externa</span><span class="track"><span style="width:30%"></span></span><span class="v">R$ 180 mil</span></div>
<div class="brow" role="listitem"><span>Reserva</span><span class="track"><span style="width:16.7%"></span></span><span class="v">R$ 100 mil</span></div>
</div>
<p class="small muted" style="margin-top:.8rem">Total de R$ 2,4 milhões. A partir do ano 2, cerca de <strong>R$ 1,8 milhão por ano</strong> para manter o que foi montado — informado ao conselho antes da aprovação. Valores fictícios do cenário.</p></div>
<div><h3 class="sub" style="margin-top:0">Trade-offs e riscos residuais, com dono</h3>
<div class="tbl" tabindex="0" role="region" aria-label="Tabela com rolagem horizontal"><table class="t">
<thead><tr><th scope="col">Risco residual</th><th scope="col">Dono</th></tr></thead>
<tbody>
<tr><td>30 servidores de loja sem suporte até a troca; escopo PCI a confirmar com o avaliador</td><td>Gerente de lojas</td></tr>
<tr><td>Correção nos centros depende do fornecedor</td><td>Diretor de logística</td></tr>
<tr><td>Marketplace fora das filas até o mês 9</td><td>Diretor de tecnologia</td></tr>
<tr><td>Limiar do EPSS ainda sem dados próprios</td><td>Dono do programa</td></tr>
<tr><td>Equipe pequena para a engenharia da plataforma</td><td>CISO</td></tr>
</tbody></table></div>
<p class="small muted" style="margin-top:.8rem">O que a solução faz pior: as lojas ficam sem verificação até o fim do piloto, e o risco de cartão depende de o agente funcionar no sistema embarcado dos PDVs.</p></div>
</div>
<h3 class="sub">Responsáveis e critérios de aceite (amostra de 14 requisitos)</h3>
<div class="tbl" tabindex="0" role="region" aria-label="Tabela com rolagem horizontal"><table class="t">
<thead><tr><th scope="col">Requisito</th><th scope="col">Dono</th><th scope="col">Como se prova</th></tr></thead>
<tbody>
<tr><td>Falha do KEV em ativo exposto identificada em até 24 h da inclusão no catálogo</td><td>Dono do programa</td><td>Inclusão simulada de um CVE presente no ambiente; tempo até o achado</td></tr>
<tr><td>Cada achado encaminhado ao dono da correção pelo tipo e pelo inventário</td><td>Dono do programa</td><td>Amostra de 50 achados com dono coerente com o tipo</td></tr>
<tr><td>Exceção com dono do risco na alçada, compensação validada e validade até o prazo da categoria</td><td>CISO</td><td>100% das exceções completas; reabertura simulada</td></tr>
<tr><td>Achado só fecha por verificação válida, posterior à correção</td><td>Operação da plataforma</td><td>Agente parado numa loja de teste não fecha achado</td></tr>
</tbody></table></div>
<div class="grid2" style="margin-top:2rem">
<div class="panel"><h3>Resultado esperado</h3><p>Nenhuma falha explorada além do prazo nos ambientes já verificados, e um relatório trimestral que diz o que ainda não é visto. <strong>É o resultado esperado do desenho, e não um resultado medido:</strong> o cenário é de estudo.</p></div>
<div class="panel"><h3>Decisões pedidas ao conselho</h3><ul><li>Aprovar o custo recorrente a partir do ano 2</li><li>Aprovar as alçadas de exceção por categoria</li><li>Aceitar os riscos residuais com os donos indicados</li><li>Apoiar a renegociação do contrato dos centros no mês 7</li></ul></div>
</div>
</div>
</section>

<section class="block" id="contextos" aria-labelledby="t-ctx">
<div class="wrap">
<div class="head">
<p class="eyebrow">Atuação transversal</p>
<h2 id="t-ctx">O mesmo raciocínio, em quatro setores</h2>
<p>Muda o negócio, mudam o risco e a restrição. O método é o mesmo: impacto, decisão, o que se perde e a evidência que prova o controle. Todos os cenários são fictícios e estão documentados na Academy.</p>
</div>
<div class="ctx">
<article class="case"><span class="sector">Pagamentos e serviços financeiros</span><h3>Aurora Pagamentos</h3><dl>
<dt>Impacto no negócio</dt><dd>Um lojista via as transações de outro por uma API de 40 endpoints mantida por doze times.</dd>
<dt>Decisão arquitetural</dt><dd>Autorização de objeto no próprio serviço, com biblioteca comum e teste de acesso cruzado obrigatório no pipeline. Até ela existir, nenhum objeto sem vínculo demonstrado com o lojista é liberado.</dd>
<dt>Trade-off</dt><dd>Regras no gateway entrariam mais rápido, mas não alcançam listagens nem chamadas entre serviços; a escolha depende de cada serviço usar a biblioteca.</dd>
<dt>Evidência esperada</dt><dd>Token do lojista 2 com o objeto do lojista 1 negado na leitura, alteração, listagem e entre serviços; se passar, a liberação é bloqueada.</dd>
</dl><a class="more" href="https://andrewsferreira.github.io/security-architecture-academy/modules/12-application-security/03-api-security-architecture/">Aula e resolução completas</a></article>
<article class="case"><span class="sector">Seguros</span><h3>Vértice Seguros</h3><dl>
<dt>Impacto no negócio</dt><dd>Compra de uma insurtech com outro provedor de identidade, 1,4 milhão de apólices e contratos de resseguro que exigem evidência anual de controles em todos os ambientes.</dd>
<dt>Decisão arquitetural</dt><dd>Provedor de identidade único para três ambientes e API de consulta com mTLS no lugar das integrações por arquivo com credencial fixa.</dd>
<dt>Trade-off</dt><dd>O plano de identidade concentra o risco de todos os ambientes; o aplicativo de sinistros passa a depender do legado e da conexão híbrida.</dd>
<dt>Evidência esperada</dt><dd>Cada consulta registrada com a identidade de quem consultou; matriz de requisitos com dono, mecanismo e teste por ambiente para a auditoria.</dd>
</dl><a class="more" href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-c-vertice/">Caso C, solução e ADRs</a></article>
<article class="case"><span class="sector">Educação</span><h3>Ipê Educação</h3><dl>
<dt>Impacto no negócio</dt><dd>85 mil alunos, saída do colocation em 12 meses e semana de provas em que mais de 2 horas fora do ar obrigam a remarcar provas. Um piloto expôs documentos de alunos.</dd>
<dt>Decisão arquitetural</dt><dd>Landing zone com guardrails antes da migração e pipeline com federação OIDC, sem credencial de longa duração.</dd>
<dt>Trade-off</dt><dd>A segurança passa a depender da proteção dos ramos no repositório; a recuperação regional em 8 horas excede a tolerância da semana de provas e fica como residual com dono.</dd>
<dt>Evidência esperada</dt><dd>Cada execução do pipeline registrada com a sessão do papel; a política que nega criar chaves de acesso vale sem exceção.</dd>
</dl><a class="more" href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-b-ipe/">Caso B, solução e ADRs</a></article>
<article class="case"><span class="sector">Varejo</span><h3>Jatobá Varejo</h3><dl>
<dt>Impacto no negócio</dt><dd>Invasão por um ativo fora do inventário; 140 lojas, centros operados por fornecedor e um marketplace adquirido sem verificação.</dd>
<dt>Decisão arquitetural</dt><dd>Programa central com donos da correção por domínio e prioridade por exploração, exposição e criticidade.</dd>
<dt>Trade-off</dt><dd>As lojas ficam sem verificação até o fim do piloto; a correção nos centros continua a depender do fornecedor.</dd>
<dt>Evidência esperada</dt><dd>Falha explorada identificada em 24 horas e nenhum serviço exposto sem dono por mais de 7 dias.</dd>
</dl><a class="more" href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-e-jatoba/">Caso E, solução e ADRs</a></article>
</div>
</div>
</section>

<section class="block alt" id="gestao" aria-labelledby="t-gestao">
<div class="wrap">
<div class="head">
<p class="eyebrow">Visão de gestão executiva</p>
<h2 id="t-gestao">Como a liderança acompanha a segurança</h2>
<p>Poucos números, cada um com fórmula, fonte, dono e a decisão que muda quando ele piora. Indicador de risco não é indicador de esforço, e meta não é resultado.</p>
</div>
<div class="legend">
<div><span class="tag tag-kri">KRI</span><p>Indicador de risco: diz quanto da exposição ainda está aberta.</p></div>
<div><span class="tag tag-kpi">KPI</span><p>Indicador de desempenho: diz se o processo está funcionando.</p></div>
<div><span class="tag tag-meta">Meta</span><p>O valor que se quer alcançar, com prazo e condição.</p></div>
<div><span class="tag tag-res">Resultado medido</span><p>O valor observado. Aqui, nenhum: o cenário é de estudo.</p></div>
</div>
<div class="tbl" tabindex="0" role="region" aria-label="Tabela com rolagem horizontal"><table class="t">
<thead><tr><th scope="col">Indicador</th><th scope="col">Tipo</th><th scope="col">Fórmula</th><th scope="col">Meta</th><th scope="col">Resultado medido</th></tr></thead>
<tbody>
<tr><td>Falhas do KEV em ativos expostos além do prazo</td><td><span class="tag tag-kri">KRI</span></td><td>Contagem e idade da mais antiga, nos ambientes já cobertos, com a lista dos que ainda não são vistos</td><td>Zero em cada ambiente, a partir da onda que o cobre</td><td class="nm">Não medido</td></tr>
<tr><td>Serviços expostos sem dono</td><td><span class="tag tag-kri">KRI</span></td><td>Contagem</td><td>Zero por mais de 7 dias</td><td class="nm">Não medido</td></tr>
<tr><td>Cobertura por ambiente</td><td><span class="tag tag-kri">KRI</span></td><td>Ativos verificados ÷ total das fontes independentes</td><td>Alvo por ambiente no mês 12</td><td class="nm">Não medido</td></tr>
<tr><td>Exceções vencidas ou sem compensação</td><td><span class="tag tag-kri">KRI</span></td><td>Contagem, por diretor</td><td>Zero</td><td class="nm">Não medido</td></tr>
<tr><td>Tempo até identificar exposição a uma nova falha do KEV</td><td><span class="tag tag-kri">KRI</span></td><td>Horas entre a inclusão e o achado</td><td>Até 24 horas</td><td class="nm">Não medido</td></tr>
<tr><td>Achados corrigidos no prazo</td><td><span class="tag tag-kpi">KPI</span></td><td>Corrigidos e validados no prazo ÷ achados com prazo encerrado, por categoria</td><td>90% nas categorias mais urgentes</td><td class="nm">Não medido</td></tr>
<tr><td>Tempo mediano de correção</td><td><span class="tag tag-kpi">KPI</span></td><td>Mediana da abertura à validação, por categoria</td><td>Dentro do prazo-teto</td><td class="nm">Não medido</td></tr>
</tbody></table></div>
<div class="principle"><p>Um ambiente sem cobertura não pode ser apresentado como um ambiente sem risco. Ele aparece no relatório como <strong>não medido</strong>, e nunca como zero.</p><span class="src">No mês 3 do plano, um zero vale para a superfície externa; as lojas, as nuvens e o interior do datacenter e dos centros ainda estão listados como cegos.</span></div>
<div class="gov">
<div><h3>Criticidade e exposição</h3><p>Inventário reconciliado de fontes independentes, com dono, criticidade e exposição por ativo.</p></div>
<div><h3>Riscos materiais e donos</h3><p>Cinco riscos em linguagem de negócio, cada residual com dono e data de revisão.</p></div>
<div><h3>Evolução da cobertura</h3><p>Cobertura por ambiente, com denominador que não vem da ferramenta que verifica.</p></div>
<div><h3>Prazos por risco</h3><p>Categoria e prazo decididos por exploração, exposição e criticidade, com escalonamento no vencimento.</p></div>
<div><h3>Exceções e residuais</h3><p>Alçada por categoria, compensação validada e validade que não passa do prazo.</p></div>
<div><h3>Priorização orçamentária</h3><p>Primeiro o que explica o incidente; custo recorrente informado antes da aprovação.</p></div>
<div><h3>Efetividade dos controles</h3><p>Achado só fecha com verificação válida; o programa é testado por purple team.</p></div>
<div><h3>Resposta a incidentes</h3><p>Falha com indício de comprometimento sai do fluxo de correção e vai para a resposta a incidentes.</p></div>
<div><h3>Roadmap de evolução</h3><p>Três ondas com critério de saída e o que cada uma ainda não enxerga.</p></div>
</div>
</div>
</section>

<section class="block" id="evidencias" aria-labelledby="t-ev">
<div class="wrap">
<div class="head">
<p class="eyebrow">Evidências</p>
<h2 id="t-ev">Os materiais completos</h2>
<p>A profundidade está nos documentos publicados na Security Architecture Academy: enunciados, soluções de referência, ADRs com consequências negativas e modelos com exemplo preenchido.</p>
</div>
<div class="ev">
<div><h3>Estudos de caso</h3><ul>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-e-jatoba/">Caso E — Jatobá Varejo</a><span>Programa corporativo de gestão de vulnerabilidades</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-c-vertice/">Caso C — Vértice Seguros</a><span>Arquitetura híbrida com Azure e AWS após aquisição</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-b-ipe/">Caso B — Ipê Educação</a><span>Migração para a AWS</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-a-meridiana/">Caso A — Meridiana Distribuidora</a><span>Datacenter tradicional, seguro cibernético e ransomware</span></li>
</ul></div>
<div><h3>Decisões registradas (ADRs)</h3><ul>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-e-jatoba/adr-001-operating-model/">Programa central com donos por domínio</a><span>Jatobá, ADR-001</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-e-jatoba/adr-002-prioritization/">Modelo de decisão para a priorização</a><span>Jatobá, ADR-002</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-e-jatoba/adr-003-store-coverage/">Agente leve para a cobertura das lojas</a><span>Jatobá, ADR-003</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-c-vertice/adr-003-legacy-integration/">API de consulta com mTLS para o legado</a><span>Vértice, ADR-003</span></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/case-studies/case-b-ipe/adr-002-pipeline-identity/">Pipeline com federação OIDC</a><span>Ipê, ADR-002</span></li>
</ul></div>
<div><h3>Modelos de arquitetura</h3><ul>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/security-architecture-assessment/">Security Architecture Assessment</a></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/hybrid-security-architecture-blueprint/">Hybrid Security Architecture Blueprint</a></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/vulnerability-management-program/">Vulnerability Management Program</a></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/security-maturity-assessment/">Security Maturity Assessment</a></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/architecture-decision-record/">Architecture Decision Record</a> · <a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/risk-register/">Risk Register</a> · <a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/threat-model/">Threat Model</a></li>
<li><a href="https://andrewsferreira.github.io/security-architecture-academy/artifacts/">Todos os modelos</a><span>10 publicados, com orientação e exemplo preenchido</span></li>
</ul></div>
</div>
</div>
</section>
