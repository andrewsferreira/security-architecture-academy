---
title: Frameworks oficiais
description: Normas, frameworks e white papers oficiais de NIST, SABSA, The Open Group, ISO, CIS, OWASP, CISA e MITRE, com versão conferida e localização dos conceitos.
---

# Frameworks oficiais

Fontes institucionais por categoria. **Localizado** indica que a seção foi identificada no sumário oficial; **Lido**, que o texto foi efetivamente consultado.

<!-- frameworks:start -->

## Security Engineering

### SP 800-125 — Guide to Security for Full Virtualization Technologies

`NIST-SP800-125` · NIST · Final (28/01/2011); partes 800-125A Rev. 1 e 800-125B · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/125/final)

Página oficial conferida. Documento de 2011 — útil para conceitos de isolamento por hipervisor; não reflete tecnologias recentes.

Módulos: M00, M08 · Leitura: Consulta (prioridade 3).

### SP 800-160 Vol. 1 Rev. 1 — Engineering Trustworthy Secure Systems

`NIST-SP800-160-V1R1` · NIST · Rev. 1, final (16/11/2022) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final)

**Conceitos:** Systems security engineering; Trustworthiness; Security requirements; Architecture definition; Verification and validation; Assurance.

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| §3.2 (p. 13) | The Concept of an Adequately Secure System (stakeholder needs, minimum tolerable levels, ASARP, evidence-based determination) | M01, M02 | **Lido** |
| §3.8 (p. 27) | System Security Viewpoints (system function, security function, life cycle assets) | M00, M04 | **Lido** |
| Cap. 2 (p. 10) | Trust and Trustworthiness (confiança como crença; confiabilidade como capacidade demonstrada por evidência) | M01, M02 | **Lido** |
| Cap. 2 (p. 7) | Systems Engineering Overview (inclui Trust and Trustworthiness, p. 10) | M02, M04 | Localizado |
| Cap. 3 (p. 12) | System Security Concepts (Adequately Secure System; Assets; Loss; Protection Needs; System Security Viewpoints) | M01, M02 | Localizado |
| Cap. 4 (p. 32) | Systems Security Engineering Framework (Problem, Solution e Trustworthiness Contexts) | M02 | Localizado |
| Apêndice C (p. 64) | Security Policy and Requirements (C.3 Distinguishing Requirements, Policy, and Mechanisms, p. 68) | M02 | Localizado |
| Apêndice D (p. 70) | Trustworthy Secure Design (D.3 Security Design Order of Precedence, p. 74) | M02, M04 | Localizado |
| Apêndice E (p. 82) | Principles for Trustworthy Secure Design (E.1–E.30, inclui E.9 Defense In Depth, E.16 Least Privilege, E.19 Mediated Access, E.20 Minimal Trusted Elements) | M01, M02, M04 | Localizado |
| Apêndice F (p. 102) | Trustworthiness and Assurance | M02 | Localizado |
| Apêndice H (p. 115) | Technical Processes (H.1 Business or Mission Analysis; H.2 Stakeholder Needs and Requirements Definition; H.3 System Requirements Definition; H.4 System Architecture Definition; H.9 Verification; H.11 Validation) | M02, M04 | Localizado |
| Apêndice I (p. 149) | Technical Management Processes (I.3 Decision Management, p. 153; I.4 Risk Management, p. 154) | M02, M03 | Localizado |

Página oficial conferida: final de 16/11/2022, substitui a versão de 21/03/2018; sem Rev. 2 mencionada. Sumário do PDF conferido (capítulos, apêndices C–L e páginas impressas); conteúdo das seções ainda não lido. Em 2026-10-23 foram lidos no PDF o §3.2, o §3.8 e a seção Trust and Trustworthiness do Cap. 2; os apêndices (C–L) não são extraídos pela ferramenta de leitura e permanecem localizados apenas pelo sumário.

Módulos: M00, M01, M02, M04 · Leitura: Essencial (prioridade 1).

### RFC 1918 — Address Allocation for Private Internets (BCP 5)

`RFC-1918` · IETF · Fevereiro de 1996; atualizado pelo RFC 6761 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.rfc-editor.org/info/rfc1918)

Página do RFC Editor conferida: BCP 5; obsoleta os RFCs 1597 e 1627.

Módulos: M00, M05, M11 · Leitura: Consulta (prioridade 3).

### RFC 2104 — HMAC: Keyed-Hashing for Message Authentication

`RFC-2104` · IETF · Fevereiro de 1997; Informational; atualizado pelo RFC 6151 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc2104)

Página lida em 2026-10-23 (título, autores, data, status, resumo). Usado no LAB-01.

Módulos: M01 · Leitura: Consulta (prioridade 3).

### RFC 7914 — The scrypt Password-Based Key Derivation Function

`RFC-7914` · IETF · Agosto de 2016; Informational · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc7914)

Página lida em 2026-10-23 (título, autores, data, status, resumo). Usado no LAB-01.

Módulos: M01 · Leitura: Consulta (prioridade 3).

### RFC 8996 — Deprecating TLS 1.0 and TLS 1.1 (BCP 195)

`RFC-8996` · IETF · Março de 2021 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc8996.html)

RFC lida em 2026-10-23: TLS 1.0 e 1.1 não devem ser usados; razões incluem dependência de SHA-1 e cifras legadas. Autores registrados por conhecimento prévio. Reconferido em 2026-10-29: o resumo diz que perfis de governo e indústria exigem evitar as versões antigas; o MUST NOT está nas Sec. 4 (TLS 1.0) e 5 (TLS 1.1); a Sec. 1 lista cifras obrigatórias indesejáveis, ausência de AEAD, integridade do handshake e autenticação dependentes de SHA-1, risco de configuração com quatro versões e fim do suporte em biblioteca. BCP 195; atualiza a RFC 7525.

Módulos: M01, M08 · Leitura: Consulta (prioridade 3).

### RFC 9846 — The Transport Layer Security (TLS) Protocol Version 1.3

`RFC-9846` · IETF · Julho de 2026 — obsoleta o RFC 8446 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-27 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc9846.html)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| §1.2 | Relationship to RFC 8446 — resumo das mudanças em relação ao RFC 8446 | M01 | **Lido** |
| §1.3 | Major Differences from TLS 1.2 — todas as mensagens do handshake depois do ServerHello são cifradas | M05 | **Lido** |
| §2 | Protocol Overview — autenticação do servidor e, opcionalmente, do cliente; CertificateVerify como assinatura de todo o handshake | M01 | **Lido** |
| §2.2 | Resumption and Pre-Shared Key (PSK) — PSK sozinha perde a forward secrecy para os dados da aplicação | M01 | **Lido** |
| §2.3 | 0-RTT Data — sem garantia de forward secrecy e sem proteção contra replay entre conexões | M01 | **Lido** |
| §4.3.9 | Pre-Shared Key Exchange Modes | M01 | Localizado |

Página conferida: julho de 2026, Standards Track; obsoleta os RFCs 8446, 5246, 5077, 6961, 7627 e 8422. Segundo a seção 1.2, é uma atualização menor que mantém o número de versão e a compatibilidade, endurece alguns requisitos e esclarece o texto. O RFC 8446 deixa de ser a referência vigente. Em 2026-10-27 foram lidas as seções 2, 2.2 e 2.3 (modos de troca de chaves, forward secrecy e 0-RTT); a §4.3.9 foi localizada apenas pelo sumário. Em 2026-10-29: sumário da Seção 1 conferido (§1.2 Relationship to RFC 8446; §1.3 Major Differences from TLS 1.2) e lida, na §1.3, a frase 'All handshake messages after the ServerHello are now encrypted' (usada no Módulo 5 — Aula 02).

Módulos: M00, M01, M05, M08, M11, M12, M13 · Leitura: Consulta (prioridade 2).

### The Protection of Information in Computer Systems

`SALTZER-SCHROEDER-1975` · Proceedings of the IEEE · Vol. 63, n. 9, pp. 1278–1308 · Leitura online gratuita · redistribuição: não verificada · Parcialmente verificada em 2026-11-05 · [abrir fonte oficial](https://web.mit.edu/Saltzer/www/publications/protection/)

**Conceitos:** Economy of mechanism; Fail-safe defaults; Complete mediation; Open design; Separation of privilege; Least privilege; Least common mechanism; Psychological acceptability; Work factor; Compromise recording.

Texto do artigo conferido em 2026-11-05 na versão HTML mantida na página de publicações de J. H. Saltzer (MIT): Seção I.A.3, Design Principles — os oito princípios (economy of mechanism, fail-safe defaults, complete mediation, open design, separation of privilege, least privilege, least common mechanism, psychological acceptability) e os dois princípios que, segundo os autores, se aplicam só imperfeitamente a sistemas computacionais (work factor, compromise recording). Periódico, volume, número e páginas (Proceedings of the IEEE, v. 63, n. 9, pp. 1278–1308, 1975) não aparecem nas páginas abertas; vêm do registro anterior, conferido em fonte secundária. Termos de redistribuição da versão HTML não exibidos.

Módulos: M01, M02 · Leitura: Consulta (prioridade 2).

### NIST SP 800-40 Rev. 4 — Guide to Enterprise Patch Management Planning: Preventive Maintenance for Technology

`NIST-SP800-40-R4` · NIST · Rev. 4, final (abril de 2022) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/40/r4/final)

PDF lido em 2026-11-04. Sec. 2.2, passo 1 — conhecer os ativos e o software e as versões que executam. Sec. 3.3 — quatro cenários de resposta ao risco: correção de rotina, correção de emergência, mitigação de emergência e ativos que não podem ser corrigidos. Sec. 3.4 — "A maintenance group is a set of assets with similar characteristics that generally have the same software maintenance needs"; recomenda grupos de manutenção em vez de tratar ativos como "exceções". Sec. 3.5 — plano de manutenção por grupo e por cenário. Sec. 3.5.4 — alternativas de longo prazo aprovadas e revistas antes por arquitetos de segurança, citando microsegmentação e perímetros definidos por software; reavaliação periódica quanto à redução de risco e ao custo de mitigar, transferir ou aceitar. Sec. 3.5.5 — "Organizations should closely track and monitor all exceptions to maintenance plans"; exceções duradouras podem pedir grupo e plano próprios. Sec. 3.6 e Tabela 1 — exemplos de métricas: porcentagem de ativos corrigidos dentro do prazo do plano, tempo médio e tempo mediano de correção, por importância da vulnerabilidade e do ativo.

Módulos: M14 · Leitura: Essencial (prioridade 1).

### CISA Known Exploited Vulnerabilities Catalog

`CISA-KEV` · CISA · Catálogo mantido continuamente (consultado em 04/11/2026) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)

Página de apresentação do programa KEV (cisa.gov/known-exploited-vulnerabilities) lida em 2026-11-04 (a página do catálogo não abriu na reconferência): a CISA mantém a fonte oficial de vulnerabilidades exploradas e recomenda usá-la como entrada da priorização. Três critérios de inclusão: CVE atribuído; "reliable evidence that the vulnerability has been actively exploited in the wild" — varredura, pesquisa e prova de conceito sozinhas não bastam; ação de correção clara, como atualização do fornecedor. Formatos de download não conferidos nesta leitura. Reconferido em 2026-11-04 (revisão da R5): o terceiro critério é haver 'a clear action for the affected organization to take'; as ações listadas são aplicar atualizações do fornecedor ou 'Remove from agency networks if the impacted product is end-of-life or cannot be updated otherwise'.

Módulos: M14 · Leitura: Essencial (prioridade 1).

### Common Vulnerability Scoring System v4.0 — Specification Document

`FIRST-CVSS-4` · FIRST · v4.0, documento versão 1.2 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.first.org/cvss/v4.0/specification-document)

Especificação lida em 2026-11-04 até cerca de 75% do texto: documento versão 1.2; quatro grupos de métricas (Base, Threat, Environmental, Supplemental); nomenclatura CVSS-B, CVSS-BT, CVSS-BE e CVSS-BTE, que "should be used wherever a numerical CVSS value is displayed or communicated". O trecho final não foi lido na reconferência. Restante da especificação lido em 2026-11-04: Exploit Maturity (Attacked, POC, Unreported, Not Defined, este tratado como Attacked — pior caso); requisitos de segurança CR/IR/AR (Not Defined tratado como High) e métricas base modificadas; métricas suplementares sem impacto na pontuação; escala qualitativa opcional (None 0.0; Low 0.1–3.9; Medium 4.0–6.9; High 7.0–8.9; Critical 9.0–10.0).

Módulos: M14 · Leitura: Essencial (prioridade 1).

### Exploit Prediction Scoring System (EPSS) — How It Works

`FIRST-EPSS` · FIRST · Página consultada em 17/12/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://www.first.org/epss/how-it-works)

Endereço corrigido em 2026-12-17: `/epss/model` responde 404. Página "How It Works" lida na mesma data: probabilidade calibrada de exploração nos próximos 30 dias; as notas são refeitas todos os dias com um modelo fixo, que só é treinado de novo quando o acompanhamento mostra desvio; janela típica de 12 meses de observações; rótulos vindos de telemetria de endpoint, honeypots, IDS/IPS e catálogos de inteligência; a nota é da população, e não do ambiente da organização; falha recém-publicada tem pouco sinal; não é um corte de aprovação. Antes: Página do modelo lida em 2026-11-04: "a daily estimate of the probability of exploitation activity being observed over the next 30 days"; probabilidade, não previsão definitiva; recalculada diariamente para cada CVE publicado; treinada com 12 meses de dados; dados de exploração de parceiros (honeypots, IDS/IPS, detecção em hosts); a versão do modelo não consta da página.

Módulos: M14 · Leitura: Consulta (prioridade 2).

### Exploit Prediction Scoring System (EPSS) — Get the Data

`FIRST-EPSS-DATA` · FIRST · Página consultada em 16/12/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://www.first.org/epss/data)

Página lida em 2026-12-16: cada versão do modelo deslocou as notas na data em que passou a publicar; uma série que cruza essa data mostra mudança de método, não da vulnerabilidade. v4 (v2025.03.14) desde 17/03/2025; v5 (v2026.06.15) desde 15/06/2026. O cabeçalho do arquivo diário traz a versão do modelo.

Módulos: M14 · Leitura: Consulta (prioridade 2).

### Stakeholder-Specific Vulnerability Categorization (SSVC)

`CISA-SSVC` · CISA · Árvore de decisão da CISA (consultada em 04/11/2026) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.cisa.gov/stakeholder-specific-vulnerability-categorization-ssvc)

Página lida em 2026-11-04: pontos de decisão — exploitation status, technical impact, automatable, mission prevalence e public well-being impact; resultados Track (sem ação agora, prazos normais), Track* (características que pedem monitoração mais próxima, prazos normais), Attend (atenção de níveis de supervisão, correção antes dos prazos normais) e Act (atenção de supervisão e liderança, correção o quanto antes).

Módulos: M14 · Leitura: Consulta (prioridade 2).

## Enterprise Security Architecture

### ISO/IEC/IEEE 42010:2022 — Architecture Description (resumo no arc42 Quality Model)

`ARC42-ISO42010-SUMMARY` · arc42 Quality Model · Página online; licença CC BY-SA 4.0 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://quality.arc42.org/standards/iso-42010)

Página lida em 2026-10-23: arquitetura como 'the fundamental concepts or properties of an entity', distinta da descrição de arquitetura. Fonte secundária; o texto da norma (paga) não foi consultado.

Módulos: M02 · Leitura: Consulta (prioridade 3).

### Cloud Adoption Framework for Azure — overview

`AZURE-CAF-OVERVIEW` · Microsoft · Atualizado em 04/09/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/overview)

Página lida em 2026-10-23. Reconferido em 2026-10-29 (rodapé: atualizado em 04/09/2026): sete fases numeradas com a decisão central de cada uma (Strategy, Plan, Ready, Adopt, Govern, Secure, Manage); a página não afirma que as fases são sequenciais nem que as operacionais correm em paralelo.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Strangler Fig

`FOWLER-STRANGLER-FIG` · martinfowler.com · 22/08/2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.martinfowler.com/bliki/StranglerFigApplication.html)

Artigo lido em 2026-10-23: quatro atividades (entender resultados, dividir o problema, entregar as partes, mudar a organização); riscos de substituições completas. Reconferido em 2026-11-04: data (22/08/2024), as quatro atividades atribuídas a Cartwright, Horn e Lewis e a frase sobre substituições completas que fracassam "most of the time".

Módulos: M08, M11 · Leitura: Consulta (prioridade 2).

### ISO/IEC/IEEE 42010:2022 — Software, systems and enterprise — Architecture description

`ISO-42010-2022` · ISO/IEC/IEEE · Edição 2 (novembro de 2022) · Pago · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://committee.iso.org/standard/74393.html)

Edição 2 (2022-11), substitui a de 2011.

Módulos: M00, M02 · Leitura: Consulta (prioridade 3).

### Integrating Risk and Security within a TOGAF Enterprise Architecture

`SABSA-G152` · The Open Group / SABSA Institute · Janeiro de 2016 (Open Group Guide) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

Título, código e data conferidos no catálogo oficial; download direto com hash SHA256. Conteúdo não lido nesta revisão. Termos de redistribuição não verificados — manter cópia apenas em private-research/. Relação com a versão atual do TOGAF Series Guide (TOG-RISK-SECURITY) a confirmar.

Módulos: M02, M03 · Leitura: Aprofundada (prioridade 2).

### Modelling SABSA with ArchiMate

`SABSA-T100` · SABSA Institute · Outubro de 2019; v2.5 de fevereiro de 2026 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

Título, código e data conferidos no catálogo oficial; download direto com hash SHA256. Conteúdo não lido nesta revisão. Termos de redistribuição não verificados — manter cópia apenas em private-research/.

Módulos: — · Leitura: Aprofundada (prioridade 3).

### SABSA White Paper

`SABSA-W100` · SABSA Institute · Publicado em 2009 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

**Conceitos:** Seis camadas e visões (Business, Architect, Designer, Builder, Tradesman, Service Manager); Matriz 6 × 6 com as perguntas What, Why, How, Who, Where, When; Business Attributes Profile; Relação com o framework de Zachman.

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Figure 1 e Table 1 (p. 8–9) | Camadas e visões do modelo SABSA | M02 | **Lido** |
| Table 3 (p. 15–16) | Matriz SABSA 6 × 6 (Assets, Motivation, Process, People, Location, Time) | M02 | **Lido** |
| Business Attributes Profile (p. 18–20) | Engenharia de requisitos com atributos de negócio, taxonomia e métricas | M02 | **Lido** |

Catálogo oficial conferido. Texto lido em 2026-10-23 numa cópia hospedada no SlideShare (© 1995–2009 SABSA Limited), pois o link direto do catálogo não é exposto ao ambiente de verificação: camadas e visões (Table 1, p. 9), matriz (Table 3, p. 16), Business Attributes Profile (pp. 19–20) e relação com Zachman (p. 8). Recomendável confirmar no PDF baixado do catálogo oficial.

Módulos: M02, M03, M04 · Leitura: Aprofundada (prioridade 2).

### White Paper W101 — Architecting a Secure Digital World

`SABSA-W101` · SABSA Institute · Agosto de 2018 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-w101-architecting-a-secure-digital-world/)

**Conceitos:** Business-driven security architecture; Business attributes; SABSA layers.

Listado no catálogo oficial com link de download direto e hash SHA256; nenhum formulário visível na página do catálogo em 2026-10-23. A página do W101 o descreve como introdução ao SABSA para iniciantes, com visão geral e benefícios; acesso inicialmente restrito a membros, hoje listado no catálogo.

Módulos: M02 · Leitura: Essencial (prioridade 1).

### SABSA Risk Management Part One – The Meaning of Risk

`SABSA-W102` · SABSA Institute · Outubro de 2018 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

Título, código e data conferidos no catálogo oficial; download direto com hash SHA256. Conteúdo não lido nesta revisão. Termos de redistribuição não verificados — manter cópia apenas em private-research/.

Módulos: M03 · Leitura: Aprofundada (prioridade 2).

### SABSA Responsibility Assignment Modelling

`SABSA-W103` · SABSA Institute · Junho de 2023 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

Título, código e data conferidos no catálogo oficial; download direto com hash SHA256. Conteúdo não lido nesta revisão. Termos de redistribuição não verificados — manter cópia apenas em private-research/.

Módulos: M03 · Leitura: Aprofundada (prioridade 3).

### SABSA Enterprise Security Architecture Principles

`SABSA-W105` · SABSA Institute · Janeiro de 2026 · Restrito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

**Conceitos:** Framework Principles, Advantages and Benefits (PAB).

Catálogo oficial lista o documento (janeiro de 2026). A página do W105 (<https://sabsa.org/w105-sabsa-enterprise-security-architecture-principles/>) informa que ele está inicialmente disponível apenas para membros do instituto antes da liberação pública, e descreve o framework PAB — ligar direcionadores de negócio a princípios, e princípios a vantagens e benefícios mensuráveis. Conteúdo não lido.

Módulos: M02 · Leitura: Essencial (prioridade 1).

### SABSA–TOGAF Integration White Paper

`SABSA-W117` · The Open Group / SABSA Institute · Outubro de 2011 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

Título, código e data conferidos no catálogo oficial; download direto com hash SHA256. Conteúdo não lido nesta revisão. Termos de redistribuição não verificados — manter cópia apenas em private-research/. Provavelmente corresponde ao white paper anunciado pela The Open Group em 07/11/2011 (TOG-SABSA-2011) — relação a confirmar.

Módulos: M02 · Leitura: Aprofundada (prioridade 2).

### TOGAF Series Guide: Integrating Risk and Security within a TOGAF Enterprise Architecture

`TOG-RISK-SECURITY` · The Open Group · Página viva — data de atualização não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://pubs.opengroup.org/togaf-standard/integrating-risk-and-security/index.html)

Introdução conferida; número e data do documento não visíveis na página.

Módulos: M02, M03 · Leitura: Consulta (prioridade 3).

### TOGAF Standard, 10th Edition (anúncio oficial)

`TOG-TOGAF-10` · The Open Group · 10ª edição (lançada em 25/04/2022) · Não confirmado · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.opengroup.org/open-group-announces-launch-togaf-standard-10th-edition)

