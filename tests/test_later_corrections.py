"""Correção posterior: página publicada que muda depois da revisão diz isso, sem reescrever o registro original.

A linha "Correção posterior" traz versão, data no horário de Brasília e resumo, e diz "(prevista)" enquanto a versão
não foi publicada; o registro da revisão ou da aprovação original fica
como estava; e a correção consta da seção Fixed da mesma versão no CHANGELOG.
"""
from __future__ import annotations

import datetime as dt
import re

import pytest

import check_changelog as cc
from _common import DOCS, ROOT, load_manifest, read_front_matter

ROW = re.compile(r"^\| Correção posterior \| v(\d+\.\d+\.\d+)(?: \(prevista\))?, (\d{4}-\d{2}-\d{2}) \(horário de Brasília\) — (.{20,}) \|$",
                 re.MULTILINE)
ORIGINAL = re.compile(r"^\| (?:Revisão técnica|Aprovação da release) \| .*?(\d{4}-\d{2}-\d{2}) \|$", re.MULTILINE)
PAGES = [p for p in sorted(DOCS.rglob("*.md"))
         if "| Correção posterior |" in p.read_text(encoding="utf-8") and "internal" not in p.relative_to(DOCS).parts]
CHANGELOG = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")


def test_the_known_corrections_are_marked():
    names = {p.relative_to(DOCS).as_posix() for p in PAGES}
    assert {"modules/01-security-fundamentals/04-applied-cryptography.md",
            "modules/04-threat-modeling/04-mitre-attack-scenarios.md",
            "modules/10-azure-gcp/07-sc100-mapping.md",
            "artifacts/hybrid-security-architecture-blueprint.md"} <= names


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_correction_keeps_the_original_record(page):
    meta, body = read_front_matter(page)
    rows = ROW.findall(body)
    assert len(rows) == body.count("| Correção posterior |"), "formato: | Correção posterior | vX.Y.Z (prevista), AAAA-MM-DD (horário de Brasília) — resumo |"
    original = ORIGINAL.findall(body)
    assert meta["status"] == "published" and len(original) == 1, "só página já publicada recebe correção posterior"
    assert meta.get("reviewed_by") or meta.get("approved_by"), "registro original ausente do cabeçalho"
    for _, date, _ in rows:
        assert dt.date.fromisoformat(date) > dt.date.fromisoformat(original[0])
    assert str(meta["last_updated"]) >= max(date for _, date, _ in rows)


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_correction_is_in_the_changelog_of_its_version(page):
    item = read_front_matter(page)[0]["id"]
    lesson = re.fullmatch(r"M(\d{2})-L(\d{2})", item)
    # Aula aparece no CHANGELOG pelo nome; artefato, pelo identificador.
    label = f"Módulo {int(lesson[1])} — Aula {lesson[2]}" if lesson else f"`{item}`"
    for version, _, _ in ROW.findall(page.read_text(encoding="utf-8")):
        section = cc.section_body(CHANGELOG, version)
        assert section and "### Fixed" in section, f"v{version}: sem seção Fixed no CHANGELOG"
        assert label in section.split("### Fixed", 1)[1].split("\n### ", 1)[0], item


def test_published_lessons_do_not_call_the_final_report_a_draft():
    """E-01: o NIST IR 8547 é final desde 27/10/2026."""
    for module in load_manifest()["modules"]:
        for page in (DOCS / "modules").glob(f"{module['id'][1:]}-*/*.md"):
            for line in page.read_text(encoding="utf-8").splitlines():
                if "8547" in line:
                    assert "ipd" not in line and "ainda não final" not in line and "não uma norma final" not in line, page.name


def test_corrections_of_one_version_share_the_date_and_say_when_it_is_only_planned():
    """A-02: uma data por versão, e a marca "(prevista)" até a release ser aprovada."""
    state = {str(r["version"]): r["status"] for r in load_manifest()["releases"]}
    dates: dict[str, set[str]] = {}
    for page in PAGES:
        for line in page.read_text(encoding="utf-8").splitlines():
            if line.startswith("| Correção posterior |"):
                version, date, _ = ROW.match(line).groups()
                dates.setdefault(version, set()).add(date)
                assert ("(prevista)" in line) == (state[version] not in {"approved", "published"}), page.name
    assert dates and all(len(values) == 1 for values in dates.values()), dates
