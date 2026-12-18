"""Ordem das alternativas dos exercícios do Nível 4 não aponta a recomendada.

Até a integração da R5, a alternativa recomendada era a B em 27 das 30 aulas. A ordem passa a seguir uma regra
que não depende da resposta: alfabética pelo rótulo curto da matriz ou, nas escalas abaixo, do menor para o
maior nível. A regra não busca distribuição uniforme; por isso não há teste de proporção.
"""
from __future__ import annotations

import re
import unicodedata

import pytest

from _common import DOCS

MODULES = ("12-application-security", "13-data-security", "14-vulnerability-management", "15-security-operations")
PAGES = [p for m in MODULES for p in sorted((DOCS / "modules" / m).glob("0*.md"))]
# Escalas naturais: a ordem alfabética embaralharia uma progressão de nível.
SCALES = {
    "12-application-security/02-owasp-asvs-requirements": ["L1", "L2", "L3"],
    "12-application-security/06-microservices-containers": ["Namespace", "Pool", "Cluster"],
    "12-application-security/07-cicd-iac-supply-chain": ["Build L1", "Build L2", "Build L3"],
    "13-data-security/01-data-classification-lifecycle": ["Dois", "Quatro", "Seis"],
}


def _key(label: str) -> str:
    plain = "".join(c for c in unicodedata.normalize("NFD", label.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]", "", plain)


def _exercise(page) -> str:
    text = page.read_text(encoding="utf-8")
    start = text.index("!!! question")
    return text[start:text.index("\n## ", start)]


def _labels(exercise: str) -> list[str]:
    header = next(line for line in exercise.splitlines() if "| Critério |" in line)
    return [cell.strip() for cell in header.strip().strip("|").split("|")][2:]


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_options_follow_a_rule_that_ignores_the_answer(page):
    exercise = _exercise(page)
    labels = _labels(exercise)
    assert [label[:4] for label in labels] == ["A — ", "B — ", "C — "]
    names = [label[4:] for label in labels]
    scale = SCALES.get(f"{page.parent.name}/{page.stem}")
    if scale is None:
        assert names == sorted(names, key=_key), "fora da ordem alfabética dos rótulos"
    else:
        assert all(name.startswith(step) for name, step in zip(names, scale)), "fora da ordem da escala"


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_recommended_letter_matches_the_statement(page):
    """Letras trocadas em só uma das partes (enunciado, matriz, texto) deixariam o exercício incoerente."""
    exercise = _exercise(page)
    question, answer = exercise.split('??? success "Resolução de referência"')
    assert re.findall(r"\*\*([ABC]) — ", question)[:3] == ["A", "B", "C"]
    assert len(re.findall(r"\*\*Recomendação: [ABC]", answer)) == 1
    assert answer.count("**Entrega de referência:**") == 1
