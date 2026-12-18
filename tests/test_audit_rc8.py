"""Regressões da auditoria independente da rc8 e da correção autorizada do Módulo 0.

São testes de texto e de conta; não medem a dificuldade de um exercício nem comprovam controles."""
import re

import pytest

from _common import DOCS, ROOT
from test_audit_rc5 import M12, M14, lesson, part
from test_audit_rc6 import scores
from test_audit_rc7 import ALL

M00 = DOCS / "modules/00-foundations"
PHASES = ("Develop", "Distribute", "Deploy", "Runtime")
CURRENT = "https://kubernetes.io/docs/concepts/security/cloud-native-security/"
PUBLIC_LESSONS = sorted((DOCS / "modules").rglob("*.md"))


# ------------------------------------------------------------------ Módulo 0: página do Kubernetes
@pytest.mark.parametrize("page", PUBLIC_LESSONS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_no_lesson_cites_the_retired_kubernetes_page_or_its_model(page):
    lines = [line for line in page.read_text(encoding="utf-8").splitlines() if not line.startswith("| Correção posterior |")]
    text = "\n".join(lines)
    assert "concepts/security/overview" not in text
    assert not re.search(r"Cloud,\s+Cluster,\s+Container\s+e\s+Code", text), "fora da linha de correção, o modelo antigo não volta"


def test_platform_lesson_teaches_the_four_phases():
    text = lesson(M00, "05")
    body, references = text.split("\n## Referências", 1)
    paragraph = next(line for line in body.splitlines() if line.startswith("A documentação do Kubernetes organiza a segurança"))
    assert all(phase in paragraph for phase in PHASES) and "ciclo de vida da carga" in paragraph
    source = next(line for line in references.splitlines() if CURRENT in line)
    assert all(phase in source for phase in PHASES) and "conferida em 2026-12-17" in source


@pytest.mark.parametrize("number", ["01", "05"])
def test_module_zero_marks_the_correction_and_keeps_the_review(number):
    text = lesson(M00, number)
    rows = re.findall(r"^\| Correção posterior \| (.+) \|$", text, re.M)
    assert len(rows) == 1 and "Kubernetes" in rows[0] and "(Develop, Distribute, Deploy, Runtime)" in rows[0]
    assert "| Revisão técnica | Andrews Ferreira — 2026-10-27 |" in text and CURRENT in text


def test_changelog_no_longer_says_the_lessons_did_not_change():
    unreleased = part((ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), "## [0.5.0]", r"\n## \[0\.4\.0\]")
    assert "o texto delas não mudou" not in unreleased
    fixed = unreleased.split("### Fixed", 1)[1]
    assert "Módulo 0 — Aula 01" in fixed and "Módulo 0 — Aula 05" in fixed and "Módulo 7 — Aula 05" in fixed


# ------------------------------------------------------------------ exercícios
@pytest.mark.parametrize("module,number", ALL, ids=lambda v: v if isinstance(v, str) else v.name[:2])
def test_no_option_is_left_for_the_student_to_design(module, number):
    """"Com as regras que você definir" aparecia em onze exercícios, sempre só na opção recomendada."""
    question = part(lesson(module, number), '!!! question "', r"\*\*Objetivos avaliados")
    options = re.findall(r"\*\*([ABC]) — (.+?)\*\*", question)
    assert len({letter for letter, _ in options}) == 3
    assert not [text for _, text in options if "você" in text]


def test_container_isolation_is_not_a_ladder():
    text = lesson(M12, "06")
    letter, rows = scores(text)
    totals = [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)]
    assert letter == "C" and totals == [15, 20, 21]
    assert sum(r[3] < max(r[1:]) for r in rows) == 2, "a recomendada perde em dois critérios"
    # se o avaliador aceitar o pool (nota de escopo de B de 2 para 3), B passa à frente
    assert rows[1][2] == 2 and totals[1] + rows[1][0] == 23 > totals[2] and "B chega a 23 e vence" in text
    assert (8 + 8, 12 + 8, 18 + 8) == (16, 20, 26) and "A toma 16 das 20, e B, exatamente as 20. C tomaria 26" in text


def test_ninety_day_ceiling_is_declared_stricter_than_the_directive():
    text = lesson(M14, "05")
    assert "Três diferenças precisam de justificativa" in text and "os 90 dias são do modelo, e não da CISA" in text
