"""Regressões da auditoria da v0.5.0-rc3 (A-01 a A-12) e das decisões DQ-1 e DQ-2.

Testes de conteúdo mostram que a regra está escrita e que as contas fecham; não provam uma arquitetura.
"""
from __future__ import annotations

import copy
import datetime as dt
import re

import pytest

import export_release as ex
import validate_manifest as vm
from _common import DOCS, ROOT, load_manifest
from test_complementary_activities import activity
from test_level4_assessment import ANSWERS, PAGE, sections

MANIFEST = load_manifest()
DEV_REPOSITORY = (ROOT / ".git").exists() and not (ROOT / "RELEASE-MANIFEST.yml").is_file()
only_dev = pytest.mark.skipif(not DEV_REPOSITORY, reason="material interno: só no repositório de desenvolvimento")
CASE = (DOCS / "case-studies/case-e-jatoba/solution.md").read_text(encoding="utf-8")
PROGRAM = (DOCS / "artifacts/vulnerability-management-program.md").read_text(encoding="utf-8")
EXCEPTIONS = (DOCS / "modules/14-vulnerability-management/06-ownership-sla-exceptions.md").read_text(encoding="utf-8")
ENCRYPTION = (DOCS / "modules/13-data-security/02-encryption-rest-transit-use.md").read_text(encoding="utf-8")
SBOM = (DOCS / "modules/12-application-security/08-sast-dast-sca-sbom.md").read_text(encoding="utf-8")


def row(text: str, start: str) -> str:
    found = [line.strip() for line in text.splitlines() if line.strip().startswith(start)]
    assert len(found) == 1, (start, len(found))
    return found[0]


# ---------------------------------------------------------------- A-01
def test_the_photos_are_the_third_incident_from_task_4_to_the_board():
    page, answers = sections(PAGE), sections(ANSWERS)
    # O enunciado pede o caso, mas não diz que é incidente nem quantos são: a Tarefa 4 mede isso (G-02).
    statement = PAGE.read_text(encoding="utf-8")
    assert "que **você** decidiu abrir na Tarefa 4, sejam quantos forem" in page[6][2] and "**cada caso que você abriu**" in page[6][2]
    assert not re.search(r"(?i)três (incidentes|situações|casos)|terceiro incidente|incidente das fotos", statement)
    assert not re.search(r"(?i)token|fotos|A\d|fornecedor comprometido|chamado", page[6][0] + page[6][2])
    assert "**terceiro incidente**" in answers[4][2]
    plan = row(answers[8][2], "| **Já, sem ser iniciativa** |")
    assert "Três incidentes abertos e comunicados" in plan and "configuração registrada antes" in plan
    summary = answers[8][2].split("**(e) Resumo executivo**", 1)[1]
    assert "Três incidentes" in summary and "fotos" in summary
    assert not re.search(r"[Dd]ois incidentes|[Dd]ois casos abertos", PAGE.read_text(encoding="utf-8") + ANSWERS.read_text(encoding="utf-8"))


def test_photo_evidence_is_recorded_before_the_bucket_is_closed():
    photos = sections(ANSWERS)[6][2].split("**As fotos (A5), terceiro incidente.**", 1)[1].split("**(b)", 1)[0]
    assert photos.index("**Registrar antes de mudar:**") < photos.index("**Fechar** o acesso público")
    for topic in ("24 horas", "três dias úteis", "**operadora**", "**controladora**", "fecha-se assim mesmo"):
        assert topic in photos, topic


# ---------------------------------------------------------------- A-03
@only_dev
def test_audit_spreadsheets_are_versioned_and_in_sync():
    import build_audit_evidence as evidence

    assert evidence.objective_errors() == []
    assert len(evidence.read(evidence.OBJECTIVES)) == 120
    assert evidence.SOURCES.read_text(encoding="utf-8") == evidence.render_sources()
    assert {r["estado"] for r in evidence.read(evidence.SOURCES)} <= {"Verified", "Partially Verified", "Not Verified"}


# ---------------------------------------------------------------- A-05 e A-10
def test_zero_targets_depend_on_coverage():
    for text, name in ((CASE, "| KRI-01 |"), (PROGRAM, "| VM-KRI-01 |")):
        line = row(text, name)
        assert re.search(r"cobertos|verificados", line) and re.search(r"em cada ambiente|onde há cobertura", line), name
    assert "Zero a partir do mês 3" not in CASE
    waves = CASE.split("### O que o KRI-01 enxerga em cada onda", 1)[1].split("\n## ", 1)[0]
    assert all(m in waves for m in ("Mês 3", "Mês 7", "Mês 12", "Ainda cego", '"não medido"'))


