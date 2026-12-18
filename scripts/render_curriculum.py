#!/usr/bin/env python3
"""Gera as páginas derivadas de curriculum/manifest.yml e da Research Library (research/).

Saídas (blocos entre marcadores <!-- nome:start --> / <!-- nome:end -->):
    docs/curriculum/index.md                → blocos "curriculum" e "activities"
    docs/curriculum/dependencies.md         → bloco "dependencies" (grafo Mermaid)
    docs/resources/index.md                 → blocos "library-summary" e "sources"
    docs/resources/books.md                 → bloco "books"
    docs/resources/official-frameworks.md   → bloco "frameworks"
    docs/resources/cloud-security.md        → bloco "cloud"
    docs/resources/reference-matrix.md      → bloco "reference-matrix"
    docs/resources/coverage.md              → bloco "coverage"
    docs/index.md                           → blocos "indicators" e "release-status" (indicadores e trilha por nível)
    docs/about/roadmap.md                   → bloco "training-path" (trilha de formação, Níveis 0–5)
    docs/case-studies/index.md              → bloco "case-studies" (tabela de estudos de caso)
    docs/assessments/index.md               → bloco "assessments" (tabela de avaliações disponíveis)
    docs/artifacts/index.md                 → bloco "artifact-models" (tabela de modelos de artefatos)
    CURRICULUM.md                           → arquivo inteiro (visão para o GitHub)

Nomenclatura pública (regras em scripts/naming.py), aplicada a partir do manifesto:
    páginas de aula      → title, public_title, H1, metadados e bloco "next-steps" na última aula
    índices de módulo    → title, H1 e bloco "lessons" (lista numerada de aulas)
    zensical.toml        → rótulos dos grupos de módulos na navegação

Uso:
    python scripts/render_curriculum.py           # atualiza os arquivos
    python scripts/render_curriculum.py --check   # falha se algum estiver desatualizado (CI)
"""

from __future__ import annotations

import argparse
import json
import posixpath
import re
import sys
import unicodedata
from collections import OrderedDict
from pathlib import Path
from typing import Any

import yaml

from _common import DOCS, ROOT, current_version, load_manifest, release_publications
from naming import Naming, module_name, modules_phrase

BIBLIOGRAPHY = ROOT / "research" / "bibliography.yml"
KNOWLEDGE_MAP = ROOT / "research" / "knowledge-map.yml"
REPO_BLOB = "https://github.com/andrewsferreira/security-architecture-academy/blob/main/"
LABELS = {
    "planned": "Planned",
    "draft": "Draft",
    "in-review": "In Review",
    "published": "Published",
    "deprecated": "Deprecated",
}
ACCESS = {
    "public": "Público",
    "free-registration": "Gratuito com cadastro",
    "free-restricted": "Gratuito com restrições",
    "paid": "Pago",
    "unconfirmed": "Não confirmado",
}
TYPES = {
    "documentation": "Documentação",
    "course": "Curso",
    "lab": "Laboratório",
    "guide": "Guia",
    "video": "Vídeo",
    "reference": "Referência",
}
SITE = "https://andrewsferreira.github.io/security-architecture-academy/"


# ---------------------------------------------------------------- utilidades
def badge(status: str) -> str:
    return f'<span class="saa-status saa-status--{status}">{LABELS.get(status, status)}</span>'


def hours(minutes: int) -> str:
    h, m = divmod(minutes, 60)
    return f"{h} h {m:02d} min" if m else f"{h} h"


def module_number(mid: str) -> str:
    return mid[1:]


def unit_base(unit: dict[str, Any]) -> str:
    if unit["id"].startswith("M"):
        return f"modules/{module_number(unit['id'])}-{unit['slug']}"
    return f"complements/{unit['slug']}"


def splice(page: str, name: str, block: str) -> str:
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if start not in page or end not in page:
        raise SystemExit(f"Marcadores {start} / {end} não encontrados")
    head, rest = page.split(start, 1)
    _, tail = rest.split(end, 1)
    return f"{head}{start}\n\n{block.rstrip()}\n\n{end}{tail}"


# ------------------------------------------------------- Curriculum Roadmap
def render_curriculum(m: dict[str, Any]) -> str:
    domains = {d["id"]: d["title"] for d in m["domains"]}
    tiers = {t["id"]: t["title"] for t in m["tiers"]}
    modules = m["modules"]
    lessons = [lesson for mod in modules for lesson in mod["lessons"]]
    counts = OrderedDict((s, 0) for s in LABELS)
    for lesson in lessons:
        counts[lesson["status"]] += 1
    pub_mods = [u for u in modules if u["status"] == "published"]
    pub_lessons = [x for u in pub_mods for x in u["lessons"] if x["status"] == "published"]
    pub_total = sum(x["minutes"] for x in pub_lessons)
    out = [
        f"**Publicado: {len(pub_mods)} módulos · {len(pub_lessons)} aulas · cerca de {pub_total // 60} horas de aulas** "
        "(sem laboratórios, estudos de caso e avaliações). "
        f"O currículo completo tem {len(modules)} módulos e {len(lessons)} aulas, com a seção complementar. "
        "Status das aulas: " + " · ".join(f"{LABELS[s]} **{n}**" for s, n in counts.items() if n) + ".",
        "",
    ]
    naming = Naming(m)
    for stage in m["stages"]:
        items = [mod for mod in modules if mod["stage"] == stage["id"]]
        out += [f"### {stage['title']}", "", stage["summary"], "",
                "| Módulo | Título | Aulas | Carga | Fase | Status |", "|:---|:---|:---|:---|:---|:---|"]
        for mod in items:
            title = mod["title"]
            if mod.get("path") and mod["status"] != "planned":
                title = f"[{title}](../{mod['path']})"
            minutes = sum(lesson["minutes"] for lesson in mod["lessons"])
            out.append(f"| {module_name(mod['id'])}<br><small>`{mod['id']}`</small> | {title} | {len(mod['lessons'])} | "
                       f"{hours(minutes)} | {mod['phase']} | {badge(mod['status'])} |")
        out.append("")
        for mod in items:
            doms = ", ".join(domains[d] for d in mod["domains"])
            prereq = ", ".join(module_name(p) for p in mod["prerequisites"]) or "nenhum"
            out += [f'??? abstract "{naming.module_title(mod["id"])}"', "",
                    f"    **ID técnico:** `{mod['id']}` · **Domínios:** {doms} · **Pré-requisitos:** {prereq}", "",
                    "    | Aula | Título | Profundidade | Tempo | Status |", "    |:---|:---|:---|:---|:---|"]
            for lesson in mod["lessons"]:
                ltitle = lesson["title"]
                if lesson.get("file") and lesson["status"] != "planned":
                    ltitle = f"[{ltitle}](../{unit_base(mod)}/{lesson['file']})"
                out.append(f"    | {naming.lesson(lesson['id']).label}<br><small>`{lesson['id']}`</small> | {ltitle} | "
                           f"{tiers[lesson['tier']]} | {lesson['minutes']} min | {badge(lesson['status'])} |")
            out.append("")
    for comp in m.get("complements") or []:
        out += ["### Seção complementar", "",
                f"| ID | Conteúdo | Aulas | Fase | Status |", "|:---|:---|:---|:---|:---|",
                f"| `{comp['id']}` | {comp['title']} | {len(comp['lessons'])} | {comp['phase']} | {badge(comp['status'])} |", ""]
    out.append("<small>Títulos de aulas com status Planned são provisórios até a produção do módulo.</small>")
    return "\n".join(out)


