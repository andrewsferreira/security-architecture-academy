---
title: "ADR-003 — Integração com o ERP por API, sem acesso direto ao banco"
description: Decisão de arquitetura do Caso B sobre a integração entre o portal do aluno na AWS e o ERP acadêmico que permanece no colocation — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-11-04
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-003 — Integração com o ERP por API, sem acesso direto ao banco

**Status:** Aceita (exemplo do Caso B) · **Data:** 2026-11-04 · **Decisores:** arquiteta de segurança, diretor de TI · **Consultados:** fornecedor do ERP, líder de desenvolvimento

## Contexto

O ERP acadêmico, em Oracle, fica no colocation por mais 24 meses. Hoje o portal lê o banco do ERP com uma conta de privilégios amplos, e o piloto alcança o colocation por uma VPN de túnel único com rotas para toda a rede. Depois da migração, o portal estará na AWS e precisará consultar matrículas, notas e financeiro.

## Requisitos e riscos relacionados

- REQ-08 e REQ-09 da [solução do caso](solution.md#requisitos-de-seguranca).
- Risco R4.

## Alternativas consideradas

- **A — Conexão direta ao banco, com a VPN atual:** o portal migrado continua lendo o banco pela VPN existente.
- **B — API de integração no colocation:** uma API com operações específicas (consultar notas, matrículas, situação financeira), com permissões mínimas no banco, alcançada por duas VPNs redundantes terminadas no Transit Gateway da conta Network, com rotas mínimas, inspeção e TLS mútuo.
- **C — Réplica de leitura do ERP na AWS:** cópia do banco em banco gerenciado, alimentada por replicação.

| Critério | Peso | A — Banco direto pela VPN atual | B — API pela VPN redundante | C — Réplica na AWS |
|:---|:---|:---|:---|:---|
| Raio de impacto de um portal comprometido | 3 | 1 | 3 | 2 |
| Integridade dos dados do ERP | 3 | 2 | 3 | 1 |
| Esforço e prazo | 2 | 3 | 2 | 2 |
| Desempenho das consultas | 1 | 3 | 2 | 3 |
| **Total ponderado** | | **18** | **24** | **16** |

Pesos: o portal é exposto à internet, e um comprometimento dele não pode alcançar o ERP (peso 3); a integridade das notas e do financeiro também pesa 3; esforço pesa 2; desempenho pesa 1, porque as consultas são de baixo volume — e é o único critério em que C, com a réplica junto do portal, tem a melhor nota. C tem nota 1 em integridade porque duplicaria dados pessoais e financeiros em outro ambiente e criaria uma segunda fonte que pode divergir da oficial; a licença do ERP para replicação também precisaria ser verificada.

## Decisão

Vamos publicar uma **API de integração** no colocation, desenvolvida com o fornecedor do ERP, com uma conta de banco restrita às operações que ela expõe. O portal chama a API por **duas VPNs IPsec** terminadas no Transit Gateway da conta Network, com rotas que anunciam só o endereço da API, inspeção no hub e **TLS mútuo** com certificado do portal. A conexão direta ao banco é encerrada antes do corte do portal.

## Consequências

- **Positivas:** um portal comprometido só alcança as operações da API; a porta do banco deixa de existir para a AWS; cada chamada é registrada com a identidade do portal.
- **Negativas:** há uma API a mais para desenvolver e manter com o fornecedor do ERP; a latência das consultas aumenta; o portal passa a depender da disponibilidade da API e da conexão.
- **Neutras:** a decisão de destino do ERP no mês 18 não muda a interface do portal, que continuará chamando a API.

## Risco residual

Uma indisponibilidade da conexão ou da API deixa o portal sem notas e financeiro. O residual é tratado com cache de leitura de curta duração no portal, com aviso ao aluno, e com a redundância das VPNs. **Dono do risco:** diretor de TI.

## Verificação

- Teste de alcance a partir do portal: só a porta da API; a do banco não responde.
- Teste de queda de um túnel durante consultas: sem interrupção percebida.
- Chamada sem certificado válido: negada.

## Revisão

No mês 18, com a decisão de destino do ERP.

## Relacionamentos

- Usa a conta Network do [ADR-001](adr-001-landing-zone.md).
