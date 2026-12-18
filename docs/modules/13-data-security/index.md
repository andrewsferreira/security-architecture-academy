---
id: M13
title: "Módulo 13 — Data Security Architecture"
description: Arquitetura de segurança de dados — classificação e ciclo de vida, criptografia em repouso, em trânsito e em uso, tokenização, hashing e mascaramento, gestão de chaves com KMS e HSM, DLP e segurança de bancos de dados, governança de dados distribuídos com a LGPD e Zero Trust aplicado a dados.
stage: n4
status: published
prerequisites: [M01, M03, M06, M07, M09]
last_updated: 2026-12-17
reviewed_by: []
approved_by: [Andrews Ferreira]
---

# Módulo 13 — Data Security Architecture { #modulo-13-data-security-architecture }

<div class="saa-lesson-meta" markdown>
<span class="saa-level">Nível 4 — Arquitetura de Segurança Aplicada</span>
<span class="saa-meta">7 aulas · cerca de 8 h de aulas</span>
<span class="saa-status saa-status--published">Published</span>
</div>

## Resumo

!!! abstract "Sobre este módulo"

    Quase todo ataque termina num dado — lido, alterado, cifrado para resgate ou levado embora. Este módulo trata a proteção de dados como arquitetura: decidir quanto vale cada dado e o que muda no tratamento, escolher onde cifrar e contra quem, tirar o dado de onde ele não precisa estar, gerir as chaves que sustentam tudo, controlar por onde ele sai e quem o lê em volume, cumprir a LGPD em sistemas distribuídos e levar ao dado os princípios de Zero Trust.

Ao concluir o módulo, você será capaz de:

- Construir um esquema de classificação com regras de tratamento e controles por fase do ciclo de vida.
- Escolher a camada de cifragem pela ameaça, configurar TLS e planejar a transição pós-quântica.
- Usar tokenização, hashing, cifragem que preserva formato e mascaramento conforme o uso do dado.
- Projetar a gestão de chaves com finalidade única, rotação, separação de funções e disponibilidade.
- Posicionar DLP nos canais de saída e proteger bancos contra a leitura em volume.
- Traduzir a LGPD em requisitos de arquitetura e propagar retenção e direitos dos titulares.
- Aplicar Zero Trust ao acesso a dados, com decisões por atributos e camadas independentes.

## Aulas

<!-- lessons:start -->

| Aula | Tema | Profundidade | Duração |
|:---|:---|:---|:---|
| [Aula 01](01-data-classification-lifecycle.md) | Classificação e ciclo de vida de dados | Fundamental | 60 min |
| [Aula 02](02-encryption-rest-transit-use.md) | Criptografia at rest, in transit e in use | Professional | 75 min |
| [Aula 03](03-tokenization-hashing-masking.md) | Tokenização, hashing e mascaramento | Professional | 60 min |
| [Aula 04](04-kms-hsm-key-rotation.md) | KMS, HSM e rotação de chaves | Professional | 75 min |
| [Aula 05](05-dlp-database-security.md) | Data Loss Prevention e segurança de bancos de dados | Professional | 75 min |
| [Aula 06](06-distributed-data-governance-lgpd.md) | Governança de dados distribuídos, privacidade, retenção e LGPD | Architect | 75 min |
| [Aula 07](07-zero-trust-data.md) | Zero Trust aplicado a dados | Architect | 60 min |

<!-- lessons:end -->

## Mapa do módulo

<figure class="saa-diagram" markdown>

```mermaid
--8<-- "assets/diagrams/m13-module-map.mmd"
```

<figcaption>Figura 1 — Mapa do Módulo 13.</figcaption>
</figure>

## Pré-requisitos

| Pré-requisito | Por quê | Como validar |
|:---|:---|:---|
| [Módulo 1](../01-security-fundamentals/index.md) | Criptografia aplicada, PKI e TLS sustentam as Aulas 02 a 04 | Questões das Aulas 04 e 05 do Módulo 1 |
| [Módulo 3](../03-governance-risk/index.md) | LGPD, análise de impacto e risco sustentam as Aulas 01 e 06 | Exercícios das Aulas 04 e 05 do Módulo 3 |
| [Módulo 7](../07-zero-trust/index.md) | Princípios e verificação contínua sustentam a Aula 07 | Exercício da Aula 04 do Módulo 7 |
| [Módulo 6](../06-iam/index.md) | Contas privilegiadas e identidades de máquina sustentam a Aula 05 | Exercício da Aula 06 do Módulo 6 |
| [Módulo 9](../09-aws/index.md) | KMS e cifragem envelope sustentam a Aula 04 | Exercício da Aula 05 do Módulo 9 |

## Atividades

- Exercício de decisão ao final de cada aula, com matriz de decisão ponderada, pesos justificados, risco residual e as condições que mudariam a escolha. A matriz organiza a comparação; a decisão continua dependendo do julgamento profissional. Requisitos obrigatórios — como os do comitê de privacidade nas Aulas 02 e 04 — funcionam como filtro antes de qualquer soma.
- Cada aula traz a seção "Controles e padrões relevantes", com controles da SP 800-53 Rev. 5 e dos CIS Controls v8.1 e, quando aplicáveis, obrigações legais, que não são voluntárias; critérios de aceite em "Como validar".
- Nenhuma atividade exige criar recursos faturáveis.

## Organizações fictícias usadas no módulo

| Organização | Perfil |
|:---|:---|
| **Lumen Saúde** | Prontuário, laudos e pesquisa com dados genéticos — o fio condutor do módulo. |
| **Aurora Pagamentos** | Dados de cartão, cofre de tokens e escopo PCI DSS. |

## Referências principais do módulo

- Brasil. *Lei nº 13.709/2018 (LGPD)*.
- NIST. *SP 800-52 Rev. 2*; *FIPS 140-3*; *IR 8547 — Transition to Post-Quantum Cryptography Standards* (final, outubro de 2026). <https://csrc.nist.gov/pubs/ir/8547/final>.
- NIST. *SP 800-57 Part 1 Rev. 5 — Recommendation for Key Management*.
- PCI SSC. *Tokenization Product Security Guidelines*.
- NIST. *SP 800-63B-4*, Sec. 3.1.1.2 — armazenamento de senhas.
- NIST. *SP 800-207 — Zero Trust Architecture*; CISA. *Zero Trust Maturity Model 2.0*.
- CIS. *CIS Critical Security Controls v8.1* — Controle 3 (*Data Protection*).

!!! note "Sobre as fontes"

    O módulo se apoia em leis, normas do NIST, diretrizes do PCI SSC e documentação oficial, lidas entre outubro e dezembro de 2026; a data de cada leitura está nas referências das aulas e na Research Library. Os artigos da LGPD foram conferidos na norma atualizada da Câmara dos Deputados e no Planalto (arts. 11, 18, 19 e 48); do art. 7º, só o caput e os incisos I e II. A Sec. 5.3 e a Tabela 1 do SP 800-57, o SP 800-88 Rev. 2 e o SP 800-188 foram lidos nos PDFs oficiais em 2026-12-17. **Limite que permanece:** o rascunho do SP 800-38G Rev. 1 foi conferido só pela página oficial. Nada aqui é aconselhamento jurídico.