def render_activities(m: dict[str, Any]) -> str:
    titles = {
        "case_studies": "Estudos de caso",
        "labs": "Laboratórios",
        "assessments": "Avaliações",
        "artifacts": "Modelos de artefatos",
    }
    out: list[str] = []
    for key, heading in titles.items():
        out += [f"### {heading}", "", "| ID | Título | Módulos | Fase | Status |", "|:---|:---|:---|:---|:---|"]
        for item in m.get(key) or []:
            title = item["title"]
            if item.get("path") and item["status"] != "planned":
                title = f"[{title}](../{item['path']})"
            if item.get("tested"):
                title += " · *executado e testado*"
            mods = ", ".join(module_name(x) for x in item.get("modules") or []) or "—"
            out.append(f"| `{item['id']}` | {title} | {mods} | {item['phase']} | {badge(item['status'])} |")
        out.append("")
    return "\n".join(out)


# ------------------------------------------- Índices de estudos de caso e modelos
# Gerados do manifesto para que cada release exporte só links para o que está no seu escopo: na árvore
# exportada, itens de releases futuras chegam como `planned`, sem `path`, e aparecem sem link.
def _available(item: dict[str, Any]) -> bool:
    return bool(item.get("path")) and item.get("status") != "planned" and (DOCS / item["path"]).is_file()


def _relative(target: str, base: str) -> str:
    path, _, anchor = target.partition("#")
    rel = posixpath.relpath(path, base)
    return f"{rel}#{anchor}" if anchor else rel


def render_case_studies(m: dict[str, Any]) -> str:
    out = ["| Caso | Cenário | Módulos | Status |", "|:---|:---|:---|:---|"]
    for item in m.get("case_studies") or []:
        title = f"**{item['title']}**"
        if _available(item):
            title = f"[{title}]({_relative(item['path'], 'case-studies')})"
        mods = modules_phrase(item["modules"]) if item.get("modules") else "—"
        out.append(f"| {title} | {item.get('summary', '—')} | {mods} | {badge(item['status'])} |")
    return "\n".join(out)


def render_assessments(m: dict[str, Any]) -> str:
    out = ["| Avaliação | Quando | Objetivo | Status |", "|:---|:---|:---|:---|"]
    for item in m.get("assessments") or []:
        if _available(item):
            title = f"[{item['title']}]({_relative(item['path'], 'assessments')})"
            out.append(f"| {title} | {item.get('when', '—')} | {item.get('summary', '—')} | {badge(item['status'])} |")
    return "\n".join(out)


def render_artifact_models(m: dict[str, Any]) -> str:
    out = ["| Modelo | Quando usar | Exemplo preenchido | Status |", "|:---|:---|:---|:---|"]
    for item in m.get("artifacts") or []:
        title = item["title"]
        example = "—"
        if _available(item):
            title = f"[{title}]({_relative(item['path'], 'artifacts')})"
            ex = item.get("example") or {}
            if ex.get("path") and (DOCS / ex["path"].partition("#")[0]).is_file():
                example = f"[{ex['label']}]({_relative(ex['path'], 'artifacts')})"
        out.append(f"| {title} | {item.get('summary', '—')} | {example} | {badge(item['status'])} |")
    return "\n".join(out)


# -------------------------------------------------------- Grafo Mermaid
def render_dependencies(m: dict[str, Any]) -> str:
    out = ["```mermaid", "flowchart TB",
           "  accTitle: Dependências entre os módulos",
           "  accDescr: Grafo de pré-requisitos gerado a partir do manifesto do currículo. Cada seta liga um "
           "módulo pré-requisito ao módulo que depende dele; os módulos estão agrupados pelos seis níveis do currículo.",
           ""]
    for stage in m["stages"]:
        sid = stage["id"].upper()
        out.append(f'  subgraph {sid}["{stage["title"]}"]')
        out.append("    direction LR")
        for mod in (x for x in m["modules"] if x["stage"] == stage["id"]):
            out.append(f'    {mod["id"]}["{module_name(mod["id"])} · {mod["title"]}"]')
        out.append("  end")
    for comp in m.get("complements") or []:
        out.append(f'  {comp["id"]}["{comp["id"]} · {comp["title"].replace("Complemento: ", "")}"]')
    out.append("")
    for unit in list(m["modules"]) + list(m.get("complements") or []):
        for dep in unit["prerequisites"]:
            out.append(f"  {dep} --> {unit['id']}")
    out.append("")
    out.append("  classDef zone fill:transparent,stroke:#64748b,stroke-width:1px,stroke-dasharray:4 3")
    out.append("  classDef active stroke:#0e9fb8,stroke-width:3px")
    out.append("  class " + ",".join(s["id"].upper() for s in m["stages"]) + " zone")
    active = [u["id"] for u in m["modules"] if u["status"] != "planned"]
    if active:
        out.append("  class " + ",".join(active) + " active")
    out.append("```")
    return "\n".join(out)


# -------------------------------------------------------- Research Library
AVAILABILITY_PT = {
    "Free Download": "Download gratuito", "Free Online Reading": "Leitura online gratuita",
    "Free With Registration": "Gratuito com cadastro", "Paid": "Pago", "Restricted": "Restrito", "Unknown": "Não confirmado",
}
REDISTRIBUTION_PT = {
    "Explicitly Permitted": "Permitida pela licença", "Restricted": "Restrita", "Prohibited": "Proibida", "Not Verified": "Não verificada",
}
VERIFICATION_PT = {
    "Verified": "Verificada", "Partially Verified": "Parcialmente verificada", "Unavailable": "Indisponível", "Pending": "Pendente",
}
ROLE_PT = {"essential": "Essencial", "deep-dive": "Aprofundada", "reference": "Consulta", "exercises": "Exercícios", "projects": "Projetos"}


def _cite(ref: dict[str, Any]) -> str:
    """Linha bibliográfica curta: autores/instituição, título, edição."""
    who = ", ".join(ref.get("authors") or []) or ref["publisher"]
    edition = f" — {ref['edition']}" if ref.get("edition") else ""
    return f"{who}. [*{ref['title']}*]({ref['url']}){edition}"


def _status(ref: dict[str, Any]) -> str:
    ver = VERIFICATION_PT[ref["verification"]]
    if ref["verification"] in ("Verified", "Partially Verified"):
        ver += f" em {ref['verified_on']}"
    else:
        ver = f"**{ver}**"
    return ver


def _ref_table(refs: list[dict[str, Any]]) -> list[str]:
    out = ["| Referência | Acesso | Redistribuição | Módulos | Leitura | Verificação |",
           "|:---|:---|:---|:---|:---|:---|"]
    for ref in refs:
        mods = ", ".join(ref.get("modules") or []) or "—"
        desc = _cite(ref) + f"<br><small>`{ref['id']}` · {ref.get('type', '')}"
        if ref.get("identifiers"):
            desc += " · " + " · ".join(f"{k.upper()} {v}" for k, v in ref["identifiers"].items())
        desc += "</small>"
        role = f"{ROLE_PT[ref['reading_role']]} · P{ref['priority']}"
        out.append(f"| {desc} | {AVAILABILITY_PT[ref['availability']]} | {REDISTRIBUTION_PT[ref['redistribution']]} | "
                   f"{mods} | {role} | {_status(ref)} |")
    return out