Lançado em 25/04/2022.

Módulos: M02 · Leitura: Consulta (prioridade 3).

### TOGAF — Architecture Principles (documentação online da série TOGAF 9)

`TOG-TOGAF9-PRINCIPLES` · The Open Group · Documentação online da série TOGAF 9; versão exata não indicada na página · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://pubs.opengroup.org/architecture/togaf9-doc/arch/chap20.html)

Página lida em 2026-10-23: componentes Name, Statement, Rationale e Implications; critérios de um bom conjunto — compreensível, robusto, completo, consistente e estável. O capítulo equivalente da 10ª edição não foi consultado.

Módulos: M02 · Leitura: Consulta (prioridade 3).

## Zero Trust

### Zero Trust Maturity Model, Version 2.0

`CISA-ZTMM-2` · CISA · 2.0 (abril de 2023) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://www.cisa.gov/zero-trust-maturity-model)

**Conceitos:** Cinco pilares: Identity, Devices, Networks, Applications and Workloads, Data; Capacidades transversais: Visibility and Analytics, Automation and Orchestration, Governance; Estágios: Traditional, Initial, Advanced, Optimal.

Página e PDF oficiais lidos em 2026-12-17: versão 2.0, abril de 2023; cinco pilares, três capacidades transversais e quatro estágios; pilar de dados na Sec. 5.5 e na Tabela 6 (p. 26 a 28). Antes: Página da CISA aberta, mas sem versão e data visíveis no trecho; pilares, capacidades e data (abril de 2023) confirmados por fonte secundária da Microsoft (learn.microsoft.com, cisa-zero-trust-maturity-model-intro). O PDF oficial não pôde ser aberto pela ferramenta (erro do site). Funções por pilar e descrições de estágios para Identity/Authentication e Networks/Network Segmentation conferidas em reprodução da Thales (ebook) e definição de estágios e capacidades transversais no Microsoft Learn (cisa-zero-trust-maturity-model-intro). Em 2026-10-29: nova tentativa de abrir o PDF oficial (cisa.gov/sites/default/files/2023-04/zero_trust_maturity_model_v2_508.pdf) falhou na ferramenta (erro do site); alerta da CISA confirma que a versão 2 substitui a de setembro de 2021 e cita cinco pilares; Microsoft Learn (atualizado em 2026-05-31) reconferido: cinco pilares, três capacidades transversais e definições dos quatro estágios. Continua Partially Verified. Em 2026-11-04: nova tentativa de abrir o PDF oficial falhou (erro do site). Continua Partially Verified; a aula declara a limitação.

Módulos: M05, M07, M13 · Leitura: Consulta (prioridade 3).

### SP 1800-35 — Implementing a Zero Trust Architecture

`NIST-SP1800-35` · NIST National Cybersecurity Center of Excellence (NCCoE) · Final (10/06/2025) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://pages.nist.gov/zero-trust-architecture/)

Notícia oficial do CSRC conferida em 2026-10-23: final de 10/06/2025, 19 implementações de exemplo com 24 fornecedores; o documento mapeia as capacidades ao CSF, à SP 800-53 Rev. 5 e às medidas de segurança de software crítico. Conteúdo das implementações não lido.

Módulos: M07, M11, M13 · Leitura: Consulta (prioridade 2).

### SP 800-207 — Zero Trust Architecture

`NIST-SP800-207` · NIST · Final (11/08/2020) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/207/final)

**Conceitos:** Sete tenets (§2.1); Policy Decision Point e Policy Enforcement Point (§3); Trust algorithm (§3.3); Modelos de implantação (§3.2); Migração e arquitetura híbrida com perímetro (§7.2).

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| §2.1 (p. 6) | Tenets of Zero Trust | M07, M02 | **Lido** |
| §2.2 (p. 8) | A Zero Trust View of a Network | M07 | Localizado |
| §3 (p. 9) | Logical Components of Zero Trust Architecture | M06, M07 | **Lido** |
| §3.1 (p. 11–12) | Variations of Zero Trust Architecture Approaches (identity governance, micro-segmentation, SDP) | M05, M07 | **Lido** |
| §3.2 (p. 13–16) | Deployed Variations of the Abstract Architecture | M07 | **Lido** |
| §3.3 (p. 17–19) | Trust Algorithm | M07 | **Lido** |
| §4 (p. 23) | Deployment Scenarios/Use Cases (inclui §4.2 Multi-cloud/Cloud-to-Cloud Enterprise) | M07, M11 | Localizado |
| §5 (p. 28–30) | Threats Associated with Zero Trust Architecture | M04, M07 | **Lido** |
| §7 (p. 36–41) | Migrating to a Zero Trust Architecture (inclui §7.2 Hybrid ZTA and Perimeter-Based Architecture) | M07, M11 | **Lido** |
| Apêndice B (p. 46) | Identified Gaps in the Current State-of-the-Art in ZTA | M07 | Localizado |

Página oficial conferida: final de 11/08/2020; relacionados SP 800-207A e CSWP 20. Sumário do PDF conferido (seções e páginas impressas) e §2.1 lida: sete princípios (tenets). Demais seções identificadas pelo sumário. Em 2026-10-23 foram lidos no PDF o §3 (componentes lógicos e fontes de dados), §3.1 (abordagens), §3.2 (modelos de implantação), §3.3 (algoritmo de confiança), §5 (ameaças) e §7 (migração). Reconferido no PDF em 2026-10-29: resumo (defesas de perímetros estáticos para usuários, ativos e recursos); sete princípios no §2.1 (pp. 6–7); componentes PE, PA, PEP e divisão do PDP em PE e PA (§3, pp. 9–10); fontes de dados (pp. 10–11); abordagens §3.1.1–3.1.3 (pp. 11–12); modelos §3.2.1–3.2.4 (pp. 13–16), com a desvantagem do enclave (p. 15) e do portal (p. 16); algoritmo de confiança §3.3 (pp. 17–19) e variações §3.3.1 (pp. 19–20), 'Ideally, a ZTA trust algorithm should be contextual'; requisitos de rede §3.4.1 itens 4 e 5 (pp. 21–22); sumário do §5 (5.1–5.7, pp. 28–30) e do §7 (7.1–7.3.7, pp. 36–41).

Módulos: M00, M01, M02, M05, M06, M07, M08, M10, M11, M12, M13 · Leitura: Essencial (prioridade 1).

### SP 800-207A — A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Location Environments

`NIST-SP800-207A` · NIST · Final (13/09/2023) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/207/a/final)

Notícia oficial do CSRC conferida em 2026-10-23: políticas de nível de identidade e de rede; gateways e infraestrutura de identidade de serviço; monitoração e telemetria para ajustar acessos e exigir autenticação adicional; service mesh como infraestrutura de apoio. Texto integral não lido. PDF lido em 2026-10-29: sumário; políticas identity-tier (escopo de acesso por identidades de serviços e usuários) e network-tier (comunicação permitida entre elementos da rede) na Sec. 3.3 (p. 10); sidecar proxies (Sec. 2.1, p. 6); gateways de entrada, saída e borda (Sec. 4.5, p. 16); SPIFFE ID identifica de forma única e específica um workload (Sec. 4.6.2, p. 18); service mesh como plataforma integrada (sumário executivo, p. 1; Sec. 4.2); telemetria para ajustar direitos e exigir step-up (arcabouço de monitoração, pp. 20–21); ambientes multicloud, híbridos e on-premises. O documento não usa o termo 'API gateway'.

Módulos: M07, M08, M09, M11, M12, M13 · Leitura: Consulta (prioridade 2).

### BeyondCorp: A New Approach to Enterprise Security

`BEYONDCORP-2014` · USENIX ;login: · Vol. 39, n. 6, dezembro de 2014 · Leitura online gratuita · redistribuição: não verificada · Parcialmente verificada em 2026-11-05 · [abrir fonte oficial](https://www.usenix.org/publications/login/dec14/ward)

Página da USENIX conferida em 2026-11-05: título, autores, ;login: v. 39, n. 6, dezembro de 2014, e resumo — o Google está removendo a exigência de uma intranet privilegiada e levando as aplicações corporativas para a internet, porque um perímetro baseado em firewall dá ao atacante que o rompe acesso relativamente fácil à intranet. O texto completo (PDF) não foi lido; detalhes da arquitetura (inventário de dispositivos, proxy de acesso) não devem ser atribuídos a esta fonte nas aulas até a leitura.

Módulos: M07 · Leitura: Aprofundada (prioridade 3).

## Governance & Risk

### CIS Critical Security Controls v8.1

`CIS-CONTROLS-V8-1` · Center for Internet Security · v8.1 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://www.cisecurity.org/controls/v8-1)

Página oficial conferida: v8.1 descrita como atualização iterativa da v8, com mapeamentos realinhados ao CSF 2.0, inclusão da função Govern, glossário ampliado e classes de ativos revisadas. Página de Implementation Groups: 153 safeguards nas versões 8 e 8.1; IG1 é 'essential cyber hygiene' e todo ambiente deveria começar por ele; IG3 inclui todos os safeguards. Contagem por IG não conferida (está em imagem). Licença não exibida — redistribuição não verificada. Reconferido em 2026-10-28: página de Implementation Groups — IG1 como essential cyber hygiene, recomendação de que toda organização comece pelo IG1, IG3 composto por todos os Controls e Safeguards, total de 153 Safeguards na v8 e na v8.1. Em 2026-10-29: lista dos 18 controles da v8.1, com números e nomes, conferida na página oficial cis-controls-list (cisecurity.org). Nomes conferidos na página cis-controls-list em 2026-10-29: 1 Inventory and Control of Enterprise Assets; 2 Inventory and Control of Software Assets; 3 Data Protection; 4 Secure Configuration of Enterprise Assets and Software; 5 Account Management; 6 Access Control Management; 7 Continuous Vulnerability Management; 8 Audit Log Management; 9 Email and Web Browser Protections; 10 Malware Defenses; 11 Data Recovery; 12 Network Infrastructure Management; 13 Network Monitoring and Defense; 14 Security Awareness and Skills Training; 15 Service Provider Management; 16 Application Software Security; 17 Incident Response Management; 18 Penetration Testing. Em 2026-11-04: títulos das safeguards dos Controles 1 (1.1 a 1.5) e 2 (2.1 a 2.7) conferidos na CIS Controls Assessment Specification for Controls v8.1, hospedada em domínio da CIS (cas.docs.cisecurity.org). Em 2026-11-04, salvaguardas 3.1 a 3.14 do Controle 3 conferidas na CIS Controls Assessment Specification da v8 (<https://controls-assessment-specification.readthedocs.io/en/latest/control-3/>); títulos da v8.1 não reconferidos.

Módulos: M02, M03, M05, M06, M07, M08, M09, M10, M11, M12, M13, M14, M15 · Leitura: Consulta (prioridade 3).

### BOD 23-01: Improving Asset Visibility and Vulnerability Detection on Federal Networks

`CISA-BOD-23-01` · CISA · Diretiva de outubro de 2022; ações exigidas até 03/04/2023 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://cisa.gov/binding-operational-directive-23-01)

Página lida em 2026-10-23: obrigatória apenas para agências civis federais dos EUA; usada no curso como referência de prática, não como obrigação. Reconferido em 2026-11-04: emitida em 03/10/2022; 'Perform automated asset discovery every 7 days'; enumeração de vulnerabilidades em todos os ativos descobertos a cada 14 dias; 'Continuous and comprehensive asset visibility is a basic pre-condition'; aplica-se a sistemas do Federal Civilian Executive Branch.

Módulos: M11, M14 · Leitura: Consulta (prioridade 3).

### Navigating the ISO/IEC 27001:2022 Transition: A 90-Day Challenge

`ISACA-ISO27001-TRANSITION-2024` · ISACA Journal · ISACA Journal, vol. 3, 2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.isaca.org/resources/isaca-journal/issues/2024/volume-3/navigating-the-iso-iec-27001-2022-transition-a-90-day-challenge)

Artigo lido em 2026-10-23 (fonte secundária confiável, associação profissional): publicação da 27001:2022 em 25/10/2022; período de transição encerrado em 31/10/2025; cláusulas 4 a 10 não podem ser excluídas por quem declara conformidade; a Declaração de Aplicabilidade registra os controles do Anexo A incluídos ou excluídos, com justificativa, e liga a avaliação ao tratamento de riscos; a ISO/IEC 27002 detalha propósito e orientação de cada controle.

Módulos: M03 · Leitura: Aprofundada (prioridade 3).

### ISO/IEC 27001:2022 — Information security, cybersecurity and privacy protection — Information security management systems — Requirements

`ISO-27001-2022` · ISO/IEC · 3ª edição (25/10/2022) · Pago · redistribuição: proibida · Parcialmente verificada em 2026-10-23 · [abrir fonte oficial](https://www.iso.org/standard/27001)

**Conceitos:** Anexo A com 93 controles em quatro temas: organizacionais (37), pessoas (8), físicos (14), tecnológicos (34).

Página de catálogo da ISO lida em 2026-12-17: edição 3, outubro de 2022, publicada (estágio 60.60), com a emenda Amd 1:2024, sobre mudanças climáticas. O texto da norma é pago e não foi lido. Antes: Norma paga; página da ISO exigiu permissão não concedida ao ambiente. A existência da edição 2022 está confirmada nos mapeamentos oficiais do NIST (NIST-CSF-INFORMATIVE-REFS); a estrutura do Anexo A foi conferida em fonte secundária (scrut.io). Data de publicação, encerramento da transição (31/10/2025), cláusulas 4–10 e Declaração de Aplicabilidade conferidos no ISACA Journal (ISACA-ISO27001-TRANSITION-2024).

Módulos: M03, M13 · Leitura: Consulta (prioridade 2).

### ISO/IEC 27002:2022 — Information security, cybersecurity and privacy protection — Information security controls

`ISO-27002-2022` · ISO/IEC · 3ª edição (15/02/2022) · Pago · redistribuição: proibida · Parcialmente verificada em 2026-10-23 · [abrir fonte oficial](https://www.iso.org/standard/75652.html)

**Conceitos:** 93 controles em quatro temas (cláusulas 5 a 8); 11 controles novos, entre eles 5.23 uso de serviços de cloud e 8.28 secure coding; Atributos de controle: tipo, propriedade, conceito de cibersegurança, capacidade operacional, domínio de segurança.

Norma paga, não lida. Estrutura conferida em fonte secundária (EY, alerta sobre a ISO/IEC 27002:2022): publicação em 15/02/2022; de 114 controles em 14 domínios para 93 em 4 temas (58 atualizados, 24 consolidados, 11 novos); cinco tipos de atributo, com exemplos de valores.

Módulos: M03, M08, M13 · Leitura: Consulta (prioridade 3).

### The NIST Cybersecurity Framework (CSF) 2.0 — NIST CSWP 29

`NIST-CSF-2` · NIST · 2.0 (CSWP 29, 26/02/2024) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final)

**Conceitos:** Functions: Govern, Identify, Protect, Detect, Respond, Recover; Organizational Profiles (atual e alvo); Tiers.

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 2 (p. 3–4) | CSF Core — seis Functions (GOVERN, IDENTIFY, PROTECT, DETECT, RESPOND, RECOVER) | M01, M03 | **Lido** |
| Sec. 3.1 (p. 6–7) | Organizational Profiles — Current e Target, cinco etapas | M03 | **Lido** |
| Sec. 3.2 e App. B (p. 7–8, 24–26) | Tiers — Partial, Risk Informed, Repeatable, Adaptive | M03 | **Lido** |
| App. A — GOVERN (p. 16–18) | Categorias GV.OC, GV.RM, GV.RR, GV.PO, GV.OV, GV.SC | M03 | **Lido** |

Publicado em 26/02/2024. DOI 10.6028/NIST.CSWP.29. PDF lido em 2026-10-23 (Sec. 1–3 e Apêndices A–B): o CSF descreve resultados e declara que não prescreve como alcançá-los (Sec. 1, p. 1). Página oficial reconferida em 2026-10-28: publicação em 26/02/2024, DOI e a declaração de que o CSF não prescreve como os resultados devem ser alcançados.

Módulos: M01, M02, M03, M04, M07, M11, M14, M15 · Leitura: Essencial (prioridade 1).

### Cybersecurity Framework — FAQs

`NIST-CSF-FAQ` · NIST · Página viva — data de atualização não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://nist.gov/cyberframework/faqs)

Functions: Govern, Identify, Protect, Detect, Respond, Recover. Tiers: Partial, Risk Informed, Repeatable, Adaptive.

Módulos: M02, M03 · Leitura: Consulta (prioridade 3).

### Cybersecurity Framework (página principal e recursos)

`NIST-CSF-HOME` · NIST · Leitura online gratuita · redistribuição: não verificada · **Indisponível** · [abrir fonte oficial](https://www.nist.gov/cyberframework)

Domínio `www.nist.gov/cyberframework` fora da lista de acesso do ambiente de verificação em 2026-10-23. Usar NIST-CSF-2 e NIST-CSF-INFORMATIVE-REFS.

Módulos: M03 · Leitura: Consulta (prioridade 3).

### CSF 2.0 Informative References

`NIST-CSF-INFORMATIVE-REFS` · NIST · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.nist.gov/cyberframework/csf-20-informative-references)

**Conceitos:** Mapeamento CSF 2.0 ↔ SP 800-53 Rev. 5.2.0, ISO/IEC 27001:2022, CIS Controls 8.1, CCM v4.0, PCI DSS 4.0.1.

Página conferida (criada em 15/02/2024, atualizada em 15/10/2026): download integral em .xlsx, traduções em 11 idiomas (inclui português), catálogo e relatórios de comparação. Mapeamentos de terceiros não têm correção testada pelo NIST.

Módulos: M02, M03 · Leitura: Consulta (prioridade 2).

### Risk Management Framework (projeto no CSRC)

`NIST-RMF` · NIST · Página viva — data de atualização não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/projects/risk-management)

Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor.

Módulos: M02, M03 · Leitura: Consulta (prioridade 3).

### SP 800-30 Rev. 1 — Guide for Conducting Risk Assessments

`NIST-SP800-30-R1` · NIST · Rev. 1, final (17/09/2012) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/30/r1/final)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 2.1 (p. 4) | Componentes da gestão de riscos: frame, assess, respond, monitor (Figura 1) | M03 | **Lido** |
| Sec. 2.3.1 (p. 8–12) | Modelo genérico de risco: fonte e evento de ameaça, vulnerabilidade, condição predisponente, probabilidade, impacto, risco (Figura 3) | M01, M03 | **Lido** |
| Sec. 2.3.2–2.3.3 (p. 14–16) | Abordagens de avaliação (quantitativa, qualitativa, semiquantitativa) e de análise (ameaça, ativo/impacto, vulnerabilidade) | M03 | **Lido** |
| Sec. 2.4 (p. 17) | Três níveis de gestão de riscos: organização, processo de negócio, sistema (Figura 4) | M03 | **Lido** |
| Cap. 3 (p. 23–38) | Processo de avaliação: preparar, conduzir, comunicar, manter | M03 | Localizado |

Página oficial conferida; sem revisão mais nova. PDF lido em 2026-10-23 até a Sec. 2.4 (Cap. 2); do Cap. 3 só o sumário foi conferido (etapas preparar, conduzir, comunicar e manter). Página oficial reconferida em 2026-10-28: sem revisão nova nem rascunho de Rev. 2.

Módulos: M01, M03, M04, M14 · Leitura: Essencial (prioridade 1).

### SP 800-37 Rev. 2 — Risk Management Framework for Information Systems and Organizations: A System Life Cycle Approach for Security and Privacy

`NIST-SP800-37-R2` · NIST · Rev. 2, final (20/12/2018) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/37/r2/final)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 2.2 (p. 9–10) | Etapas do RMF: Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor | M03 | **Lido** |
| Sec. 3.1 (Tabela 1) (p. 12–13) | Prepare — tarefas no nível da organização (P-1 a P-7) | M03 | **Lido** |
| Apêndice F | Decisões de autorização | M03 | Localizado |

Página oficial conferida: final de 20/12/2018, substitui a Rev. 1 (2014); nenhuma Rev. 3 mencionada. O resumo cita categorização, seleção, implementação e avaliação de controles, autorização e monitoramento contínuo, além das atividades de preparação. As sete etapas (Prepare, Categorize, Select, Implement, Assess, Authorize, Monitor) foram conferidas na página do projeto RMF (NIST-RMF). PDF lido em 2026-10-23 até a Sec. 3.1: autorização para operar ou para usar, autorização de controles comuns para herança, fronteira de autorização (nota 36, p. 16) e prioridade para a autorização contínua (Sumário Executivo, p. viii). Tarefas do nível de sistema e Apêndice F não lidos. Página oficial reconferida em 2026-10-28: Rev. 2 final de dezembro de 2018, sem menção a Rev. 3 ou a revisão em andamento.

Módulos: M03, M04 · Leitura: Essencial (prioridade 1).

### SP 800-53 Rev. 5 — Security and Privacy Controls for Information Systems and Organizations

`NIST-SP800-53` · NIST · Rev. 5 (atualização de 10/12/2020); Release 5.2.0 de 27/08/2025 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)

**Conceitos:** Control families; Control enhancements; Catálogo versus baseline; OSCAL.

Página oficial conferida: Release 5.2.0 em 27/08/2025; materiais suplementares em OSCAL (JSON, XML, YAML), planilhas e crosswalk ISO/IEC 27001:2022. Partes: SP 800-53A Rev. 5 e SP 800-53B. Catálogo — não é uma lista de obrigações para toda organização. A página lista 20 famílias de controles, inclusive Supply Chain Risk Management. Texto do controle AC-5 (Separation of Duties) conferido em réplica do catálogo (stigviewer.com, 2026-10-23): identificar e documentar deveres que exigem separação e definir autorizações de acesso que a suportem; discussão inclui dividir funções de negócio e de suporte entre pessoas diferentes e evitar que quem administra controle de acesso também administre funções de auditoria; baselines moderada e alta. Texto do controle SA-22 (Unsupported System Components) conferido em réplica (stigviewer.com): substituir componentes sem suporte do fornecedor ou prover fontes alternativas de suporte; discussão admite isolamento como redução de risco; baselines baixa, moderada e alta. Reconferido em 2026-10-28: Release 5.2.0 (27/08/2025) com novos controles e melhorias SA-15(13), SA-24 e SI-02(07) e revisão de SI-07(12); 20 famílias. Em 2026-10-29: títulos e enunciados dos controles citados nas aulas do Professional conferidos no catálogo OSCAL oficial da Release 5.2.0 (usnistgov/oscal-content, NIST_SP-800-53_rev5_catalog.json, 1.196 controles e melhorias).