def days(cell: str) -> int:
    return int(re.search(r"(\d+) dias", cell)[1])


@pytest.mark.parametrize("text", [CASE, PROGRAM], ids=["caso-e", "art-vmp"])
def test_exception_never_outlives_the_deadline(text):
    for category in ("Agir", "Atender", "Acompanhar de perto"):
        lines = [line for line in text.splitlines() if line.startswith(f"| {category} |") and " dias" in line]
        deadline, exception = lines
        assert days(exception.split("|")[3]) <= days(deadline.split("|")[3]), category


def test_lesson_states_the_exception_limit():
    assert "**não passe do prazo-teto da categoria**" in EXCEPTIONS and "**Teto externo não se estende.**" in EXCEPTIONS
    limits = {"Agir": 3, "Atender": 14, "Acompanhar de perto": 30}
    for category, limit in limits.items():
        line = next(li for li in EXCEPTIONS.splitlines() if li.startswith(f"| {category} |"))
        assert days(line.split("|")[3]) == limit


def test_coverage_total_does_not_come_from_the_tool_that_checks():
    table = CASE.split("Fonte do total (denominador)", 1)[1].split("\n\n", 1)[0]
    sources = [line.split("|")[2] for line in table.splitlines() if line.startswith("| ")]
    assert len(sources) == 7
    assert not [s for s in sources if re.search(r"EDR|agente|monitoração passiva|descoberta externa", s)]


def test_recurring_cost_adds_up_and_reaches_the_board():
    table = CASE.split("a partir do ano 2 (R$) |", 1)[1].split("**Total recorrente**", 1)
    values = [int(v.replace(".", "")) for v in re.findall(r"\| ([\d.]+) \|$", table[0], re.M)]
    total = int(re.search(r"\*\*([\d.]+)\*\*", table[1])[1].replace(".", ""))
    assert sum(values) == total == 1_800_000
    assert "R$ 1,8 milhão por ano" in CASE.split("## Resumo executivo", 1)[1]


def test_case_e_score_is_declared_as_self_assessment():
    weights = {"Segurança": 20, "Cobertura de requisitos": 15, "Justificativas": 20, "Viabilidade operacional": 15,
               "Resiliência": 10, "Custo": 10, "Documentação": 10}
    section = CASE.split("## Autoavaliação desta solução pela rubrica", 1)[1]
    score = sum(w * (1 if "| Excelente |" in row(section, f"| {c} |") else 0.7) for c, w in weights.items())
    assert score == 85 and "**85** de 100" in section and "**É uma autoavaliação:**" in section


# ---------------------------------------------------------------- A-06 e A-08
def test_final_schedule_is_not_limited_to_112_bits():
    assert "em **todos os tamanhos hoje aceitos**" in ENCRYPTION
    assert "com pelo menos 112 bits de segurança clássica e EdDSA" not in ENCRYPTION


def test_sbom_minimum_is_not_called_mandatory():
    section = SBOM.split("**Mínimo não quer dizer obrigatório.**", 1)[1].split("\n## ", 1)[0]
    for level in ("| **Obrigatório** |", "| **Mínimo esperado** |", "| **Recomendado dentro do campo** |", "| **Fora do mínimo** |"):
        assert level in section, level
    assert "2026_cisa_sbom_minimum_elements_508c.pdf" in SBOM and "15 agências" in SBOM


# ---------------------------------------------------------------- A-11
def test_manifest_date_follows_the_records():
    recorded = [r[f] for r in MANIFEST["releases"] for f in ("approved_on", "published_on") if isinstance(r.get(f), dt.date)]
    assert MANIFEST["updated"] >= max(recorded)


def test_changelog_describes_the_release_and_not_the_candidates():
    section = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8").split("## [0.5.0]", 1)[1].split("\n## [", 1)[0]
    assert not re.search(r"auditoria independente|revisão da candidata|\brc\d", section)


# ---------------------------------------------------------------- A-12
def test_dual_signature_requires_both():
    answer = activity("M13-L02")[1]
    assert "quando **as duas** conferem" in answer and "adulterada, recusado" in answer


def test_api_discovery_and_past_exposure_are_part_of_the_answer():
    answer = activity("M12-L03")[1]
    for topic in ("**Descoberta:**", "DNS e certificados", "**abrir incidente**", "Levante desde quando", "**inconclusivo**"):
        assert topic in answer, topic


