"""Regressões da auditoria independente da v0.5.0-rc6 (G-01 a G-03 e itens menores).

São testes de texto e de conta. Não provam que um exercício é difícil o bastante nem que um controle funciona.
"""
import csv
import re

import pytest

from test_audit_rc5 import CASE, DOCS, EXAM, KEY, M12, M14, M15, ROOT, lesson, only_dev, part

PAGES = sorted(p for m in (12, 13, 14, 15) for p in (DOCS / "modules").glob(f"{m}-*/0*.md"))
REDONE = {"M12-L02": (M12, "02"), "M14-L02": (M14, "02"), "M15-L04": (M15, "04"), "M15-L06": (M15, "06")}


def scores(text):
    """Letra recomendada e, por critério, (peso, notas de A, B e C)."""
    answer = text.split('??? success "Resolução de referência"', 1)[1]
    rows = re.findall(r"^    \| [^|]+ \| (\d) \| (\d) \| (\d) \| (\d) \|$", answer, re.M)
    return re.search(r"\*\*Recomendação: ([ABC])", answer)[1], [tuple(map(int, r)) for r in rows]


# ------------------------------------------------------------------ G-01
@pytest.mark.parametrize("module,number", REDONE.values(), ids=REDONE)
def test_redone_exercises_require_weighing(module, number):
    letter, rows = scores(lesson(module, number))
    chosen = "ABC".index(letter) + 1
    totals = [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)]
    best, second = sorted(totals, reverse=True)[:2]
    assert totals[chosen - 1] == best and best - second <= 4
    assert any(r[chosen] < max(r[1:]) for r in rows), "a opção recomendada precisa perder em algum critério"
    assert all(any(r[i] == 3 for r in rows) for i in (1, 2, 3)), "toda opção precisa ganhar ou empatar em algum critério"


def test_accounts_of_the_redone_exercises():
    asvs, validation = lesson(M12, "02"), lesson(M15, "06")
    assert (12 + 3 * 8, 12 * 3 + 3 * 2 + 20 // 2, 12 * 8, 36 + 6 * 2 + 40 // 2) == (36, 52, 96, 68)
    for value in ("**36 dias**", "**52 dias**", "**96 dias**", "68 dias"):
        assert value in asvs, value
    assert (14 + 4 + 4, 4 * 6 + 2 * 4 + 4, 16 + 4 + 4, 36 + 16 + 12) == (22, 36, 24, 64)
    for value in ("**22 dias**", "**36 dias**", "**24 dias**", "pediria 64"):
        assert value in validation, value


def test_sensitivity_claims_are_true():
    for module, number, claim in ((M14, "02", (25, 24)), (M15, "04", (22, 21))):
        text = lesson(module, number)
        assert f"{claim[0]} a {claim[1]}" in text
    _, rows = scores(lesson(M14, "02"))
    assert [sum((4 if i == 3 else r[0]) * r[k] for i, r in enumerate(rows)) for k in (1, 2)] == [25, 24]
    _, rows = scores(lesson(M15, "04"))
    assert [sum(r[0] * (2 if i == 1 and k == 1 else r[k]) for i, r in enumerate(rows)) for k in (1, 2)] == [22, 21]


@pytest.mark.parametrize("page", PAGES, ids=lambda p: f"{p.parent.name[:2]}-{p.name[:2]}")
def test_every_exercise_asks_for_what_is_lost(page):
    criteria = page.read_text(encoding="utf-8").split("**Critérios de avaliação:**", 1)[1].split("???", 1)[0]
    assert "o que a opção recomendada faz pior do que a segunda colocada" in criteria


# ------------------------------------------------------------------ G-02 e G-03
def test_criteria_describe_the_answer_and_not_the_decision():
    exam = EXAM.read_text(encoding="utf-8")
    criteria = " ".join(re.findall(r"\*\*Critérios objetivos:\*\* (.+)", exam))
    for decision in ("fica no serviço que tem o dado", "lista de campos é positiva", "nega por padrão", "lista permitida", "barradas **agora**",
                     "credencial fixa do pipeline desaparece", "vira caso", "saem do alcance", "valida, não descobre", "não vira nota média",
                     "na primeira fase", "não cobre um comprometimento", "não esperam o plano", "nenhuma identidade do Active Directory"):
        assert decision not in criteria, decision
    assert "antes de qualquer inventário" not in exam


# ------------------------------------------------------------------ itens menores
def test_sixty_day_ceiling_reaches_the_exception_tables():
    for page in (CASE / "solution.md", DOCS / "artifacts/vulnerability-management-program.md", next(M14.glob("06-*.md"))):
        rows = [line for line in page.read_text(encoding="utf-8").splitlines() if line.startswith("| Acompanhar | Dono do ativo |")]
        assert len(rows) == 1 and "prazo + exceção não passam de 60 dias no total" in rows[0], page.name


def test_directive_clock_names_the_dashboard():
    text = lesson(M14, "05")
    assert "painéis da agência e federal do programa CDM" in text
    assert "Continuous Diagnostics and Mitigation" in text and "só existe nas agências dos EUA" in text


def test_key_shows_the_exposure_and_accepts_a_fourth_incident():
    key = KEY.read_text(encoding="utf-8")
    table = part(part(key, "## Tarefa 4"), "**Exposição enquanto o prazo corre.**", r"\*\*Por que o A2")
    assert re.findall(r"^\| (A\d) \|", table, re.M) == [f"A{n}" for n in range(1, 7)]
    assert "**Nesse caso são quatro incidentes**" in part(key, "## Tarefa 4")
    for task in (6, 8):
        assert "se o A6 foi aberto à parte" in part(key, f"## Tarefa {task} "), task


def test_intermediate_points_do_not_change_approval():
    table = part(EXAM.read_text(encoding="utf-8"), "**Pontos intermediários.**", "A parte alta melhora")
    rows = [(level.strip(), int(a), int(b)) for level, a, b in re.findall(r"^\| [^|]+ \| ([^|]+) \| (\d+) \| (\d+) \|$", table, re.M)]
    assert [(a, b) for _, a, b in rows] == [(15, 10), (13, 8), (11, 7), (7, 5), (4, 3)]
    assert 4 * 11 + 4 * 7 == 72 and max(a for level, a, _ in rows if level.startswith("Insuficiente")) < 11


@only_dev
def test_objectives_proved_only_in_the_lesson_are_partial():
    with (DOCS / "internal/evidence/r5/matriz-objetivos.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    strong = {"AS-N4 e aula", "Caso E"}
    assert all((r["situacao"] == "Demonstrado") == (r["base_da_evidencia"] in strong) for r in rows)
    assert (sum(r["situacao"] == "Demonstrado" for r in rows), sum(r["situacao"] == "Parcial" for r in rows)) == (92, 28)


def test_kubernetes_note_names_the_right_module():
    note = (ROOT / "research/bibliography.yml").read_text(encoding="utf-8")
    assert "Módulos 00 e 07, já publicados" not in note