Módulos: M01, M02, M03, M04, M05, M06, M07, M08, M09, M10, M11, M12, M13, M14, M15 · Leitura: Consulta (prioridade 2).

### SP 800-53A Rev. 5 — Assessing Security and Privacy Controls in Information Systems and Organizations

`NIST-SP800-53A-R5` · NIST · Rev. 5, final (25/01/2022) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final)

**Conceitos:** Métodos de avaliação: examinar, entrevistar e testar.

Página oficial conferida: metodologia e procedimentos de avaliação alinhados à SP 800-53 Rev. 5, adaptáveis ao risco e executáveis em várias fases do ciclo de vida. Definições de examine, interview e test conferidas no glossário do CSRC, com origem na SP 800-53A Rev. 5.

Módulos: M03, M04 · Leitura: Consulta (prioridade 2).

### SP 800-53B — Control Baselines for Information Systems and Organizations

`NIST-SP800-53B` · NIST · Final (10/12/2020); Release 5.2.0 de 27/08/2025, sem mudanças nas baselines · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/53/b/upd1/final)

**Conceitos:** Baselines low, moderate e high; Baseline de privacidade; Tailoring; Overlays.

Página oficial conferida: baselines por nível de impacto, baseline de privacidade independente do nível, orientação de tailoring e de overlays. A Release 5.2.0 não alterou as baselines. Reconferido em 2026-10-28: Release 5.2.0 da SP 800-53B (27/08/2025) sem mudanças nas baselines, só para manter a numeração consistente com a SP 800-53 e a SP 800-53A.

Módulos: M03 · Leitura: Consulta (prioridade 2).

### SP 800-55 Vol. 1 — Measurement Guide for Information Security: Identifying and Selecting Measures

`NIST-SP800-55-V1` · NIST · Final (04/12/2024); Vol. 2 — Developing an Information Security Measurement Program · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/55/v1/final)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 1.4 e 2.4 (p. 2, 9–11) | Medidas versus métricas | M03 | **Lido** |
| Sec. 2.2 (p. 7–8) | Avaliação qualitativa, semiquantitativa e quantitativa | M03 | **Lido** |
| Sec. 3.1–3.2 (p. 12–17) | Documentação de medidas, coleta e qualidade dos dados; características de boas medidas | M03, M14 | **Lido** |
| Sec. 3.3 (p. 17–18) | Tipos de medida: implementação, eficácia, eficiência e impacto | M03, M14 | **Lido** |
| Sec. 3.4 (p. 20–22) | Priorização de medidas | M03 | **Lido** |

Páginas oficiais dos volumes 1 e 2 conferidas (04/12/2024); substituem a SP 800-55 Rev. 1 (2008). Vol. 1 lido em 2026-10-23 (Sec. 1–3); Vol. 2 não lido. Reconferido em 2026-11-04 (M14): Sec. 1.4 — medida como valor quantificável e objetivo, métrica como medidas e resultados para acompanhar progresso e apoiar decisões frente a uma meta; Sec. 2.4 — descartar métrica quantitativa que não reflita o desempenho de um controle ou um risco material; Sec. 3.3 — tipos implementação, eficácia, eficiência e impacto; Sec. 4.2 — medida exata pode ser irrelevante se não apoia as prioridades declaradas.

Módulos: M03, M07, M14 · Leitura: Consulta (prioridade 2).

### Documenting Architecture Decisions (2011)

`NYGARD-ADR-2011` · Cognitect (Michael Nygard) · 15/11/2011 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)

Seções Title, Context, Decision, Status e Consequences.

Módulos: M02, M04 · Leitura: Consulta (prioridade 3).

### PCI DSS v4.0.1 — Payment Card Industry Data Security Standard

`PCI-DSS-401` · PCI Security Standards Council · v4.0.1 (11/06/2024); substituiu a v4.0 em 31/12/2024 · Gratuito com cadastro · redistribuição: restrita · Parcialmente verificada em 2026-10-28 · [abrir fonte oficial](https://www.pcisecuritystandards.org/document_library/)

Anúncio oficial do PCI SSC conferido em 2026-10-28 (blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1): publicação em 11/06/2024, sem requisitos adicionados ou removidos, v4.0 retirada em 31/12/2024 e data de vigência dos requisitos futuros (31/03/2025) mantida. Página oficial do padrão conferida (pcisecuritystandards.org/standards/pci-dss/): aplica-se a entidades que armazenam, processam ou transmitem dados de portadores de cartão ou dados sensíveis de autenticação e às que podem afetar a segurança do CDE; a exigência de conformidade fica a critério de organizações que mantêm programas de conformidade, como bandeiras e adquirentes. Estrutura de 12 requisitos em 6 objetivos conferida apenas em fonte secundária (opensecurityarchitecture.org); o documento oficial exige aceite de licença e não foi lido. Os requisitos 11.4.5, 11.4.6, 12.5.2 e 12.5.2.1 foram conferidos no SAQ D da mesma versão (PCI-SAQ-D-SP-401).

Módulos: M03, M05, M11, M13, M14 · Leitura: Consulta (prioridade 2).

### Information Supplement — Guidance for PCI DSS Scoping and Network Segmentation

`PCI-SSC-SCOPING-2017` · PCI Security Standards Council · v1.1 (maio de 2017) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://listings.pcisecuritystandards.org/documents/Guidance-PCI-DSS-Scoping-and-Segmentation_v1_1.pdf)

Trechos do PDF oficial conferidos em 2026-12-16: Sec. 1.1, p. 4 (suplementa, não substitui o padrão); Sec. 2, p. 6 (segmentação não é requisito, é fortemente recomendada; sem segmentação adequada, a rede inteira está no escopo); Sec. 3, p. 12 (categorias de escopo; sistemas que prestam autenticação ao CDE estão no escopo e não podem dar caminho a sistemas fora dele; critérios para ficar fora); Sec. 4.1, p. 15 (serviços de diretório e autenticação como serviços compartilhados no escopo). Documento anterior ao PCI DSS v4.0; usar como orientação.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Information Supplement — PCI DSS Scoping and Segmentation Guidance for Modern Network Architectures

`PCI-SSC-SCOPING-MODERN-2024` · PCI Security Standards Council · setembro de 2024 · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs-prv.pcisecuritystandards.org/Guidance%20Document/PCI%20DSS%20General/PCI-DSS-Scoping-and-Segmentation-Guidance-for-Modern-Network-Architectures.pdf)

Trechos do PDF oficial conferidos em 2026-12-16: Sec. 2, p. 4 (declaração de escopo, com remissão à seção 4 do PCI DSS v4.0.1; para ficar fora, o sistema não pode afetar os dados nem se for comprometido, e a segmentação é verificada por teste de intrusão); Sec. 3.1, p. 7 (VPN ou link privado não bastam como segmentação); Sec. 3.2, p. 9 (pipelines e console no teste); Sec. 5.1, p. 17 (ataque ao AD ou ao IAM); Sec. 7.1, p. 24 (pipelines que publicam no CDE no escopo); Sec. 8, p. 27 e 28 (11.4.5, 12.5.2 e 12.5.2.1). Suplementa, não substitui o padrão.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### PCI DSS v4.0.1 — Self-Assessment Questionnaire D for Service Providers

`PCI-SAQ-D-SP-401` · PCI Security Standards Council · r2 (janeiro de 2025) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs-prv.pcisecuritystandards.org/SAQ%20(Assessment)/SAQ/PCI-DSS-v4-0-1-SAQ-D-Service-Provider-r2.pdf)

Requisitos conferidos no PDF oficial em 2026-12-16: 11.4.5 (p. 104), 11.4.6 (p. 105), 12.5.2 (p. 117 e 118) e 12.5.2.1 (p. 119); também 6.3.1 (p. 53), 6.3.3 (p. 54), 11.3.1 (p. 98), 11.3.1.1 (p. 99), 11.3.1.2 e 11.3.1.3 (p. 100), 11.3.2 e 11.3.2.1 (p. 101). Reproduz os requisitos, sem as orientações do padrão integral.

Módulos: M11, M14 · Leitura: Consulta (prioridade 3).

### PCI SSC FAQ 1597 — prazos dos requisitos 6.3.3 e 11.3.1

`PCI-FAQ-1597` · PCI Security Standards Council · Página consultada em 17/12/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://www.pcisecuritystandards.org/faqs/1597/)

Lido em 2026-12-17: o 6.3.3 trata do prazo para instalar patches e atualizações de segurança; os de vulnerabilidades críticas, em até um mês do lançamento; os demais aplicáveis, em prazo que a entidade define pela sua avaliação de risco, coerente com a classificação do 6.3.1. Os requisitos 11.3.1 e 11.3.1.1 tratam das varreduras internas e não fixam esse prazo.

Módulos: M14 · Leitura: Consulta (prioridade 3).

### PCI SSC FAQ 1308 — correlação entre versões em hash e truncadas do PAN

`PCI-FAQ-1308` · PCI Security Standards Council · Junho de 2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://www.pcisecuritystandards.org/faqs/1308/)

Lido em 2026-12-17: se versões em hash e truncadas do mesmo PAN convivem, o 3.5.1 pede controles adicionais contra a correlação; o mais simples é não guardar as duas; o hash criptográfico com chave, com a gestão de chaves do 3.5.1.1, é aceito como controle adicional.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### SABSA — White Paper Requests (catálogo de white papers)

`SABSA-CATALOG` · The SABSA Institute · Página viva — data de atualização não exibida · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://sabsa.org/white-paper-requests/)

Catálogo oficial com W100, W101, W102, W103, W105, W117, SW104, R101, T100 e G152, cada um com link de download e hash SHA256. A página não exibe formulário nem termos; termos de redistribuição não verificados.

Módulos: — · Leitura: Consulta (prioridade 3).

### TOGAF and SABSA Integration (white paper, 2011)

`TOG-SABSA-2011` · The Open Group / The SABSA Institute · Comunicado de 07/11/2011 · Não confirmado · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.opengroup.org/open-group-issues-guide-integrating-togaf%C2%AE-sabsa%C2%AE-secure-architecture-methodology)

Comunicado de 07/11/2011.

Módulos: M02 · Leitura: Consulta (prioridade 3).

### BOD 26-04: Prioritizing Security Updates Based on Risk

`CISA-BOD-26-04` · CISA · Diretiva de 10/06/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk)

Texto oficial da diretiva lido por inteiro em 2026-12-16, no navegador (a ferramenta de leitura não abre a página); comunicado da CISA (GovDelivery) lido em 2026-11-04. Emitida em 10/06/2026; substitui e revoga as BOD 19-02 e 22-01. Quatro variáveis: exposição do ativo, status no KEV, automação da exploração e impacto técnico. Tabela 1 (Apêndice A), 16 combinações, em dias corridos: 3 dias com triagem forense, 3 dias, 14 dias, 60 dias ou na próxima atualização do sistema. O prazo corre da entrada no KEV ou da identificação no ativo, o que vier antes, e muda quando os fatos mudam. Fases: imediata, 60 e 180 dias. Não se aplica a contratados, salvo previsão no contrato; as agências devem revisar os contratos. Obrigatória apenas para agências civis federais dos EUA. A orientação de implementação não foi lida. Início do prazo, precisado em 2026-12-17: a entrada no KEV ou, pela BOD 23-01, a identificação no ativo com atualização dos painéis da agência e federal do programa CDM, o que vier primeiro. Trecho lido na página oficial da CISA, no navegador, em 2026-12-17; são os painéis da agência e federal.

Módulos: M14 · Leitura: Consulta (prioridade 2).

### CISA Directive Highlights Risk-Based Vulnerability Management

`WILEY-BOD-26-04` · Wiley Rein LLP · Alerta de 10/06/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.wiley.law/alert-CISA-Directive-Highlights-Risk-Based-Vulnerability-Management)

Lido em 2026-11-04; fonte secundária. Adoção dos novos prazos em 180 dias, até 07/12/2026; vulnerabilidade que reúne exposição pública, exploração automatizável, controle total e inclusão no KEV deve ser corrigida em três dias, com "forensic triage"; uso das capacidades da CISA de varredura e relato automatizado. A diretiva não se aplica diretamente a contratados, mas orienta as agências a "review contracts to ensure that contractors who support or operate agency information systems" ajudem no cumprimento. Lacunas apontadas: vulnerabilidades exploradas antes de entrar no KEV e vulnerabilidades sem correção disponível.

Módulos: M14 · Leitura: Consulta (prioridade 3).

### What is continuous threat exposure management (CTEM)?

`IBM-CTEM` · IBM · Página Think (consultada em 04/11/2026) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.ibm.com/think/topics/ctem)

Lido em 2026-11-04; fonte secundária, usada porque a definição original do CTEM é da Gartner, em relatório pago. Cinco etapas: scoping, discovery, prioritization, validation e mobilization; "Gartner introduced the concept of CTEM in the early 2020s", sem ano exato.

Módulos: M14 · Leitura: Consulta (prioridade 3).

### NIST SP 800-161 Rev. 1 (Update 1) — Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations

`NIST-SP800-161-R1-UPD1` · NIST · Rev. 1, atualização 1 (01/11/2024); substitui a versão de 05/05/2022 · Download gratuito · redistribuição: não verificada · Parcialmente verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/161/r1/upd1/final)

Página oficial e PDF lidos em 2026-11-04 até a Sec. 2.3.4 e o sumário. Sec. 1 — aplica-se a TI e OT, incluindo IoT; Sec. 1.4.3 — atenção aos controles exigidos em contratos com fornecedores primários e subcontratados; Sec. 2 — determinar a criticidade das funções e sua dependência dos produtos e serviços fornecidos; Sec. 2.3 — abordagem em três níveis: Nível 1, organização (estratégia, política e plano de implementação que definem governança e limites); Nível 2, missão e processo de negócio; Nível 3, operacional (planos de C-SCRM por sistema com controles ajustados); Sec. 2.3.1 — abordagem por equipe e responsabilidade compartilhada; Sec. 3.4 — práticas fundamentais, de sustentação e de aprimoramento. Apêndices C (exposição a risco), F (cadeia de software, EO 14028) e G não lidos.

Módulos: M15 · Leitura: Essencial (prioridade 1).

### CSA Research Note: CISA BOD 26-04 — Risk-Based Vulnerability Remediation

`CSA-BOD-26-04-NOTE` · Cloud Security Alliance · 20/08/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://labs.cloudsecurityalliance.org/research/csa-research-note-cisa-bod-26-04-risk-based-vulnerability-re/)

Nota de pesquisa lida em 2026-11-04 (fonte secundária): BOD 26-04 emitida em 10/06/2026, revoga e substitui as BOD 19-02 e 22-01; vulnerabilidades que reúnem exposição pública, automatização, controle total e exploração confirmada devem ser corrigidas em três dias corridos, com triagem forense quando há KEV e controle total; demais janelas de 14 e 60 dias ou adiamento até a próxima atualização programada do ativo. A nota não menciona o prazo de 180 dias citado pela Wiley. Texto oficial da diretiva não lido (cisa.gov falhou na ferramenta em 2026-11-04).

Módulos: M14 · Leitura: Consulta (prioridade 3).

## Identity Security

### Security best practices in IAM — IAM User Guide

`AWS-IAM-BEST-PRACTICES` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

Página lida em 2026-10-23: 14 práticas — federação com credenciais temporárias para humanos, papéis para workloads, MFA (resistente a phishing quando possível), proteção do root, privilégio mínimo, Access Analyzer, revisão de não usados, condições, verificação de acesso público e entre contas, guardrails com SCPs e RCPs, permissions boundaries. Reconferido em 2026-10-29: 14 títulos, inclusive 'Apply least-privilege permissions'; MFA: 'We recommend that you use phishing-resistant MFA such as passkeys and security keys wherever possible.'

Módulos: M09 · Leitura: Essencial (prioridade 1).

### What is IAM Identity Center?

`AWS-IAM-IDENTITY-CENTER` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)

Página lida em 2026-10-23: conectar o IdP existente ou criar usuários; permission sets para funções comuns em várias contas; instância de organização como boa prática e única que gerencia acesso a contas. Reconferido em 2026-10-29 (identity-center-instances.html): instância de organização recomendada para minimizar pontos de gestão; instâncias de conta sem permissões multi-conta nem portal de acesso às contas AWS. Anúncio What's New de 05/08/2026: em novas instâncias de organização, a gestão de acesso a contas AWS passou a ser opcional na configuração inicial; sem ela, o serviço não provisiona seu service-linked role nas contas-membro; pode ser habilitada depois. Página manage-your-identity-source-considerations.html lida em 2026-11-04: na troca entre dois IdPs externos, o IAM Identity Center preserva usuários, grupos, associações e atribuições, desde que as asserções do novo IdP tragam os nomes de usuário existentes; com SCIM, conferir o casamento de usuários e grupos; sessões ativas persistem até o fim da duração máxima configurada e podem ser encerradas pela console.

Módulos: M09, M11 · Leitura: Consulta (prioridade 2).

### Create a role for OpenID Connect federation (console) — AWS IAM User Guide

`AWS-IAM-OIDC-ROLE` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp_oidc.html)

Página lida em 2026-10-23: condições de aud e sub na política de confiança; aviso de que sem limitar o sub ao repositório, ações do GitHub de organizações fora do controle da conta podem assumir o papel; o IAM rejeita políticas sem sub ou com curinga para o provedor do GitHub. Reconferido em 2026-10-29: o IAM rejeita sub ausente, nulo ou só curinga (asterisco ou ponto de interrogação) para o provedor do GitHub, mas aceita valores como repo:Org/ seguido de curinga; recomenda limitar a repositórios ou ramos específicos; aud sts.amazonaws.com nos exemplos; HCP Terraform exige app.terraform.io:sub.

Módulos: M06, M09, M11, M12 · Leitura: Consulta (prioridade 2).

### Policy evaluation logic e Cross-account policy evaluation logic — IAM User Guide

`AWS-IAM-POLICY-EVALUATION` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)

Páginas lidas em 2026-10-23: na mesma conta, identidade e recurso formam união; boundaries, SCPs e RCPs formam interseção; negação explícita prevalece; entre contas, a requisição só é permitida se a avaliação nas duas contas permitir (reference_policies_evaluation-logic-cross-account.html).

Módulos: M09, M10 · Leitura: Consulta (prioridade 2).

### What is AWS Identity and Access Management Roles Anywhere?

`AWS-IAM-ROLES-ANYWHERE` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/introduction.html)

Página lida em 2026-10-23: trust anchors (AWS Private CA ou CA externa), perfis com session policy, papéis que confiam no serviço; fronteira de confiança é a conta, salvo condições na política de confiança. Página trust-model.html lida em 2026-10-29: o serviço valida que o certificado foi emitido por CA configurada como trust anchor na conta; recomenda condições adicionais sobre atributos do certificado (Subject, Issuer e SAN viram PrincipalTag) e recomenda fortemente aws:SourceArn ou aws:SourceAccount ou sts:SourceIdentity na política de confiança; exemplo com aws:SourceArn do trust anchor e aws:PrincipalTag/x509Subject/CN.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### Configure SAML and SCIM with Microsoft Entra ID and IAM Identity Center

`AWS-IDC-ENTRA` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/singlesignon/latest/userguide/idp-microsoft-entra.html)

Página lida em 2026-10-23: SAML 2.0 para entrada e SCIM 2.0 para provisionamento; atributos para controle de acesso; limitações: remoção de atributo não sincroniza, grupos aninhados não são provisionados, atributos multivalorados rejeitados, convidados exigem mapeamento de claims.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### What is Azure role-based access control (Azure RBAC)?

`AZURE-RBAC-OVERVIEW` · Microsoft · Atualizado em 12/03/2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/role-based-access-control/overview)

Página lida em 2026-10-23: quatro níveis de escopo (management group, assinatura, grupo de recursos, recurso); modelo aditivo; deny assignment aplicável bloqueia o acesso antes do cálculo das permissões; condições em atribuições. Em 2026-10-29, a página de deny assignments (AZURE-DENY-ASSIGNMENTS) foi lida: o cliente não cria deny assignments diretamente, salvo pelas configurações de negação de deployment stacks.

Módulos: M10 · Leitura: Consulta (prioridade 2).

### Guidance on Phishing-Resistant and Numbers Matching Multifactor Authentication

`CISA-MFA-GUIDANCE-2022` · CISA (via alerta TLP:WHITE do Health-ISAC) · Fact sheets de 31/10/2022; alerta de 01/11/2022 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.aha.org/system/files/media/file/2022/11/cisa-tlp-white-guidance-on-phishing-resistant-and-numbers-matching-multifactor-authentication-11-1-22.pdf)

Lido o alerta que resume os fact sheets da CISA: adoção de MFA resistente a phishing por todas as organizações; number matching como mitigação intermediária para MFA por push. O fact sheet original não pôde ser aberto pela ferramenta. Em 2026-11-04 foi lido o fact sheet primário da CISA, Implementing Phishing-Resistant MFA (outubro de 2022, <https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf>): a CISA "strongly urges all organizations to implement phishing-resistant MFA"; FIDO/WebAuthn e PKI são as formas resistentes a phishing; number matching não é resistente a phishing, mas é resistente a push bombing e recomendado como medida intermediária. A afirmação da M06-L01 passa a ter base primária.

Módulos: M06 · Leitura: Aprofundada (prioridade 3).

### Federating Google Cloud with Microsoft Entra ID

