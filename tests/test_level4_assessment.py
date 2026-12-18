"""AS-N4 (avaliação integradora do Nível 4): rubrica, estrutura das tarefas, gabarito e vínculo com o currículo."""

from __future__ import annotations

import re

import pytest
import yaml

from _common import DOCS, ROOT
from test_assessment_rubrics import OUTCOME_ROW, OUTCOMES_COLUMN, TABLE, parse

PAGE = DOCS / "assessments" / "level-4-integrative.md"
ANSWERS = DOCS / "assessments" / "answers" / "level-4-integrative.md"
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
    assert "??? success" not in text and "answers/level-4-integrative.md" in text


def test_rubric_covers_every_level_4_outcome():
    text = PAGE.read_text(encoding="utf-8")
    covered = {int(n) for _, cells in OUTCOMES_COLUMN.findall(TABLE.search(text).group(0)) for n in cells.split(",")}
    listed = {int(n) for n in OUTCOME_ROW.findall(text.split("### Resultados de aprendizagem do Nível 4", 1)[1])}
    assert listed == set(range(1, 17)) == covered


def test_cited_lessons_exist_and_every_module_is_assessed():
    manifest = yaml.safe_load((ROOT / "curriculum" / "manifest.yml").read_text(encoding="utf-8"))
    count = {int(m["id"][1:]): len(m["lessons"]) for m in manifest["modules"]}
    cited = set()
    for _, _, body in sections(PAGE).values():
        cited |= {(int(m), int(a)) for m, a in re.findall(r"Módulo (\d+) — Aula (\d+)", body)}
    assert cited and all(1 <= lesson <= count[mod] for mod, lesson in cited)
    assert {mod for mod, _ in cited} == {12, 13, 14, 15}


def test_answer_key_decision_matrix_adds_up_and_the_margin_is_declared():
    body = sections(ANSWERS)[8][2]
    rows = [[int(c) for c in m] for m in re.findall(r"^\| [^|*]+ \| (\d) \| (\d) \| (\d) \| (\d) \|$", body, re.M)]
    totals = [int(n) for n in re.search(r"\*\*Total ponderado\*\* \| \| \*\*(\d+)\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\*", body).groups()]
    assert len(rows) == 4 and [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)] == totals
    assert totals[1] - totals[0] == 1 and "margem de um ponto" in body
    # Condição declarada: migração rápida dos embarcadores põe A na frente.
    continuity = rows[1]
    assert totals[0] + continuity[0] * (3 - continuity[1]) > totals[1]


def test_answer_key_numbers_follow_from_the_scenario():
    scenario = PAGE.read_text(encoding="utf-8")
    for fact in ("**4.800 achados abertos**", "70 eram repetições", "cerca de 260 achados", "640 ativos", "encontra 910",
                 "590 são verificados", "380 com credencial", "**2 TB por hora", "roteirizador, 3 TB; rastreamento, 6 TB; ERP, 8 TB"):
        assert fact in scenario, fact
    task4, task6 = sections(ANSWERS)[4][2], sections(ANSWERS)[6][2]

    def br(value: float) -> str:
        return f"{value:.1f}".replace(".", ",")

    for num, den in ((590, 910), (380, 590), (590, 640), (380, 910)):
        assert br(100 * num / den) + "%" in task4, (num, den)
    distinct = round(4800 * (1 - 70 / 200))
    assert distinct == 3120 and "**3.120**" in task4 and distinct / 260 == 12 and "**12 meses**" in task4
    # Recuperação: fila única estoura o MTD; restauração em paralelo à reconstrução do domínio, não.
    router, tracking, erp, domain, check = 3 / 2, 6 / 2, 8 / 2, 6, 1
    queue = domain + router + check
    assert queue == 8.5 > 8 and queue + tracking + check == 12.5 > 12
    assert "**8,5 horas**" in task6 and "**12,5**" in task6
    ready = {"Roteirizador": max(domain, router) + check, "Rastreamento": router + tracking + check,
             "ERP": router + tracking + erp + check}
    for system, mtd in (("Roteirizador", 8), ("Rastreamento", 12), ("ERP", 48)):
        row = next(line for line in task6.splitlines() if line.startswith(f"| {system} ("))
        hours = str(ready[system]).rstrip("0").rstrip(".").replace(".", ",")
        assert f"**{hours} h**" in row and row.endswith(f"| {mtd} h |") and ready[system] < mtd


def test_vulnerability_is_not_confused_with_incident():
    """Regra do Nível 4: indício de comprometimento abre incidente; corrigir ou conceder exceção não o encerra."""
    page, answers = PAGE.read_text(encoding="utf-8"), sections(ANSWERS)
    assert "Tratar só como correção ou exceção um achado que traz indício de comprometimento" in page
    # O erro crítico vale para qualquer achado; citar qual deles traz o indício entregaria a Tarefa 4 (G-02).
    assert not re.search(r"A\d", page.split("### Erros críticos", 1)[1].split("### ", 1)[0])
    rows = {m[0]: m[1] for m in re.findall(r"^\| (A\d) \| (?:[^|]+\|){4}([^|]+)\|$", answers[4][2], re.M)}
    assert sorted(rows) == ["A1", "A2", "A3", "A4", "A5", "A6"]
    assert "**Sim" in rows["A2"] and "**Sim" in rows["A5"] and rows["A3"].strip() == "Não"
    assert "só vale **depois** que o incidente do A2 estiver contido" in answers[8][2]


def test_executive_summary_fits():
    answers = ANSWERS.read_text(encoding="utf-8")
    label, summary = re.search(r"Resumo executivo\*\* \(referência, (\d+) palavras\).*?\n\n((?:>.*\n)+)", answers).groups()
    words = len(summary.replace(">", " ").split())
    assert words == int(label) <= 250
