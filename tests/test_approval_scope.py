"""Escopo da aprovação: aprovar uma release não altera o registro de aprovação de outra.

Cenário que originou o teste: ao exportar a release seguinte, o exportador gravava o novo aprovador em toda
página com ``reviewed_by: []``, inclusive nas já publicadas, que ficavam com duas chaves ``approved_by``.
"""
from __future__ import annotations

import copy
import datetime as dt
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import _common  # noqa: E402
import check_structure as cs  # noqa: E402
import export_release as ex  # noqa: E402

MANIFEST = _common.load_manifest()
DEV_REPOSITORY = (ROOT / ".git").exists() and not (ROOT / "RELEASE-MANIFEST.yml").is_file()
NEW = "Aprovador da Release Seguinte"
ON = dt.date(2027, 3, 1)
APPROVAL_FIELDS = ("status", "published_on", "reviewed_by", "approved_by")
REVIEW_LABELS = ("| Aprovação da release |", "| Processo de revisão |", "| Revisão técnica |")
PENDING = ex.REVIEW_ROW

PUBLISHED_BY_RELEASE = (
    "---\nstatus: published\nlast_updated: 2026-12-16\nreviewed_by: []\napproved_by: [Mantenedor]\n---\n\n"
    "| Aprovação da release | Mantenedor — v0.4.0, 2026-12-16 |\n| Processo de revisão | Percurso essencial |\n")
PUBLISHED_INDIVIDUALLY = (
    "---\nstatus: published\nreviewed_by: [Mantenedor]\n---\n\n"
    "| Revisão técnica | Revisado por Mantenedor — 2026-10-27 |\n")
IN_REVIEW = f"---\nstatus: in-review\nreviewed_by: []\n---\n\n{PENDING}\n"


def front(text: str) -> str:
    return text.split("---\n", 2)[1]


def keys(text: str, key: str) -> int:
    return sum(line.startswith(f"{key}:") for line in front(text).splitlines())


def items(manifest: dict) -> dict[str, dict]:
    """Todos os itens com status próprio: unidades, aulas e atividades."""
    found = {}
    for key in ex.SCOPES:
        for item in manifest.get(key) or []:
            found[str(item["id"])] = item
            found.update({str(lesson["id"]): lesson for lesson in item.get("lessons") or []})
    return found


def record(item: dict) -> dict:
    return {field: item.get(field) for field in APPROVAL_FIELDS}


def future_release(manifest: dict, human_review: str) -> tuple[dict, dict]:
    """Manifesto com uma release futura pronta para publicar: um módulo e um caso novos em revisão."""
    data = copy.deepcopy(manifest)
    module = copy.deepcopy(next(m for m in data["modules"] if m["id"] == "M00"))
    module.update(id="M90", stage=data["stages"][-1]["id"], status="in-review", path="modules/90-x/index.md")
    for number, lesson in enumerate(module["lessons"], 1):
        lesson.update(id=f"M90-L{number:02d}", status="in-review")
    for item in [module, *module["lessons"]]:
        for field in ("published_on", "reviewed_by", "approved_by"):
            item.pop(field, None)
    data["modules"].append(module)
    data["case_studies"].append({"id": "CS-Z", "title": "Caso", "modules": ["M90"], "status": "in-review",
                                 "reviewed_by": [], "path": "case-studies/case-z/index.md"})
    release = {"id": "R90", "version": "9.0.0", "status": "approved", "human_review": human_review,
               "modules": ["M90"], "case_studies": ["CS-Z"], "approved_by": [NEW], "approved_on": ON}
    data["releases"].append(release)
    return data, release


# ------------------------------------------------------------------ páginas
@pytest.mark.parametrize("human_review", _common.HUMAN_REVIEW)
@pytest.mark.parametrize("text", [PUBLISHED_BY_RELEASE, PUBLISHED_INDIVIDUALLY], ids=["por-release", "individual"])
def test_published_page_keeps_its_approval(text, human_review):
    assert ex.publish_page(text, [NEW], ON, "docs/modules/09-aws/01-x.md", human_review, "9.0.0") == text