# ---------------------------------------------------------------- DQ-1
@only_dev
def test_publication_edits_wait_for_the_release(tmp_path):
    """DQ-1: a coluna do Nível 4 só mudou com a R5 publicada; depois, a troca vive na página de origem."""
    page = "docs/curriculum/competencies.md"
    source = (ROOT / page).read_text(encoding="utf-8")
    assert source.count("Caso E e avaliação integradora") == 3 and "Módulos 12 a 15 | Módulos 16 e 17 |" in source
    assert not (ROOT / ex.ON_PUBLICATION / "R5.yml").exists(), "publicada a R5, o arquivo de trocas sai"
    # O mecanismo continua valendo para as próximas releases: mesma troca, com a página de antes da publicação.
    after_row = "| C9 | — | — | Módulos 5, 7 e 8 | Módulo 11 | Módulo 14, Caso E e avaliação integradora | Módulos 16 e 17 |"
    before_row = "| C9 | — | — | Módulos 5, 7 e 8 | Módulo 11 | Módulo 14 | Módulos 16 e 17 |"
    assert source.count(after_row) == 1
    before = source.replace(after_row, before_row)
    edits = tmp_path / "root" / ex.ON_PUBLICATION
    edits.mkdir(parents=True)
    (edits / "R5.yml").write_text(
        "edits:\n  - path: " + page + "\n    replace:\n      - from: \"" + before_row + "\"\n"
        "        to: \"" + after_row + "\"\n", encoding="utf-8")
    target = tmp_path / "out" / page
    target.parent.mkdir(parents=True)
    target.write_text(before, encoding="utf-8")
    assert ex.apply_publication_edits(tmp_path / "out", "R5", tmp_path / "root") == [page]
    assert target.read_text(encoding="utf-8") == source
    assert ex.apply_publication_edits(tmp_path / "out", "R5", tmp_path / "root") == [page], "trocas já feitas são aceitas"
    target.write_text(before.replace("| C9 |", "| C9* |"), encoding="utf-8")
    with pytest.raises(ex.ExportError, match="trecho não encontrado"):
        ex.apply_publication_edits(tmp_path / "out", "R5", tmp_path / "root")
    assert not ex.is_public(f"{ex.ON_PUBLICATION}/R5.yml", ex.load_allowlist())


def test_planned_mark_leaves_only_at_publication():
    line = "| Correção posterior | v0.5.0 (prevista), 2026-12-17 (horário de Brasília) — resumo da correção |"
    assert ex.confirm_corrections(line, "0.5.0") == line.replace(" (prevista)", "")
    assert ex.confirm_corrections(line, "0.6.0") == line


# ---------------------------------------------------------------- DQ-2
@pytest.mark.parametrize("value", [None, "pending", "completa"])
def test_final_export_refuses_a_release_without_the_human_review_scope(value, tmp_path, monkeypatch):
    data = copy.deepcopy(MANIFEST)
    release = data["releases"][-1]
    release.update(status="approved", approved_by=["Mantenedor"], approved_on=dt.date(2027, 1, 4), published_on=None)
    release.pop("human_review", None)
    if value:
        release["human_review"] = value
    monkeypatch.setattr(ex, "load_manifest", lambda *_: data)
    with pytest.raises(ex.ExportError, match="human_review é obrigatório"):
        ex.export(release["id"], "final", tmp_path / "out")
    assert not (tmp_path / "out").exists()


@pytest.mark.parametrize("value", ex.HUMAN_REVIEW)
def test_recorded_scope_is_accepted(value):
    ex.check_human_review({"human_review": value}, "R9")


def test_releases_published_before_the_field_are_still_exportable():
    for release in MANIFEST["releases"]:
        if release["status"] == "published":
            ex.check_human_review(release, release["id"])


@pytest.mark.parametrize(("status", "value", "accepted"), [
    ("in-review", "pending", True), ("approved", None, False), ("approved", "pending", False),
    ("approved", "essential-path", True), ("published", None, True), ("planned", None, True)])
def test_manifest_validator_tracks_the_review_state(status, value, accepted):
    class Probe:
        check = vm_class.check_human_review

        def __init__(self):
            self.m, self.errors = {"releases": [{"id": "R9", "status": status, **({"human_review": value} if value else {})}]}, []

        def err(self, message):
            self.errors.append(message)

    probe = Probe()
    probe.check()
    assert (probe.errors == []) is accepted


vm_class = next(c for c in vars(vm).values() if isinstance(c, type) and hasattr(c, "check_human_review"))
