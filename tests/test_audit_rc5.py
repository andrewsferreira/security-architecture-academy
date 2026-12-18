"""Regressões da auditoria interna da v0.5.0-rc5 (F-01 a F-26) e dos achados A-04, A-07 e A-09.

São testes de texto e de conta: conferem que os materiais dizem o mesmo entre si. Não provam que um controle funciona.
"""
import csv
import itertools
import re
from pathlib import Path

import pytest

DOCS = Path(__file__).resolve().parents[1] / "docs"
ROOT = DOCS.parent
M12, M13, M14, M15 = (DOCS / "modules" / name for name in (
    "12-application-security", "13-data-security", "14-vulnerability-management", "15-security-operations"))
CASE = DOCS / "case-studies" / "case-e-jatoba"
EXAM = DOCS / "assessments" / "level-4-integrative.md"
KEY = DOCS / "assessments" / "answers" / "level-4-integrative.md"
only_dev = pytest.mark.skipif(not (DOCS / "internal").is_dir(), reason="docs/internal só existe no repositório de desenvolvimento")


def lesson(folder: Path, number: str) -> str:
    return next(folder.glob(f"{number}-*.md")).read_text(encoding="utf-8")


def part(text: str, start: str, end: str = r"\n## ") -> str:
    return re.split(end, text.split(start, 1)[1], maxsplit=1)[0]


# ------------------------------------------------------------------ F-01 e F-02: um só modelo de prioridade
MODEL_PAGES = {"aula": M14 / "05-prioritization-cvss-epss-kev.md", "solucao": CASE / "solution.md",
               "adr": CASE / "adr-002-prioritization.md", "modelo": DOCS / "artifacts" / "vulnerability-management-program.md"}


@pytest.mark.parametrize("page", MODEL_PAGES.values(), ids=MODEL_PAGES)
def test_priority_model_is_the_same_everywhere(page):
    text = page.read_text(encoding="utf-8").replace("**", "")
    assert "automatizável e com controle total em ativo exposto" in text
    assert "automatizável ou com controle total, mas não os dois" in text
    assert "teto de 60 dias se o ativo é exposto ou a exploração é automatizável" in text


def bod(kev, exposed, auto, total):
    """Tabela 1 da BOD 26-04, em dias; None é a próxima atualização programada."""
    if kev and total and (exposed or auto) or exposed and auto and (kev or total):
        return 3
    if kev or exposed and (auto or total):
        return 14
    return 60 if exposed or auto else None


def course(kev, exposed, auto, total):
    """Modelo da M14-L05, só com os quatro fatores da BOD."""
    if exposed and (kev or auto and total):
        return 3
    if kev or exposed and (auto or total):
        return 14
    return 60 if exposed or auto else None


def test_only_two_differences_from_the_directive():
    cases = list(itertools.product((True, False), repeat=4))
    different = {c: (bod(*c), course(*c)) for c in cases if bod(*c) != course(*c)}
    assert different == {(True, True, False, False): (14, 3), (True, False, True, True): (3, 14)}
    table = part(lesson(M14, "05"), "| Combinação | Linhas |", r"\n\n")
    rows = [[c.strip() for c in line.strip("|").split("|")] for line in table.splitlines()[2:]]
    assert sum(int(r[1]) for r in rows) == len(cases) == 16
    # rc9: duas diferenças entre prazos e uma terceira, em que a diretiva não fixa número e o modelo fixa 90 dias.
    without_number = [r for r in rows if "sem número de dias" in r[2]]
    assert len(without_number) == 1 and without_number[0][4] == "**Mais rígido**" and "90 dias" in without_number[0][3]
    assert sorted(r[4] for r in rows if r[4] != "—" and r not in without_number) == ["**Mais permissivo**", "**Mais rígido**"]


# ------------------------------------------------------------------ F-03, F-04, F-07 e F-08
def test_change_condition_is_not_already_true():
    text = lesson(M13, "07")
    assert "o comitê aceita um termo de responsabilidade" in text and "exigisse que um **mecanismo** impedisse" in text
    assert "exigisse que nenhum resultado saísse sem revisão" not in text


