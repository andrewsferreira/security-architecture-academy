---
title: "ADR-003 — Integração com o sistema de apólices por API de consulta"
description: Decisão de arquitetura do Caso C sobre a integração entre o sistema de apólices legado da Vértice Seguros e o aplicativo de sinistros na AWS — alternativas, matriz de decisão, consequências e risco residual.
status: published
last_updated: 2026-12-16
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# ADR-003 — Integração com o sistema de apólices por API de consulta

**Status:** Aceita (exemplo do Caso C) · **Data:** 2026-11-04 · **Decisores:** arquiteto de segurança, diretor de TI · **Consultados:** diretor de produtos, fornecedor do sistema de apólices, líder técnico da Rumo

## Contexto

Todas as noites, o sistema de apólices gera um arquivo com as 1,4 milhão de apólices ativas, enviado por SFTP pela internet ao aplicativo de sinistros na AWS, com usuário e senha fixos que três pessoas conhecem. A auditoria apontou a integração. O fornecedor aceita desenvolver uma camada de API em seis meses. O aplicativo de sinistros precisa atender toda a carteira da Vértice até o mês 12.

## Requisitos e riscos relacionados

- REQ-05, REQ-06 e REQ-11 da [solução do caso](solution.md#requisitos-logicos-com-realizacao-por-ambiente).
- Riscos R1 e R5.

## Alternativas consideradas

- **A — API de consulta no datacenter, com mTLS:** o fornecedor desenvolve uma API que responde à consulta de uma apólice; o aplicativo de sinistros a chama pela conexão privada entre a AWS e o datacenter, autenticado por certificado de cliente, só com o que precisa para o sinistro em análise.
- **B — SFTP endurecido:** o arquivo continua, com autenticação por chave por par de sistemas, transporte pela conexão privada e cifragem do arquivo.
- **C — Replicação das apólices para um banco na AWS:** uma ferramenta de replicação mantém uma cópia da base de apólices em um banco gerenciado na conta do aplicativo.

| Critério | Peso | A — API com mTLS | B — SFTP endurecido | C — Replicação para a AWS |
|:---|:---|:---|:---|:---|
| Raio de impacto de um comprometimento | 3 | 3 | 2 | 2 |
| Atualidade dos dados para o sinistro | 3 | 3 | 1 | 2 |
| Esforço em 12 meses | 2 | 2 | 3 | 2 |
| Dependência do legado em tempo de execução | 1 | 2 | 3 | 1 |
| **Total ponderado** | | **24** | **18** | **17** |

Pesos: o raio de impacto é o risco que a auditoria apontou (peso 3); a atualidade pesa 3 porque um sinistro aberto no dia em que a apólice foi emitida ou alterada não pode esperar o arquivo da noite; o esforço pesa 2 pelo prazo do fornecedor; a dependência do legado pesa 1. Em A, a dependência fica com 2 porque o sinistro passa a depender de o legado responder; em B, com 3, porque o aplicativo trabalha com o arquivo da noite anterior mesmo se o legado parar; em C, com 1, porque a replicação acrescenta uma dependência permanente em um componente que precisa conhecer o esquema do banco legado. B e C ficam próximos, com perfis diferentes: B mantém a base inteira em trânsito toda noite; C mantém a base inteira copiada na AWS. Nenhum dos dois reduz a quantidade de dados exposta a um comprometimento do aplicativo.

## Decisão

Vamos integrar o aplicativo de sinistros ao sistema de apólices por **API de consulta no datacenter, com mTLS**, pela conexão privada entre a AWS e o datacenter. O aplicativo consulta a apólice do sinistro em análise e não guarda a base. O certificado de cliente do aplicativo é emitido pela PKI da Vértice, com validade curta e renovação automática. A API registra cada consulta com a identidade do cliente e é limitada por taxa. Até a API ficar pronta, o SFTP continua como **transição**: credencial trocada, acesso restrito aos endereços de origem e registro no SIEM. O SFTP é desligado quando toda a carteira estiver atendida pela API.

## Consequências

- **Positivas:** um comprometimento do aplicativo expõe as apólices consultadas, não a base inteira; os dados do sinistro são os do momento; a credencial fixa desaparece; cada consulta tem dono e registro.
- **Negativas:** o aplicativo de sinistros passa a depender da disponibilidade do sistema de apólices e da conexão híbrida — a recuperação do aplicativo inclui agora o datacenter; o prazo depende do fornecedor; a PKI precisa emitir e renovar certificados para workloads em outro provedor.
- **Neutras:** o time da Rumo continua dono do aplicativo; a Vértice passa a ser dona da API.

## Risco residual

Até o desligamento, previsto para o mês 12 — a API fica pronta no mês 6, e a carteira migra em lotes depois disso —, o SFTP de transição continua transportando a base inteira; a troca de credencial e a restrição de origem reduzem, mas não eliminam, o risco R1. Depois disso, um aplicativo comprometido poderia consultar apólices em volume, dentro do limite de taxa. O residual é tratado com alerta no SIEM para volume de consultas fora do padrão e com o desligamento do SFTP como critério de saída da Onda 3. **Dono do risco:** diretor de TI.

## Verificação

- Chamada à API sem certificado de cliente ou com certificado de outra emissora: negada.
- Inventário de credenciais da integração: nenhuma senha fixa depois do mês 12.
- Consulta em volume acima do limite: bloqueada e alertada no SIEM.
- Queda de um túnel entre a AWS e o datacenter: consultas continuam pelo outro.

## Revisão

No mês 6, com a entrega do fornecedor, e quando o SFTP for desligado; depois, anualmente.

## Relacionamentos

- Usa a identidade de workload e o REQ-06 definidos no [ADR-002](adr-002-common-policies.md).
- Depende da conectividade da Onda 2 da [solução do caso](solution.md#plano-de-implementacao).
