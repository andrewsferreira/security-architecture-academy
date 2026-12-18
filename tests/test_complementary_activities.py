"""Atividades complementares: cobrem os dois objetivos que a AS-N4 deixou parciais e não viram um segundo exercício.

Objetivos: M12-L03, inventário com APIs de terceiros consumidas; M13-L02,
plano de transição pós-quântica.
"""
from __future__ import annotations

import re

import pytest

from _common import DOCS

PAGES = {
    "M12-L03": DOCS / "modules/12-application-security/03-api-security-architecture.md",
    "M13-L02": DOCS / "modules/13-data-security/02-encryption-rest-transit-use.md",
}


def activity(lid: str) -> tuple[str, str]:
    text = PAGES[lid].read_text(encoding="utf-8")
    section = text.split("\n### Atividade complementar: ", 1)[1].split("\n## ", 1)[0]
    question, answer = section.split('??? success "Resolução comentada"')
    return question, answer


@pytest.mark.parametrize("lid", PAGES)
def test_activity_has_delivery_criteria_and_answer(lid):
    question, answer = activity(lid)
    assert "**O que entregar:**" in question
    # O tempo precisa ser declarado. Pode ser previsão ou medida; o teste não obriga a continuar sem medir.
    assert re.search(r"[Cc]erca de \d+ minutos|[Tt]empo medido[^.]*\d+ minutos", question), f"{lid}: tempo não declarado"
    assert re.search(r"previsão|medid[ao]", question), f"{lid}: não diz se o tempo é previsão ou medida"
    criteria = question.split("**Como avaliar:**", 1)[1]
    assert len(re.findall(r"^- ", criteria, re.M)) >= 3
    assert len(re.findall(r"^    - ", answer.split("**Enganos frequentes:**", 1)[1], re.M)) >= 3


@pytest.mark.parametrize("lid", PAGES)
def test_every_item_of_the_scenario_is_answered(lid):
    question, answer = activity(lid)
    items = re.findall(r"^\| ([A-F1-9]) \| ", question, re.M)
    assert len(items) >= 5
    for item in items:
        assert re.search(rf"\b{item}\b", answer), f"{lid}: item {item} sem resolução"


def test_consumed_third_party_api_is_the_point():
    question, answer = activity("M12-L03")
    assert question.count("Consumida, de um parceiro") == 1
    for topic in ("esquema", "limite de tamanho e de tempo", "redirecionamento", "encarregado", "parceiro falha"):
        assert topic in answer, topic


def test_transition_plan_separates_the_three_uses_of_cryptography():
    question, answer = activity("M13-L02")
    for topic in ("ML-KEM", "AES-256", "assinatura", "Revisão:", "Agilidade:", "Critério de saída"):
        assert topic in answer, topic
    assert "calendário do NIST será revisto" in question