`GCP-FEDERATION-ENTRA` · Google Cloud · Revisado em 26/06/2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/architecture/identity/federating-gcp-with-azure-active-directory)

Página lida em 2026-10-23 (primeiros 100 mil caracteres): sincronização unidirecional sem senhas; SSO por SAML aplicando MFA e políticas do Entra; mapeamento por UPN com domínio personalizado; limitações com convidados B2B; um Cloud Identity por tenant; exclusão de grupo no Entra não exclui no Google Cloud.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### IAM overview — Google Cloud

`GCP-IAM-OVERVIEW` · Google Cloud · Atualizado em 20/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/iam/docs/overview)

Página lida em 2026-10-23: não se concedem permissões diretamente; papéis básicos não devem ser usados em produção; política de permissão efetiva é a união com as dos ancestrais; deny policies bloqueiam permissões mesmo concedidas; PAB define recursos elegíveis; Privileged Access Manager para acesso temporário; API eventualmente consistente. Em 2026-11-04 (revisão final do Professional), a página Roles overview (docs.cloud.google.com/iam/docs/roles-overview, atualizada em 2026-11-04) informa que os papéis básicos são Admin (roles/admin), Writer (roles/writer) e Reader (roles/reader), que Owner, Editor e Viewer são os papéis básicos legados e que 'In production environments, do not grant basic roles unless there is no alternative'.

Módulos: M10 · Leitura: Essencial (prioridade 2).

### Best practices for using service accounts securely

`GCP-SA-BEST-PRACTICES` · Google Cloud · Atualizado em 20/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts)

Página lida em 2026-10-23: evitar chaves sempre que possível; contas de serviço anexadas e workload identity federation; contas padrão podem receber Editor automaticamente — desabilitar com restrição organizacional; restrições de criação de chaves aplicadas por padrão em organizações criadas a partir de 03/05/2024. Reconferido em 2026-10-29 (atualizada em 26/10/2026): com chave, 'there is no reliable way to tell who used the key'; impersonação registra o principal que agiu como a conta de serviço, e o guia recomenda evitar que usuários impersonem contas mais privilegiadas; a restrição que desabilita concessões automáticas não remove o Editor das contas padrão já existentes; restrições de chaves aplicadas por padrão em organizações criadas a partir de 03/05/2024.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### Workforce Identity Federation — Google Cloud IAM

`GCP-WORKFORCE-IDF` · Google Cloud · Atualizado em 20/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/iam/docs/workforce-identity-federation)

Página lida em 2026-10-23: não armazena contas no Google Cloud; IdPs OIDC ou SAML (Entra ID, AD FS, Okta); mapeamento de atributos em CEL; condições de atributo; limite de 400 grupos por usuário; lista própria de produtos suportados.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Workload Identity Federation — Google Cloud IAM

`GCP-WORKLOAD-IDENTITY-FED` · Google Cloud · Atualizada em 26/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.cloud.google.com/iam/docs/workload-identity-federation)

Página lida em 2026-10-23: troca de credenciais pelo STS (RFC 8693) por tokens de curta duração; pools e provedores; mapeamento e condições de atributos; um pool por ambiente; risco de conceder acesso a todo o pool. Reconferido em 2026-10-29 (página atualizada em 26/10/2026): chaves de conta de serviço como credenciais poderosas; especificação OAuth 2.0 token exchange (link para a RFC 8693); STS devolve token federado; pools, provedores, mapeamento de atributos e condições em CEL; conceder acesso a todo o pool pode trazer risco; um pool por ambiente fora do Google Cloud; condições contra confused deputy.

Módulos: M06, M07, M09, M10, M11 · Leitura: Consulta (prioridade 2).

### What is cloud infrastructure entitlement management (CIEM)?

`IBM-WHAT-IS-CIEM` · IBM Think · 17/06/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.ibm.com/think/topics/ciem)

Página lida em 2026-10-23: CIEM como módulo frequentemente entregue dentro de uma CNAPP; comparação entre permissões concedidas e usadas.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Active Directory Forest Recovery Guide

`MS-AD-FOREST-RECOVERY` · Microsoft Learn · Atualizado em 16/08/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/forest-recovery-guide/ad-forest-recovery-guide)

Página de entrada lida em 2026-10-23 (versão localizada): recuperação de floresta como último recurso quando todos os DCs deixam de funcionar normalmente, por corrupção ou comprometimento; estrutura do guia em etapas. Detalhes de planejamento não lidos. Página 'Steps for restoring the forest' lida: cinco etapas — identificar o problema; determinar como recuperar; recuperação inicial isolada de um DC por domínio, limpeza, redefinição de contas privilegiadas e correção de problemas da violação; reimplantar os demais DCs; limpeza final (resolução de nomes e aplicações). Procedimentos detalhados (subpáginas) não lidos. Reconferido em 2026-10-29: a página de entrada descreve falha de toda a floresta que deixa todos os DCs incapazes de funcionar normalmente; não menciona corrupção nem comprometimento, e a expressão 'último recurso' não está nela — a página de etapas registra que, em muitos casos, a recuperação total da floresta deve ser a última opção. Etapa 3: em isolamento, recuperar um DC por domínio, limpá-lo, reconectar os domínios, redefinir contas privilegiadas e corrigir problemas de violações. Os passos minimizam a reintrodução de dados perigosos. A página de procedimentos lista a redefinição das senhas da krbtgt, de relações de confiança e da conta de computador do DC (detalhes não lidos). Rodapé da página de entrada: 'Last updated on 2025-07-11'. Em 2026-10-29: página 'Reset the krbtgt password' (atualizada em 22/05/2025) — redefinir duas vezes, com espera de 10 horas entre as redefinições (tempo de vida máximo padrão de tíquetes de usuário e de serviço; mais, se a política mudou), porque o histórico de senhas da krbtgt é 2.

Módulos: M06, M08, M10, M11, M15 · Leitura: Consulta (prioridade 2).

### The enterprise access model (módulo de treinamento SC-100)

`MS-ENTERPRISE-ACCESS-MODEL` · Microsoft Learn · Atualizado em 2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/training/modules/design-solutions-secure-privileged-access/2-enterprise-access-model)

Página lida em 2026-10-23: planos de dados/workload, gestão e controle; caminhos de acesso de usuários, aplicações e privilegiados; separação de funções entre planos, ativação just-in-time, aprovação, escopo mínimo e contas de emergência. Não compara explicitamente com o modelo de tiers legado. Reconferido em 2026-10-29: tabela de princípios para papéis privilegiados (separação de funções entre planos, ativação just-in-time, aprovação para papéis de alto impacto, escopo mínimo com unidades administrativas, contas de emergência com credenciais únicas e tokens físicos); seção Zero Trust: impor hierarquia para impedir o controle de planos superiores a partir de inferiores. A página não trata de estações de acesso privilegiado, intermediários nem gravação de sessão.

Módulos: M06, M07, M08, M10, M11 · Leitura: Consulta (prioridade 2).

### What is Microsoft Entra Cloud Sync?

`MS-ENTRA-CLOUD-SYNC` · Microsoft · Atualizado em 21/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/identity/hybrid/cloud-sync/what-is-cloud-sync)

Página lida em 2026-10-23: agente de provisionamento com conexões apenas de saída; serviço de provisionamento na nuvem; múltiplos agentes para alta disponibilidade; florestas desconectadas; não é substituto direto de todas as implantações do Connect Sync — usar o guia de decisão.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### What is Conditional Access in Microsoft Entra ID?

`MS-ENTRA-CONDITIONAL-ACCESS` · Microsoft · Atualizado em 27/04/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview)

Página lida em 2026-10-23: sinais de usuário, grupo, agente, localização IP, dispositivo, aplicação, risco e Defender for Cloud Apps; decisões de bloqueio ou concessão com requisitos (MFA, força de autenticação, dispositivo compatível, etc.); aplicado após o primeiro fator; exige Entra ID P1; políticas de risco exigem ID Protection (P2).

Módulos: M10, M07 · Leitura: Consulta (prioridade 2).

### Authentication for Microsoft Entra hybrid identity solutions

`MS-ENTRA-HYBRID-AUTHN` · Microsoft Learn · Atualizada em 09/04/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/identity/hybrid/connect/choose-ad-authn)

Página lida em 2026-10-23 (versão localizada, conteúdo em inglês): recomendação de habilitar PHS em qualquer cenário, como contingência e para detecção de credenciais vazadas; PTA e federação dependem do ambiente local; failover manual. Reconferido em 2026-10-29: PHS em qualquer método (contingência; troca manual pelo Entra Connect; relatório de credenciais vazadas do ID Protection exige PHS; failover só se configurado antes da falha); com PHS, organizações voltaram a operar em horas após ransomware, sem PHS levaram semanas; PTA com um ou mais agentes, três recomendados; federação com dois ou mais AD FS e dois ou mais WAP na DMZ, balanceamento e certificado TLS. A página não trata do certificado de assinatura de tokens. Correção em 2026-10-29 (revisão independente): a tabela comparativa lista, para PHS, só 'Disabled accounts (up to 30-minute delay)'; o texto diz que os estados de senha expirada e conta bloqueada não são sincronizados. PTA e federação aplicam conta desabilitada, bloqueada, expirada, senha expirada e horário de logon.

Módulos: M06, M07, M08, M10, M11 · Leitura: Consulta (prioridade 2).

### Manage emergency access admin accounts — Microsoft Entra ID

`MS-ENTRA-EMERGENCY-ACCESS` · Microsoft Learn · Atualizado em 05/06/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access)

Página lida em 2026-10-29: duas ou mais contas de emergência; métodos sem senha que atendem à MFA obrigatória — passkey (FIDO2), recomendado, ou autenticação baseada em certificado — diferentes dos usados pelos administradores comuns; excluir as contas apenas das políticas de acesso condicional que bloqueiam ou restringem a entrada (políticas em modo de relatório não precisam de exclusão), de preferência por um grupo dedicado; alerta de severidade crítica a cada uso; validação pelo menos a cada 90 dias e após mudanças de equipe ou de assinaturas. Página reconferida em 2026-11-04: validação pelo menos a cada 90 dias, após mudanças de equipe e de assinaturas; teste regular (por exemplo, trimestral) de entrada com a configuração atual de acesso condicional.

Módulos: M10, M11 · Leitura: Consulta (prioridade 3).

### Planning for mandatory multifactor authentication for Azure and other admin portals — Microsoft Entra ID

`MS-AZURE-MANDATORY-MFA` · Microsoft Learn · Atualizado em 03/04/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/identity/authentication/concept-mandatory-multifactor-authentication)

Página lida em 2026-10-29: fase 1 desde outubro de 2024 — MFA para operações no portal do Azure, Entra admin center e Intune admin center (Microsoft 365 admin center desde fevereiro de 2025); fase 2 desde 01/10/2025 — MFA para operações de criação, alteração e exclusão via Azure CLI, Azure PowerShell, app móvel, ferramentas de IaC e REST API (leitura não exige); adiamentos possíveis até 30/09/2025 (fase 1) e 01/07/2026 (fase 2); contas de emergência também precisam de MFA, com passkey (FIDO2) ou autenticação por certificado; identidades de workload (identidades gerenciadas e service principals) não são afetadas; contas de usuário usadas em automação são afetadas e devem migrar para identidades de workload.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### Overview: Cross-tenant access with Microsoft Entra External ID

`MS-ENTRA-CROSS-TENANT-ACCESS` · Microsoft Learn · Atualizado em 28/03/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/external-id/cross-tenant-access-overview)

Página lida em 2026-10-29: as configurações de confiança de entrada determinam se as políticas de acesso condicional confiam nas declarações de MFA, de dispositivo compatível e de dispositivo ingressado no Entra híbrido vindas da organização externa; com a confiança em MFA, as políticas continuam aplicadas, mas o usuário que já fez MFA no locatário de origem não a repete.

Módulos: M10 · Leitura: Consulta (prioridade 3).

### OpenID Connect reference — GitHub Actions

`GITHUB-ACTIONS-OIDC` · GitHub Docs · Consultado em 04/11/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.github.com/en/actions/reference/security/oidc)

Página lida em 2026-11-04: quando o job referencia um ambiente, o sub é repo:ORG/REPO:environment:NOME; a forma ref:refs/heads/RAMO só vale quando o job não referencia ambiente e não é pull request; repositórios criados depois de 15/07/2026 usam por padrão um formato imutável com os identificadores do dono e do repositório; repositórios anteriores mantêm o formato antigo salvo opção do dono; o formato imutável não existe no GitHub Enterprise Server. Reconferido em 2026-11-04 (revisão da R5): sem ambiente, eventos pull_request geram sub repo:ORG/REPO:pull_request; ramos e tags usam ref:refs/heads/... e ref:refs/tags/...; repositórios anteriores a 15/07/2026 mantêm o formato antigo salvo adesão na organização ou no repositório; formato imutável repo:OWNER@OWNER-ID/REPO@REPO-ID:ref:refs/heads/BRANCH. Reconferida em 2026-11-13 (formatos com ambiente, com ramo e imutável, com o exemplo repo:octo-org@123456/octo-repo@456789:ref:refs/heads/main) e passou a ser citada como fonte da M09-L03.

Módulos: M09, M12 · Leitura: Consulta (prioridade 3).

### Protected Users Security Group

`MS-PROTECTED-USERS` · Microsoft Learn · Atualizada em 27/06/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group)

Página lida em 2026-10-29: membros não autenticam por NTLM; Kerberos sem chaves DES ou RC4 (exige AES); sem delegação irrestrita ou restrita; TGT com vida de 240 minutos; não adicionar contas de serviço nem de computador ao grupo.

Módulos: M08 · Leitura: Consulta (prioridade 3).

### What are managed identities for Azure resources?

`MS-ENTRA-MANAGED-IDENTITIES` · Microsoft · Atualizado em 19/08/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview)

Página lida em 2026-10-23: eliminam a gestão de credenciais; credenciais não acessíveis ao desenvolvedor; system-assigned vinculada ao ciclo de vida do recurso; user-assigned compartilhável e recomendada para serviços Microsoft; tokens obtidos pelo SDK sem segredos.

Módulos: M10, M11 · Leitura: Consulta (prioridade 2).

### What is Microsoft Entra Privileged Identity Management?

`MS-ENTRA-PIM` · Microsoft · Atualizado em 23/04/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure)

Página lida em 2026-10-23: papéis do Entra, papéis de recursos do Azure e PIM for Groups; atribuições elegíveis versus ativas. Página pim-how-to-add-role-to-user lida em 2026-10-29 (atualizada em 23/04/2026): não é possível remover a última atribuição ativa de Global Administrator, e atribuições temporárias de Global Administrator não expiram se forem as últimas — proteção contra autobloqueio; a página recomenda conta de emergência com atribuição ativa permanente de Global Administrator. A página não descreve essa proteção para Privileged Role Administrator. Página pim-approval-workflow lida em 2026-11-04: aprovadores podem ser um ou mais usuários ou grupos; a solicitação é resolvida pelo primeiro aprovador que aprova ou nega; aprovações em várias etapas não são suportadas.

Módulos: M10, M06 · Leitura: Consulta (prioridade 2).

### Workload identity federation — Microsoft Entra Workload ID

`MS-ENTRA-WORKLOAD-ID-FED` · Microsoft Learn · Atualizada em 09/04/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://learn.microsoft.com/en-us/entra/workload-id/workload-identity-federation)

Página lida em 2026-10-23: elimina segredos e certificados de workloads externos; correspondência exata (sensível a maiúsculas) de issuer, subject e audience; cenários GitHub Actions, Kubernetes, Google Cloud, AWS e SPIFFE; o escopo da confiança depende da precisão do sujeito e do emissor. Reconferido em 2026-10-29: segredos e certificados exigem armazenamento seguro e rotação, com risco de indisponibilidade ao expirar; issuer, subject e audience com correspondência sensível a maiúsculas; credencial federada em identidade gerenciada atribuída pelo usuário ou registro de aplicação; cenários Kubernetes (inclusive on-premises), GitHub Actions, Google Cloud, AWS, SPIFFE/SPIRE e Azure Pipelines.

Módulos: M06, M10, M11 · Leitura: Consulta (prioridade 2).

### Microsoft's guidance to help mitigate Kerberoasting

`MS-KERBEROASTING-2024` · Microsoft Security Blog · 11/10/2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://www.microsoft.com/security/blog/2024/10/11/microsofts-guidance-to-help-mitigate-kerberoasting)

Artigo lido em 2026-10-23: contas com SPN; quebra offline; gMSA/dMSA; senhas longas e aleatórias; AES; auditoria de SPNs; detecção por tipo de cifra incomum e volume de pedidos. Reconferido em 2026-10-29: gMSA com senhas de 120 caracteres aleatórios; dMSA como geração mais recente, no Windows Server 2025; mínimo de 14 caracteres para senhas de contas de serviço; AES 128 e 256 bits nos tíquetes de serviço e desabilitar RC4 nas contas; RC4 sem sal nem hash iterado; auditar e remover SPNs; detectar tipos de cifra incomuns e muitos pedidos de um mesmo usuário em pouco tempo.

Módulos: M06, M08, M14, M15 · Leitura: Consulta (prioridade 2).

### SP 800-162 — Guide to Attribute Based Access Control (ABAC) Definition and Considerations

`NIST-SP800-162` · NIST · Janeiro de 2014, atualizações de 02/08/2019 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://nvlpubs.nist.gov/nistpubs/specialpublications/NIST.SP.800-162.pdf)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 2 (p. 4–17) | ABAC — conceitos, comparação com ACL e RBAC, componentes da empresa | M06, M07 | **Lido** |
| Sec. 3 (p. 17–26) | Considerações de implantação (custo, governança, atributos, auditoria) | M06 | **Lido** |

PDF lido em 2026-10-23 (Sec. 2–3, parcialmente): ABAC concede ou nega acesso por atributos do sujeito, do objeto e condições de ambiente; ACL e RBAC são casos especiais de ABAC; risco de explosão de papéis no RBAC; responder 'quem pode acessar este objeto' é mais difícil em ABAC. Reconferido no PDF em 2026-10-29 (revisão do Professional): sumário das Seções 2 e 3 (2.4.3 na p. 14; Sec. 3 na p. 17; 3.1.3 na p. 22; 3.2 na p. 25); definições de PDP e PEP (p. 15) e de PIP e PAP (p. 16); autoridades de atributo (2.4.2, p. 13); Natural Language Policies (2.4.1, p. 12); o indivíduo não deve alterar o próprio atributo e fontes autoritativas na declaração de práticas de atributos (3.1.3.3, p. 23); esforço significativo para saber quem acessa um objeto (3.1.2.3, p. 20); serviços de autorização sozinhos não bastam (3.1.2.5, p. 21).

Módulos: M06, M07, M12, M13 · Leitura: Consulta (prioridade 2).

### SP 800-63-4 — Digital Identity Guidelines (com SP 800-63A-4, 63B-4 e 63C-4)

`NIST-SP800-63-4` · NIST · Rev. 4, final (31/07/2025); substitui a SP 800-63-3 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/63/4/final)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| SP 800-63B-4, Sec. 2 | Authentication Assurance Levels (AAL1, AAL2, AAL3) e resistência a phishing | M06 | **Lido** |
| SP 800-63B-4, Sec. 3.1.1 | Senhas: comprimento, composição, troca periódica, lista de bloqueio | M06 | **Lido** |
| SP 800-63B-4, Sec. 3.1.3 | Autenticadores fora de banda; PSTN/SMS restrito; e-mail proibido | M06 | **Lido** |