def render_library_summary(bib: dict[str, Any]) -> str:
    refs = bib["references"]
    count = OrderedDict((k, 0) for k in VERIFICATION_PT)
    for ref in refs:
        count[ref["verification"]] += 1
    plural = {"Verified": ("verificada", "verificadas"), "Partially Verified": ("parcialmente verificada", "parcialmente verificadas"),
              "Unavailable": ("indisponível", "indisponíveis"), "Pending": ("pendente", "pendentes")}
    parts = [f"{n} {plural[k][0] if n == 1 else plural[k][1]}" for k, n in count.items() if n]
    essential = [r for r in refs if r["reading_role"] == "essential" and r["verification"] in ("Verified", "Partially Verified")]
    lines = [f"**{len(refs)} referências registradas** — " + ", ".join(parts) + ".", "",
             "**Leitura essencial:** " + ", ".join(f"[{r['title'].split(':')[0]}]({r['url']})" for r in essential) + "."]
    return "\n".join(lines)


def render_sources(bib: dict[str, Any]) -> str:
    out: list[str] = []
    for key, label in bib["categories"].items():
        refs = [r for r in bib["references"] if r["category"] == key]
        if not refs:
            out += [f"### {label}", "", "*Nenhuma fonte registrada nesta categoria — lacuna registrada no relatório de cobertura.*", ""]
            continue
        out += [f"### {label}", ""] + _ref_table(refs) + [""]
    return "\n".join(out).rstrip()


def render_books(bib: dict[str, Any]) -> str:
    out: list[str] = []
    for ref in [r for r in bib["references"] if r.get("type") == "Book"]:
        out += [f"## {ref['title']}", "",
                "| Campo | Valor |", "|:---|:---|",
                f"| Autores | {', '.join(ref.get('authors') or [])} |",
                f"| Editora, edição | {ref['publisher']} — {ref.get('edition', '—')} |"]
        if ref.get("identifiers"):
            out.append("| Identificadores | " + " · ".join(f"{k.upper()} {v}" for k, v in ref["identifiers"].items()) + " |")
        out += [f"| Acesso | [{AVAILABILITY_PT[ref['availability']]}]({ref['url']}) |",
                f"| Redistribuição | {REDISTRIBUTION_PT[ref['redistribution']]} |",
                f"| Verificação | {_status(ref)} |", "",
                f"{ref['notes']}", "",
                "| Capítulo | Título | Páginas | Módulos | Situação |", "|:---|:---|:---|:---|:---|"]
        for ch in ref.get("chapters") or []:
            pages = f"{ch['pages']} ({'impressa' if ch.get('page_basis') == 'printed' else 'PDF'})" if ch.get("pages") else "—"
            state = "**Lido**" if ch["consulted"] else "Sumário"
            out.append(f"| {ch['locator']} | {ch['title']} | {pages} | {', '.join(ch.get('modules') or []) or '—'} | {state} |")
        out.append("")
    return "\n".join(out).rstrip()


# Âncoras de versões publicadas que mudaram com a correção do título da fonte (não podem quebrar).
LEGACY_REF_ANCHORS = {
    "ANPD-RES-15-2024": ["resolucao-cdanpd-no-15-de-abril-de-2024-regulamento-de-comunicacao-de-incidente-de-seguranca"],
}


def render_category_pages(bib: dict[str, Any], categories: tuple[str, ...]) -> str:
    out: list[str] = []
    for key in categories:
        refs = [r for r in bib["references"] if r["category"] == key and r.get("type") != "Book"]
        if not refs:
            continue
        out += [f"## {bib['categories'][key]}", ""]
        for ref in refs:
            for anchor in LEGACY_REF_ANCHORS.get(ref["id"], []):
                out += [f'<a id="{anchor}"></a>', ""]
            out += [f"### {ref['title']}", "",
                    f"`{ref['id']}` · {ref['publisher']}" + (f" · {ref['edition']}" if ref.get("edition") else "") +
                    f" · {AVAILABILITY_PT[ref['availability']]} · redistribuição: {REDISTRIBUTION_PT[ref['redistribution']].lower()} · "
                    f"{_status(ref)} · [abrir fonte oficial]({ref['url']})", ""]
            if ref.get("concepts"):
                out.append("**Conceitos:** " + "; ".join(ref["concepts"]) + ".")
                out.append("")
            located = [c for c in ref.get("chapters") or []]
            if located:
                out += ["| Localização | Título | Módulos | Situação |", "|:---|:---|:---|:---|"]
                for ch in located:
                    page = f" (p. {ch['pages']})" if ch.get("pages") else ""
                    out.append(f"| {ch['locator']}{page} | {ch['title']} | {', '.join(ch.get('modules') or []) or '—'} | "
                               f"{'**Lido**' if ch['consulted'] else 'Localizado'} |")
                out.append("")
            out += [f"{ref['notes']}", "", f"Módulos: {', '.join(ref.get('modules') or []) or '—'} · "
                    f"Leitura: {ROLE_PT[ref['reading_role']]} (prioridade {ref['priority']}).", ""]
    return "\n".join(out).rstrip()


def render_reference_matrix(bib: dict[str, Any], kmap: dict[str, Any], m: dict[str, Any] | None = None) -> str:
    """Rastreabilidade conceito → fonte e localização → aulas → diagramas → aplicação.

    Aulas com página disponível (status diferente de planned) viram links; as demais aparecem só pelo ID.
    """
    titles = {r["id"]: r["title"].split(":")[0] for r in bib["references"]}
    urls = {r["id"]: r["url"] for r in bib["references"]}
    pages: dict[str, str] = {}
    for unit in (m or {}).get("modules", []) + (m or {}).get("complements", []):
        for lesson in unit.get("lessons") or []:
            if lesson.get("file") and lesson.get("status") != "planned":
                pages[lesson["id"]] = f"../{unit_base(unit)}/{lesson['file']}"
    out = ["| Conceito | Fonte e localização | Aulas | Diagramas | Nível | Aplicação arquitetural | Limitações | Situação |",
           "|:---|:---|:---|:---|:---|:---|:---|:---|"]
    for c in kmap["concepts"]:
        src = f"[{titles[c['ref']]}]({urls[c['ref']]}) — {c['locator']}<br><small>`{c['ref']}`</small>"
        state = "**Lido**" if c["consulted"] else "Localizado"
        lessons = ", ".join(f"[{lid}]({pages[lid]})" if lid in pages else f"`{lid}`" for lid in c.get("lessons") or [])
        lessons = lessons or f"<small>Módulos {', '.join(c['modules'])}</small>"
        diagrams = "<br>".join(f"`{d}`" for d in c.get("diagrams") or []) or "—"
        out.append(f"| {c['concept']} | {src} | {lessons} | {diagrams} | {c['tier']} | {c['application']} | "
                   f"{c['limitations']} | {state} |")
    return "\n".join(out)


def render_coverage(bib: dict[str, Any], kmap: dict[str, Any], m: dict[str, Any]) -> str:
    from validate_references import coverage, page_citations, render_report  # import tardio: evita ciclo
    return render_report(coverage(bib, kmap, m, page_citations()), bib["categories"])



