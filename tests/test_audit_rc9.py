"""Regressões da auditoria independente da rc9: corpo das opções, margens e pistas na AS-N4.

São testes de texto e de conta; não medem a dificuldade de um exercício nem comprovam controles."""
import re

import pytest

from test_audit_rc5 import EXAM, KEY, M12, M13, M14, M15, lesson, part
from test_audit_rc6 import scores
from test_audit_rc7 import ALL

NAMES = dict(ids=lambda v: v if isinstance(v, str) else v.name[:2])
# Marcas de desenho deixado em aberto numa opção. O enunciado inteiro é conferido: título, corpo e listas.
OPEN_DESIGN = re.compile(r"(?i)\bvocês?\b|\bà sua escolha\b|\ba (?:definir|propor|escolher)\b|\bpor definir\b|\bque (?:o estudante|a sua proposta)\b")


def totals(rows):
    return [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)]


def changed(rows, index, option=None, score=None, weight=None):
    """Totais com uma nota ou um peso trocado."""
    new = [list(r) for r in rows]
    if weight is not None:
        new[index][0] = weight
    if option is not None:
        new[index]["ABC".index(option) + 1] = score
    return totals(new)


@pytest.mark.parametrize("module,number", ALL, **NAMES)
def test_whole_statement_leaves_no_option_open(module, number):
    """J-01: a M15-L04 descrevia a opção B numa lista, fora do título em negrito, e escapava do teste anterior."""
    statement = part(lesson(module, number), '!!! question "', r"\*\*Objetivos avaliados")
    assert len(set(re.findall(r"\*\*([ABC]) — ", statement))) == 3
    assert not OPEN_DESIGN.findall(statement)


def test_incident_option_states_the_authority_on_call():
    statement = part(lesson(M15, "04"), '!!! question "', r"\*\*Objetivos avaliados")
    assert "pode isolar estações, contas e servidores e acionar a empresa de resposta" in statement
    assert "parar um serviço inteiro continua com a diretoria" in statement


@pytest.mark.parametrize("module,number", ALL, **NAMES)
def test_margin_is_at_most_four_and_the_choice_costs_something(module, number):
    letter, rows = scores(lesson(module, number))
    chosen = "ABC".index(letter)
    total = totals(rows)
    second = max(t for i, t in enumerate(total) if i != chosen)
    assert 1 <= total[chosen] - second <= 4, total
    rival = total.index(second) if total.index(second) != chosen else total.index(second, chosen + 1)
    assert any(r[chosen + 1] < r[rival + 1] for r in rows), "a recomendada precisa perder da segunda em algum critério"


REWEIGHED = {("12", "04"): (14, 24, 26), ("12", "05"): (23, 26, 21), ("14", "04"): (19, 18, 16), ("14", "05"): (14, 20, 19),
             ("13", "06"): (19, 12, 17), ("14", "08"): (18, 22, 23), ("15", "01"): (24, 23, 20), ("15", "03"): (21, 18, 20)}


@pytest.mark.parametrize("key,expected", REWEIGHED.items(), ids=lambda v: "-".join(map(str, v)))
def test_reweighed_exercises(key, expected):
    module = {"12": M12, "13": M13, "14": M14, "15": M15}[key[0]]
    text = lesson(module, key[1])
    assert tuple(totals(scores(text)[1])) == expected
    assert "**O dado a favor da outra opção:**" in text


def test_inversions_written_in_the_answers_are_true():
    def rows(module, number):
        return scores(lesson(module, number))[1]
    cases = [  # aula, totais recalculados, (vencedora, vencida), frase
        ((M12, "04"), changed(rows(M12, "04"), 1, "B", 3), (27, 26), "B vence por 27 a 26"),
        ((M12, "05"), changed(rows(M12, "05"), 0, "A", 3), (26, 26), "as duas empatariam em 26"),
        ((M13, "06"), changed(rows(M13, "06"), 2, "C", 2), (19, 19), "as duas empatam em 19"),
        ((M14, "04"), changed(rows(M14, "04"), 1, "B", 2), (20, 19), "ela venceria por 20 a 19"),
        ((M14, "04"), changed(rows(M14, "04"), 1, "A", 1), (18, 17), "B venceria por 18 a 17"),
        ((M14, "05"), changed(rows(M14, "05"), 1, "B", 2), (19, 18), "C vence por 19 a 18"),
        ((M14, "08"), changed(rows(M14, "08"), 0, "C", 1), (22, 20), "B vence por 22 a 20"),
        ((M15, "01"), changed(rows(M15, "01"), 1, weight=3), (26, 25), "B vence por 26 a 25"),
        ((M15, "03"), changed(rows(M15, "03"), 0, "C", 3), (23, 21), "C vence por 23 a 21"),
    ]
    for (module, number), total, (winner, loser), claim in cases:
        assert claim in lesson(module, number), claim
        assert sorted(total, reverse=True)[:2] == [winner, loser], (number, total)
    assert (4 * 2, 5 * 8, 6 * 8) == (8, 40, 48)


# ------------------------------------------------------------------ AS-N4
def test_exam_does_not_hint_which_asset_is_the_critical_one():
    exam = EXAM.read_text(encoding="utf-8")
    for task in ("## Tarefa 6", "## Tarefa 8"):
        body = part(exam, task, r"\n## ")
        assert not re.search(r"(?i)roteirizador|\b5h\b|madrugada|parar o ", body), task
    assert "com o motivo da escolha" in part(exam, "## Tarefa 6", r"\n## ")
    assert "qual é, motivo" in part(exam, "## Tarefa 8", r"\n## ")
    assert "rotas das 5h" not in part(exam, "## Rubrica", r"\n### ")
    key = KEY.read_text(encoding="utf-8")
    assert "**(b) Playbook do caso mais urgente: o roteirizador.** O motivo:" in key and "Playbook do token ou das fotos" in key


def test_validation_objective_does_not_state_the_answer():
    task = part(EXAM.read_text(encoding="utf-8"), "## Tarefa 7", r"\n## ")
    assert "como validação" not in task and "situar o teste de invasão entre as outras formas de testar" in task


def test_rubric_explains_the_floor():
    exam = EXAM.read_text(encoding="utf-8")
    rubric = (EXAM.parent / "rubrics.md").read_text(encoding="utf-8")
    assert "Insuficiente (30%)" in rubric and "dá 30% ao nível *Insuficiente*: 3 de 10 e 4,5 de 15, arredondados para 4" in exam
    assert (int(15 * 30 / 100), int(10 * 30 / 100)) == (4, 3)