Página oficial conferida em 2026-10-23 (final de 31/07/2025, substitui a 63-3 de 02/03/2020). Versão HTML da 63B-4 lida até a Sec. 3.2: AAL3 exige autenticador resistente a phishing; AAL2 deve oferecer ao menos uma opção resistente a phishing; autenticadores sincronizáveis (passkeys sincronizadas) não podem ser usados em AAL3; senhas de fator único com no mínimo 15 caracteres; sem regras de composição nem troca periódica; PSTN restrito; e-mail proibido para fora de banda. Escrito para sistemas do governo federal dos EUA. Em 2026-10-29 (HTML da 63B-4): Sec. 2.1 — 'Verifiers SHOULD make multi-factor authentication options available at AAL1'; Sec. 2.2.2 — oferta obrigatória de ao menos uma opção resistente a phishing no AAL2 (Sec. 3.2.5); Sec. 2.3.2 — AAL3 com chave privada não exportável, resistência a phishing e proibição de autenticadores sincronizáveis; Sec. 3.1.1–3.1.5 — senhas, look-up secrets, fora de banda e OTP não são resistentes a phishing. Em 2026-11-04, Sec. 3.1.1.2 da 63B-4 lida na versão HTML oficial (<https://pages.nist.gov/800-63-4/sp800-63b/authenticators>): senhas SHALL ser guardadas com sal e hash por esquema adequado, SHOULD por esquema aprovado (SP 800-132 ou orientação posterior); sal SHALL ter ao menos 32 bits; fator de custo SHOULD ser o mais alto possível; SHOULD iteração adicional com chave, guardada separadamente (SHALL) e de preferência em HSM (SHOULD).

Módulos: M05, M06, M07, M09, M10, M11, M12, M13 · Leitura: Essencial (prioridade 1).

### Security Assertion Markup Language (SAML) V2.0 Technical Overview

`OASIS-SAML2-TECH-OVERVIEW` · OASIS · Committee Draft 02, 25/03/2008 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://docs.oasis-open.org/security/saml/Post2.0/sstc-saml-tech-overview-2.0.html)

Documento lido em 2026-10-23 (Sec. 3–5). É uma visão geral não normativa (Committee Draft); a especificação normativa é o conjunto SAML V2.0 da OASIS. Reconferido em 2026-10-29: sumário das Sec. 3–5; papéis em 3.1; asserções, bindings e perfis em 4.3; SSO iniciado pelo SP em 5.1.2–5.1.3 e pelo IdP em 5.1.4; 5.1.1 registra que no fluxo iniciado pelo IdP nenhuma mensagem AuthnRequest do SP ao IdP está envolvida.

Módulos: M06 · Leitura: Consulta (prioridade 2).

### OpenID Connect Core 1.0 incorporating errata set 2

`OIDC-CORE-1` · OpenID Foundation · Final, errata set 2 (15/12/2023) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://openid.net/specs/openid-connect-core-1_0.html)

Especificação lida em 2026-10-23 (resumo, ID Token e fluxos): iss, sub, aud, exp e iat obrigatórios; fluxos Authorization Code, Implicit e Hybrid. Reconferido em 2026-10-29: resumo ('identity layer on top of the OAuth 2.0 protocol'); Sec. 2 — iss, sub, aud, exp, iat REQUIRED; auth_time obrigatório com max_age; acr e amr OPTIONAL; nonce associa sessão e mitiga repetição; Sec. 3.1.3.7 — validação de iss (correspondência exata), aud, assinatura pelo alg, exp e nonce.

Módulos: M06, M12 · Leitura: Consulta (prioridade 2).

### Microsoft Details NTLM Phase-Out Plan in Windows: How IT Teams Can Prepare

`PETRI-NTLM-2026` · Petri · 02/02/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://petri.com/?p=773920)

Artigo lido em 2026-10-23 (fonte secundária de imprensa especializada): auditoria aprimorada de NTLM, Local KDC e IAKerb, NTLM de rede bloqueado por padrão em versões futuras, com reabilitação possível por política; citação da Microsoft de que desabilitar por padrão não significa remover. Reconferido em 2026-11-04: três fases (visibilidade, alternativas Local KDC/IAKerb, desabilitação por padrão com reabilitação por política), NTLM de rede bloqueado por padrão em versões futuras, frase de que desabilitar não significa remover e ações de preparação. O trecho obtido não exibiu autor e data nem o link da publicação primária da Microsoft; continua fonte secundária.

Módulos: M06, M08 · Leitura: Aprofundada (prioridade 3).

### Deprecated features for Windows client

`MS-WINDOWS-DEPRECATED-FEATURES` · Microsoft Learn · Página viva — linha NTLM anunciada em junho de 2024, atualização de novembro de 2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-05 · [abrir fonte oficial](https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features)

Página oficial lida em 2026-11-05. Linha NTLM (junho de 2024): todas as versões do NTLM, incluindo LANMAN, NTLMv1 e NTLMv2, não estão mais em desenvolvimento ativo e estão obsoletas; o uso continua funcionando na próxima versão do Windows Server e na próxima versão anual do Windows; chamadas a NTLM devem ser substituídas por Negotiate, que tenta Kerberos e só recorre a NTLM quando necessário. Atualização de novembro de 2024 na mesma linha: NTLMv1 removido a partir do Windows 11, versão 24H2, e do Windows Server 2025. O post da Microsoft sobre o plano em fases de desabilitação por padrão (Windows IT Pro Blog, techcommunity.microsoft.com, ID 4489526) foi localizado, mas o texto não pôde ser lido pela ferramenta de verificação; o plano continua sustentado por PETRI-NTLM-2026 (fonte secundária).

Módulos: M06, M08 · Leitura: Consulta (prioridade 2).

### RFC 4120 — The Kerberos Network Authentication Service (V5)

`RFC-4120` · IETF · Julho de 2005 (Standards Track); torna obsoleta a RFC 1510 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://rfc-editor.org/rfc/rfc4120.html)

RFC lida em 2026-10-23 (Sec. 1 e 3, parcialmente). Autores registrados por conhecimento prévio, não conferidos.

Módulos: M06, M08 · Leitura: Consulta (prioridade 3).

### RFC 9700 — Best Current Practice for OAuth 2.0 Security (BCP 240)

`RFC-9700` · IETF · Janeiro de 2025; atualiza RFC 6749, 6750 e 6819 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc9700.html)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 2 | Best Practices (redirect exato, PKCE, implicit, password grant, tokens restritos ao remetente, refresh tokens, audiência) | M06, M12 | **Lido** |

RFC lida em 2026-10-23 (Sec. 2). Autores além de Lodderstedt registrados por conhecimento prévio, não conferidos. Reconferido em 2026-10-29: §2.1 correspondência exata (exceto porta em localhost); §2.1.1 PKCE MUST para clientes públicos, RECOMMENDED para confidenciais, servidores MUST suportar; §2.1.2 implicit SHOULD NOT; §2.2.1 tokens restritos ao remetente SHOULD; §2.2.2 refresh tokens de clientes públicos MUST restritos ou rotacionados; §2.3 audiência SHOULD; §2.4 password grant MUST NOT; §2.5 autenticação de cliente SHOULD, criptografia assimétrica RECOMMENDED; §2.6 respostas de autorização MUST NOT em conexões não cifradas.

Módulos: M06, M07, M12 · Leitura: Essencial (prioridade 1).

### SPIFFE Concepts

`SPIFFE-CONCEPTS` · SPIFFE project (CNCF) · Documentação online (latest) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://spiffe.io/docs/latest/spiffe-about/spiffe-concepts/)

Página lida em 2026-10-23. Reconferido em 2026-10-29: formato spiffe://trust domain/workload identifier; SVID em X.509 ou JWT; tokens suscetíveis a repetição, X.509-SVID aconselhado sempre que possível (JWT pode ser a única opção com proxy L7 no caminho); a Workload API não exige que o workload conheça a própria identidade, sem segredos coimplantados; domínios de confiança distintos para locais ou ambientes com práticas de segurança diferentes (homologação versus produção).

Módulos: M05, M06, M07, M11, M12 · Leitura: Consulta (prioridade 3).

### RFC 9068 — JSON Web Token (JWT) Profile for OAuth 2.0 Access Tokens

`RFC-9068` · IETF · Outubro de 2021 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://rfc-editor.org/rfc/rfc9068.html)

RFC lida em 2026-11-04: Sec. 2.1 — typ at+jwt, assinatura obrigatória, alg none proibido, RS256 suportado; Sec. 2.2 — iss, exp, aud, sub, client_id, iat e jti; Sec. 4 — o servidor de recursos MUST conferir typ, emissor exato, audiência própria, assinatura (rejeitando none) e expiração, e responder invalid_token.

Módulos: M12 · Leitura: Consulta (prioridade 2).

### RFC 8705 — OAuth 2.0 Mutual-TLS Client Authentication and Certificate-Bound Access Tokens

`RFC-8705` · IETF · Fevereiro de 2020 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://rfc-editor.org/rfc/rfc8705.html)

RFC lida em 2026-11-04: Sec. 2.1 (método PKI) e 2.2 (certificado autoassinado registrado); Sec. 3 — token vinculado ao certificado usado no endpoint de token, cnf com x5t#S256, o servidor de recursos MUST conferir o certificado da conexão e responder invalid_token em caso de divergência; Sec. 8 — antes do TLS 1.3, o certificado do cliente trafega sem cifragem no handshake inicial.

Módulos: M12 · Leitura: Consulta (prioridade 2).

### RFC 9449 — OAuth 2.0 Demonstrating Proof of Possession (DPoP)

`RFC-9449` · IETF · Setembro de 2023 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://rfc-editor.org/rfc/rfc9449.html)

RFC lida em 2026-11-04: Sec. 4.2 — prova dpop+jwt com jwk, jti, htm, htu, iat e ath; Sec. 6 — cnf com jkt; Sec. 2 e 11.4 — geração de provas por XSS fora do escopo; Sec. 11.1 e 11.2 — repetição e provas pré-geradas, nonces; Sec. 11.7 — a prova não cobre o corpo; Sec. 7.2 — rejeitar token DPoP apresentado como Bearer; DPoP não é autenticação de cliente.

Módulos: M12 · Leitura: Consulta (prioridade 2).

### RFC 8693 — OAuth 2.0 Token Exchange

`RFC-8693` · IETF · Janeiro de 2020 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://rfc-editor.org/rfc/rfc8693.html)

Reconsultada em 2026-12-17: audience, scope e actor_token são opcionais; a emissão do claim act depende da política do servidor; a troca não dá, sozinha, prova de posse. Antes: RFC lida em 2026-11-04: Sec. 1.1 — personificação (ator indistinguível do sujeito) e delegação (ator com identidade própria); Sec. 2.1 — grant type urn:ietf:params:oauth:grant-type:token-exchange, subject_token, actor_token, resource, audience e scope, com o alerta sobre clientes não autenticados; Sec. 4.1 — claim act; Sec. 5 — escopo e vida útil limitados.

Módulos: M12 · Leitura: Consulta (prioridade 2).

### RFC 7662 — OAuth 2.0 Token Introspection

`RFC-7662` · IETF · Outubro de 2015 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc7662.html)

Sec. 4 lida em 2026-12-16 — o cache da resposta abre uma janela em que um token revogado ainda é aceito.

Módulos: M12 · Leitura: Consulta (prioridade 3).

### RFC 8725 — JSON Web Token Best Current Practices

`RFC-8725` · IETF · Fevereiro de 2020 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://www.rfc-editor.org/rfc/rfc8725.html)

Sec. 3.1, 3.2 e 3.11 lidas em 2026-12-16 — lista de algoritmos definida por quem valida; cada chave com um só algoritmo.

Módulos: M12 · Leitura: Consulta (prioridade 3).

## Application Security

### Using Abuse Case Models for Security Requirements Analysis

`MCDERMOTT-FOX-ABUSE-1999` · Annual Computer Security Applications Conference (ACSAC) · ACSAC 1999 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.ida.liu.se/~TDDC90/literature/papers/mcdermott_acsac99.pdf)

Artigo lido em 2026-10-23 em cópia hospedada por disciplina da Universidade de Linköping (o PDF não exibe o local de publicação; ACSAC 1999 conforme o nome do arquivo e índices bibliográficos). Redistribuição não verificada.

Módulos: M04 · Leitura: Aprofundada (prioridade 3).

### CAPEC — Common Attack Pattern Enumeration and Classification

`MITRE-CAPEC` · MITRE · Catálogo online, lançado em 2007; versão atual não exibida na página Sobre · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://capec.mitre.org/about)

Página Sobre lida em 2026-10-23: catálogo público de padrões de ataque derivados de exploits reais, com mitigações sugeridas. Termos de uso não exibidos nessa página.

Módulos: M04, M12 · Leitura: Consulta (prioridade 3).

### Threats — Microsoft Threat Modeling Tool

`MS-TMT-STRIDE` · Microsoft Learn · Atualizada em 25/08/2022 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats)

Página lida em 2026-10-23 (versão localizada vi-vn, mesmo conteúdo em inglês): definições de Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service e Elevation of Privilege.

Módulos: M04 · Leitura: Consulta (prioridade 2).

### SP 800-190 — Application Container Security Guide

`NIST-SP800-190` · NIST · Final (25/09/2017) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/190/final)

Página oficial conferida; sem revisão mais nova. O boletim ITL de outubro de 2017 (<https://csrc.nist.gov/files/pubs/shared/itlb/itlbul2017-10.pdf>) confirma que a publicação recomenda contramedidas em seis níveis: imagem, registry, orquestrador, container, SO do host e hardware. Texto integral não lido. Texto lido em 2026-11-04 em cópia do PDF oficial (espelho de nvlpubs): Sec. 4.1.1, 4.1.2, 4.1.4 e 4.1.5 (imagens — vulnerabilidades, configuração, segredos, assinatura), 4.2.1 a 4.2.3 (registry), 4.3.1, 4.3.2 e 4.3.4 (orquestrador, separação por sensibilidade), 4.4.1 (runtime) e Executive Summary (sistemas operacionais específicos para containers); Sec. 4.4.3 e 4.5 não lidas. Ainda em 2026-11-04, lidas no PDF oficial (nvlpubs) as Sec. 4.4.3 (configuração do runtime: conformidade automatizada com padrões como o CIS Docker Benchmark, SELinux/AppArmor, seccomp padrão no mínimo), 4.4.4 (ferramentas cientes de containers; raiz somente leitura), 4.4.5 (containers não autorizados: ambientes separados, criação ligada a identidade individual e registrada) e 4.5.1 a 4.5.5 (SO específico, não misturar workloads, atualização de kernel e runtime, auditoria de acesso ao host, montagem mínima do sistema de arquivos do host).

Módulos: M00, M12, M14 · Leitura: Consulta (prioridade 3).

### SP 800-204 — Security Strategies for Microservices-based Application Systems

`NIST-SP800-204` · NIST · Final (07/08/2019); partes 800-204A, B, C e D · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/204/final)

**Conceitos:** Service mesh (204A); ABAC para microsserviços (204B); DevSecOps (204C); Supply chain em CI/CD (204D).

Página oficial conferida. Partes conferidas: 800-204A (maio de 2020, service mesh), 800-204B (agosto de 2021, ABAC com service mesh), 800-204C (março de 2022, DevSecOps com service mesh), 800-204D (fevereiro de 2024, segurança da cadeia de suprimentos em pipelines CI/CD). Conteúdo interno não lido. Usado no Módulo 12 como referência geral de microsserviços; a parte 800-204A (service mesh) e a 800-204D (cadeia de suprimentos em CI/CD) têm registros próprios, com leitura em 2026-11-04.

Módulos: M00, M07, M11, M12 · Leitura: Consulta (prioridade 3).

### Threat Modeling Again, STRIDE per Element

`OSTERMAN-STRIDE-PER-ELEMENT-2007` · Microsoft (blog arquivado no Microsoft Learn) · 10/09/2007 · Leitura online gratuita · redistribuição: não verificada · Parcialmente verificada em 2026-10-23 · [abrir fonte oficial](https://learn.microsoft.com/ru-ru/archive/blogs/larryosterman/threat-modeling-again-stride-per-element)

Texto lido em 2026-10-23: para cada tipo de elemento há um conjunto limitado de categorias STRIDE; todo fluxo de dados está sujeito a Tampering, Information Disclosure e Denial of Service. A tabela completa por elemento está em imagem não legível pela ferramenta — o restante do mapeamento na M04-L02 é apresentado como mapeamento usual, não como citação.

Módulos: M04 · Leitura: Aprofundada (prioridade 3).

### OWASP Application Security Verification Standard (ASVS) 5.0.0

`OWASP-ASVS-5` · OWASP Foundation · 5.0.0 (estável; maio de 2025) · Download gratuito · redistribuição: permitida pela licença · Verificada em 2026-12-17 · [abrir fonte oficial](https://owasp.org/www-project-ASVS/)

Em 2026-12-17, lidos na tag v5.0.0_release os capítulos V8 e V16 (requisitos 8.2.2 e 16.3.2) e os requisitos 1.2.4 e 6.3.3. Antes: Página do projeto conferida: versão 5.0.0 estável; licença Creative Commons Attribution-ShareAlike 4.0 International; fonte oficial no GitHub OWASP/ASVS e site asvs.owasp.org. Data de lançamento não exibida na página do projeto (confirmada depois no site asvs.owasp.org, ver abaixo). Estrutura conferida em fonte secundária (quality.arc42.org, 2026-10-23): 17 capítulos (V1 Encoding and Sanitization a V17 WebRTC, incluindo V2 Validation and Business Logic, V6 Authentication, V8 Authorization, V15 Secure Coding and Architecture, V16 Security Logging and Error Handling); níveis cumulativos L1, L2 e L3; identificadores <capítulo>.<seção>.<requisito>, citados com a versão (ex.: v5.0.0-6.2.1); lançamento em maio de 2025. Reconferido em 2026-10-28 no site oficial asvs.owasp.org: versão estável 5.0.0 publicada em 30/05/2025, licença CC BY-SA 4.0 e formato de identificador v<versão>-<capítulo>.<seção>.<requisito>. Capítulos e descrição dos níveis continuam conferidos só em fonte secundária (o repositório no GitHub não pôde ser lido pela ferramenta). Em 2026-11-04 (revisão da R5): rebaixado para Partially Verified — versão 5.0.0, data de 30/05/2025, licença e formato dos identificadores confirmados na fonte oficial; lista de capítulos e caráter cumulativo dos níveis conferidos só em fonte secundária. Em 2026-11-04, texto do padrão conferido no repositório oficial (github.com/OWASP/ASVS, tag v5.0.0_release, pasta 5.0/en): 17 capítulos, de V1 Encoding and Sanitization a V17 WebRTC; três níveis, com L2 exigindo todos os requisitos L1 e L2; identificador <capítulo>.<seção>.<requisito> e forma versionada v<versão>-<identificador>; requisitos 1.2.5 (injeção de comandos do SO) e 6.2.1 (senha com no mínimo 8 caracteres, 15 fortemente recomendados), ambos L1. A estrutura deixa de depender de fonte secundária.

Módulos: M00, M04, M05, M06, M12, M14 · Leitura: Consulta (prioridade 2).

### OWASP Developer Guide — Threat Modeling Project

`OWASP-TM-PROJECT` · OWASP Foundation · Página online (Developer Guide) · Leitura online gratuita · redistribuição: permitida pela licença · Verificada em 2026-10-23 · [abrir fonte oficial](https://devguide.owasp.org/en/04-design/01-threat-modeling/01-threat-modeling-project/)

Página lida em 2026-10-23: projeto em status Incubator; pytm e Cornucopia como projetos Production; Threat Dragon como Lab. Licença do Developer Guide: Creative Commons Attribution-ShareAlike 4.0 International.

Módulos: M04, M12 · Leitura: Consulta (prioridade 3).

### Attack Trees

`SCHNEIER-ATTACK-TREES-1999` · Dr. Dobb's Journal · Dr. Dobb's Journal, dezembro de 1999 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.schneier.com/academic/archives/1999/12/attack_trees.html)

Artigo lido em 2026-10-23: objetivo na raiz, formas de alcançá-lo nas folhas; nós OR são alternativas, nós AND são passos necessários; valores booleanos ou contínuos propagados (OR = filho mais barato; AND = soma); bibliotecas de árvores reutilizáveis.

Módulos: M04 · Leitura: Essencial (prioridade 2).

### Threat Modeling Manifesto

`TM-MANIFESTO` · Threat Modeling Manifesto Working Group · Página online; data não exibida · Leitura online gratuita · redistribuição: permitida pela licença · Verificada em 2026-10-23 · [abrir fonte oficial](https://threatmodelingmanifesto.org/)

**Conceitos:** Quatro perguntas: o que estamos construindo, o que pode dar errado, o que faremos a respeito, fizemos um bom trabalho; Valores: cultura de encontrar e corrigir problemas de design acima de conformidade de checklist; Análise cedo e frequente, em iterações.

Página lida em 2026-10-23. Licença declarada: Creative Commons Attribution 4.0 International (CC BY 4.0).

Módulos: M04, M12 · Leitura: Essencial (prioridade 1).

### NIST SP 800-218 — Secure Software Development Framework (SSDF) Version 1.1

`NIST-SP800-218` · NIST · Final (03/02/2022) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/218/final)

PDF oficial lido em 2026-11-04 (nvlpubs): Abstract (p. iii) — práticas que podem ser integradas a cada implementação de SDLC; Executive Summary (p. vi) — foco nos resultados, não nas ferramentas, e sem prescrever como implementar; Sec. 3 (p. 3) — não pretende criar um checklist; Table 1 (pp. 5–19) — PO.1 a PO.5, PS.1 a PS.3, PW.1, PW.2, PW.4 a PW.9 (PW.3 movido para PW.4) e RV.1 a RV.3. Página de publicações do projeto (atualizada em 06/10/2026) lista a 1.1 como final e a Rev. 1 (versão 1.2) como rascunho de 17/12/2025.

Módulos: M12 · Leitura: Essencial (prioridade 1).

### NIST SP 800-218 Rev. 1 (Initial Public Draft) — SSDF Version 1.2

`NIST-SP800-218R1-IPD` · NIST · Rascunho (17/12/2025) · Download gratuito · redistribuição: não verificada · Parcialmente verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/218/r1/ipd)

Situação conferida em 2026-11-04 na página de publicações do projeto SSDF: rascunho publicado em 17/12/2025, sem versão final até a data da página (06/10/2026). Conteúdo não lido.

Módulos: M12 · Leitura: Consulta (prioridade 3).

### OWASP Software Assurance Maturity Model (SAMM) v2

`OWASP-SAMM-2` · OWASP · Versão 2 (janeiro de 2020) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://owaspsamm.org/release-notes-v2/)

Página do modelo lida em 2026-12-17: cinco funções e as 15 práticas, com os nomes. Antes: Notas de versão lidas em 2026-11-04: cinco funções de negócio (Governance, Design, Implementation, Verification, Operations), 15 práticas de segurança, cada uma com dois streams, e três níveis de maturidade. Nomes das práticas não conferidos (a página cita só Defect Management, em Implementation).

Módulos: M12 · Leitura: Consulta (prioridade 2).

### OWASP API Security Top 10 — 2023

`OWASP-API-TOP10-2023` · OWASP · Edição 2023 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://owasp.org/API-Security/editions/2023/en/0x00-toc/)

API1:2023 reconsultada em 2026-12-17: comparar o identificador da sessão com o do parâmetro resolve só uma parte pequena dos casos; a verificação vale em toda função que usa entrada do cliente para alcançar um registro. Antes: Sumário lido em 2026-11-04 (o endereço redireciona para api-security.owasp.org): API1:2023 a API10:2023, com os nomes oficiais; edição 2023 como a atual, sem edição mais nova listada. Página do API1:2023 lida — recomendações de prevenção: mecanismo de autorização baseado em políticas e hierarquia de usuários, verificação da ação no registro, identificadores aleatórios, testes de autorização e não liberar mudanças que façam os testes falharem.

Módulos: M12, M14 · Leitura: Essencial (prioridade 1).

### NIST SP 800-204A — Building Secure Microservices-based Applications Using Service-Mesh Architecture

`NIST-SP800-204A` · NIST · Final (maio de 2020) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/204/a/final)

PDF oficial lido em 2026-11-04: SM-DR2 e SM-DR6 (Sec. 4.1), SM-DR7 (4.2), SM-DR8 e SM-DR10 (4.3), SM-DR12, SM-DR13 e SM-DR16 (4.4), SM-DR21 (4.5). O documento não usa o termo modo estrito.

Módulos: M12 · Leitura: Consulta (prioridade 2).

### NIST SP 800-204D — Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines

`NIST-SP800-204D` · NIST · Final (fevereiro de 2024) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/204/d/final)

PDF oficial lido em 2026-11-04: Sec. 2.1 — SBOMs sozinhos não servem para gestão de vulnerabilidades; Sec. 3.1.1 — estações de desenvolvedores não devem ser confiadas no build; Sec. 5.1.1 — atestações assinadas com chave segura, armazenamento à prova de adulteração; Sec. 5.1.2 — quem aprova merge não aprova o próprio; aprovação para colaboradores externos; Sec. 5.1.4 — ausência de segredos, commits assinados, dependências avaliadas por política; Sec. 5.2.1 — GitOps. O documento cita o SLSA só como palavra-chave e não menciona in-toto.

Módulos: M12, M15 · Leitura: Essencial (prioridade 1).

### SLSA — Supply-chain Levels for Software Artifacts, specification v1.2

`SLSA-1-2` · OpenSSF · Versão 1.2 (aprovada) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://slsa.dev/spec/v1.2/)

Em 2026-12-17, consultadas na v1.2 as páginas Verifying artifacts (o L3 não cobre o comprometimento da própria plataforma de build) e Threats, ameaça E (administrador da plataforma tratado na verificação). Antes: Endereço corrigido em 2026-12-17: `/spec/v1` redireciona para a v1.1; `/spec/v1.2/` mostra a versão 1.2, com estado Approved e as trilhas Build e Source. Antes: Build track basics da v1.2 lida em 2026-12-17: página aprovada, níveis L0 a L3 com o foco de cada um. Antes: Lido em 2026-11-04: as páginas da v1.1 informam que a v1.2 é a versão atual; a página de níveis da v1.2 descreve as trilhas Build e Source; os níveis Build L0 a L3, requisitos e proteção, conferidos na especificação v1.1 (<https://slsa.dev/spec/v1.1/levels>). Ano da v1.2 não conferido. Reconferido em 2026-11-04 (revisão da R5): a página Build track basics da v1.2 (<https://slsa.dev/spec/v1.2/build-track-basics>) detalha os níveis L0 a L3 e indica o L3 para "Most software releases", ressalvando que costuma exigir mudanças significativas nas plataformas de build.

Módulos: M12, M15 · Leitura: Essencial (prioridade 1).

### 2025 Minimum Elements for a Software Bill of Materials (SBOM) — rascunho para consulta pública

`CISA-SBOM-2025` · CISA · Rascunho de agosto de 2025 · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf)

PDF lido em 2026-11-04: rascunho pré-decisório para comentários; 11 campos (SBOM Author, Software Producer, Component Name, Component Version, Software Identifiers, Component Hash, License, Dependency Relationship, Tool Name, Timestamp, Generation Context); novos em relação à NTIA 2021 — hash, licença, ferramenta e contexto de geração; Timestamp em ISO 8601. Superado pela versão final de 29/07/2026: ver CISA-SBOM-2026. Mantido como registro histórico.

Módulos: M12, M15 · Leitura: Consulta (prioridade 2).

### 2026 Minimum Elements for a Software Bill of Materials (SBOM)

`CISA-SBOM-2026` · CISA, NSA, FBI e agências parceiras · Versão 2.1 (29/07/2026) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://www.cisa.gov/sites/default/files/2026-07/2026_cisa_sbom_minimum_elements_508c.pdf)

PDF conjunto relido em 2026-12-17 (p. 7 e 19) e texto completo na publicação da coautora ASD ACSC: elementos mínimos escritos como "should"; nenhuma exigência nova; elementos adicionais, guarda e codificação fora do escopo. 18 agências autoras. Antes: PDF oficial lido em 2026-12-16 (p. 4, 7, 8, 12 a 14 e 19) e texto completo na publicação da agência coautora ASD/ACSC. Substitui os elementos mínimos da NTIA de 2021 (p. 4); não cria exigências (p. 7). Tabela 1 (p. 19): 17 campos — 9 de metadados do SBOM e 8 de dados do componente, 10 deles novos. Práticas (p. 13 e 14): atualização dos dados, cobertura sem profundidade mínima, distribuição, informação desconhecida, frequência e dados processáveis por máquina (SPDX e CycloneDX). Sucede o rascunho de 2025 (CISA-SBOM-2025).

Módulos: M12, M15 · Leitura: Consulta (prioridade 2).

### About push protection — GitHub Docs

`GITHUB-PUSH-PROTECTION` · GitHub Docs · Consultado em 04/11/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.github.com/en/code-security/concepts/secret-security/about-push-protection)

Página lida em 2026-11-04: bloqueia envios com segredos antes de chegarem ao repositório; no repositório, exige GitHub Secret Protection e vem desabilitada; quem tem escrita pode contornar informando o motivo, com alerta e registro de auditoria; contorno delegado restringe quem contorna; proteção por usuário habilitada por padrão para repositórios públicos.

Módulos: M12 · Leitura: Consulta (prioridade 3).

### Istio — Security best practices

`ISTIO-SECURITY-BP` · Istio · Página online, sem número de versão · Leitura online gratuita · redistribuição: não verificada · Parcialmente verificada em 2026-12-17 · [abrir fonte oficial](https://istio.io/latest/docs/ops/best-practices/security/)

Em 2026-12-17, consultados os trechos sobre modo permissivo por padrão, mTLS que autentica e não autoriza, negação por padrão, limites da captura de tráfego e políticas de rede como reforço. O fim da página não foi lido. Usada como exemplo de produto, e não como recomendação.

Módulos: M12 · Leitura: Consulta (prioridade 3).

## Data Security

<a id="resolucao-cdanpd-no-15-de-abril-de-2024-regulamento-de-comunicacao-de-incidente-de-seguranca"></a>

### Resolução CD/ANPD nº 15, de 24 de abril de 2024 — Regulamento de Comunicação de Incidente de Segurança

`ANPD-RES-15-2024` · ANPD · 24/04/2024; DOU de 26/04/2024, Seção 1, p. 114–115 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html)

**Conceitos:** Comunicação à ANPD e ao titular em três dias úteis; Critérios de risco ou dano relevante; Registro de incidentes por no mínimo cinco anos.

Texto integral conferido em 2026-10-28 na Biblioteca Digital do Ministério da Justiça (cópia oficial, que declara não substituir o original publicado no DOU), com ementa "Aprova o Regulamento de Comunicação de Incidente de Segurança" e assinatura do Diretor-Presidente: art. 5º, caput e incisos I a VI (risco ou dano relevante quando puder afetar significativamente interesses e direitos fundamentais e, cumulativamente, envolver ao menos um critério — dados sensíveis; de crianças, adolescentes ou idosos; financeiros; de autenticação em sistemas; protegidos por sigilo legal, judicial ou profissional; em larga escala); art. 6º, caput (três dias úteis para comunicar a ANPD, ressalvado prazo previsto em legislação específica), § 1º (contagem a partir do conhecimento pelo controlador de que o incidente afetou dados pessoais), § 3º (complementação fundamentada em vinte dias úteis), § 5º (comunicação pelo controlador, por meio do encarregado) e § 8º (prazos do caput e do § 3º em dobro para agentes de pequeno porte); art. 9º, caput (três dias úteis para comunicar o titular, contados do mesmo conhecimento) e § 6º (em dobro para agentes de pequeno porte); art. 10, caput (registro do incidente, inclusive do não comunicado, por no mínimo cinco anos a partir do registro). O art. 2º da resolução altera o regulamento de agentes de pequeno porte (Resolução CD/ANPD nº 2/2022). A cópia integral não mostra a data de publicação; o registro do mesmo item na Biblioteca Digital do Ministério da Justiça (<https://bibliotecadigital.mj.gov.br/handle/1/12879>, conferido em 2026-10-28) informa a fonte "Diário Oficial da União, Seção 1, p. 114-115" e a data 2024-04-26. A página do próprio Diário Oficial não foi lida. Orientação oficial da ANPD sobre comunicação de incidente de segurança conferida no mesmo dia (gov.br/anpd, página publicada em 23/12/2022 e modificada em 26/08/2026): três dias úteis para a ANPD e os titulares (arts. 6º e 9º), complementação em vinte dias úteis a contar da comunicação, comunicação pelo encarregado ou representante legal por peticionamento eletrônico no SEI!ANPD; a página não trata dos prazos em dobro nem do registro interno. Em 2026-10-28, antes desta conferência, o mesmo texto tinha sido conferido em reprodução integral (Normas Brasil), porque o portal da ANPD estava indisponível.

Módulos: M03, M11, M13, M15 · Leitura: Consulta (prioridade 2).

### Resolução CD/ANPD nº 19, de 23 de agosto de 2024 — Regulamento de Transferência Internacional de Dados

`ANPD-RES-19-2024` · ANPD · Agosto de 2024 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024)

Em 2026-10-23, conteúdo conferido apenas em alerta de escritório de advocacia (Lefosse, <https://lefosse.com/noticias/alerta/transferencia-internacional-de-dados-prazo-para-adocao-das-clausulas-padrao-da-anpd-se-encerra-em-23-de-agosto/>). Em 2026-11-04, texto integral lido em reprodução impressa da página oficial (arquivo hospedado pelo portal Migalhas, que termina com a advertência de que não substitui a versão certificada do DOU); o portal oficial do Planalto bloqueou o acesso nesta data e o texto no DOU não foi lido. Pontos conferidos: ementa (aprova o Regulamento de Transferência Internacional de Dados e o conteúdo das cláusulas-padrão contratuais); Anexo I, art. 1º, I e II (adequação; garantias do controlador por cláusulas contratuais específicas, cláusulas-padrão contratuais e normas corporativas globais) e art. 9º, II; art. 2º, parágrafo único (incorporar as cláusulas-padrão em até 12 meses da publicação); art. 3º, III e IV (transferência como transmitir, compartilhar ou disponibilizar acesso; transferência internacional para país estrangeiro ou organismo internacional); arts. 5º e 6º (caracterização; coleta feita diretamente por agente no exterior não é transferência internacional); art. 17, caput e §§ 1º e 2º (texto das cláusulas ao titular mediante solicitação, em 15 dias; publicação na internet de documento em português com as informações da transferência); art. 32. O texto não trata de computação em nuvem. Ainda em 2026-11-04, lido o texto na página oficial da ANPD (<https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024>), que registra publicação no DOU em 23/08/2024 e retificação de 18/08/2025 e adverte não substituir o DOU: conferidos Resolução art. 1º e art. 2º, parágrafo único (12 meses); Anexo I, art. 1º (I, II a–c, parágrafo único), art. 3º, III e IV, art. 6º, art. 9º (I, II a–c, parágrafo único) e art. 17, §§ 1º e 2º; a página não menciona computação em nuvem. A página de assuntos internacionais da ANPD confirma data e escopo. Texto no DOU não lido (in.gov.br bloqueia a ferramenta). Registro passa a Verified com base na publicação oficial da ANPD. Em 2026-11-13, o campo url passou a apontar para a página oficial da ANPD, que fundamenta a verificação, no lugar da reprodução hospedada pelo portal Migalhas.

Módulos: M11, M13 · Leitura: Consulta (prioridade 2).

### Resolução CD/ANPD nº 32, de 26 de janeiro de 2026 — Reconhecimento da União Europeia como organismo internacional com grau de proteção adequado

`ANPD-RES-32-2026` · ANPD · Janeiro de 2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados)

Conferida em 2026-12-16 em duas publicações da ANPD: a página de transferência internacional (registra o reconhecimento, aponta o texto no DOU e não lista outro país ou organismo) e a versão em inglês da resolução (<https://www.gov.br/anpd/pt-br/centrais-de-conteudo/outros-documentos-e-publicacoes-institucionais/resolucao-no-32-decisao-de-adequacao-uniao-europeia-em-lingua-inglesa.pdf>): art. 1º e parágrafo único (Estados-membros, Islândia, Liechtenstein e Noruega e instituições da União), art. 2º (exclusões), art. 4º (reavaliação em até quatro anos), art. 5º (demais mecanismos do art. 33 preservados) e art. 6º (vigência na publicação). O texto no DOU não foi lido: in.gov.br não respondeu à ferramenta.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### AWS Key Management Service — Developer Guide (overview e concepts)

`AWS-KMS` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)

Páginas overview e concepts lidas em 2026-10-23: chaves protegidas por HSMs validados FIPS 140-3 nível 3, nunca saem do KMS sem cifragem; chaves gerenciadas pelo cliente (política exclusiva do cliente, rotação opcional), gerenciadas pela AWS (rotação anual) e de propriedade da AWS. Também lidas em 2026-10-23: key-policies.html (política de chave como forma principal de controle; exatamente uma por chave; sem permissão na política de chave, políticas IAM que permitem não têm efeito; política padrão habilita IAM; políticas de chave são regionais), kms-cryptography.html (cifragem envelope, root key) e a referência da API GenerateDataKey (retorna cópia em claro e cópia cifrada; apagar a cópia em claro da memória após o uso; guardar a cifrada com os dados). rotate-keys.html lida em 2026-10-23: o KMS retém todo o material de chave anterior e escolhe a versão correta ao decifrar; rotação automática só para chaves simétricas gerenciadas pelo cliente com material gerado pelo KMS; período padrão de 365 dias, configurável; chaves gerenciadas pela AWS rotacionam anualmente. Reconferido em 2026-10-29: key-policy-default.html — a declaração 'Enable IAM User Permissions' dá à conta acesso total à chave e torna eficazes as políticas IAM; administradores da chave não têm permissão de uso, mas, como podem mudar a política de chave e criar grants, 'can give themselves and others AWS KMS permissions not specified in this policy'; rotating-keys-enable.html — rotação automática só para chaves simétricas com material gerado pelo KMS (inclusive multi-Região), período de 90 a 2560 dias, padrão de 365; sem rotação automática para chaves assimétricas, HMAC, com material importado ou em custom key stores; chaves gerenciadas pela AWS giram todo ano; permissão kms:RotateKeyOnDemand existe na política padrão de administradores. Página rotate-keys.html lida em 2026-11-04: rotação automática só para chaves simétricas com material gerado pelo KMS; sob demanda também para material importado; chaves assimétricas, HMAC e em custom key stores só com rotação manual; a rotação não recifra dados e o KMS usa a versão do material que cifrou; período padrão de 365 dias (a faixa permitida não aparece nessa página). Referência da API EnableKeyRotation lida em 2026-11-04: RotationPeriodInDays entre 90 e 2560 dias, padrão de 365 dias — confirma a faixa citada na M09-L05.

Módulos: M09, M10, M11, M13 · Leitura: Consulta (prioridade 2).

### External key stores — AWS KMS Developer Guide

`AWS-KMS-XKS` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html)

Relida em 2026-12-17: cifragem dupla; o KMS entrega a chave de dados em claro ao serviço da AWS, que pode guardá-la por um tempo; depois da revogação, ela funciona até o recurso ser desativado ou a guarda expirar. Antes: Página lida em 2026-10-23: cifragem dupla; cliente responde por disponibilidade, durabilidade e latência; revogação torna o texto cifrado irrecuperável; a AWS afirma que, para a maioria dos clientes, o risco de disponibilidade e latência supera o benefício percebido; RTT recomendado de até 35 ms.

Módulos: M11, M13 · Leitura: Consulta (prioridade 3).

### What is Amazon Macie?

`AWS-MACIE` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)

Página lida em 2026-10-23: identificadores gerenciados e personalizados; achados de dados sensíveis e de política.

Módulos: M09, M11, M13 · Leitura: Consulta (prioridade 3).

### What is AWS Secrets Manager?

`AWS-SECRETS-MANAGER` · AWS · Documentação online; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)

Página lida em 2026-10-23: substitui credenciais embutidas por chamada em tempo de execução; rotação automática (gerenciada ou por Lambda); cifragem com KMS. Página rotating-secrets.html lida em 2026-10-23: rotação gerenciada sem Lambda para a maioria dos segredos gerenciados; rotação externa gerenciada para parceiros; rotação por função Lambda para os demais. Página rotate-secrets_managed.html lida em 2026-11-04 (revisão independente): rotação gerenciada só para credenciais do usuário mestre do Aurora, do RDS e do DocumentDB, senha de administrador do Redshift, certificados do ECS Service Connect e segredos de parceiros; demais segredos por função Lambda; a página recomenda que a aplicação use usuário de banco com privilégio mínimo, e não o usuário mestre, com a estratégia de usuários alternados.

Módulos: M09, M11 · Leitura: Consulta (prioridade 3).

### CA/Browser Forum — Ballot SC081v3: Introduce Schedule of Reducing Validity and Data Reuse Periods

`CABF-SC081` · CA/Browser Forum · Aprovada; votação encerrada em 11/04/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)

Página oficial conferida: aprovada (emissores 25 sim, 0 não, 5 abstenções; consumidores 4 sim); validade máxima de 398 dias para 47 dias, com reduções de março de 2026 a março de 2029. Etapas intermediárias conferidas em 2026-12-16 nos Baseline Requirements do próprio fórum (versão 2.2.6, seção 6.3.2; antes, em fonte secundária): 200 dias a partir de 15/03/2026, 100 dias a partir de 15/03/2027 e 47 dias a partir de 15/03/2029.

Módulos: M01, M11, M13 · Leitura: Consulta (prioridade 2).

### Cloud External Key Manager

`GCP-CLOUD-EKM` · Google Cloud · Atualizado em 22/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/kms/docs/ekm)

Relida em 2026-12-17: chave nunca guardada no Google; o parceiro recebe o dado já cifrado pelo Cloud KMS; o acesso é concedido e revogado no gerenciador externo. Antes: Página lida em 2026-10-23: chave nunca enviada ao Google; perda de acesso à chave pode tornar dados irrecuperáveis; preferir EKM via VPC para disponibilidade; parceiros Fortanix, Futurex e Thales. Reconferido em 2026-11-04 (atualizada em 27/10/2026): cada pedido ao parceiro inclui um campo com o motivo (Key Access Justifications), e o parceiro pode permitir ou negar conforme o código; a chave fica no sistema externo e nunca é enviada ao Google; perdido o acesso a qualquer das chaves, os dados não podem ser recuperados; para melhor disponibilidade, considerar Cloud EKM via VPC ou chaves do Cloud HSM.

Módulos: M11, M13 · Leitura: Consulta (prioridade 3).

### Overview of VPC Service Controls

`GCP-VPC-SC` · Google Cloud · Atualizado em 22/10/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.cloud.google.com/vpc-service-controls/docs/overview)

Página lida em 2026-10-23: perímetros em torno de recursos; níveis de acesso; regras de entrada e saída; modo dry-run; complementa o IAM, com recomendação de usar ambos. Página ingress-egress-rules lida em 2026-11-04: egressTo.resources aceita projetos, pastas ou organizações (ou curinga), não buckets individuais; externalResources só para S3, Azure Blob e ADLS Gen2 usados por BigQuery Omni ou catálogo federado.

Módulos: M10, M11, M13 · Leitura: Consulta (prioridade 3).

### Lei nº 13.709, de 14 de agosto de 2018 — Lei Geral de Proteção de Dados Pessoais (LGPD), texto compilado

`LGPD-L13709` · Presidência da República (Planalto) · Texto compilado com alterações até a Lei nº 15.352, de 2026 · Leitura online gratuita · redistribuição: permitida pela licença · Verificada em 2026-12-17 · [abrir fonte oficial](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Art. 5º, II | Definição de dado pessoal sensível | M13 | **Lido** |
| Art. 6º | Princípios (finalidade, adequação, necessidade, livre acesso, qualidade, transparência, segurança, prevenção, não discriminação, responsabilização) | M03, M13 | **Lido** |
| Art. 7º | Bases legais para tratamento | M13 | **Lido** |
| Art. 46 | Medidas de segurança técnicas e administrativas | M03, M13 | **Lido** |
| Art. 48 | Comunicação de incidente de segurança à ANPD e ao titular | M03, M13, M15 | **Lido** |
| Art. 50 | Boas práticas e programa de governança em privacidade | M03, M13 | **Lido** |

Art. 19 e art. 18, § 6º, reconsultados no Planalto em 2026-12-17: inciso I, formato simplificado, imediatamente; inciso II, declaração clara e completa, em até 15 dias do requerimento. Antes: Em 2026-12-17, lidos no Planalto os arts. 18 (§ 6º: informar de imediato os agentes com quem houve uso compartilhado) e 19 (II: declaração completa em até 15 dias, para confirmação e acesso; sem número de dias para eliminação). Do art. 7º, só o caput e os incisos I e II. Antes: Texto oficial do Planalto conferido. Sem licença aplicável: a Lei nº 9.610/1998, art. 8º, IV (texto do Planalto conferido em 2026-10-23), exclui da proteção autoral 'os textos de tratados ou convenções, leis, decretos, regulamentos, decisões judiciais e demais atos oficiais'. Reconferido em 2026-10-28 no Planalto: arts. 5º, II; 11, caput; 37, caput; 46, caput e § 2º (desde a fase de concepção); 48, caput; 49. Em 2026-11-04, com o Planalto inacessível à ferramenta, conferidos na norma atualizada publicada pela Câmara dos Deputados (<https://www2.camara.leg.br/legin/fed/lei/2018/lei-13709-14-agosto-2018-787077-normaatualizada-pl.html>, metadados de 26/02/2026): art. 5º, II, III, XI e XIV; art. 6º, III e VII; art. 12, caput e § 1º; arts. 15 e 16; art. 37; art. 38; art. 46, caput e § 2º; art. 49.

Módulos: M03, M06, M11, M13 · Leitura: Essencial (prioridade 1).

### What is data security posture management (DSPM)?

`MS-WHAT-IS-DSPM` · Microsoft · Página Security 101; data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.microsoft.com/en-us/security/business/security-101/what-is-data-security-posture-management-dspm)

Página lida em 2026-10-23. Texto de fornecedor.

Módulos: M11, M13 · Leitura: Consulta (prioridade 3).

### FIPS 203 — Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM)

`NIST-FIPS-203` · NIST · Final (13/08/2024); relacionados FIPS 204, FIPS 205 e SP 800-227 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/fips/203/final)