# -------------------------------------------------------- disponibilidade por nível (homepage)
LEVEL_TEXT = {
    "R1": "Infraestrutura, fundamentos de segurança e introdução à arquitetura de segurança, "
          "com laboratórios, estudo de caso e avaliação integradora.",
    "R2": "Governança, riscos e controles; métodos de design e threat modeling; "
          "avaliação integradora do Nível 1.",
    "R3": "Rede, identidade, Zero Trust e ambientes on-premises e legados.",
    "R4": "AWS, Azure, Google Cloud e a integração segura entre ambientes.",
    "R5": "Aplicações, dados, gestão de vulnerabilidades e exposição, operações e resiliência.",
    "R6": "Arquitetura corporativa, governança entre unidades, estudos de caso integradores e projeto final.",
}


def level_text(rel: dict[str, Any]) -> str:
    """Resumo de uma release na homepage: módulos (nomes públicos) e foco."""
    scope = modules_phrase(list(rel.get("modules") or []))
    if rel.get("complements"):
        scope += " e complemento de IA"
    return f"**{scope}.** {LEVEL_TEXT.get(rel['id'], '')}".rstrip()


def release_availability(m: dict[str, Any], rel: dict[str, Any]) -> tuple[str, str]:
    """Retorna (classe de status, rótulo) de uma release a partir do estado real do manifesto."""
    mods = {u["id"]: u for u in m["modules"] + m.get("complements", [])}
    scope = [mods[i] for i in (rel.get("modules") or []) + (rel.get("complements") or [])]
    if scope and all(u["status"] == "published" for u in scope):
        return "published", "Disponível"
    if rel.get("status") in {"in-review", "approved"}:
        return "in-review", "Em revisão"
    if rel.get("status") == "in-development" or any(u["status"] != "planned" for u in scope):
        return "draft", "Em desenvolvimento"
    return "planned", "Planejado"


# Âncoras dos cartões da página inicial publicados na v0.1.x (Fundamentals, Professional e Architect),
# mantidas nos cartões que hoje correspondem a cada etapa.
JOURNEY_ANCHORS = {"R1": "fundamentals", "R3": "professional", "R6": "architect"}


def published_counts(m: dict[str, Any]) -> dict[str, int]:
    """Indicadores do conteúdo publicado: só itens com status ``published`` entram na contagem."""
    mods = [u for u in m["modules"] if u["status"] == "published"]
    cases = [x for x in m.get("case_studies") or [] if x["status"] == "published"]
    adrs = sum(len(list((DOCS / x["path"]).parent.glob("adr-*.md"))) for x in cases if x.get("path"))
    return {
        "lessons": sum(1 for u in mods for x in u["lessons"] if x.get("status") == "published"),
        "modules": len(mods),
        "cases": len(cases),
        "adrs": adrs,
        "assessments": sum(1 for x in m.get("assessments") or [] if x["status"] == "published"),
        "artifacts": sum(1 for x in m.get("artifacts") or [] if x["status"] == "published"),
        "labs": sum(1 for x in m.get("labs") or [] if x["status"] == "published"),
    }


def published_editions(m: dict[str, Any]) -> str:
    """Versões publicadas, só para conferência automática (atributo de dados, fora do texto da página)."""
    return " ".join(f"v{current_version(r)}" for r in m.get("releases") or []
                    if release_availability(m, r)[0] == "published")


def render_indicators(m: dict[str, Any]) -> str:
    """Faixa de indicadores da página inicial, calculada do conteúdo publicado."""
    c = published_counts(m)
    mods = [u["id"] for u in m["modules"] if u["status"] == "published"]
    span = f"{module_name(mods[0])} ao {module_name(mods[-1])}" if len(mods) > 1 else (module_name(mods[0]) if mods else "")
    done = [s["title"].split(" — ")[0].split()[-1] for s in m["stages"] if level_state(m, s["id"])[0] == "available"]
    levels = (f"Níveis {done[0]} a {done[-1]}" if len(done) > 2 else " e ".join(f"Nível {n}" for n in done)) if done else ""
    items = [
        (c["lessons"], "aulas publicadas", levels),
        (c["modules"], "módulos", span),
        (c["cases"], "estudos de caso", f"com {c['adrs']} ADRs" if c["adrs"] else ""),
        (c["assessments"], "avaliações", "com gabaritos comentados"),
        (c["artifacts"], "modelos de artefatos", "com exemplo preenchido"),
    ]
    out = ['<ul class="saa-stats" aria-label="Conteúdo publicado">']
    for value, label, note in items:
        if not value:
            continue
        note_html = f'<span class="saa-stats__note">{note}</span>' if note else ""
        out.append(f'<li><span class="saa-stats__value">{value}</span> '
                   f'<span class="saa-stats__label">{label}</span>{note_html}</li>')
    out.append("</ul>")
    return "\n".join(out)


def level_anchors(m: dict[str, Any]) -> dict[str, str]:
    """Âncoras publicadas na página inicial (#fundamentals, #professional, #architect), no nível correspondente."""
    mods = {u["id"]: u for u in m["modules"]}
    rels = {r["id"]: r for r in m.get("releases") or []}
    return {mods[rels[rid]["modules"][0]]["stage"]: anchor for rid, anchor in JOURNEY_ANCHORS.items()
            if rid in rels and rels[rid].get("modules")}


def level_state(m: dict[str, Any], stage_id: str) -> tuple[str, str]:
    """(classe, rótulo) de um nível: disponível só quando todos os seus módulos estão publicados."""
    units = [u for u in m["modules"] if u["stage"] == stage_id]
    if units and all(u["status"] == "published" for u in units):
        return "available", "Disponível"
    return "upcoming", "Ainda não publicado"


def render_release_status(m: dict[str, Any], prefix: str = "", heading: str = "###") -> str:
    """Trilha de formação (Níveis 0–5) com módulos numerados; só módulos publicados recebem link."""
    anchors = level_anchors(m)
    out = [f'<div class="saa-path" data-saa-edition="{published_editions(m)}" markdown>', ""]
    for stage in m["stages"]:
        cls, label = level_state(m, stage["id"])
        number, name = stage["title"].split(" — ", 1)
        anchor = f" {{ #{anchors[stage['id']]} }}" if stage["id"] in anchors else ""
        units = [u for u in m["modules"] if u["stage"] == stage["id"]]
        out += [f'<div class="saa-path__level saa-path__level--{cls}" markdown>', "",
                f'<p class="saa-path__number">{number}</p>', "",
                f"{heading} {name}{anchor}", "",
                stage.get("summary", ""), "",
                f'<span class="saa-avail saa-avail--{cls}">{label}</span>', ""]
        for u in units:
            title = f"{module_name(u['id'])} — {u['title']}"
            if u["status"] == "published":
                out.append(f"- [{title}]({prefix}{unit_base(u)}/index.md)")
            else:
                out.append(f"- {title}")
        if stage is m["stages"][-1]:
            for c in m.get("complements") or []:
                title = "Seção complementar — " + c["title"].split(": ", 1)[-1]
                out.append(f"- [{title}]({prefix}{unit_base(c)}/index.md)" if c["status"] == "published" else f"- {title}")
        out += ["", "</div>", ""]
    out += ["</div>"]
    return "\n".join(out)


# Âncoras do antigo roadmap (v0.1.x: Fundamentals, Professional e Architect), mantidas no nível correspondente.
ROADMAP_ANCHORS = {"n0": "release-1-fundamentals", "n2": "release-2-professional", "n5": "release-3-architect"}


