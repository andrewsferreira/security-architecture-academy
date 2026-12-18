"""Coerência entre o estado real das releases e o que as páginas públicas dizem sobre ele."""

from __future__ import annotations

import re

import pytest

import render_curriculum as rc
from _common import DOCS, ROOT, load_manifest

MANIFEST = load_manifest()
MODULES = {m["id"]: m for m in MANIFEST["modules"]}
R1 = next(r for r in MANIFEST["releases"] if r["id"] == "R1")
R1_PUBLISHED = all(MODULES[m]["status"] == "published" for m in R1["modules"])

# Frases que contradizem uma Release 1 publicada (encontradas na v0.1.0 e corrigidas na v0.1.1).
STALE = [
    r"n[ãa]o estiverem publicados",
    r"Nenhum n[íi]vel est[áa] publicado",
    r"aguardando a revis[ãa]o do mantenedor para publica[çc][ãa]o",
    r"primeiro conjunto de conte[úu]do [ée] o \*\*M[óo]dulo 0?2",
    r"dispon[íi]vel para revis[ãa]o o material",
    r"As aulas do \*\*M02\*\* est[ãa]o produzidas",
]


def student_pages():
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if not rel.startswith(("docs/internal/", "docs/resources/")):
            yield path
    for name in ("README.md", "GETTING-STARTED.md", "ROADMAP.md"):
        yield ROOT / name


@pytest.mark.skipif(not R1_PUBLISHED, reason="Release 1 ainda não publicada")
def test_no_stale_unpublished_statements():
    found = []
    for path in student_pages():
        text = path.read_text(encoding="utf-8")
        for pattern in STALE:
            if re.search(pattern, text):
                found.append(f"{path.relative_to(ROOT)}: {pattern}")
    assert not found, "\n".join(found)


def test_roadmap_release_table_follows_manifest():
    """O estado das releases no ROADMAP é gerado do manifesto; o texto à mão não declara estado."""
    text = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
    block = text.split("<!-- roadmap-releases:start -->", 1)[1].split("<!-- roadmap-releases:end -->", 1)[0]
    assert block.strip() == rc.render_roadmap_releases(MANIFEST).strip()
    rows = {line.split("|")[1].strip(): line for line in block.splitlines() if line.startswith("| **")}
    assert len(rows) == len(MANIFEST["releases"])
    for rel in MANIFEST["releases"]:
        row = next(v for k, v in rows.items() if k.startswith(f"**{rel['id'][1:]} — "))
        published = rc.release_availability(MANIFEST, rel)[0] == "published"
        assert ("✅ disponível" in row) == published, rel["id"]
    hand_written = text.replace(block, "")
    for claim in ("✅ disponível", "em revisão", "aguardando", "não publicada"):
        assert claim not in hand_written, claim


@pytest.mark.skipif(not R1_PUBLISHED, reason="Release 1 ainda não publicada")
def test_getting_started_starts_at_initial_module():
    text = (DOCS / "getting-started" / "index.md").read_text(encoding="utf-8")
    available = text.split("## O que está disponível", 1)[1].split("\n## ", 1)[0]
    first = re.search(r"\]\(\.\./modules/([\w-]+)/index\.md\)", available).group(1)
    assert first == "00-foundations"
    assert rc.render_available(MANIFEST).strip() in available
    assert "Nível 0" in available or "Níveis 0," in available


def test_homepage_availability_follows_manifest():
    """Trilha da página inicial: um nível só aparece disponível quando todos os seus módulos estão publicados."""
    block = rc.render_release_status(MANIFEST)
    for stage in MANIFEST["stages"]:
        units = [u for u in MANIFEST["modules"] if u["stage"] == stage["id"]]
        published = bool(units) and all(u["status"] == "published" for u in units)
        card = block.split(f'<p class="saa-path__number">{stage["title"].split(" — ")[0]}</p>', 1)[1].split("</div>", 1)[0]
        assert ("saa-avail--available" in card) == published, stage["id"]
        for u in units:
            assert (f"]({rc.unit_base(u)}/index.md)" in card) == (u["status"] == "published"), u["id"]
    visible = re.sub(r'data-saa-edition="[^"]*"', "", block)
    assert not re.search(r"\bv\d+\.\d+\.\d+", visible) and "Release" not in visible


def test_status_legend_keeps_definitions():
    """A legenda descreve cada status; não é o estado de um item e não pode ser reescrita."""
    text = (DOCS / "curriculum" / "index.md").read_text(encoding="utf-8")
    for status, label in (("in-review", "In Review"), ("published", "Published"), ("draft", "Draft")):
        assert f'| <span class="saa-status saa-status--{status}">{label}</span> |' in text


@pytest.mark.skipif(not (ROOT / "authoring").is_dir(), reason="templates de autoria só no desenvolvimento")
def test_lesson_templates_start_at_l01():
    for name in ("technical-lesson.md", "concept-explanation.md"):
        text = (ROOT / "authoring" / name).read_text(encoding="utf-8")
        assert re.search(r"^id: M\d{2}-L01$", text, re.M), name
        assert not re.search(r"M\d{2}-L00", text), name