**Conceitos:** FIPS 203 (ML-KEM, encapsulamento de chaves); FIPS 204 (Module-Lattice-Based Digital Signature Standard); FIPS 205 (Stateless Hash-Based Digital Signature Standard).

Páginas oficiais conferidas: FIPS 203, 204 (Module-Lattice-Based Digital Signature Standard) e 205 (Stateless Hash-Based Digital Signature Standard), todos de 13/08/2024. Nota de planejamento de 17/11/2025 sobre errata do FIPS 203.

Módulos: M01, M13 · Leitura: Consulta (prioridade 2).

### NIST IR 8547 — Transition to Post-Quantum Cryptography Standards (Initial Public Draft)

`NIST-IR-8547` · NIST · Initial Public Draft (12/11/2024); substituído pela versão final · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/ir/8547/ipd)

Página conferida: rascunho público; comentários encerrados em 10/01/2025. Datas propostas de descontinuação não foram lidas. Tratar como proposta, não como requisito. Em 2026-11-04 (revisão da R5): substituído pela versão final de 27/10/2026, registro NIST-IR-8547-FINAL; este registro descreve só o rascunho de 2024.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### SP 1800-16 — Securing Web Transactions: TLS Server Certificate Management

`NIST-SP1800-16` · NIST NCCoE · Final (16/06/2020), volumes A–D · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/1800/16/final)

Página oficial conferida: volumes A (resumo executivo), B (riscos e boas práticas), C (arquitetura) e D (guias). Conteúdo não lido.

Módulos: M01, M13 · Leitura: Aprofundada (prioridade 2).

### SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management: Part 1 – General

`NIST-SP800-57-PT1-R5` · NIST · Rev. 5, final (04/05/2020) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

Em 2026-12-17, lidas a Sec. 5.3 (a partir da p. 35; a Sec. 5.3.1 lista os fatores que afetam o período) e a Tabela 1 (p. 46 a 48): chave simétrica de cifragem de dados com até 2 anos de uso pelo originador e até 3 anos além disso para o destinatário. Antes: Página oficial conferida; sem revisão mais nova mencionada; substitui a Rev. 4 (2016). Conteúdo interno não lido nesta revisão. PDF lido em 2026-11-04 (<https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf>), em partes: glossário da Sec. 2.1 (período criptográfico, períodos de uso pelo originador e pelo destinatário, chave de cifragem de dados, chave de cifragem de chaves, estados pré-ativação, ativa, suspensa, desativada, comprometida e destruída) e Sec. 5.2 (uma chave para uma única finalidade, com as razões). Tabela 1 e Sec. 5.3 não alcançadas pela ferramenta. Em 2026-11-04, nova tentativa: o texto extraído do PDF termina na Sec. 5.2; a Sec. 5.3 e a Tabela 1 continuam não lidas. Nenhuma afirmação das aulas depende delas (a M13-L04 não cita períodos sugeridos).

Módulos: M01, M09, M11, M13 · Leitura: Essencial (prioridade 1).

### SP 800-57 Part 1 Rev. 6 (Initial Public Draft) — Recommendation for Key Management: Part 1 – General

`NIST-SP800-57-PT1-R6-IPD` · NIST · Rascunho público inicial (05/12/2025) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/57/pt1/r6/ipd)

Página oficial lida em 2026-12-16; o texto do rascunho não foi lido. Comentários até 05/02/2026. Mudanças anunciadas: Ascon e os algoritmos dos FIPS 203, 204 e 205; chaves de estabelecimento e de armazenamento tratadas em separado; prazos de aprovação de algoritmos remetidos à SP 800-131A; seção sobre armazenamento de material de chave. A Rev. 5 segue como versão final.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### NIST IR 8547 — Transition to Post-Quantum Cryptography Standards

`NIST-IR-8547-FINAL` · NIST · Final (27/10/2026) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://csrc.nist.gov/pubs/ir/8547/final)

Relido em 2026-12-17: Tabela 2 da versão final traz "≥ 112 bits of classical security strength" para ECDSA e RSA e "≥ 128" para EdDSA, com a mesma data para todos; Sec. 3.2.2 — assinatura dupla só é válida se todas as componentes conferirem. Antes: Página oficial lida em 2026-11-04: final de 27/10/2026 (rascunho de 12/11/2024 no registro NIST-IR-8547). PDF lido (aprovado pelo Editorial Review Board em 21/10/2026): Sec. 4.1.1 e Tabela 2 — assinaturas RSA e ECDSA com 112 bits ou mais e EdDSA descontinuadas depois de 2030 e proibidas depois de 2035; Sec. 4.1.2 e Tabela 4 — o mesmo para DH e MQV em corpos finitos e curvas elípticas, ML-KEM-768 como padrão; Sec. 4.1.3 — padrões simétricos de 112 bits proibidos em 2030; Sec. 1 e 4 — sistemas federais de alto valor e alto impacto com estabelecimento de chaves pós-quântico até 31/12/2030 e assinaturas até 31/12/2031; Sec. 3.2 — híbridos como medida temporária; Sec. 4.2 — orientação de TLS híbrido na próxima revisão da SP 800-52. Apoia a EO 14412 e o memorando OMB M-26-15. Reconferido em 2026-12-16: PDF oficial (Tabela 2, p. 15, e Tabela 4, p. 16 e 17: descontinuados depois de 2030 e proibidos depois de 2035) e histórico da página do NIST (rascunho em 12/11/2024, final em 27/10/2026). Em 03/12/2026 o NIST anunciou revisão do calendário: ver NIST-PQC-STATEMENT-2026-12.

Módulos: M01, M13 · Leitura: Essencial (prioridade 1).

### NIST Statement on Implications of Recent Research on Cryptographic Security

`NIST-PQC-STATEMENT-2026-12` · NIST · Declaração de 03/12/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)

Página oficial lida em 2026-12-16: o NIST avalia os padrões vulneráveis à computação quântica e publicará em breve um calendário de descontinuação revisado e mais rigoroso; sem datas. Declara manter a confiança nos seus padrões pós-quânticos.

Módulos: M01, M13 · Leitura: Consulta (prioridade 2).

### NIST SP 800-52 Rev. 2 — Guidelines for the Selection, Configuration, and Use of TLS Implementations

`NIST-SP800-52-R2` · NIST · Final (agosto de 2019) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-52r2.pdf)

PDF lido em 2026-11-04: Sec. 3.1 — servidores com TLS 1.2 e suporte a TLS 1.3 até 01/01/2024; servidores só governamentais sem TLS 1.0, SSL 3.0 e SSL 2.0; TLS 1.0 e 1.1 desencorajados nos demais; Sec. 3.3.1 — cifras com algoritmos aprovados, preferência por chaves efêmeras e AEAD, 3DES não permitido, suítes de TLS 1.3 listadas; Sec. 3.3.3 — pelo menos 112 bits; Sec. 3.2 — certificados X.509 v3, RSA 2048 ou ECDSA P-256/P-384, validade de até 3 anos, OCSP.

Módulos: M13 · Leitura: Consulta (prioridade 2).

### FIPS 140-3 — Security Requirements for Cryptographic Modules

`NIST-FIPS-140-3` · NIST · Final (22/03/2019) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/fips/140-3/final)

PDF lido em 2026-11-04 (<https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.140-3.pdf>): alinhado à ISO/IEC 19790:2012 (com corrigendo de 2015) e testado pela ISO/IEC 24759:2017, com modificações das SP 800-140 a 800-140F; quatro níveis de segurança qualitativos crescentes; mudança principal em relação às versões anteriores limitada aos requisitos físicos não invasivos. Requisitos de cada nível não lidos.

Módulos: M13 · Leitura: Consulta (prioridade 2).

### A Technical Analysis of Confidential Computing

`CCC-ABOUT` · Confidential Computing Consortium (Linux Foundation) · Arquivo listado pelo CCC como v1.3; a capa traz v1.2, outubro de 2021 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://confidentialcomputing.io/wp-content/uploads/sites/10/2023/03/CCC-A-Technical-Analysis-of-Confidential-Computing-v1.3_unlocked.pdf)

Registro corrigido em 2026-12-17: a página `/about/` responde 404, e a página inicial não traz a definição formal. O documento técnico, listado em confidentialcomputing.io/resources/white-papers-reports/, traz: Sec. 2.1, p. 4 (proteção de dados em uso pela execução em ambiente de execução confiável, baseado em hardware e atestado) e Sec. 3.1, p. 6 (confidencialidade dos dados, integridade dos dados e integridade do código). O ID foi mantido para não quebrar as citações. Antes: Página lida em 2026-11-04: computação confidencial é a proteção de dados em uso pela execução do processamento em um ambiente de execução confiável baseado em hardware e atestado.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### PCI SSC — Tokenization Product Security Guidelines

`PCI-TOKENIZATION-2015` · PCI Security Standards Council · Versão 1.0 (abril de 2015) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://listings.pcisecuritystandards.org/documents/Tokenization_Product_Security_Guidelines.pdf)

PDF lido em 2026-11-04: documento suplementar que não substitui padrões do PCI SSC (p. 2); não trata do escopo do CDE (p. 4); tipos de token — irreversível autenticável e não autenticável, reversível criptográfico e não criptográfico (pp. 7–8); GT 5 — recuperação do PAN a partir só do token computacionalmente inviável (p. 15); GT 10 — acesso restrito, MFA recomendada (pp. 18–20); domínio 3 — cifragem obrigatória do PAN no cofre (p. 24); RC 2A — controles de acesso para tokenização e destokenização, por papel (pp. 40–41).

Módulos: M13 · Leitura: Consulta (prioridade 2).

### NIST SP 800-38G Rev. 1 (2nd Public Draft) — Methods for Format-Preserving Encryption

`NIST-SP800-38G-R1-2PD` · NIST · Segunda versão preliminar (03/02/2025) · Download gratuito · redistribuição: não verificada · Parcialmente verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/38/g/r1/2pd)

Página oficial lida em 2026-11-04: segunda versão preliminar de 03/02/2025, comentários até 04/04/2025; FF3 deixa de ser especificado após fraqueza no tweak schedule (Beyne); domínio mínimo do FF1 aumentado; inversa do AES não permitida como CIPH; aritmética de ponto flutuante proibida; a SP 800-38G original é de março de 2016, com FF1 e FF3. Texto do rascunho não lido.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### NIST SP 800-188 — De-Identifying Government Datasets — Techniques and Governance

`NIST-SP800-188` · NIST · Final (setembro de 2023) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/188/final)

PDF oficial lido em 2026-12-17: aprovado em 07/09/2023; sumário executivo, Sec. 2.1, 2.2 e 3.2.1 — limites da remoção de identificadores, privacidade diferencial e risco de reidentificação. Sec. 4 não lida. Antes: Anúncio oficial lido em 2026-11-04 (<https://csrc.nist.gov/News/2023/nist-publishes-sp-800-188>): publicado em setembro de 2023, com NIST e Census Bureau; trata de técnicas tradicionais e métodos formais, como privacidade diferencial, e dos limites das técnicas tradicionais; sucede o NIST IR 8053. Texto da publicação não lido.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### NIST SP 800-88 Rev. 2 — Guidelines for Media Sanitization

`NIST-SP800-88-R2` · NIST · Final (26/09/2025); substitui a Rev. 1 (17/12/2014) · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/88/r2/final)

PDF oficial lido em 2026-12-17: métodos clear, purge e destroy (Sec. 3.1); eliminação criptográfica como possível única forma de purge em armazenamento lógico (Sec. 3.1.2) e as suas condições (Sec. 3.2); verificação, validação e certificado (Sec. 4.5 e 4.6). Antes: Página oficial lida em 2026-11-04: final de 26/09/2025, rascunho de 21/07/2025, substitui a Rev. 1. Mudanças e métodos não descritos na página; texto não lido. FAQ oficial (Q5, Q9, Q12 e Q13) lida em 2026-12-16: condições da eliminação criptográfica.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### Learn about data loss prevention simulation mode — Microsoft Purview

`MS-PURVIEW-DLP-SIMULATION` · Microsoft Learn · Atualizado em 14/03/2025 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn)

Página lida em 2026-11-04: simulação mostra o impacto da política antes de aplicá-la e permite ajustar para reduzir falsos positivos sem afetar usuários; recomendada na implantação de políticas novas e para testar mudanças; itens e alertas da simulação ficam separados; até 15 dias de execução e 30 de retenção; locais citados incluem SharePoint Online, OneDrive, Exchange, Teams, dispositivos e itens do Fabric.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### Using server-side encryption with AWS KMS keys (SSE-KMS)

`AWS-S3-SSE-KMS` · AWS · Página lida em 2026-12-16 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html)

Lida em 2026-12-16 — baixar um objeto com SSE-KMS exige kms:Decrypt na chave; gravar exige kms:GenerateDataKey.

Módulos: M01, M09, M10, M13 · Leitura: Consulta (prioridade 3).

### Customer-managed encryption keys — Cloud Storage

`GCP-STORAGE-CMEK` · Google Cloud · Página lida em 2026-12-16 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs.cloud.google.com/storage/docs/encryption/customer-managed-keys)

Lida em 2026-12-16 — o agente de serviço decifra o objeto para o solicitante; sem a chave, a leitura falha para todos.

Módulos: M01, M10, M13 · Leitura: Consulta (prioridade 3).

### Customer-managed Cloud KMS keys — BigQuery

`GCP-BQ-CMEK` · Google Cloud · Página lida em 2026-12-16 e 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption)

Lida em duas partes, 2026-12-16 e 2026-12-17 — o papel na chave é da conta de serviço do BigQuery; quem tem permissão na tabela lê o dado mesmo sem acesso à chave; a perda de acesso vale em até uma hora; com 60 dias seguidos sem a chave, a tabela pode ser apagada.

Módulos: M10, M11, M13 · Leitura: Consulta (prioridade 3).

### Column-level encryption with Cloud KMS keys — BigQuery

`GCP-BQ-COLUMN-ENCRYPTION` · Google Cloud · Página lida em 2026-12-16 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://docs.cloud.google.com/bigquery/docs/column-key-encrypt)

Lida em 2026-12-16 — só com acesso à tabela, o usuário vê texto cifrado; o texto em claro exige também permissão na chave.

Módulos: M10, M13 · Leitura: Consulta (prioridade 3).

### Customer-managed keys for Azure Storage encryption

`AZURE-STORAGE-CMK` · Microsoft Learn · Página lida em 2026-12-16 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/storage/common/customer-managed-keys-overview)

Lida em 2026-12-16 — wrapkey, unwrapkey e get são da identidade gerenciada da conta, e não do cliente; chave desabilitada nega o acesso a todos, com erro 403.

Módulos: M01, M10, M13 · Leitura: Consulta (prioridade 3).

### Managed HSM access control e soft-delete overview

`AZURE-MHSM-ACCESS` · Microsoft Learn · Páginas lidas em 2026-12-16 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://learn.microsoft.com/en-gb/azure/key-vault/managed-hsm/access-control)

Lidas em 2026-12-16 — quem tem Contributor na assinatura pode excluir o HSM, mas não acessar as chaves; o Administrador Global pode atribuir o papel de administrador do HSM; exclusão reversível sempre ativa, de 7 a 90 dias; proteção contra eliminação opcional e desligada por padrão.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### Accessing AWS Key Management Service — eventual consistency

`AWS-KMS-CONSISTENCY` · AWS · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html)

Lida em 2026-12-17 — mudanças costumam valer em poucos segundos e, em alguns casos, levam minutos.

Módulos: M09, M13 · Leitura: Consulta (prioridade 3).

### Reducing the cost of SSE-KMS with Amazon S3 Bucket Keys

`AWS-S3-BUCKET-KEY` · AWS · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-key.html)

Lida em 2026-12-17 — pedidos que reaproveitam a chave de bucket não chamam o KMS nem conferem a política da chave; a duração não é informada.

Módulos: M09, M13 · Leitura: Consulta (prioridade 3).

### Encrypting Amazon RDS resources

`AWS-RDS-ENCRYPTION` · AWS · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html)

Relida em 2026-12-17: retirar do principal o acesso à chave não afeta um banco em execução; com réplica de leitura, estado terminal direto; o RDS cria um snapshot final, e restaurar exige reativar a chave. Antes: Lida em 2026-12-17 — decifração transparente para o cliente do banco; com a chave desativada, a instância fica recuperável por sete dias, e as que têm réplica de leitura vão direto ao estado terminal.

Módulos: M01, M09, M10, M13 · Leitura: Consulta (prioridade 3).

### Cloud KMS resource consistency

`GCP-KMS-CONSISTENCY` · Google Cloud · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/kms/docs/consistency)

Lida em 2026-12-17 — versão desativada continua utilizável por até um minuto, em geral, e por horas em casos excepcionais; reabilitar tem efeito imediato.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### Enable and disable keys — AWS KMS Developer Guide

`AWS-KMS-DISABLE` · AWS · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.aws.amazon.com/kms/latest/developerguide/enabling-keys.html)

Lida em 2026-12-17 — a chave desativada deixa de ser utilizável, sujeita à propagação; recursos cifrados com chaves de dados só são afetados quando a chave do KMS volta a ser usada.

Módulos: M09 · Leitura: Consulta (prioridade 3).

### BigQuery audit logs overview

`GCP-BQ-AUDIT-LOGS` · Google Cloud · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/bigquery/docs/reference/auditlogs)

Lida em três partes, em 2026-12-17 — o evento TableDataRead indica a leitura de uma tabela; os jobs aparecem em JobInsertion e JobChange; a identidade de quem chama não é ocultada em acesso bem-sucedido.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Example logs for service accounts — IAM

`GCP-SA-AUDIT-EXAMPLES` · Google Cloud · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/iam/docs/audit-logging/examples-service-accounts)

Lida em 2026-12-17 — com credencial de curta duração, o registro costuma mostrar a conta de serviço e quem criou a credencial, com exceções por serviço; com chave de conta de serviço, mostra a conta e, em geral, o nome da chave. O caso da conta anexada a um recurso não está descrito na página.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### Overview of Key Access Justifications

`GCP-KAJ` · Google Cloud · Página lida em 2026-12-17 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/assured-workloads/key-access-justifications/docs/overview)

Lida em 2026-12-17 — cada operação com a chave leva um código de justificativa, que permite aprovar ou negar; governa só a passagem do dado em repouso para o dado em uso; exige o Assured Workloads.

Módulos: M11 · Leitura: Consulta (prioridade 3).

### VPC Service Controls — Supported products and limitations

`GCP-VPC-SC-PRODUCTS` · Google Cloud · Página online, sem número de versão · Leitura online gratuita · redistribuição: não verificada · Parcialmente verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/vpc-service-controls/docs/supported-products)

Em 2026-12-17, consultada só a linha do BigQuery: salvar resultados no Google Drive é bloqueado a partir do perímetro; se uma regra de entrada dá acesso, o usuário pode consultar e salvar o resultado em arquivo local pelo console. O restante da página não foi lido. Verificação documental: nenhum serviço foi testado.

Módulos: M10, M13 · Leitura: Consulta (prioridade 3).

### Cloud Workstations — Set up security best practices

`GCP-WORKSTATIONS` · Google Cloud · Página online, sem número de versão · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://docs.cloud.google.com/workstations/docs/set-up-security-best-practices)

Consultada em 2026-12-17: perímetro de serviço para reduzir exfiltração, bloqueio de SSH direto, retirada do IP público e proxy de saída. A página não trata de área de transferência, download nem impressão. Verificação documental: nenhum serviço foi testado.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### Azure encryption overview

`AZURE-ENCRYPTION-OVERVIEW` · Microsoft · Página online, sem número de versão · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-overview)

Consultada em 2026-12-17: na cifragem no cliente, o provedor não tem acesso às chaves nem decifra; no servidor, três modelos de chave, inclusive com a chave em repositório do cliente. A página não trata da leitura do dado em claro pelo serviço que decifra: essa conclusão é da aula, coerente com as fontes do AWS KMS XKS e do Key Access Justifications.

Módulos: M13 · Leitura: Consulta (prioridade 3).

### Azure confidential computing overview

`AZURE-CONFIDENTIAL-COMPUTING` · Microsoft · Página online, sem número de versão · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-12-17 · [abrir fonte oficial](https://learn.microsoft.com/en-us/azure/confidential-computing/overview)

Consultada em 2026-12-17: com o recurso habilitado e bem configurado, a Microsoft não acessa dados em claro do cliente; o modelo reduz a confiança necessária em operadores, e não a elimina. A página não detalha a atestação nem o código dentro do TEE. Verificação documental: nenhum serviço foi testado.

Módulos: M13 · Leitura: Consulta (prioridade 3).

## Operational Resilience

### Reliability Pillar — AWS Well-Architected Framework (design principles)

`AWS-WA-RELIABILITY` · AWS · Página viva — data não exibida · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/design-principles.html)

**Conceitos:** Automatically recover from failure; Test recovery procedures; Scale horizontally; Stop guessing capacity; Manage change through automation.

Cinco princípios de design conferidos na página.

Módulos: M00, M03, M04, M08, M09, M11, M15 · Leitura: Consulta (prioridade 3).

### CIS Benchmarks

`CIS-BENCHMARKS` · Center for Internet Security · Catálogo vivo; FAQ consultado em 2026-10-23 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://www.cisecurity.org/cis-benchmarks)

FAQ oficial lido: processo de consenso; mais de 100 benchmarks em mais de 25 famílias de produtos (o próprio site cita mais de 140 tecnologias em outro trecho); Level 1 de baixo impacto, Level 2 para defesa em profundidade, perfil STIG substitui o antigo Level 3; PDFs gratuitos, outros formatos para membros. Termos de uso não verificados.

Módulos: M08, M09, M10, M11, M12, M13, M14 · Leitura: Consulta (prioridade 2).

### #StopRansomware Guide

`CISA-STOPRANSOMWARE-GUIDE` · CISA, FBI, NSA e MS-ISAC · Setembro de 2023 (atualiza o guia CISA/MS-ISAC de setembro de 2020) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.cisa.gov/stopransomware/ransomware-guide)