@pytest.mark.parametrize("human_review", _common.HUMAN_REVIEW)
def test_every_published_page_of_the_repository_keeps_its_approval(human_review):
    """R1 a R4 e as próximas: nenhuma página já publicada recebe o aprovador de outra release."""
    checked = 0
    for page in sorted((ROOT / "docs").rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        if _common.read_front_matter(page)[0].get("status") != "published":
            continue
        out = ex.publish_page(text, [NEW], ON, page.relative_to(ROOT).as_posix(), human_review, "9.0.0")
        rel = page.relative_to(ROOT).as_posix()
        assert front(out) == front(text), f"{rel}: registro de aprovação alterado"
        assert NEW not in out, f"{rel}: recebeu o aprovador de outra release"
        rows = [[ln for ln in t.splitlines() if ln.startswith(REVIEW_LABELS)] for t in (text, out)]
        assert rows[0] == rows[1], f"{rel}: linhas de revisão alteradas"
        checked += 1
    assert checked > 100


@pytest.mark.parametrize(("human_review", "field"), [("individual", "reviewed_by"), ("essential-path", "approved_by")])
def test_page_in_review_receives_the_approval_once(human_review, field):
    out = ex.publish_page(IN_REVIEW, [NEW], ON, "docs/modules/90-x/01-x.md", human_review, "9.0.0")
    meta = yaml.safe_load(front(out))
    assert meta["status"] == "published" and meta[field] == [NEW]
    assert keys(out, "approved_by") == (1 if field == "approved_by" else 0) and keys(out, "reviewed_by") == 1
    assert PENDING not in out and NEW in out.split("---\n", 2)[2]
    assert ex.publish_page(out, ["Outro"], ON, "docs/modules/90-x/01-x.md", human_review, "9.1.0") == out


def test_page_in_review_with_an_approval_is_refused():
    """Página reaberta com a aprovação antiga: exportar esconderia qual aprovação vale."""
    reopened = PUBLISHED_BY_RELEASE.replace("status: published", "status: in-review")
    with pytest.raises(ex.ExportError, match="já tem aprovação"):
        ex.publish_page(reopened, [NEW], ON, "docs/modules/09-aws/01-x.md", "essential-path", "9.0.0")


def test_only_the_front_matter_holds_the_record():
    """Um exemplo de YAML no corpo da página não é o registro dela."""
    sample = "```yaml\nstatus: in-review\nreviewed_by: []\n```\n"
    for text in (PUBLISHED_INDIVIDUALLY + sample, IN_REVIEW + sample):
        out = ex.publish_page(text, [NEW], ON, "docs/modules/90-x/01-x.md", "essential-path", "9.0.0")
        assert out.endswith(sample)


# ---------------------------------------------------------------- manifesto
@pytest.mark.parametrize("human_review", _common.HUMAN_REVIEW)
def test_future_release_keeps_every_previous_record(human_review):
    data, release = future_release(MANIFEST, human_review)
    before = {k: record(v) for k, v in items(data).items() if v["status"] == "published"}
    scope = {key: {str(i["id"]) for i in data.get(key) or [] if i["status"] in {"published", "in-review"}}
             for key in ex.SCOPES}
    out = items(ex.transform_manifest(data, scope, "final", release))
    assert len(before) > 100
    assert {k: record(out[k]) for k in before} == before
    field = "reviewed_by" if human_review == "individual" else "approved_by"
    for new in ("M90", "M90-L01", "CS-Z"):
        assert (out[new]["status"], out[new]["published_on"], out[new][field]) == ("published", ON, [NEW]), new


@pytest.mark.parametrize("release_id", [r["id"] for r in MANIFEST["releases"] if r["status"] == "published"])
def test_reexport_of_each_release_keeps_the_records_in_scope_and_drops_the_others(release_id):
    data = copy.deepcopy(MANIFEST)
    release = next(r for r in data["releases"] if r["id"] == release_id)
    release.update(approved_by=[NEW], approved_on=ON)
    before = {k: record(v) for k, v in items(data).items()}
    scope = ex.cumulative_scope(data, release_id)
    inside = {i for ids in scope.values() for i in ids}
    for key, item in items(ex.transform_manifest(data, scope, "final", release)).items():
        if key.split("-L")[0] in inside or key in inside:
            if before[key]["status"] == "published":
                assert record(item) == before[key], key
        else:
            assert item["status"] == "planned", key
            assert not {"published_on", "reviewed_by", "approved_by"} & item.keys(), f"{key}: registro fora do escopo"


# ---------------------------------------------------- gate de chaves repetidas
DUPLICATED = PUBLISHED_BY_RELEASE.replace("approved_by: [Mantenedor]", f"approved_by: [{NEW}]\napproved_by: [Mantenedor]")


def test_duplicated_front_matter_key_is_an_error(tmp_path):
    page = tmp_path / "x.md"
    page.write_text(DUPLICATED, encoding="utf-8")
    with pytest.raises(yaml.YAMLError, match="approved_by"):
        _common.read_front_matter(page)
    page.write_text(PUBLISHED_BY_RELEASE, encoding="utf-8")
    assert _common.read_front_matter(page)[0]["approved_by"] == ["Mantenedor"]


def test_structure_gate_reports_the_duplicated_key(tmp_path, monkeypatch):
    (tmp_path / "x.md").write_text(DUPLICATED, encoding="utf-8")
    monkeypatch.setattr(cs, "DOCS", tmp_path)
    assert any("docs/x.md" in e and "approved_by" in e for e in cs.check(release=False).errors)


def test_duplicated_manifest_key_is_an_error(tmp_path):
    path = tmp_path / "manifest.yml"
    path.write_text("releases:\n  - id: R1\n    approved_by: [A]\n    approved_by: [B]\n", encoding="utf-8")
    with pytest.raises(yaml.YAMLError, match="approved_by"):
        _common.load_manifest(path)


# ------------------------------------------------------------ exportação real
@pytest.mark.skipif(not DEV_REPOSITORY, reason="exportação: só no repositório de desenvolvimento")
def test_real_export_keeps_the_approval_of_published_pages(tmp_path, monkeypatch):
    """Reprodução do defeito: exportação final completa, com outro aprovador, sobre páginas já publicadas."""
    last = [r["id"] for r in MANIFEST["releases"] if r["status"] == "published"][-1]
    manifest = copy.deepcopy(MANIFEST)
    release = next(r for r in manifest["releases"] if r["id"] == last)
    release.update(approved_by=[NEW], approved_on=ON)
    # Com uma versão de correção em preparo, a exportação final gera a correção: ela também recebe o aprovador.
    pending = (release.get("patches") or [None])[-1]
    if pending and pending.get("status") in {"in-review", "approved"}:
        pending.update(status="approved", approved_by=[NEW], approved_on=ON)
    monkeypatch.setattr(ex, "load_manifest", lambda *_: copy.deepcopy(manifest))
    # O CHANGELOG já datado e o commit aprovado têm testes próprios; aqui interessam as páginas.
    monkeypatch.setattr(ex, "publish_changelog", lambda text, version, date: text)
    monkeypatch.setattr(ex, "check_approved_commit", lambda *_: "0" * 40)
    ex.export(last, "final", tmp_path / "out")
    wrong = []
    for page in sorted((tmp_path / "out" / "docs").rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        if NEW in text or (text.startswith("---\n") and keys(text, "approved_by") > 1):
            wrong.append(page.relative_to(tmp_path / "out").as_posix())
    assert wrong == []
