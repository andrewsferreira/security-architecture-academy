"""Erratas E-04 e E-05: chave gerenciada não é, por si só, barreira contra quem lê o dado.

Cobre as duas páginas já publicadas e as páginas da R5 com o mesmo tema. São testes de conteúdo: mostram que
a regra está escrita e que as contas fecham. Não provam o comportamento de um serviço de nuvem.
"""
from __future__ import annotations

import re

import pytest

from _common import DOCS, read_front_matter

LESSON = DOCS / "modules/01-security-fundamentals/04-applied-cryptography.md"
BLUEPRINT = DOCS / "artifacts/hybrid-security-architecture-blueprint.md"
EXERCISE = LESSON.read_text(encoding="utf-8").split("## Exercício de tomada de decisão", 1)[1].split("\n## ", 1)[0]
PAGE = BLUEPRINT.read_text(encoding="utf-8")
TEMPLATE, EXAMPLE = PAGE.split("## Exemplo preenchido", 1)


def rows(text: str, header: str) -> list[list[str]]:
    """Linhas da primeira tabela cujo cabeçalho começa com ``header``."""
    table, inside = [], False
    for line in text.splitlines():
        line = line.strip()
        if line.startswith(f"| {header} |"):
            inside = True
        if inside and not line.startswith("|"):
            break
        if inside:
            table.append([cell.strip() for cell in line.strip("|").split("|")])
    assert table, f"tabela não encontrada: {header}"
    return [table[0], *table[2:]]


def plain(text: str) -> str:
    return text.replace("*", "")


# ------------------------------------------------------------------ E-04
def matrix() -> dict[str, dict[str, int]]:
    head, *body = rows(EXERCISE, "Critério | Peso")
    return {plain(line[0]): {name: int(plain(cell)) for name, cell in zip(head[1:], line[1:]) if cell} for line in body}


def total(option: str, separation: int | None = None) -> int:
    table = matrix()
    criteria = [name for name in table if not name.startswith("Total")]
    first = next(name for name in criteria if name.startswith("Separação"))
    return sum(table[c]["Peso"] * (separation if separation and c == first else table[c][option]) for c in criteria)


def option(prefix: str) -> str:
    found = [name for name in next(iter(matrix().values())) if name.startswith(prefix) or name.endswith(prefix)]
    assert len(found) == 1, prefix
    return found[0]


def test_the_organization_key_is_scored_by_who_decrypts():
    reader, service = option("Modelo 1"), option("Modelo 2")
    separation = next(line for name, line in matrix().items() if name.startswith("Separação"))
    assert separation[reader] == 3 and separation[service] == 1 == separation[option("A —")]
    assert (total(option("A —")), total(reader), total(service), total(option("C —")), total(option("D —"))) == (12, 15, 9, 12, 13)


def test_each_model_has_its_own_recommendation():
    _, *cases = rows(EXERCISE, "Situação")
    independent, same_admin, service = cases
    assert independent[0].startswith("Modelo 1") and "**B** (15)" in independent[1]
    assert same_admin[1].startswith("Nenhuma ainda")
    assert service[0] == "Modelo 2" and "**D** (13)" in service[1]
    assert "**Recomendação: B.**" not in EXERCISE


def test_shared_administration_totals_are_the_ones_in_the_text():
    case = next(line for line in rows(EXERCISE, "Situação") if "mesmos administradores" in line[0])
    assert total(option("Modelo 1"), 2) == 12 and "cai para 2 e o total, para 12" in case[2]
    assert total(option("D —"), 2) == 10 and "o total vai a 10" in case[2]


def test_exercise_states_filter_test_and_limits():
    for text in ("elimina B no modelo 2", "**Teste que decide:**", "não é instantâneo", "**O que mudaria a decisão:**"):
        assert text in EXERCISE, text
    assert "cria uma segunda condição para ler os dados" not in EXERCISE
    assert {"AWS-S3-SSE-KMS", "GCP-STORAGE-CMEK", "AZURE-STORAGE-CMK"} <= set(read_front_matter(LESSON)[0]["sources"])


# ------------------------------------------------------------------ E-05
CRITERIA = ("Corte geral", "Autorização individual", "Cifragem na aplicação, no campo ou na coluna",
            "Identidade que decifra", "Propagação e cache", "Disponibilidade e recuperação")


def test_blueprint_separates_the_six_acceptance_criteria():
    _, *body = rows(EXAMPLE, "Critério | Teste")
    names = [plain(line[0]) for line in body]
    assert len(names) == len(CRITERIA) and all(n.startswith(c) for n, c in zip(names, CRITERIA))
    assert "Leitura sem permissão na chave é negada" not in PAGE


def test_individual_authorization_is_claimed_only_where_the_reader_is_checked():
    body = {plain(line[0]): line for line in rows(EXAMPLE, "Critério | Teste")[1:]}
    individual = next(line for name, line in body.items() if name.startswith("Autorização individual"))
    assert "Só o S3" in individual[3]
    services = rows(EXAMPLE, "Dado e serviço no cenário")[1:]
    readers = [line for line in services if "kms:Decrypt" in line[2]]
    assert len(readers) == 1 and "Amazon S3" in readers[0][0]
    for line in services:
        if "BigQuery" in line[0] or "conta de armazenamento" in line[0] or "banco gerenciado" in line[0]:
            assert line[3].startswith("Nada"), line[0]


def test_blueprint_marks_what_the_scenario_does_not_define():
    services = rows(EXAMPLE, "Dado e serviço no cenário")[1:]
    record = next(line for line in services if line[0].startswith("Prontuário"))
    assert "A definir" in record[2] and "Não declarado" in record[3]
    archive = next(line for line in services if "datacenter" in line[0])
    assert "Nenhuma definida" in archive[1]
    assert "**não estabelece** cifragem na aplicação" in EXAMPLE and "nenhum desses testes foi executado" in EXAMPLE


def test_template_asks_who_decrypts_and_for_the_measured_cut():
    for text in ("Quem decifra", "O que a chave barra", "Corte geral: tempo medido", "**corte geral**", "**autorização individual**"):
        assert text in TEMPLATE, text


# ------------------------------------------------------------------ registros e R5
@pytest.mark.parametrize(("page", "original"), [
    (LESSON, "| Revisão técnica | Andrews Ferreira — 2026-10-27 |"),
    (LESSON, "(horário de Brasília) — NIST IR 8547: de rascunho para a versão final"),
    (BLUEPRINT, "| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |"),
])
def test_original_records_stay(page, original):
    assert original in page.read_text(encoding="utf-8")


def test_release_5_pages_agree_on_the_model():
    data = (DOCS / "modules/13-data-security/07-zero-trust-data.md").read_text(encoding="utf-8")
    assert "**O corte pela chave não é instantâneo.**" in data and "Bucket Key" in data
    answers = (DOCS / "assessments/answers/level-4-integrative.md").read_text(encoding="utf-8")
    key = next(line for line in answers.splitlines() if line.startswith("| `kek-entregas` |"))
    assert "Serviço de entregas" not in key
    assert re.search(r"`kek-entregas` .* não barra quem já lê o banco", answers)