Página lida em 2026-10-23: backups offline e cifrados, testados; golden images; IaC versionado; armazenamento imutável com cautela; vetores iniciais (serviços expostos, credenciais, phishing, malware precursor, terceiros); checklist de resposta em quatro fases. Documento do governo dos EUA; contatos de notificação são dos EUA. Reconferido em 2026-10-29: não expor RDP na web e limitar seu uso, com MFA e registro de tentativas; separar contas administrativas e de usuário; privilégio mínimo; monitorar força bruta e password spraying; desabilitar SMBv1, migrar para SMBv3 e bloquear a porta TCP 445 de entrada e saída; LAPS onde possível em sistemas anteriores ao Windows Server 2019; trocar usuários e senhas administrativos padrão; backups offline e cifrados com teste de disponibilidade e integridade; golden images atualizadas; IaC versionado e auditado; armazenamento imutável com cautela, por não atender a critérios de certas regulações. Guia de setembro de 2023, atualiza o de setembro de 2020. Reaberto em 2026-11-04: edição de setembro de 2023; conferidos backups offline e cifrados, testados; variantes que procuram e apagam ou cifram backups acessíveis; armazenamento imutável com cautela por critérios regulatórios; SMBv1 desabilitado, SMBv3 e bloqueio da porta TCP 445 de entrada e saída no perímetro; LAPS onde possível em sistemas anteriores ao Windows Server 2019 e Windows 10; RDP não exposto, MFA resistente a phishing e registro de tentativas; contas administrativas separadas; lista de aplicações permitidas e/ou EDR em todos os ativos; o termo gerenciado centralmente refere-se ao antivírus, não ao EDR (M08-L05 corrigida).

Módulos: M08, M11, M15 · Leitura: Essencial (prioridade 1).

### MITRE ATT&CK

`MITRE-ATTACK` · MITRE · v20 (outubro de 2026) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://attack.mitre.org/)

Página de atualizações conferida: versão atual v20, de 13/10/2026. Página de táticas Enterprise lida em 2026-10-23 (conteúdo v20.0): 15 táticas — Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Stealth (TA0005), Defense Impairment (TA0112), Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact. Termos de uso (página Legal & Branding) não verificados. Técnicas conferidas nas páginas da v20: T1133 External Remote Services (Persistence, Initial Access), T1078 Valid Accounts (Stealth, Persistence, Privilege Escalation, Initial Access), T1003 OS Credential Dumping, T1087 Account Discovery, T1021 Remote Services, T1685 Disable or Modify Tools (Defense Impairment, 18 técnicas), T1490 Inhibit System Recovery e T1486 Data Encrypted for Impact (Impact). T1558 Steal or Forge Kerberos Tickets (Credential Access) conferida, com subtécnicas .001 Golden Ticket, .002 Silver Ticket, .003 Kerberoasting, .004 AS-REP Roasting e .005 Ccache Files. Reconferido em 2026-10-28: página de versões (v20.0 desde 13/10/2026; v19.2 de 28/04/2026 a 12/10/2026; v18.1 de 28/10/2025 a 27/04/2026); lista de 15 táticas Enterprise; T1078 (Stealth, Persistence, Privilege Escalation, Initial Access), T1133 (Persistence, Initial Access) e T1490 (Impact); página da TA0112 Defense Impairment criada em 14/04/2026 (anterior à v20), com 18 técnicas. As páginas de versões anteriores (/versions/v19, /versions/v18) não puderam ser lidas (robots), então a versão exata em que a tática foi introduzida não foi confirmada. Também em 2026-10-28: T1003 (Credential Access), T1685 (Defense Impairment), T1070 Indicator Removal (Stealth; subtécnicas .003 a .010), T1566 Phishing (Initial Access), T1213 e T1530 (Collection), T1567 (Exfiltration) e T1598 Phishing for Information (Reconnaissance; objetivo de obter dados da vítima, frequentemente credenciais, em vez de executar código). Em 2026-10-29 (v20): T1606.002 Forge Web Credentials: SAML Tokens (Credential Access) — com um certificado de assinatura válido, o adversário forja tokens SAML com quaisquer declarações de permissão. Em 2026-10-29 (v20): T1046 Network Service Discovery (Discovery, TA0007), usada na sequência da avaliação intermediária. Em 2026-10-29 (v20): T1136.003 Create Account: Cloud Account (Persistence) e T1078.004 Valid Accounts: Cloud Accounts (Stealth, Persistence, Privilege Escalation, Initial Access), usadas na Aula 06 do Módulo 9. Em 2026-11-04: a página de data sources informa que elas foram descontinuadas na v18 (outubro de 2025), sem novas data sources; a página de Detection Strategies (v20) as define como abordagens de alto nível para detectar técnicas, que organizam analytics por plataforma. Reconferido em 2026-11-04 (revisão da R5): T1685 (Defense Impairment, TA0112) tem as subtécnicas .001 Disable or Modify Windows Event Log, .002 Disable or Modify Cloud Log, .003 Modify or Spoof Tool UI, .004 Disable or Modify Linux Audit System Log, .005 Clear Windows Event Logs, .006 Clear Linux or Mac System Logs e .007 Impair Autonomous Defenses; a limpeza de logs saiu da T1070.

Módulos: M01, M03, M04, M05, M06, M08, M09, M11, M14, M15 · Leitura: Consulta (prioridade 3).

### NIST IR 8374 Rev. 1 — Ransomware Risk Management: A Cybersecurity Framework 2.0 Community Profile

`NIST-IR-8374-R1` · NIST · Rev. 1, final (11/06/2026); substitui a IR 8374 (2022) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/ir/8374/r1/final)

Página oficial conferida em 2026-10-23 (até então, conteúdo do perfil não lido). PDF lido em 2026-11-04: Sec. 1.1 — dupla extorsão e o dilema de pagar ou restaurar; Sec. 1.2 — seis grupos de dicas (planejar, educar, evitar vulnerabilidades exploráveis, detectar e parar rápido, limitar a propagação com contas padrão, MFA, privilégio mínimo e dados imutáveis, facilitar a recuperação com plano exercitado, backups protegidos e testados e contatos); Sec. 2, Tabela 1 — PR.DS-11 (backups mantidos, protegidos e testados, cópia offline), RC.RP-03 (integridade dos backups verificada antes da restauração), RS.MA-01 (execução imediata do plano para conter exfiltração), RC.RP-01, RC.CO-03/04, RS.CO-02/03, GV.SC-08 (planos de contingência coordenados com fornecedores) e DE.AE-04 (estimativa de impacto como apoio à análise de custo e benefício de pagar o resgate); o perfil não recomenda pagar nem não pagar.

Módulos: M03, M08, M15 · Leitura: Consulta (prioridade 2).

### SP 1800-11 — Data Integrity: Recovering from Ransomware and Other Destructive Events

`NIST-SP1800-11` · NIST NCCoE · Final (setembro de 2020), volumes A–C · Download gratuito · redistribuição: não verificada · Verificada em 2026-12-16 · [abrir fonte oficial](https://www.nccoe.nist.gov/projects/building-blocks/data-integrity/recover)

Página do projeto conferida em 2026-10-23: recuperação de sistemas operacionais, bancos, arquivos, aplicações e configurações com dados precisos, completos e livres de malware; projetos irmãos de identificar/proteger e detectar/responder. Em 2026-12-16, volume B (PDF oficial do NCCoE, <https://www.nccoe.nist.gov/sites/default/files/legacy-files/di-nist-sp1800-11b-final.pdf>) aberto: data de setembro de 2020 confirmada e trechos conferidos — Sec. 5, p. 19 (armazenamento protegido contra escrita), Sec. 4.1.2, p. 16 (frequência de backup), Sec. 5.1.1.3, p. 21 (backup posterior ao ataque contém dados corrompidos) e Sec. 5.1.2.2, p. 22 (última versão íntegra identificada pelos registros). Passa a Verified para essas afirmações e para as da página do projeto; os volumes não foram lidos por inteiro.

Módulos: M08, M11, M15 · Leitura: Consulta (prioridade 3).

### SP 800-128 — Guide for Security-Focused Configuration Management of Information Systems

`NIST-SP800-128` · NIST · Agosto de 2011, atualizações de 10/10/2019 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-29 · [abrir fonte oficial](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-128.pdf)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Sec. 2 (p. 7–12) | Fundamentos de SecCM: definição, quatro fases, baseline, comitê de controle de configuração | M08 | **Lido** |

PDF lido em 2026-10-23 (Sec. 2 e início da Sec. 3). Autores registrados por conhecimento prévio, não conferidos. Reconferido em 2026-10-29 (páginas impressas): SecCM definida na Sec. 2.1.3 (p. 6); quatro fases na Sec. 2.2 (p. 7, confirmada no sumário); CCB como 'check and balance' na Sec. 2.3.3 (pp. 9–10); baseline 'formally reviewed and agreed on' na Sec. 2.3.7 (p. 11). As páginas registradas antes estavam deslocadas em uma unidade.

Módulos: M08, M14 · Leitura: Consulta (prioridade 2).

### SP 800-34 Rev. 1 — Contingency Planning Guide for Federal Information Systems

`NIST-SP800-34-R1` · NIST · Rev. 1, maio de 2010, atualizada em 11/11/2010 · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-28 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

| Localização | Título | Módulos | Situação |
|:---|:---|:---|:---|
| Cap. 3 (p. 13) | Processo de planejamento de contingência em sete etapas | M03 | **Lido** |
| Sec. 3.2 (p. 15–19) | Business Impact Analysis — processos e criticidade, requisitos de recursos, prioridades de recuperação; definições de MTD, RTO e RPO | M03, M12 | **Lido** |
| Sec. 2.2 (p. 8–11) | Tipos de plano (BCP, COOP, comunicação de crise, CIP, resposta a incidentes, DRP, ISCP, OEP) | M03, M12, M15 | **Lido** |

Página oficial conferida; nenhuma revisão mais nova mencionada. Escrito para sistemas federais dos EUA; conceitos de BIA, RTO e RPO são amplamente reutilizados. PDF lido em 2026-10-23 (Cap. 2–3): o RTO normalmente precisa ser menor que o MTD, e o RPO não faz parte do MTD (Sec. 3.2.1, p. 17). Página oficial reconferida em 2026-10-28: Rev. 1 (maio de 2010, atualizada em 11/11/2010), sem revisão nova; o PDF não pôde ser lido pela ferramenta nesta data — as seções citadas seguem a leitura de 2026-10-23.

Módulos: M00, M03, M04, M06, M08, M11, M15 · Leitura: Consulta (prioridade 2).

### SP 800-61 Rev. 3 — Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile

`NIST-SP800-61-R3` · NIST · Final, 03/04/2025; substitui a Rev. 2 (2012) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

Página da publicação conferida em 2026-10-23 (título, data, autores, resumo, substituição da Rev. 2); até então, conteúdo do documento não lido. PDF lido em 2026-11-04 (cerca de 92% do texto): Sec. 1.1 — substitui a SP 800-61r2; Sec. 2.1, Fig. 2 e Tabela 1 — modelo baseado nas seis Funções do CSF 2.0: Govern, Identify e Protect como preparação, 'not part of the incident response itself'; Detect, Respond e Recover como resposta; melhoria contínua em ID.IM; mapeamento das quatro fases da Rev. 2 (Preparation; Detection & Analysis; Containment, Eradication & Recovery; Post-Incident Activity) para as Funções; a Rev. 2 tratava a resposta como atividade separada de um time separado, e agora 'Incident response is now considered a critical part of cybersecurity risk management that should be integrated across organizational operations'; Sec. 2.2 — papéis: liderança, responsáveis pelo tratamento, profissionais de tecnologia, jurídico, relações públicas, RH, segurança física, donos de ativos e terceiros (MSSP, provedores de nuvem) com responsabilidades em contrato.

Módulos: M09, M11, M15 · Leitura: Consulta (prioridade 2).

### SP 800-70 Rev. 5 — National Checklist Program for IT Products: Guidelines for Checklist Users and Developers

`NIST-SP800-70-R5` · NIST · Rev. 5, final (08/05/2026); substitui a Rev. 4 (2018) · Download gratuito · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/70/r5/final)

Página oficial conferida em 2026-10-23: checklists com instruções, procedimentos ou conteúdo executável para configurar, verificar, detectar mudanças não autorizadas e produzir evidência de postura. Mudanças em relação à Rev. 4 não descritas na página.

Módulos: M08 · Leitura: Consulta (prioridade 3).

### SP 800-92 — Guide to Computer Security Log Management

`NIST-SP800-92` · NIST · Final, 13/09/2006 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/92/final)

Página da publicação conferida em 2026-10-23 (título, data, autores, resumo). Documento de 2006; verificar status de revisão antes de citar como prática atual. Conteúdo não lido. Reconferido em 2026-11-04: existe a Rev. 1 em rascunho público inicial (11/10/2023), registro NIST-SP800-92-R1-IPD; a versão de 2006 continua sendo a final.

Módulos: M09, M11, M15 · Leitura: Consulta (prioridade 3).

### Understanding the Open Cybersecurity Schema Framework

`OCSF-UNDERSTANDING` · OCSF Project · Documento no repositório ocsf-docs (branch main) · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-10-23 · [abrir fonte oficial](https://github.com/ocsf/ocsf-docs/blob/main/overview/understanding-ocsf.md)

Documento lido em 2026-10-23: categorias System Activity, Network Activity, Identity & Access Management, Findings, Discovery e Application Activity; agnóstico a formato de armazenamento e ETL.

Módulos: M11, M15 · Leitura: Consulta (prioridade 3).

### Best Practices for Event Logging and Threat Detection

`ASD-EVENT-LOGGING-2024` · ASD's ACSC, CISA e parceiros internacionais · Guia conjunto de agosto de 2024 · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://cisa.gov/resources-tools/resources/best-practices-event-logging-and-threat-detection)

Página da CISA lida em 2026-11-04 (só introdução); texto integral lido na cópia em PDF do IC3 (ic3.gov/CSA/2024/240822.pdf) no mesmo dia; a página do ACSC bloqueia a ferramenta. Fatores: política de registro aprovada pela organização (o que registrar, facilidades, monitoração, retenção, reavaliação, responsabilidades com provedores); conteúdo do registro — carimbo de tempo com milissegundos, tipo de evento, identificador do dispositivo, sessão, IPs de origem e destino, código de estado, usuário, comando executado e identificador único; qualidade acima de volume (PowerShell com script block e module logging; uso de LOLBins no Linux); fonte de tempo confiável, UTC e ISO 8601, sincronização de TI para OT; retenção baseada em risco, lembrando que algumas intrusões levam até 18 meses para serem descobertas, com camadas quente e fria; coleta para repositório central seguro e depois SIEM ou XDR; prioridades — sistemas críticos, serviços expostos, identidade e controladores de domínio, dispositivos de borda, estações administrativas, repositórios de dados, proxies, DNS e e-mail; integridade — transporte seguro (TLS 1.3), acesso por necessidade, armazenamento segmentado, exclusão restrita, SIEM endurecido; LOTL — UEBA, criação de processos com linha de comando, regras para uso anômalo de ferramentas nativas, EDR e caça; nuvem — registrar todas as operações do plano de controle; OT — sensores e captura de rede, IDS em vez de IPS.

Módulos: M15 · Leitura: Essencial (prioridade 1).

### OMB M-26-14 — Ensuring Effective and Efficient Agency Logging and Network Visibility to Defend Against Evolving Cyber Threats

`OMB-M-26-14` · Office of Management and Budget (EUA) · Memorando de 22/05/2026; revoga o M-21-31 · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.whitehouse.gov/wp-content/uploads/2026/05/M-26-14-Ensuring-Effective-and-Efficient-Agency-Logging-and-Network-Visibility-to-Defend-Against-Evolving-Cyber-Threats.pdf)

PDF lido em 2026-11-04: "Effective immediately, OMB Memorandum M-21-31 is rescinded"; logs pesquisáveis por pelo menos 6 meses e recuperáveis por um ano (Apêndice B, item 1); armazenamento pode ser descentralizado, mas disponível ao SOC de nível mais alto (Apêndice B, item 2); sincronização por NTP ou equivalente com fonte rastreável (Apêndice B, item 3); modelo de maturidade em cinco níveis (0 Ineffective a 4 Optimal) medido em cinco elementos — Inventory Visibility, Collection Coverage, Collection Operations, Data Retention e Log Management (Apêndice C); cifragem em trânsito e em repouso e hash periódico para o nível 3; arquitetura de referência de logging da CISA em 90 dias; compartilhamento com CISA e FBI mediante pedido; orientação para IoT e OT. Obrigatório apenas para agências federais dos EUA.

Módulos: M15 · Leitura: Consulta (prioridade 2).

### NIST SP 800-92 Rev. 1 (Initial Public Draft) — Cybersecurity Log Management Planning Guide

`NIST-SP800-92-R1-IPD` · NIST · Rascunho público inicial (11/10/2023); comentários encerrados em 29/11/2023 · Download gratuito · redistribuição: não verificada · Parcialmente verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/92/r1/ipd)

Página oficial lida em 2026-11-04: rascunho, não final; "Log management is the process for generating, transmitting, storing, accessing, and disposing of log data"; define um playbook para planejar melhorias na gestão de logs. Conteúdo do PDF não lido.

Módulos: M15 · Leitura: Consulta (prioridade 3).

### Implementing SIEM and SOAR Platforms: Practitioner Guidance

`ASD-SIEM-SOAR-2025` · ASD's ACSC, CISA e parceiros internacionais · Maio de 2025; série com Executive Guidance e Priority Logs for SIEM Ingestion · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.cyber.gov.au/sites/default/files/2025-05/implementing_siem_and_soar_platforms_-_practitioner_guidance.pdf)

PDF do guia para praticantes lido em 2026-11-04; página da CISA com a série conferida (três documentos). Escopo e prova de conceito com dono do sistema; normalização de campos e sincronização de tempo; lacunas de cobertura aceitas só com avaliação de risco documentada; "Most SIEM pricing models are based on the quantity of logs ingested"; logs sem valor de segurança para armazenamento mais barato e arquitetura com repositório primeiro; ponto de partida de retenção de um ano para eventos administrativos e de segurança e 90 dias para informativos; ajuste contínuo das regras; "A SOAR platform will never replace human incident responders"; SOAR em geral inadequado para ambientes imaturos; linha de base de semanas na implantação; operação interna exige várias pessoas em tempo integral e terceirizar pode criar lacunas; testes regulares de TTPs conhecidas (alterações no AD, dump do LSASS, Golden Ticket, DCSync, C2, reconhecimento interno). Executive Guidance e Priority Logs não lidos.

Módulos: M15 · Leitura: Essencial (prioridade 1).

### Identifying and Mitigating Living Off the Land Techniques

`CISA-LOTL-2024` · CISA, NSA, FBI e parceiros · Guia conjunto de 07/02/2024 · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://media.defense.gov/2024/Feb/07/2003389936/-1/-1/0/JOINT-GUIDANCE-IDENTIFYING-AND-MITIGATING-LOTL.PDF)

PDF lido em 2026-11-04 até cerca de 85% do texto. Registro detalhado de linha de comando, PowerShell e WMI (evento 4688 e Sysmon 1); verificar periodicamente se os logs continuam completos e encaminhados; agregação fora de banda em local write-once, read-many; correlação no SIEM; linhas de base de ferramentas, contas, tráfego e contas privilegiadas; conjunto mínimo de ferramentas administrativas; UEBA; allowlisting de aplicações; em nuvem, registro de todas as operações do plano de controle, inclusive de serviços e regiões não usados, MFA resistente a phishing, acesso privilegiado sob demanda e proteção dos serviços de metadados. O texto se refere ao Azure Active Directory (nome anterior do Entra ID).

Módulos: M15 · Leitura: Consulta (prioridade 2).

### Sigma — Rules (documentação)

`SIGMA-RULES` · SigmaHQ · Documentação consultada em 04/11/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://sigmahq.io/docs/basics/rules.html)

Lido em 2026-11-04: formato genérico e aberto de assinaturas, independente de fornecedor; regras em YAML com logsource (category, product, service), detection, condition, level e tags com prefixo attack. para o ATT&CK; ferramentas convertem a regra em consultas de SIEM.

Módulos: M15 · Leitura: Consulta (prioridade 3).

### NIST SP 800-84 — Guide to Test, Training, and Exercise Programs for IT Plans and Capabilities

`NIST-SP800-84` · NIST · Final (21/09/2006) · Download gratuito · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://csrc.nist.gov/pubs/sp/800/84/final)

Página oficial lida em 2026-11-04: final de 21/09/2006, sem revisão listada no histórico; descreve projeto, desenvolvimento, condução e avaliação de eventos de teste, treinamento e exercício para uma organização. Conteúdo do PDF (tipos de exercício) não lido; documento antigo — conferir prática atual. PDF lido em 2026-11-04 (nvlpubs, Legacy): tabletop é só discussão, sem acionar equipamentos (Sec. 2); exercícios funcionais permitem ao pessoal com responsabilidades operacionais validar os planos em ambiente operacional simulado (Sec. 5); ciclo de quatro fases — projeto, desenvolvimento, condução e avaliação, com relatório pós-ação (Sec. 2.4 e 2.5); setembro de 2006.

Módulos: M15 · Leitura: Consulta (prioridade 3).

### CISA Tabletop Exercise Packages (CTEPs)

`CISA-CTEP` · CISA · Página consultada em 04/11/2026 · Leitura online gratuita · redistribuição: não verificada · Verificada em 2026-11-04 · [abrir fonte oficial](https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages)

Lido em 2026-11-04: mais de 100 pacotes; cada um com objetivos, cenários, perguntas de discussão e material de referência personalizáveis, guias para planejadores, facilitadores e avaliadores e participantes, convite, apresentação, formulário de retorno e modelo de relatório pós-exercício (After Action Report); cenários de cibersegurança incluem ransomware, ameaça interna, phishing e comprometimento de ICS; "Partners can use CTEPs to initiate discussions within their organizations."

Módulos: M15 · Leitura: Exercícios (prioridade 2).

<!-- frameworks:end -->