def render_training_path(m: dict[str, Any]) -> str:
    """Página Trilha de formação: níveis, módulos numerados, aulas e disponibilidade, sem linguagem de versão."""
    c = published_counts(m)
    out = [f"**{c['modules']} módulos publicados · {c['lessons']} aulas · {c['cases']} estudos de caso · "
           f"{c['assessments']} avaliações · {c['artifacts']} modelos de artefatos.** Os módulos publicados têm link; "
           "os demais aparecem com o nome e o número que terão na formação.", ""]
    for stage in m["stages"]:
        cls, label = level_state(m, stage["id"])
        units = [u for u in m["modules"] if u["stage"] == stage["id"]]
        if stage["id"] in ROADMAP_ANCHORS:
            out += [f'<a id="{ROADMAP_ANCHORS[stage["id"]]}"></a>', ""]
        out += [f"## {stage['title']}", "", stage.get("summary", ""), "",
                f'<span class="saa-avail saa-avail--{cls}">{label}</span>', "",
                "| Módulo | Título | Aulas |", "|:---|:---|:---|"]
        for u in units:
            name = module_name(u["id"])
            cell = f"[{name}](../{unit_base(u)}/index.md)" if u["status"] == "published" else name
            out.append(f"| {cell} | {u['title']} | {len(u['lessons'])} |")
        if stage is m["stages"][-1]:
            for comp in m.get("complements") or []:
                title = comp["title"].split(": ", 1)[-1]
                cell = (f"[Seção complementar](../{unit_base(comp)}/index.md)" if comp["status"] == "published"
                        else "Seção complementar")
                out.append(f"| {cell} | {title} | {len(comp.get('lessons') or [])} |")
        out.append("")
    return "\n".join(out)


# -------------------------------------------------------- disponibilidade (Como usar, plano de estudo, trilhas)
MODULE_CARDS = {
    "M00": ("server", "Infraestrutura e Computação",
            "Sete aulas: computação e virtualização, TCP/IP, segmentação, datacenter e alta disponibilidade, "
            "containers e APIs, cloud e leitura de diagramas."),
    "M01": ("shield-check", "Fundamentos de Segurança",
            "Sete aulas: propriedades de segurança, princípios de design, fronteiras de confiança, criptografia, "
            "PKI e TLS, risco e modelos formais."),
    "M02": ("route", "Introdução à Arquitetura de Segurança",
            "Oito aulas sobre o papel do arquiteto, níveis de arquitetura, padrões e exceções, referências, "
            "frameworks, requisitos e ADRs."),
    "M03": ("scale", "Governança, Riscos e Controles",
            "Oito aulas: NIST CSF 2.0 e RMF, seleção de controles, ISO/IEC 27001, LGPD e PCI DSS, BIA, "
            "risk register, catálogo de controles e indicadores."),
    "M04": ("crosshair", "Métodos de Design e Threat Modeling",
            "Sete aulas: DFDs, STRIDE, árvores de ataque e abuse cases, MITRE ATT&CK, dependências, "
            "requisitos derivados de ameaças e revisão As-Is/To-Be."),
    "M05": ("network", "Network Security Architecture",
            "Sete aulas: zonas e microsegmentação, perímetro e inspeção, tráfego north-south e east-west, "
            "acesso remoto, SD-WAN, SASE e SSE, NAC e o desenho de uma rede corporativa segura."),
    "M06": ("fingerprint", "Identity & Access Management",
            "Nove aulas: IAM, IGA, PAM e PIM, modelos de autorização, Active Directory e Kerberos, SAML, OAuth "
            "e OIDC, identidade híbrida, contas privilegiadas e de máquina, federação de workloads, ciclo de vida "
            "e recuperação de identidade."),
    "M07": ("shield-check", "Zero Trust Architecture",
            "Sete aulas: NIST SP 800-207, componentes lógicos, abordagens e modelos de implantação, verificação "
            "contínua, proteção de workloads, CISA ZTMM e implantação progressiva com legados."),
    "M08": ("server-cog", "On-Premises e Sistemas Legados",
            "Sete aulas: datacenter, hardening e baselines, Windows, Linux e AD, backup e resiliência contra "
            "ransomware, sistemas sem suporte, protocolos inseguros e modernização gradual."),
    "M09": ("cloud", "AWS Security Architecture",
            "Sete aulas: responsabilidade compartilhada, Organizations e landing zones, IAM e Identity Center, VPC, "
            "KMS e Secrets Manager, detecção e governança, AWS SRA e integração com on-premises."),
    "M10": ("cloud", "Azure e Google Cloud",
            "Sete aulas: Azure Landing Zones, Entra ID, Defender for Cloud, Azure Policy e Arc, hierarquia e IAM do "
            "Google Cloud, equivalências entre as três nuvens e, como complemento, o mapeamento para o SC-100."),
    "M11": ("git-fork", "Hybrid & Multicloud Security Architecture",
            "Onze aulas: conectividade, DNS, identidade, logs e SOC, chaves e certificados, postura, inventário, "
            "recuperação, comunicação entre workloads, soberania e três modelos de referência."),
    "M12": ("code", "Application Security Architecture",
            "Oito aulas: SDLC seguro, requisitos com o OWASP ASVS, APIs, autenticação e autorização distribuídas, "
            "gateway e service mesh, containers, cadeia de suprimentos de software e verificação no pipeline."),
    "M13": ("database", "Data Security Architecture",
            "Sete aulas: classificação e ciclo de vida, criptografia, tokenização e mascaramento, KMS e HSM, DLP e "
            "bancos de dados, governança e LGPD e Zero Trust aplicado a dados."),
    "M14": ("bug", "Vulnerability & Exposure Management Architecture",
            "Oito aulas: arquitetura do programa, descoberta de ativos, cobertura por superfície, gestão de exposição, "
            "priorização, donos e prazos, indicadores e programas para várias organizações."),
    "M15": ("radar", "Security Operations & Resilience Architecture",
            "Sete aulas: telemetria, SIEM, SOAR, XDR e EDR, detecção híbrida, resposta a incidentes e crises, "
            "resiliência contra ransomware, validação de controles e cadeia de suprimentos."),
}
CASE_CARDS = {
    "CS-A": ("Caso A — Meridiana",
             "Uma distribuidora com rede plana, VPN só com senha e pressão da seguradora. As-Is, To-Be e ADRs."),
    "CS-B": ("Caso B — Ipê Educação",
             "Uma instituição de ensino que sai do colocation em doze meses e leva a plataforma de ensino para a AWS. "
             "As-Is, To-Be e ADRs."),
    "CS-C": ("Caso C — Vértice Seguros",
             "Uma seguradora com legado no datacenter, dados no Azure e uma empresa adquirida na AWS. "
             "As-Is, To-Be e ADRs."),
    "CS-E": ("Caso E — Jatobá Varejo",
             "Uma rede varejista invadida por um equipamento fora do inventário desenha o seu programa de gestão de "
             "vulnerabilidades. As-Is, To-Be e ADRs."),
}


def published_modules(m: dict[str, Any]) -> list[dict[str, Any]]:
    return [u for u in m["modules"] if u["status"] == "published"]