def test_asvs_rule_leads_to_the_answer_key():
    text = lesson(M12, "02")
    assert "**L2 como base**" in text and "**requisitos de L3 só nos fluxos**" in text
    assert "L3 para as que movimentam dinheiro" not in text
    figure = (ROOT / "assets/diagrams/m12-l02-asvs-profile.mmd").read_text(encoding="utf-8")
    assert "candidato a sair do perfil" not in figure and "pede revisão do modelo de ameaças" in figure
    assert "DAST em produção" not in part(lesson(M12, "08"), "<figcaption>", "</figcaption>")


# ------------------------------------------------------------------ F-05: o exemplo não resolve o exercício
OPEN = [(m, n) for m, ns in ((M12, "01 03 04 05 07 08"), (M13, "01 02 03 05 06 07"), (M14, "02 03 04 05 06 07 08"),
                             (M15, "01 02 03 04 05 06 07")) for n in ns.split()]
GIVEN_AWAY = {("12", "04"): "estorno:criar", ("12", "03"): "biblioteca comum", ("12", "05"): "modo estrito", ("13", "03"): "é tokenizado",
              ("13", "07"): "quatro horas", ("14", "03"): "análise semanal", ("14", "08"): "Custódia local", ("15", "02"): "MDR 24x7",
              ("15", "04"): "pré-autorizadas", ("15", "05"): "modo conformidade", ("15", "06"): "trimestral", ("15", "07"): "PAM"}


@pytest.mark.parametrize("module,number", OPEN, ids=lambda v: v if isinstance(v, str) else v.name[:2])
def test_example_leaves_the_decision_open(module, number):
    text = lesson(module, number)
    example = part(text, "## Exemplo empresarial")
    assert re.search(r"\*\*Em aberto:\*\*.+exercício desta aula", example)
    assert "novo desenho:" not in example
    answer = GIVEN_AWAY.get((module.name[:2], number))
    assert answer is None or answer not in example


def test_twenty_six_examples_were_reviewed():
    assert len(OPEN) == 26


# ------------------------------------------------------------------ F-09 e F-13: contas
def test_capacity_accounts():
    sdlc, pipeline = lesson(M12, "01"), lesson(M12, "08")
    assert (12 * 6, 2 * 30, 4 * 30, 2 * 6) == (72, 60, 120, 12)
    for value in ("**72 h**", "**60 h**", "120 h", "**12 h**"):
        assert value in sdlc, value
    assert 250 + 80 + 30 == 360 and (360 * 0.5, 30 * 0.5, 2 * 20) == (180, 15, 40)
    for value in ("**180 h**", "**15 h**", "**40 h**"):
        assert value in pipeline, value


def test_no_overdue_without_decision():
    text = lesson(M14, "06")
    assert "não é um estado do processo" in text and "mais a metade do prazo" not in text
    for category, ceiling in (("Agir", 3), ("Atender", 14), ("Acompanhar de perto", 30)):
        assert f"| {category} | {ceiling} dias | {ceiling} dias | {2 * ceiling} dias |" in text


# ------------------------------------------------------------------ F-11, F-12, F-14, F-16
def test_data_subject_deadlines_are_separate():
    text = lesson(M13, "06")
    assert "**15 dias** do requerimento" in text and "art. 18, § 6º" in text
    assert "Para **eliminação**, a lei não traz número de dias" in text


def test_cryptoperiod_has_range_and_example():
    text = lesson(M13, "04")
    assert "**até 2 anos**" in text and "**até 3 anos além disso**" in text and "Sec. 5.3 não lidas" not in text
    assert "**Períodos da chave:**" in text


def test_kerberoasting_does_not_depend_on_weak_cipher():
    assert "em volume anormal ou fora da linha de base" in lesson(M15, "03")
    d1 = part(KEY.read_text(encoding="utf-8"), "## Tarefa 5")
    assert "em volume anormal ou fora da linha de base de quem pede" in d1 and "ticket com **AES**" in d1


def test_pipeline_rule_is_the_same():
    for text in (lesson(M12, "08"), lesson(M14, "07").replace("**", ""), KEY.read_text(encoding="utf-8")):
        assert "vulnerabilidade crítica alcançável ou com exploração conhecida" in text


