"""AS-N3 (avaliação integradora do Nível 3): rubrica, estrutura das tarefas, gabarito e vínculo com o currículo."""

from __future__ import annotations

import json
import re

import pytest
import yaml

from _common import DOCS, ROOT
from test_assessment_rubrics import OUTCOME_ROW, OUTCOMES_COLUMN, TABLE, parse

PAGE = DOCS / "assessments" / "level-3-integrative.md"
ANSWERS = DOCS / "assessments" / "answers" / "level-3-integrative.md"
TASK = re.compile(r"^## Tarefa (\d+) — (.+?)(?: \((\d+) pontos\))?$", re.M)
STATEMENT_PARTS = ("**Contexto.**", "**Objetivos avaliados:**", "**Requisitos:**", "**Entrega esperada:**", "**Critérios objetivos:**")
ANSWER_PARTS = ("**Alternativas aceitáveis.**", "**Erros comuns.**", "**Riscos residuais.**", "**O que mudaria a decisão.**")


def sections(path):
    """Número da tarefa → (título, pontos, texto), até o próximo título de segundo nível."""
    text = path.read_text(encoding="utf-8")
    out = {}
    for m in TASK.finditer(text):
        body = re.split(r"^## ", text[m.end():], maxsplit=1, flags=re.M)[0]
        out[int(m.group(1))] = (m.group(2), int(m.group(3) or 0), body)
    return out


def test_rubric_points_match_task_headings_and_approval():
    rows, approval = parse(PAGE)
    headings = [points for _, points, _ in sections(PAGE).values()]
    assert headings == [r[0] for r in rows] and sum(headings) == 100
    assert approval == 70
    adequate = [r[2] for r in rows]
    assert sum(adequate) == 72
    # Uma tarefa Insuficiente, mesmo a de menor peso, com Adequado nas demais, fica abaixo da aprovação.
    for points, excellent, ok, insufficient in rows:
        assert sum(adequate) - ok + insufficient < approval


def test_insufficient_task_fails_even_with_enough_points():
    """Excelente em sete tarefas e Insuficiente em uma soma mais de 70: a regra precisa barrar, e barra."""
    rows, approval = parse(PAGE)
    assert min(100 - r[0] + r[3] for r in rows) > approval
    text = PAGE.read_text(encoding="utf-8")
    assert "**e** nenhuma tarefa avaliada como *Insuficiente*" in text
    assert "### Erros críticos" in text and "torna a tarefa *Insuficiente*" in text


@pytest.mark.parametrize("number", range(1, 9))
def test_every_task_has_the_required_parts(number):
    _, points, body = sections(PAGE)[number]
    assert points > 0
    for part in STATEMENT_PARTS:
        assert part in body, (number, part)
    assert re.search(r"\*\*Restriç(ão|ões):\*\*", body), number
    _, _, answer = sections(ANSWERS)[number]
    for part in ANSWER_PARTS:
        assert part in answer, (number, part)
    assert len(answer.split("**Alternativas aceitáveis.**")[0].split()) > 150, "solução de referência ausente ou curta"


def test_titles_match_and_answers_are_separate():
    page, answers = sections(PAGE), sections(ANSWERS)
    assert list(page) == list(answers) == list(range(1, 9))
    assert {n: t for n, (t, _, _) in page.items()} == {n: t for n, (t, _, _) in answers.items()}
    text = PAGE.read_text(encoding="utf-8")
    assert "??? success" not in text and "answers/level-3-integrative.md" in text


def test_rubric_covers_every_level_3_outcome():
    text = PAGE.read_text(encoding="utf-8")
    covered = {int(n) for _, cells in OUTCOMES_COLUMN.findall(TABLE.search(text).group(0)) for n in cells.split(",")}
    listed = {int(n) for n in OUTCOME_ROW.findall(text.split("### Resultados de aprendizagem do Nível 3", 1)[1])}
    assert listed == set(range(1, 16)) == covered


def test_cited_lessons_exist_and_sc100_is_not_assessed():
    manifest = yaml.safe_load((ROOT / "curriculum" / "manifest.yml").read_text(encoding="utf-8"))
    count = {int(m["id"][1:]): len(m["lessons"]) for m in manifest["modules"]}
    cited = set()
    for _, _, body in sections(PAGE).values():
        cited |= {(int(m), int(a)) for m, a in re.findall(r"Módulo (\d+) — Aula (\d+)", body)}
    assert cited and all(1 <= lesson <= count[mod] for mod, lesson in cited)
    assert {mod for mod, _ in cited} == {9, 10, 11}
    assert (10, 7) not in cited, "a aula do SC-100 é complementar e não é cobrada"


def test_answer_key_decision_matrix_adds_up():
    body = sections(ANSWERS)[2][2]
    rows = [[int(c) for c in m] for m in re.findall(r"^\| [^|*]+ \| (\d) \| (\d) \| (\d) \| (\d) \|$", body, re.M)]
    totals = [int(n) for n in re.search(r"\*\*Total\*\* \| \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\*", body).groups()]
    assert len(rows) == 5 and [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)] == totals
    # Condição declarada: se o teste do modelo falhar, a nota de B em previsão cai para 1 e C passa à frente.
    b_fails = totals[1] - rows[0][0] * (rows[0][2] - 1)
    assert f"o total vai a {b_fails}" in body and b_fails < totals[2]


def test_answer_key_policies_are_valid_json_and_summary_fits():
    answers = ANSWERS.read_text(encoding="utf-8")
    policies = [json.loads(block) for block in re.findall(r"```json\n(.*?)```", answers, re.S)]
    assert len(policies) == 3 and all(p["Version"] == "2012-10-17" for p in policies)
    summary = re.search(r"\*\*Resumo executivo.*?\n\n((?:>.*\n)+)", answers).group(1)
    assert len(summary.replace(">", " ").split()) <= 200