def levels_phrase(m: dict[str, Any]) -> str:
    """Níveis disponíveis: completos ("Nível 0 e Nível 1 completos") ou parciais, a partir do estado real."""
    pub = {u["id"] for u in published_modules(m)}
    complete, partial = [], []
    for stage in m["stages"]:
        ids = [u["id"] for u in m["modules"] if u["stage"] == stage["id"]]
        name = stage["title"].split(" — ")[0]
        if ids and set(ids) <= pub:
            complete.append(name)
        elif pub & set(ids):
            partial.append(f"o {modules_phrase([i for i in ids if i in pub])} do {name}")
    text = ""
    if len(complete) > 2:  # "Níveis 0, 1 e 2 completos"
        nums = [name.split()[-1] for name in complete]
        text = "Níveis " + ", ".join(nums[:-1]) + " e " + nums[-1] + " completos"
    elif complete:
        text = " e ".join(complete) + (" completos" if len(complete) > 1 else " completo")
    if partial:
        text += (" e " if text else "") + " e ".join(partial)
    return text


def availability_summary(m: dict[str, Any]) -> str:
    mods = published_modules(m)
    lessons = sum(len(u["lessons"]) for u in mods)
    return f"**{levels_phrase(m)}** — {modules_phrase([u['id'] for u in mods])}, {lessons} aulas"


def render_available(m: dict[str, Any]) -> str:
    """Bloco "O que está disponível" de Como usar a Academy, a partir dos itens publicados."""
    mods = published_modules(m)
    if not mods:
        return ("Nenhum nível está publicado ainda. O [currículo](../curriculum/index.md) mostra o estado real "
                "de cada módulo.")
    published_cases = [x for x in m.get("case_studies") or [] if x["status"] == "published"]
    cases_word = "estudos de caso" if len(published_cases) > 1 else "estudo de caso"
    out = [f"O portal traz {availability_summary(m)}, com laboratórios, {cases_word}, avaliações e modelos.",
           "", '<div class="grid cards" markdown>', ""]
    for u in mods:
        icon, short, text = MODULE_CARDS.get(u["id"], ("book-open", u["title"], u.get("summary", "")))
        out += [f"-   :lucide-{icon}:{{ .lg .saa-card-icon }} **[{module_name(u['id'])} — {short}](../{unit_base(u)}/index.md)**",
                "", "    ---", "", f"    {text}", ""]
    labs = [x for x in m.get("labs") or [] if x["status"] == "published"]
    if labs:
        nums = [x["id"].split("-")[1] for x in labs]
        out += ["-   :lucide-flask-conical:{ .lg .saa-card-icon } **[Laboratórios "
                + (", ".join(nums[:-1]) + " e " + nums[-1] if len(nums) > 1 else nums[0]) + "](../labs/index.md)**",
                "", "    ---", "",
                "    Plano de rede, mecanismos de segurança e arquitetura como código — locais, sem custo e com "
                "dados fictícios.", ""]
    cases = [x for x in m.get("case_studies") or [] if x["status"] == "published"]
    for c in cases:
        name, text = CASE_CARDS.get(c["id"], (c["title"].split(" (")[0], "Estudo de caso com As-Is, To-Be e ADRs."))
        out += [f"-   :lucide-building-2:{{ .lg .saa-card-icon }} **[{name}](../{c['path']})**",
                "", "    ---", "", f"    {text}", ""]
    assess = [x for x in m.get("assessments") or [] if x["status"] == "published"]
    if assess:
        finals = [x for x in assess if x.get("kind") == "final"]
        ids = {x["id"] for x in finals}
        parts = []
        if {"AS-FUND", "AS-N1"} <= ids:
            parts = ["a avaliação integradora do Módulo Inicial ao Módulo 2", "a avaliação integradora do Nível 1"]
        elif finals:
            parts = ["a avaliação integradora do Módulo Inicial ao Módulo 2"]
        if any(x.get("kind") == "intermediate" for x in assess):
            parts.append("a avaliação intermediária dos Níveis 1 e 2")
        if "AS-N3" in ids:
            parts.append("a avaliação integradora do Nível 3")
        if "AS-N4" in ids:
            parts.append("a avaliação integradora do Nível 4")
        if not parts:
            listed = ""
        elif len(parts) == 1:
            listed = f" e {parts[0]}"
        else:
            listed = ", " + ", ".join(parts[:-1]) + f" e {parts[-1]}"
        # Só os módulos que têm avaliação própria publicada — o restante é coberto pelas integradoras.
        names = [f"do {module_name(mid)}" for x in assess if x.get("kind") == "module" for mid in x["modules"]]
        joined = ", ".join(names[:-1]) + f" e {names[-1]}" if len(names) > 1 else "".join(names)
        by_module = f", avaliações próprias {joined}" if names else ""
        text = f"Diagnóstica{by_module}{listed}, com gabaritos comentados."
        out += ["-   :lucide-clipboard-check:{ .lg .saa-card-icon } **[Avaliações](../assessments/index.md)**",
                "", "    ---", "", f"    {text}", ""]
    out += ["</div>", "",
            "A [trilha de formação](../about/roadmap.md) e o [currículo](../curriculum/index.md) mostram a formação "
            "completa, do Nível 0 ao Nível 5."]
    return "\n".join(out)


def render_study_availability(m: dict[str, Any]) -> str:
    mods = published_modules(m)
    if not mods:
        return ('!!! info "Disponibilidade do conteúdo"\n\n    O plano descreve o percurso completo; '
                "nenhum nível está publicado ainda.")
    return ('!!! info "Disponibilidade do conteúdo"\n\n'
            f"    O plano descreve o percurso completo. Hoje o portal traz {availability_summary(m)}, "
            "com as atividades associadas. As semanas que dependem de módulos ainda não publicados aparecem "
            "na [trilha de formação](../about/roadmap.md) com o nome e o número de cada módulo.")


def render_release_table(m: dict[str, Any]) -> str:
    """Tabela de disponibilidade das trilhas: um nível por linha, com módulos e estado real."""
    out = ["| Nível | Módulos | Aulas | Estado |", "|:---|:---|:---|:---|"]
    for stage in m["stages"]:
        units = [u for u in m["modules"] if u["stage"] == stage["id"]]
        scope = modules_phrase([u["id"] for u in units])
        if stage is m["stages"][-1] and m.get("complements"):
            scope += " e seção complementar"
        _, label = level_state(m, stage["id"])
        out.append(f"| **{stage['title']}** | {scope} | {sum(len(u['lessons']) for u in units)} | {label} |")
    return "\n".join(out)


ROADMAP_STATE = {
    "published": "✅ disponível",
    "in-review": "🔄 em revisão",
    "draft": "🔄 em desenvolvimento",
    "planned": "⏳ planejada",
}