# ------------------------------------------------------------------ F-06, F-17, F-18, F-20 e A-09: AS-N4
def test_criteria_do_not_state_the_conclusions():
    exam = EXAM.read_text(encoding="utf-8")
    criteria = " ".join(re.findall(r"\*\*Critérios objetivos:\*\* (.+)", exam))
    for conclusion in ("o A2 e o A5 abrem incidente", "pseudonimiza", "datado em D0", "não fica no topo", "somem por falta de CVE",
                       "três incidentes", "registrada antes de ser fechada"):
        assert conclusion not in criteria, conclusion


def test_four_new_situations_have_an_answer_only_in_the_key():
    exam, key = part(EXAM.read_text(encoding="utf-8"), "## Tarefa 4"), part(KEY.read_text(encoding="utf-8"), "## Tarefa 4")
    assert re.findall(r"^\| \*\*(S\d)\*\*", exam, re.M) == ["S1", "S2", "S3", "S4"]
    verdicts = dict(re.findall(r"^\| (S\d) \| ([^|]+) \|", key, re.M))
    assert verdicts == {"S1": "Não", "S2": "Não", "S3": "Não", "S4": "**Sim**"}


def test_time_per_task_adds_up_and_is_a_forecast():
    exam = EXAM.read_text(encoding="utf-8")
    times = [(int(a), int(b)) for a, b in re.findall(r"^\| \d — .+ \| (\d+) a (\d+) min \|$", exam, re.M)]
    assert len(times) == 8 and (sum(a for a, _ in times), sum(b for _, b in times)) == (10 * 60, 14 * 60)
    assert "são uma **previsão**" in exam and "não foi medida com estudantes" in exam


def test_diagrams_have_a_text_version_in_the_repository():
    for page in (EXAM, KEY):
        text = page.read_text(encoding="utf-8")
        assert "**A figura em texto.**" in text and "só é desenhado no portal" in text


def test_freeze_months_are_in_the_plan():
    exam, key = EXAM.read_text(encoding="utf-8"), KEY.read_text(encoding="utf-8")
    assert "**março**" in exam and "de abril a março" in exam
    months = "abril maio junho julho agosto setembro outubro novembro dezembro janeiro fevereiro março".split()
    assert (months.index("novembro") + 1, months.index("dezembro") + 1) == (8, 9)
    assert "**Congelamento** — meses 8 e 9 (novembro e dezembro)" in key
    assert "grupo de manutenção" in part(exam, "## Tarefa 4") and "**Grupos de manutenção.**" in key
    assert "3 dias para isolar" not in key and "conter já, pelo incidente" in key


# ------------------------------------------------------------------ A-04: alcance do requisito 6.3.3
def test_pci_one_month_has_exact_scope():
    for page in ("solution.md", "adr-002-prioritization.md", "adr-003-store-coverage.md"):
        text = (CASE / page).read_text(encoding="utf-8").replace("**", "")
        assert "um mês do lançamento do patch/atualização" in text, page
        assert "própria da Jatobá" in text, page
        assert "aplicáve" in text, page


@only_dev
def test_sources_sheet_lists_the_case_and_the_lesson():
    with (DOCS / "internal/evidence/r5/fontes.csv").open(encoding="utf-8", newline="") as handle:
        rows = {r["id"]: r for r in csv.DictReader(handle)}
    for source in ("PCI-DSS-401", "PCI-SAQ-D-SP-401"):
        assert "M14-L06" in rows[source]["aulas_base"] and "CASO-E-ADR-003" in rows[source]["caso_e"]
    assert rows["IBM-CTEM"]["natureza"] == "Secundária"


# ------------------------------------------------------------------ A-07: exceções do Vault Lock
def test_vault_lock_exceptions():
    text = lesson(M15, "05")
    answer = part(text, "**2.** Qual a diferença prática", r"\*\*3\.\*\*")
    for body in (text.split("**O que o modo conformidade não impede.**", 1)[1], answer):
        assert re.search(r"[Cc]ofre vazio", body) and "EXPIRED" in body and "90 dias" in body
    assert "no mínimo 3 dias" in answer


# ------------------------------------------------------------------ F-19: endereços
def test_broken_source_addresses_do_not_return():
    bibliography = (ROOT / "research/bibliography.yml").read_text(encoding="utf-8")
    for url in ("https://www.first.org/epss/model", "https://confidentialcomputing.io/about/", "https://slsa.dev/spec/v1\n",
                "https://kubernetes.io/docs/concepts/security/overview/"):
        assert f"url: {url}" not in bibliography, url
