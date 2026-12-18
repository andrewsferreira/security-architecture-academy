"""Regras de apresentação do portal (redesign com a identidade aprovada).

- Vitrine sem linguagem de release ou versão e sem o repositório do projeto.
- Laboratórios são a única exceção para links de repositório (instalação e README).
- Nenhuma requisição a terceiros: fontes e Mermaid servidos pelo próprio portal.
- Indicadores calculados só do conteúdo publicado.
- Cadeia de decisão de seis etapas com retroalimentação explícita.
- Identificadores e âncoras publicados continuam existindo.
"""

from __future__ import annotations

import copy
import re

import pytest

import render_curriculum as rc
from _common import DOCS, ROOT, load_config, load_manifest

MANIFEST = load_manifest()
CONFIG = load_config()["project"]
PROJECT_REPO = re.compile(r"github\.com/andrewsferreira(?:/|\b)", re.IGNORECASE)
VERSION = re.compile(r"\bv0\.\d+\.\d+\b")  # versões do projeto (fontes citadas têm versões próprias)
EDITION_ATTR = re.compile(r'data-saa-edition="[^"]*"')

# Páginas de vitrine: entrada, trilha, índices de conteúdo e institucionais.
SHOWCASE = [
    "index.md", "getting-started/index.md", "learning-paths/index.md", "learning-paths/study-plan.md",
    "curriculum/index.md", "curriculum/coverage-matrix.md", "about/index.md", "about/roadmap.md",
    "case-studies/index.md", "assessments/index.md", "artifacts/index.md", "resources/index.md",
    "resources/research-methodology.md", "labs/index.md", "executive-portfolio/index.md",
]


def visible(text: str) -> str:
    return EDITION_ATTR.sub("", text)


@pytest.mark.parametrize("page", SHOWCASE)
def test_showcase_has_no_release_language_or_project_repository(page):
    text = visible((DOCS / page).read_text(encoding="utf-8"))
    assert not PROJECT_REPO.search(text), f"{page}: link ou menção ao repositório do projeto"
    assert not VERSION.search(text), f"{page}: número de versão na tela"
    assert not re.search(r"\bReleases?\s+\d+\b(?![.\d])", text), f"{page}: 'Release N' na tela"
    assert "em desenvolvimento" not in text.lower(), page
    assert "Curriculum Roadmap" not in text, page


def test_navigation_has_no_external_repository_links_and_keeps_executive_entry():
    raw = (ROOT / "zensical.toml").read_text(encoding="utf-8")
    nav = raw.split("nav = [", 1)[1].split("\n]\n", 1)[0]
    assert "github.com" not in nav
    assert '{ "Visão executiva" = "executive-portfolio/index.md" }' in nav
    assert '{ "Trilha de formação" = [' in nav and "Roadmap" not in nav


def test_lab_pages_are_the_only_exception_for_repository_links():
    """O link ao repositório só pode aparecer em laboratórios (instalação e README) ou no registro de aprovação."""
    for page in sorted(DOCS.rglob("*.md")):
        rel = page.relative_to(DOCS).as_posix()
        if rel.startswith(("labs/", "internal/")) or rel == "getting-started/local-development.md":
            continue
        for line in page.read_text(encoding="utf-8").splitlines():
            if PROJECT_REPO.search(line):
                # Proveniência editorial preservada como está (revisão retroativa registrada nas aulas).
                assert line.startswith(("| Revisão técnica |", "| Revisão bibliográfica |")), f"{rel}: {line[:120]}"


def test_no_third_party_requests_from_templates_and_scripts():
    for path in [*(ROOT / "overrides").glob("*.html"), *(DOCS / "assets" / "javascripts").glob("*.js"),
                 *(DOCS / "assets" / "stylesheets").glob("*.css")]:
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r'(?:src|href)=["\'](https?://[^"\']+)', text):
            assert match.group(1).startswith(("https://www.linkedin.com/", "{{")), f"{path.name}: {match.group(1)}"
        assert "@import url(" not in text and "fonts.googleapis" not in text, path.name
    js = (DOCS / "assets" / "javascripts" / "mermaid-local.js").read_text(encoding="utf-8")
    vendor = re.search(r'"vendor/(mermaid-[\d.]+\.min\.js)"', js).group(1)
    assert (DOCS / "assets" / "javascripts" / "vendor" / vendor).is_file()
    assert (DOCS / "assets" / "javascripts" / "vendor" / "mermaid-LICENSE.txt").is_file()
    main = (ROOT / "overrides" / "main.html").read_text(encoding="utf-8")
    assert "assets/javascripts/mermaid-local.js" in main.split("{% block extrahead %}", 1)[1]


def test_stylesheet_has_no_release_counter():
    css = (DOCS / "assets" / "stylesheets" / "extra.css").read_text(encoding="utf-8")
    assert "Release" not in re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)


def test_indicators_count_only_published_content():
    data = copy.deepcopy(MANIFEST)
    counts = rc.published_counts(data)
    assert counts["lessons"] == sum(1 for u in data["modules"] if u["status"] == "published"
                                    for x in u["lessons"] if x["status"] == "published")
    target = next(u for u in data["modules"] if u["status"] == "published")
    before = rc.published_counts(data)
    target["status"] = "in-review"
    after = rc.published_counts(data)
    assert after["modules"] == before["modules"] - 1
    assert after["lessons"] == before["lessons"] - sum(1 for x in target["lessons"] if x["status"] == "published")
    block = rc.render_indicators(MANIFEST)
    assert f'<span class="saa-stats__value">{counts["lessons"]}</span>' in block
    assert f'<span class="saa-stats__value">{counts["modules"]}</span>' in block


def test_homepage_methodology_chain_has_six_steps_and_feedback():
    text = (DOCS / "index.md").read_text(encoding="utf-8")
    assert "Arquitetura de segurança é uma disciplina de decisões." in text
    chain = text.split("<div class=\"saa-chain\" data-saa-chain markdown>", 1)[1].split("## Trilha de formação", 1)[0]
    steps = re.findall(r"^### (.+)$", chain, re.MULTILINE)
    assert steps == ["Negócio", "Riscos", "Requisitos e políticas", "Controles", "Arquitetura e implementação",
                     "Monitoramento, evidências e revisão"]
    assert "**Retroalimentação.**" in chain
    script = (DOCS / "assets" / "javascripts" / "decision-chain.js").read_text(encoding="utf-8")
    assert 'role", "tablist"' in script and "ArrowRight" in script
    assert "assets/javascripts/decision-chain.js" in CONFIG["extra_javascript"]


def test_training_path_keeps_published_anchors_and_lists_every_level():
    home = rc.render_release_status(MANIFEST)
    for anchor in ("fundamentals", "professional", "architect"):
        assert f"{{ #{anchor} }}" in home
    path = rc.render_training_path(MANIFEST)
    for anchor in rc.ROADMAP_ANCHORS.values():
        assert f'<a id="{anchor}"></a>' in path
    for stage in MANIFEST["stages"]:
        assert f"## {stage['title']}" in path
    for unit in MANIFEST["modules"]:
        linked = f"](../{rc.unit_base(unit)}/index.md)" in path
        assert linked == (unit["status"] == "published"), unit["id"]