def render_roadmap_releases(m: dict[str, Any]) -> str:
    """Tabela de releases do ROADMAP: escopo, versão e estado derivados do manifesto.

    O estado vem dos itens do escopo (``release_availability``), não de texto escrito à mão — na árvore
    publicada, a mesma tabela passa a indicar a release como disponível.
    """
    stages = {s["id"]: s["title"] for s in m["stages"]}
    mods = {u["id"]: u for u in m["modules"]}
    out = ["| Release | Níveis | Escopo | Versão | Estado |", "|:---|:---|:---|:---|:---|"]
    for rel in m.get("releases") or []:
        levels = sorted({mods[i]["stage"] for i in rel.get("modules") or []})
        level_names = "; ".join(stages[s].split(" — ")[0] for s in levels)
        cls, _ = release_availability(m, rel)
        state = ROADMAP_STATE[cls]
        versions = [r for r in release_publications(rel) if r.get("status") in {"approved", "published"}]
        if cls == "published" and versions:
            dated = [f"v{r['version']} ({r['published_on']})" if r.get("published_on") else f"v{r['version']}"
                     for r in versions]
            version = ", ".join(dated)
        else:
            version = f"v{rel['version']}"
        name = rel["title"].split(" — ", 1)[-1]
        out.append(f"| **{rel['id'][1:]} — {name}** | {level_names} | {level_text(rel)} | {version} | {state} |")
    return "\n".join(out)


