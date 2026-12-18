"""Regressões do relatório completo da auditoria independente da rc6: exercícios que facilitavam, "Como apresentar",
exemplo da rubrica e números de cenário. São testes de texto e de conta; não medem a dificuldade de um exercício."""
import re

import pytest

from test_audit_rc5 import EXAM, KEY, M12, M13, M14, M15, lesson, part
from test_audit_rc6 import scores

FACILITATED = [(folder, n) for folder, numbers in ((M12, "01 03 04 06 07 08"), (M13, "01 03 04 05 06"), (M14, "01 04 05 06 07 08"),
                                                   (M15, "01 03 05 07")) for n in numbers.split()]


def test_the_auditor_listed_twenty_one_lessons():
    assert len(FACILITATED) == 21


@pytest.mark.parametrize("module,number", FACILITATED, ids=lambda v: v if isinstance(v, str) else v.name[:2])
def test_scenario_has_a_fact_for_the_other_option_and_the_answer_faces_it(module, number):
    answer = lesson(module, number).split('??? success "Resolução de referência"', 1)[1]
    found = re.findall(r"^    - \*\*O dado a favor da outra opção:\*\* (.+)$", answer, re.M)
    assert len(found) == 1 and len(found[0].split()) > 25


@pytest.mark.parametrize("module,number,flaw", [
    (M13, "03", "com a chave no data lake"), (M13, "05", "bloqueio imediato"), (M14, "06", "aceitação automática quando o prazo vence"),
    (M14, "07", "mantido como hoje"), (M15, "01", "mais capacidade no SIEM**"), (M15, "03", "mantidas pelos fornecedores**")])
def test_alternatives_have_no_planted_flaw(module, number, flaw):
    assert flaw not in part(lesson(module, number), '!!! question "', r"\*\*Objetivos avaliados")


def test_arithmetic_of_the_contrary_facts():
    assert (9 * 20 / 60, 40 - 26, 25 * 3, 4 * 1200, 2 * 1200) == (3, 14, 75, 4800, 2400)
    for module, number, value in ((M12, "07", "3 horas de espera"), (M12, "03", "dos 14 endpoints"), (M13, "05", "toma 75 dias"),
                                  (M13, "01", "4.800 horas em B e 2.400 em A")):
        assert value in lesson(module, number), value


@pytest.mark.parametrize("module,number,assumed", [
    (M12, "01", "onde o olhar humano faz diferença"), (M13, "01", "ele não deveria existir"), (M14, "05", "O modelo é público"),
    (M14, "07", "os números vêm depois")])
def test_presentation_does_not_assume_the_solution(module, number, assumed):
    assert assumed not in part(lesson(module, number), "## Como apresentar e justificar")


def test_serious_gap_example_uses_a_real_task():
    exam = EXAM.read_text(encoding="utf-8")
    criteria = re.findall(r"\*\*Critérios objetivos:\*\* (.+)", exam)
    assert "Exemplo: na Tarefa 8, que tem seis critérios" in exam and criteria[7].count(";") + 1 == 6


def test_short_situations_stay_out_of_the_count():
    assert "**não entram** na conta de incidentes da Sabiá" in part(KEY.read_text(encoding="utf-8"), "## Tarefa 4")


def test_scenario_numbers_close():
    assert 35 * 34 == 1190 and "(35 × 34)" in lesson(M12, "05")
    text = lesson(M15, "07")
    assert 9 + 5 + 31 + 10 == 55 and "31 têm acesso limitado" in text
    assert "todo bloqueio passa por um analista" in lesson(M12, "08")


def test_recommended_option_still_wins():
    for module, number in FACILITATED:
        letter, rows = scores(lesson(module, number))
        totals = [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)]
        assert totals["ABC".index(letter)] == max(totals) and totals.count(max(totals)) == 1, number


# ------------------------------------------------------------------ auditoria independente da rc7
ALL = [(folder, p.name[:2]) for folder in (M12, M13, M14, M15) for p in sorted(folder.glob("0*.md"))]


@pytest.mark.parametrize("module,number", ALL, ids=lambda v: v if isinstance(v, str) else v.name[:2])
def test_recommended_option_loses_somewhere_and_wins_by_little(module, number):
    letter, rows = scores(lesson(module, number))
    chosen = "ABC".index(letter) + 1
    totals = [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)]
    others = [t for i, t in enumerate(totals, 1) if i != chosen]
    assert any(r[chosen] < max(r[1:]) for r in rows), "a recomendada domina todos os critérios"
    assert 1 <= totals[chosen - 1] - max(others) <= 6, totals


def test_asvs_exercise_names_the_score_that_decides():
    text = lesson(M12, "02")
    _, rows = scores(text)
    assert "**A nota que decide:**" in text and sum(r[0] * (3 if i == 0 else r[1]) for i, r in enumerate(rows)) == 19


def test_task_six_does_not_rebuild_the_list_of_incidents():
    exam = EXAM.read_text(encoding="utf-8")
    task = part(exam, "## Tarefa 6", r"\n## ")
    assert "**cada caso que você abriu**" in task and "a quantidade é a mesma nas duas tarefas" in task
    for leak in ("token", "fotos", "A5", "A2", "fornecedor comprometido", "três casos", "três situações", "três incidentes"):
        assert leak not in task, leak
    assert "exploração confirmada em ativo interno" not in part(exam, "## Tarefa 4")


def test_exam_instructions_are_consistent():
    exam = EXAM.read_text(encoding="utf-8")
    assert "10 a 14 h (previsão)" in exam and "8 a 14 h" not in exam
    assert "o menor total aprovado é **72**" in part(exam, "## Instruções")
    assert "auditoria" not in part(exam, "**Tempo.**", r"\n\n")


def test_routine_category_always_has_a_ceiling():
    from test_audit_rc5 import CASE, DOCS
    for page in (next(M14.glob("05-*.md")), CASE / "solution.md", CASE / "adr-002-prioritization.md", DOCS / "artifacts/vulnerability-management-program.md"):
        assert re.search(r"(de|e de) \**90 dias\** nos demais casos", page.read_text(encoding="utf-8")), page.name


# critérios dos exercícios que eram a opção recomendada, e não uma qualidade da resposta
CRITERIA_LEAKS = (
    "Os gatilhos de alto risco são", "O controle principal fica onde", "O token da chamada não serve em outro serviço", "O critério distingue código novo de legado",
    "Quem aprova responde pelo risco", "A correção e a aceitação de risco ficam com", "A classe decorre do acesso", "enquanto as regras próprias não existem", "A escolha do modo irreversível",
)


@pytest.mark.parametrize("module,number", ALL, ids=lambda v: v if isinstance(v, str) else v.name[:2])
def test_exercise_criteria_do_not_name_the_recommended_option(module, number):
    text = lesson(module, number)
    criteria = part(text, "**Critérios de avaliação:**", r"\n\?\?\? ")
    assert not [leak for leak in CRITERIA_LEAKS if leak in criteria]