# -------------------------------------------------------- CURRICULUM.md
def render_root(m: dict[str, Any]) -> str:
    tiers = {t["id"]: t["title"] for t in m["tiers"]}
    naming = Naming(m)
    lines = [
        "# Currículo",
        "",
        "<!-- Arquivo gerado por scripts/render_curriculum.py a partir de curriculum/manifest.yml. Não edite à mão. -->",
        "",
        f"Visão completa da formação. Versão navegável: [Curriculum Roadmap]({SITE}curriculum/). "
        f"Manifesto atualizado em {m['updated']}.",
        "",
        "**Legenda de status:** Planned (planejado) · Draft (em escrita) · In Review (em revisão) · "
        "Published (publicado) · Deprecated (descontinuado).",
        "",
        "## Fases do projeto",
        "",
        "| Fase | Status |",
        "|:---|:---|",
    ]
    lines += [f"| {p['title']} | {LABELS[p['status']]} |" for p in m["phases"]]
    lines.append("")
    for stage in m["stages"]:
        lines += [f"## {stage['title']}", "", stage["summary"], ""]
        for mod in (x for x in m["modules"] if x["stage"] == stage["id"]):
            prereq = ", ".join(module_name(p) for p in mod["prerequisites"]) or "nenhum"
            lines += [f"### {naming.module_title(mod['id'])}", "",
                      f"ID técnico: `{mod['id']}` · Status: **{LABELS[mod['status']]}** · Fase {mod['phase']} · "
                      f"Pré-requisitos: {prereq}", ""]
            for lesson in mod["lessons"]:
                title = lesson["title"]
                if lesson.get("file") and lesson["status"] != "planned":
                    title = f"[{title}](docs/{unit_base(mod)}/{lesson['file']})"
                lines.append(f"- **{naming.lesson(lesson['id']).label}** — {title} — `{lesson['id']}` · "
                             f"{tiers[lesson['tier']]}, {lesson['minutes']} min — {LABELS[lesson['status']]}")
            lines.append("")
    for comp in m.get("complements") or []:
        lines += [f"## {comp['title']}", "", f"Status: **{LABELS[comp['status']]}** · Fase {comp['phase']}", ""]
        lines += [f"- `{x['id']}` {x['title']} — {LABELS[x['status']]}" for x in comp["lessons"]]
        lines.append("")
    lines += ["## Atividades e artefatos", ""]
    for key, heading in (("case_studies", "Estudos de caso"), ("labs", "Laboratórios"),
                         ("assessments", "Avaliações"), ("artifacts", "Modelos de artefatos")):
        lines += [f"### {heading}", ""]
        for item in m.get(key) or []:
            title = item["title"]
            if item.get("path") and item["status"] != "planned":
                title = f"[{title}](docs/{item['path']})"
            lines.append(f"- `{item['id']}` {title} — {LABELS[item['status']]}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# -------------------------------------------------- Nomenclatura nas páginas
FM_TITLE_RE = re.compile(r"^title: .*$", re.MULTILINE)
FM_PUBLIC_TITLE_RE = re.compile(r"^public_title: .*\n", re.MULTILINE)
H1_RE = re.compile(r"^# .+$", re.MULTILINE)
LEVEL_SPAN_RE = re.compile(r'<span class="saa-level">[^<]*</span>')
LESSON_META_RE = re.compile(r'(<span class="saa-meta">\d+ min)(?: · ID técnico: [^<]*)?(</span>)')
NAV_GROUP_RE = '(\\{{ ")[^"]+(" = \\[\\n\\s*"{path}")'


def _yaml_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def _set_front_matter(text: str, title: str, public_title: str | None) -> str:
    if not text.startswith("---\n"):
        raise SystemExit("página sem front matter")
    end = text.index("\n---", 4)
    head, body = text[:end], text[end:]
    if not FM_TITLE_RE.search(head):
        raise SystemExit("front matter sem title")
    head = FM_PUBLIC_TITLE_RE.sub("", head)
    line = f"title: {_yaml_str(title)}"
    if public_title:
        line += f"\npublic_title: {_yaml_str(public_title)}"
    head = FM_TITLE_RE.sub(lambda _: line, head, count=1)
    return head + body


def slugify(value: str) -> str:
    """Mesmo algoritmo do slug padrão do Markdown (toc), usado nas âncoras dos títulos."""
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    return re.sub(r"[-\s]+", "-", value)


def _set_h1(text: str, heading: str, anchor: str | None = None) -> str:
    """Define o H1; ``anchor`` preserva a âncora publicada antes da mudança de título."""
    end = text.index("\n---", 4) + 4
    head, body = text[:end], text[end:]
    if not H1_RE.search(body):
        raise SystemExit("página sem título H1")
    line = f"# {heading}" + (f" {{ #{anchor} }}" if anchor else "")
    return head + H1_RE.sub(lambda _: line, body, count=1)


def _stage_label(m: dict[str, Any], stage_id: str) -> str:
    title = next(s["title"] for s in m["stages"] if s["id"] == stage_id)
    return title.split(" — ")[0]  # "Nível 0"


def _active(item: dict[str, Any]) -> bool:
    return item.get("status") not in (None, "planned")


def render_next_steps(m: dict[str, Any], naming: Naming, mod: dict[str, Any]) -> str:
    """Bloco ao fim da última aula de um módulo: atividades do módulo e continuidade."""
    rel = "../../"  # das páginas de aula até docs/
    name = naming.module_name(mod["id"])
    practice, integrative = [], []
    for lab in m.get("labs") or []:
        if mod["id"] in (lab.get("modules") or []) and lab.get("path") and _active(lab):
            practice.append(f"[{lab['title']}]({rel}{lab['path']})")
    for exam in m.get("assessments") or []:
        mods = exam.get("modules") or []
        if not (exam.get("path") and _active(exam)):
            continue
        if exam.get("kind") == "module" and mods == [mod["id"]]:
            practice.append(f"[Avaliação do {name}]({rel}{exam['path']})")
    for case in m.get("case_studies") or []:
        if (case.get("modules") or [None])[0] == mod["id"] and case.get("path") and _active(case):
            integrative.append(f"[{case['title']}]({rel}{case['path']})")
    for exam in m.get("assessments") or []:
        mods = exam.get("modules") or []
        if exam.get("kind") == "final" and mods and mods[-1] == mod["id"] and exam.get("path") and _active(exam):
            integrative.append(f"[{exam['title']}]({rel}{exam['path']})")
    modules = m["modules"]
    index = next(i for i, x in enumerate(modules) if x["id"] == mod["id"])
    following = modules[index + 1] if index + 1 < len(modules) else None
    lines = ['!!! tip "Próximos passos"', "",
             f"    Você concluiu a última aula do **{name}** — [voltar ao módulo]({mod['path'].rsplit('/', 1)[-1]})."]
    if practice:
        lines += ["", "    Pratique e avalie o módulo:", ""] + [f"    - {item}" for item in practice]
    if integrative:
        lines += ["", "    Atividades integradoras:", ""] + [f"    - {item}" for item in integrative]
    if following and following.get("path") and _active(following):
        lines += ["", f"    Em seguida: [{naming.module_title(following['id'])}]({rel}{following['path']})."]
    return "\n".join(lines)


def render_module_lessons(m: dict[str, Any], naming: Naming, mod: dict[str, Any]) -> str:
    tiers = {t["id"]: t["title"] for t in m["tiers"]}
    out = ["| Aula | Tema | Profundidade | Duração |", "|:---|:---|:---|:---|"]
    for lesson in mod["lessons"]:
        info = naming.lesson(lesson["id"])
        label = info.label
        if lesson.get("file") and _active(lesson):
            label = f"[{label}]({lesson['file']})"
        out.append(f"| {label} | {lesson['title']} | {tiers.get(lesson['tier'], lesson['tier'])} | {lesson['minutes']} min |")
    return "\n".join(out)


def naming_targets(m: dict[str, Any], config_text: str) -> tuple[list[tuple[Path, str]], str]:
    """Páginas de módulo e de aula com a nomenclatura pública, e o zensical.toml atualizado."""
    naming = Naming(m)
    results: list[tuple[Path, str]] = []
    for mod in m["modules"]:
        if not (mod.get("path") and _active(mod)):
            continue
        page = DOCS / mod["path"]
        title = naming.module_title(mod["id"])
        text = page.read_text(encoding="utf-8")
        # Âncora do H1 da v0.1.0 ("Módulo 00 — …"), preservada para links já compartilhados.
        legacy = slugify(f"Módulo {mod['id'][1:]} — {mod['title']}")
        text = _set_h1(_set_front_matter(text, title, None), title, legacy)
        if mod["status"] != "draft":  # rascunhos ficam fora da navegação e sem lista de aulas
            text = splice(text, "lessons", render_module_lessons(m, naming, mod))
            pattern = re.compile(NAV_GROUP_RE.format(path=re.escape(mod["path"])))
            config_text, found = pattern.subn(lambda g: f"{g.group(1)}{title}{g.group(2)}", config_text)
            if found != 1:
                raise SystemExit(f"zensical.toml: grupo de navegação de {mod['id']} não encontrado")
        results.append((page, text))
        level = f"{naming.module_name(mod['id'])} · {_stage_label(m, mod['stage'])}"
        with_files = [x for x in mod["lessons"] if x.get("file") and _active(x)]
        last = mod["lessons"][-1] if mod["lessons"] else None
        for lesson in with_files:
            info = naming.lesson(lesson["id"])
            page = DOCS / unit_base(mod) / lesson["file"]
            text = page.read_text(encoding="utf-8")
            text = _set_h1(_set_front_matter(text, info.short_title, info.full_title), info.short_title,
                           slugify(info.title))
            text, n = LEVEL_SPAN_RE.subn(f'<span class="saa-level">{level}</span>', text, count=1)
            if not n:
                raise SystemExit(f"{lesson['id']}: bloco saa-lesson-meta sem saa-level")
            text, n = LESSON_META_RE.subn(lambda g: f"{g.group(1)} · ID técnico: {lesson['id']}{g.group(2)}", text, count=1)
            if not n:
                raise SystemExit(f"{lesson['id']}: bloco saa-lesson-meta sem duração")
            if lesson is last:
                text = splice(text, "next-steps", render_next_steps(m, naming, mod))
            results.append((page, text))
    return results, config_text


# -------------------------------------------------------- execução
def targets() -> list[tuple[Path, str]]:
    m = load_manifest()
    with BIBLIOGRAPHY.open(encoding="utf-8") as fh:
        bib = yaml.safe_load(fh)
    with KNOWLEDGE_MAP.open(encoding="utf-8") as fh:
        kmap = yaml.safe_load(fh)
    results: list[tuple[Path, str]] = []

    page = DOCS / "curriculum" / "index.md"
    text = page.read_text(encoding="utf-8")
    text = splice(text, "curriculum", render_curriculum(m))
    text = splice(text, "activities", render_activities(m))
    results.append((page, text))

    page = DOCS / "curriculum" / "dependencies.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "dependencies", render_dependencies(m))))

    res = DOCS / "resources"
    text = (res / "index.md").read_text(encoding="utf-8")
    text = splice(text, "library-summary", render_library_summary(bib))
    text = splice(text, "sources", render_sources(bib))
    results.append((res / "index.md", text))
    for name, block, content in (
        ("books.md", "books", render_books(bib)),
        ("official-frameworks.md", "frameworks", render_category_pages(
            bib, ("security-engineering", "enterprise-architecture", "zero-trust", "governance-risk", "identity",
                  "application-security", "data-security", "operational-resilience"))),
        ("cloud-security.md", "cloud", render_category_pages(bib, ("cloud-security", "hybrid-multicloud"))),
        ("reference-matrix.md", "reference-matrix", render_reference_matrix(bib, kmap, m)),
        ("coverage.md", "coverage", render_coverage(bib, kmap, m)),
    ):
        page = res / name
        results.append((page, splice(page.read_text(encoding="utf-8"), block, content)))

    page = DOCS / "index.md"
    text = splice(page.read_text(encoding="utf-8"), "indicators", render_indicators(m))
    results.append((page, splice(text, "release-status", render_release_status(m))))
    page = DOCS / "about" / "roadmap.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "training-path", render_training_path(m))))
    page = DOCS / "case-studies" / "index.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "case-studies", render_case_studies(m))))
    page = DOCS / "assessments" / "index.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "assessments", render_assessments(m))))
    page = DOCS / "artifacts" / "index.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "artifact-models", render_artifact_models(m))))

    results.append((ROOT / "CURRICULUM.md", render_root(m)))
    page = ROOT / "ROADMAP.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "roadmap-releases", render_roadmap_releases(m))))
    page = DOCS / "getting-started" / "index.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "available", render_available(m))))
    page = DOCS / "learning-paths" / "study-plan.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "availability", render_study_availability(m))))
    page = DOCS / "learning-paths" / "index.md"
    results.append((page, splice(page.read_text(encoding="utf-8"), "release-table", render_release_table(m))))

    config_path = ROOT / "zensical.toml"
    pages, config_text = naming_targets(m, config_path.read_text(encoding="utf-8"))
    results += pages
    results.append((config_path, config_text))
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="não escreve; falha se houver divergência")
    args = parser.parse_args()
    stale = []
    for path, content in targets():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path)
            if not args.check:
                path.write_text(content, encoding="utf-8")
                print(f"Atualizado: {path.relative_to(ROOT)}")
    if args.check:
        if stale:
            for path in stale:
                print(f"  desatualizado: {path.relative_to(ROOT)}")
            print("[FALHOU] Páginas geradas divergem do manifesto. Execute: make curriculum")
            sys.exit(1)
        print("[OK] Páginas geradas sincronizadas com o manifesto e a Research Library")


if __name__ == "__main__":
    main()
