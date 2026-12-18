#!/usr/bin/env python3
"""Gera a árvore pública de uma release — somente o conteúdo do escopo aprovado.

O repositório de desenvolvimento contém todo o trabalho (inclusive módulos em
revisão e rascunhos). O repositório público recebe apenas a árvore gerada por
este script, que contém o escopo **cumulativo** das releases até a indicada
(R1; R1+R2; …), as páginas institucionais e a infraestrutura do portal.

Modos:
    --mode candidate  Árvore para revisão do mantenedor. Status permanecem
                      'in-review'; valida com as regras de branch.
    --mode final      Árvore de publicação. Exige release 'approved' com
                      approved_by/approved_on preenchidos pelo mantenedor; marca o
                      escopo como 'published' e valida com --release.

Uso:
    python scripts/export_release.py --release R1 --mode candidate --out build/public
    python scripts/export_release.py --release R1 --mode final --out build/public

Seleção dos arquivos (nesta ordem):
    1. Somente arquivos versionados (git ls-files) — nunca a pasta .git.
    2. Allowlist explícita (curriculum/public-allowlist.yml): o que não está nela
       fica só no desenvolvimento (relatórios de processo, arquivos locais).
    3. Escopo cumulativo da release, pelo manifesto: módulos, atividades,
       diagramas e conceitos de releases futuras são removidos. Diagramas sem
       prefixo de módulo só entram se alguma página exportada os usa (ou se
       estão em ``shared_diagrams`` da allowlist).
    4. Classificação (fail-closed): todo arquivo da árvore precisa ter uma
       razão para ser público — item do currículo no escopo, página da
       navegação pública, asset do portal, dado da Research Library,
       infraestrutura pública. Arquivo sem classificação interrompe a
       exportação. ``--inventory`` grava o inventário (fora da árvore).

Relações com módulos fora do escopo também saem da árvore: o campo ``modules``
das referências (e dos capítulos) e dos conceitos do mapa de conhecimento só
lista módulos do escopo, e conceitos ligados apenas a módulos futuros não são
publicados. As referências da biblioteca continuam todas na árvore.

A árvore recebe RELEASE-MANIFEST.yml: versão, escopo (aulas, laboratórios,
avaliações, diagramas, referências), aprovação, commit privado de origem e o
SHA-256 de cada arquivo — verificado por scripts/verify_release_manifest.py no
CI e no deploy do repositório público.

O CHANGELOG exportado traz só a versão da release e as já publicadas: notas em
*Unreleased* e seções pendentes de outras versões ficam no desenvolvimento. No
modo final, o cabeçalho "## [X.Y.Z] — não publicada" da versão recebe a data de
aprovação (contrato em scripts/check_changelog.py).

No modo final, o commit aprovado (approved_source_commit) é conferido: entre
ele e o HEAD só podem mudar o manifesto e as páginas geradas a partir dele, e
os arquivos exportados não podem ter alterações não commitadas.

O script nunca altera o repositório de desenvolvimento: escreve apenas em
--out, que precisa estar vazio ou não existir. Ao final, executa as validações
dentro da árvore gerada (--no-validate para pular), incluindo a verificação de
atribuição de autoria na árvore e no site compilado.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

from _common import (DEVELOPMENT_REPOSITORY, FRONT_MATTER_RE, HUMAN_REVIEW, PUBLIC_REPOSITORY, REVIEW_PROCESS, load_yaml,
                     publication_target, release_publications)
from check_changelog import release_changelog

ROOT = Path(__file__).resolve().parent.parent
SCOPES = ("modules", "complements", "case_studies", "labs", "assessments", "artifacts")
COLLECTIONS = ("case_studies", "labs", "assessments", "artifacts")
NAV_ITEM_RE = re.compile(r'^\s*(?:\{ "[^"]+" = )?"([^"]+\.md)"(?: \})?,?\s*$')
EMPTY_GROUP_RE = re.compile(r'^[ \t]*\{ "[^"]+" = \[\n[ \t]*\] \},\n', re.MULTILINE)
DIAGRAM_MODULE_RE = re.compile(r"^m(\d{2})-")
STATUS_LINE_RE = re.compile(r"^status: in-review$", re.MULTILINE)
REVIEWED_RE = re.compile(r"^reviewed_by: \[\]$", re.MULTILINE)
APPROVED_RE = re.compile(r"^approved_by:", re.MULTILINE)
# Registro de publicação de um item: sai inteiro quando o item está fora do escopo da release exportada.
RECORD_FIELDS = ("published_on", "reviewed_by", "approved_by")
REVIEW_ROW = "| Revisão técnica | Pendente — aguardando revisão do mantenedor |"
BADGE_IN_REVIEW = '<span class="saa-status saa-status--in-review">In Review</span>'
BADGE_PUBLISHED = '<span class="saa-status saa-status--published">Published</span>'


ALLOWLIST = Path("curriculum") / "public-allowlist.yml"
RELEASE_MANIFEST = "RELEASE-MANIFEST.yml"
GENERATED = {
    "CURRICULUM.md", "docs/index.md", "docs/about/roadmap.md", "docs/curriculum/index.md", "docs/curriculum/dependencies.md",
    "docs/resources/index.md", "docs/resources/books.md", "docs/resources/official-frameworks.md",
    "docs/resources/cloud-security.md", "docs/resources/reference-matrix.md", "docs/resources/coverage.md",
}
ON_PUBLICATION = "curriculum/on-publication"
CHANGEABLE_AFTER_APPROVAL = GENERATED | {"curriculum/manifest.yml"}
PRIVATE_REPOSITORY = DEVELOPMENT_REPOSITORY
PUBLIC_TREE = PUBLIC_REPOSITORY  # a árvore exportada é verificada com as regras do repositório público


class ExportError(Exception):
    pass


def load_allowlist(root: Path = ROOT) -> dict[str, list[str]]:
    data = yaml.safe_load((root / ALLOWLIST).read_text(encoding="utf-8")) or {}
    return {"files": list(data.get("files") or []), "directories": list(data.get("directories") or []),
            "exclude": list(data.get("exclude") or []), "shared_diagrams": list(data.get("shared_diagrams") or [])}


def is_public(rel: str, allow: dict[str, list[str]]) -> bool:
    """Arquivo pode ir ao repositório público? ``exclude`` aceita caminhos exatos e diretórios (terminados em /)."""
    for item in allow.get("exclude", []):
        if rel == item or (item.endswith("/") and rel.startswith(item)):
            return False
    return rel in allow["files"] or any(rel.startswith(d) for d in allow["directories"])


def git(root: Path, *args: str) -> str:
    result = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    if result.returncode != 0:
        raise ExportError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout.strip()


def git_raw(root: Path, *args: str) -> str:
    """Como ``git``, mas devolve a saída sem cortar os espaços do fim: serve para comparar conteúdo de arquivo."""
    result = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        raise ExportError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout


GENERATED_BLOCK_RE = re.compile(r"<!-- ([\w-]+):start -->.*?<!-- \1:end -->", re.S)


def without_generated_blocks(text: str) -> str:
    """Texto escrito à mão: tudo fora dos blocos gerados do manifesto (os marcadores ficam)."""
    return GENERATED_BLOCK_RE.sub(lambda m: f"<!-- {m.group(1)}:start --><!-- {m.group(1)}:end -->", text)


def check_approved_commit(root: Path, release: dict[str, Any], exported: list[str]) -> str:
    """Garante que a árvore final corresponde ao commit revisado pelo mantenedor."""
    approved = str(release.get("approved_source_commit") or "")
    if not re.fullmatch(r"[0-9a-f]{40}", approved):
        raise ExportError("modo final exige approved_source_commit (SHA completo do commit revisado pelo mantenedor)")
    git(root, "cat-file", "-e", f"{approved}^{{commit}}")
    changed = set(filter(None, git(root, "diff", "--name-only", approved, "HEAD").splitlines()))
    unexpected = sorted((changed & set(exported)) - CHANGEABLE_AFTER_APPROVAL)
    version = str(release.get("version") or "")
    if version:
        # O registro da aprovação tira a marca "(prevista)" das correções desta versão, como a exportação faria.
        # Só essa troca é aceita: qualquer outra diferença continua a invalidar a aprovação.
        unexpected = [rel for rel in unexpected
                      if confirm_corrections(git_raw(root, "show", f"{approved}:{rel}"), version)
                      != (root / rel).read_text(encoding="utf-8")]
    # Arquivos com blocos gerados do manifesto fora de GENERATED (ROADMAP.md): a aprovação registrada no manifesto
    # muda o bloco gerado. Só é aceito se o texto fora dos blocos <!-- nome:start --> … <!-- nome:end --> for
    # idêntico ao do commit aprovado; o conteúdo dos blocos é conferido por render_curriculum.py --check.
    unexpected = [rel for rel in unexpected
                  if not rel.endswith(".md")
                  or without_generated_blocks(git_raw(root, "show", f"{approved}:{rel}"))
                  != without_generated_blocks((root / rel).read_text(encoding="utf-8"))
                  or GENERATED_BLOCK_RE.search((root / rel).read_text(encoding="utf-8")) is None]
    if unexpected:
        raise ExportError("arquivos exportados mudaram depois do commit aprovado: " + ", ".join(unexpected[:10]))
    dirty_paths = set(filter(None, git(root, "diff", "--name-only", "HEAD").splitlines()))
    if dirty_paths & set(exported):
        raise ExportError("há alterações não commitadas em arquivos exportados: "
                          + ", ".join(sorted(dirty_paths & set(exported))[:10]))
    return approved


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def release_manifest(manifest: dict[str, Any], release: dict[str, Any], scope: dict[str, set[str]],
                     mode: str, out: Path, source: dict[str, Any]) -> dict[str, Any]:
    """Manifesto da publicação gerada — a versão inicial da release ou a versão de correção em preparo.

    ``history`` lista as publicações anteriores da mesma release (versão, datas e commits), sem alterá-las.
    """
    records = release_publications(release)
    target = records[-1]
    """Manifesto de publicação gravado na raiz da árvore exportada."""
    units = [u for key in ("modules", "complements") for u in manifest.get(key) or [] if str(u["id"]) in scope[key]]
    lessons, refs = [], set()
    for unit in units:
        for lesson in unit.get("lessons") or []:
            lessons.append({"id": lesson["id"], "title": lesson.get("title"), "status": lesson.get("status")})
            if lesson.get("file"):
                page = out / unit_dir(unit) / lesson["file"]
                if page.is_file():
                    front = page.read_text(encoding="utf-8").split("---", 2)[1]
                    data = yaml.safe_load(front) or {}
                    refs.update(str(r) for r in (data.get("sources") or []) + (data.get("further_reading") or []))
    collections = {key: [{"id": i["id"], "title": i.get("title"), "status": i.get("status")}
                         for i in manifest.get(key) or [] if str(i["id"]) in scope[key]] for key in COLLECTIONS}
    files = {}
    for path in sorted(out.rglob("*")):
        rel = path.relative_to(out).as_posix()
        if path.is_file() and rel != RELEASE_MANIFEST:
            files[rel] = sha256(path)
    approved = mode == "final"
    history = [{"version": str(r["version"]), "kind": r["kind"], "published_on": _iso(r.get("published_on")),
                "approved_source_commit": r.get("approved_source_commit"), "public_commit": r.get("public_commit")}
               for r in records[:-1]]
    return {
        "schema_version": 1,
        "release": release["id"],
        "version": str(target["version"]),
        "tag": f"v{target['version']}",
        "kind": target["kind"],
        "candidate": target.get("candidate"),
        "title": target.get("title") or release.get("title"),
        "mode": mode,
        "status": target.get("status"),
        "levels": sorted({str(u.get("stage")) for u in units}),
        "scope": {
            "modules": [{"id": u["id"], "title": u.get("title"), "status": u.get("status"),
                         "prerequisites": u.get("prerequisites") or []} for u in units],
            "lessons": lessons,
            **collections,
        },
        "diagrams": sorted(p.stem for p in (out / "assets" / "diagrams").glob("*.mmd")),
        "references": sorted(refs),
        "editorial_state": "approved" if approved else "in-review — aguardando revisão do mantenedor",
        "technical_state": "validado pela exportação (ver validações na árvore)",
        "approval": {
            "approved_by": list(target.get("approved_by") or []),
            "approved_on": _iso(target.get("approved_on")),
            "approved_source_commit": target.get("approved_source_commit"),
        },
        "source": source,
        "public_commit": target.get("public_commit"),
        "publication": {"published_on": _iso(target.get("published_on")), "url": target.get("url")},
        # Campos que só existem depois desta árvore: não são preenchidos aqui nem alterados depois
        # (o commit público é imutável e os hashes não mudam).
        "post_export": {
            "fields": [name for name, value in (("public_commit", target.get("public_commit")),
                                                ("publication.published_on", target.get("published_on")),
                                                ("publication.url", target.get("url"))) if not value],
            "note": ("Conhecidos só depois do commit público e do deploy desta árvore. Ficam registrados no "
                     "manifesto do repositório de desenvolvimento e chegam às árvores exportadas depois "
                     "desta: em curriculum/manifest.yml e, nas correções seguintes da mesma release, em "
                     "'history'."),
        },
        "history": history,
        "files": files,
    }


def _iso(value: Any) -> Any:
    return value.isoformat() if isinstance(value, dt.date) else value


# ----------------------------------------------------------------- escopo
def load_manifest(root: Path = ROOT) -> dict[str, Any]:
    return load_yaml((root / "curriculum" / "manifest.yml").read_text(encoding="utf-8"))


def cumulative_scope(manifest: dict[str, Any], release_id: str) -> dict[str, set[str]]:
    """Escopo acumulado das releases da primeira até `release_id`, inclusive."""
    releases = manifest.get("releases") or []
    ids = [str(r.get("id")) for r in releases]
    if release_id not in ids:
        raise ExportError(f"release desconhecida: {release_id} (disponíveis: {', '.join(ids)})")
    scope: dict[str, set[str]] = {key: set() for key in SCOPES}
    for rel in releases[: ids.index(release_id) + 1]:
        for key in SCOPES:
            scope[key].update(str(x) for x in rel.get(key) or [])
    return scope


def unit_dir(unit: dict[str, Any]) -> str:
    uid = str(unit["id"])
    if uid.startswith("M"):
        return f"docs/modules/{uid[1:]}-{unit['slug']}"
    return f"docs/complements/{unit['slug']}"


def excluded_paths(manifest: dict[str, Any], scope: dict[str, set[str]]) -> tuple[list[str], set[str]]:
    """Retorna (prefixos de caminho a excluir, números de módulo fora do escopo)."""
    prefixes: list[str] = []
    out_modules: set[str] = set()
    for key in ("modules", "complements"):
        for unit in manifest.get(key) or []:
            if str(unit["id"]) not in scope[key]:
                prefixes.append(unit_dir(unit) + "/")
                if key == "modules":
                    out_modules.add(str(unit["id"])[1:])
    for key in COLLECTIONS:
        for item in manifest.get(key) or []:
            if str(item["id"]) in scope[key] or not item.get("path"):
                continue
            path = f"docs/{item['path']}"
            prefixes.append(path.rsplit("/", 1)[0] + "/" if path.endswith("/index.md") else path)
            if item.get("answers"):
                prefixes.append(f"docs/{item['answers']}")
            if key == "labs":
                prefixes.append(f"examples/{Path(item['path']).stem}/")
    return prefixes, out_modules


def tracked_files(root: Path) -> list[str]:
    result = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True)
    return [p for p in result.stdout.decode("utf-8").split("\0") if p]


def is_excluded(rel: str, prefixes: list[str], out_modules: set[str]) -> bool:
    if any(rel == p or rel.startswith(p) for p in prefixes if p.endswith("/")) or rel in prefixes:
        return True
    if rel.startswith("assets/diagrams/"):
        match = DIAGRAM_MODULE_RE.match(Path(rel).name)
        return bool(match and match.group(1) in out_modules)
    return False


# ------------------------------------------------------------- transformações
def transform_manifest(manifest: dict[str, Any], scope: dict[str, set[str]], mode: str,
                       release: dict[str, Any]) -> dict[str, Any]:
    """Manifesto público. No modo final, itens do escopo passam a ``published``.

    Itens já publicados conservam a data e os revisores da publicação original; só itens publicados
    pela primeira vez recebem a data e os aprovadores desta publicação (inicial ou de correção).
    """
    target = publication_target(release)
    approvers = list(target.get("approved_by") or [])
    date = target.get("approved_on")
    individual = release.get("human_review", "individual") == "individual"

    def publish(item: dict[str, Any]) -> None:
        first = item.get("status") != "published" or not item.get("published_on")
        item["status"] = "published"
        if first:
            item["published_on"] = date
            if individual:
                item["reviewed_by"] = approvers
            else:
                item["approved_by"] = approvers

    for key in ("modules", "complements"):
        for unit in manifest.get(key) or []:
            inside = str(unit["id"]) in scope[key]
            if not inside:
                unit["status"] = "planned"
                for field in ("path", *RECORD_FIELDS):
                    unit.pop(field, None)
                for lesson in unit.get("lessons") or []:
                    lesson["status"] = "planned"
                    for field in ("file", *RECORD_FIELDS):
                        lesson.pop(field, None)
            elif mode == "final":
                for item in [unit] + list(unit.get("lessons") or []):
                    if item.get("status") in {"in-review", "published"}:
                        publish(item)
    for key in COLLECTIONS:
        for item in manifest.get(key) or []:
            if str(item["id"]) not in scope[key]:
                item["status"] = "planned"
                for field in ("path", "answers", "tested", *RECORD_FIELDS):
                    item.pop(field, None)
            elif mode == "final" and item.get("status") in {"in-review", "published"}:
                publish(item)
    return manifest


def transform_knowledge_map(kmap: dict[str, Any], scope: dict[str, set[str]], out: Path) -> dict[str, Any]:
    """Remove do mapa de conhecimento os conceitos ligados só a aulas ou módulos fora do escopo.

    Conceitos sem aula associada (orientação de pesquisa) permanecem se algum módulo deles está no
    escopo (ou se não têm módulo). Nos demais, ficam apenas as aulas e os módulos do escopo e os
    diagramas presentes na árvore pública.
    """
    units = scope["modules"] | scope["complements"]
    kept = []
    for original in kmap.get("concepts") or []:
        concept = dict(original)
        lessons = list(concept.get("lessons") or [])
        if lessons:
            inside = [lid for lid in lessons if str(lid).split("-", 1)[0] in units]
            if not inside:
                continue
            concept["lessons"] = inside
        modules = list(concept.get("modules") or [])
        if modules:
            # Relação com módulo futuro não é publicada; conceito só de módulos futuros fica de fora.
            concept["modules"] = [m for m in modules if str(m) in units]
            if not concept["modules"]:
                continue
        if concept.get("diagrams"):
            concept["diagrams"] = [d for d in concept["diagrams"]
                                   if (out / "assets" / "diagrams" / f"{d}.mmd").is_file()]
        kept.append(concept)
    return {**kmap, "concepts": kept}


MODULE_KEY_RE = re.compile(r"^(?P<indent>\s*)(?:- )?modules:\s*$")
MODULE_ITEM_RE = re.compile(r"^(?P<indent>\s*)- (?P<id>[MC]\d{2})\s*$")


def transform_bibliography(text: str, scope: dict[str, set[str]]) -> str:
    """Bibliografia pública: o campo ``modules`` (da referência e de cada capítulo) só lista módulos do escopo.

    Edita o texto (preserva comentários e formatação do arquivo). Nenhuma referência é removida;
    uma referência ligada só a módulos futuros fica com ``modules: []``.
    """
    units = scope["modules"] | scope["complements"]
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        key = MODULE_KEY_RE.match(line)
        if not key:
            out.append(line)
            i += 1
            continue
        col = len(key.group("indent")) + (2 if line.lstrip().startswith("- ") else 0)
        j, items = i + 1, []
        while j < len(lines) and (m := MODULE_ITEM_RE.match(lines[j])) and len(m.group("indent")) == col:
            items.append(m.group("id"))
            j += 1
        kept = [x for x in items if x in units]
        if items and not kept:
            out.append(line.rstrip() + " []")
        else:
            out.append(line)
            out += [" " * col + f"- {x}" for x in kept]
        i = j
    result = "\n".join(out)
    expected = yaml.safe_load(text)
    for ref in expected.get("references") or []:
        ref["modules"] = [m for m in ref.get("modules") or [] if m in units]
        for chapter in ref.get("chapters") or []:
            if "modules" in chapter:
                chapter["modules"] = [m for m in chapter.get("modules") or [] if m in units]
    if yaml.safe_load(result) != expected:  # fail-closed: o filtro de texto tem de equivaler ao filtro dos dados
        raise ExportError("transform_bibliography: o filtro do campo modules divergiu do esperado")
    return result


SNIPPET_DIAGRAM_RE = re.compile(r"assets/diagrams/([\w.-]+)\.mmd")


def unreferenced_shared_diagrams(out: Path, allow: dict[str, list[str]]) -> list[str]:
    """Diagramas sem prefixo de módulo que nenhuma página exportada usa e que não estão em ``shared_diagrams``.

    Um diagrama de atividade futura (por exemplo, de um caso de outra release) só é usado pelas páginas
    dessa atividade, que ficaram de fora; por isso não entra na árvore.
    """
    used: set[str] = set()
    for page in list((out / "docs").rglob("*.md")) + [out / "README.md"]:
        if page.is_file():
            used.update(SNIPPET_DIAGRAM_RE.findall(page.read_text(encoding="utf-8")))
    shared = {Path(s).stem for s in allow.get("shared_diagrams") or []}
    return sorted(p.relative_to(out).as_posix() for p in (out / "assets" / "diagrams").glob("*.mmd")
                  if not DIAGRAM_MODULE_RE.match(p.name) and p.stem not in used | shared)


INFRA_PREFIXES = (
    (".github/", "infraestrutura pública: CI, templates de issue e PR e deploy do repositório público"),
    ("overrides/", "tema do portal"),
    ("includes/", "trechos incluídos nas páginas do portal"),
    ("docs/assets/", "asset do portal (marca, fontes, imagens, estilos)"),
    ("assets/", "asset do portal (marca, imagens)"),
    ("research/", "dado da Research Library (bibliografia, mapa de conhecimento, notas de leitura)"),
    ("scripts/", "ferramenta pública de validação, geração e verificação da release"),
    ("tests/", "teste público executado pelo CI do repositório público"),
)


def classify_tree(out: Path, manifest: dict[str, Any], scope: dict[str, set[str]],
                  allow: dict[str, list[str]]) -> tuple[list[dict[str, str]], list[str]]:
    """Classifica cada arquivo da árvore exportada. Retorna (inventário, arquivos sem classificação).

    ``manifest`` é o manifesto público (já transformado); ``status`` vem dele. A ordem das regras importa:
    currículo primeiro, depois páginas da navegação, depois infraestrutura.
    """
    nav = {m.group(1) for line in (out / "zensical.toml").read_text(encoding="utf-8").splitlines()
           if (m := NAV_ITEM_RE.match(line))}
    curriculum: list[tuple[str, str, str, str]] = []  # (prefixo ou caminho, item, status, tipo)
    for key in ("modules", "complements"):
        for unit in manifest.get(key) or []:
            if str(unit["id"]) not in scope[key]:
                continue
            base = unit_dir(unit) + "/"
            curriculum.append((base + "index.md", str(unit["id"]), str(unit.get("status")), "índice de módulo"))
            for lesson in unit.get("lessons") or []:
                if lesson.get("file"):
                    curriculum.append((base + lesson["file"], str(lesson["id"]), str(lesson.get("status")), "aula"))
            curriculum.append((base, str(unit["id"]), str(unit.get("status")), "página do módulo"))
    for key in COLLECTIONS:
        for item in manifest.get(key) or []:
            if str(item["id"]) not in scope[key] or not item.get("path"):
                continue
            status, iid = str(item.get("status")), str(item["id"])
            path = f"docs/{item['path']}"
            curriculum.append((path, iid, status, key))
            if path.endswith("/index.md"):
                curriculum.append((path.rsplit("/", 1)[0] + "/", iid, status, key))
            if item.get("answers"):
                curriculum.append((f"docs/{item['answers']}", iid, status, f"{key} (gabarito)"))
            if key == "labs":
                curriculum.append((f"examples/{Path(item['path']).stem}/", iid, status, "código do laboratório"))
    shared = set(allow.get("shared_diagrams") or [])
    inventory: list[dict[str, str]] = []
    unclassified: list[str] = []
    for path in sorted(out.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(out).as_posix()
        if "__pycache__/" in rel:
            continue
        entry = {"path": rel, "type": path.suffix.lstrip(".") or path.name, "item": "", "status": "", "reason": ""}
        hit = next((c for c in curriculum if rel == c[0] or (c[0].endswith("/") and rel.startswith(c[0]))), None)
        match = DIAGRAM_MODULE_RE.match(path.name) if rel.startswith("assets/diagrams/") else None
        if rel == RELEASE_MANIFEST:
            entry["reason"] = "manifesto da release (gerado, com o SHA-256 de cada arquivo)"
        elif hit:
            entry.update(item=hit[1], status=hit[2], reason=f"currículo no escopo: {hit[3]}")
        elif rel in allow["files"]:
            entry["reason"] = "documento ou configuração da raiz listado na allowlist"
        elif rel in {"curriculum/manifest.yml", "curriculum/public-allowlist.yml"}:
            entry["reason"] = "dado do currículo (manifesto público e allowlist)"
        elif rel.startswith("docs/") and rel.endswith(".md") and rel[5:] in nav:
            entry["reason"] = "página da navegação pública (institucional, índice ou referência)"
        elif match:
            mid = f"M{match.group(1)}"
            if mid in scope["modules"]:
                entry.update(item=mid, reason="diagrama de módulo no escopo")
        elif rel.startswith("assets/diagrams/"):
            entry["reason"] = ("diagrama compartilhado publicado (allowlist shared_diagrams)" if rel in shared
                               else "diagrama usado por página exportada")
        else:
            entry["reason"] = next((why for prefix, why in INFRA_PREFIXES if rel.startswith(prefix)), "")
            if rel.startswith("docs/") and not rel.startswith("docs/assets/"):
                entry["reason"] = ""  # página fora do currículo e da navegação: não tem razão para ser pública
        if not entry["reason"]:
            unclassified.append(rel)
        inventory.append(entry)
    return inventory, unclassified


def transform_nav(config_text: str, out: Path) -> str:
    lines = []
    for line in config_text.splitlines(keepends=True):
        match = NAV_ITEM_RE.match(line)
        if match and not match.group(1).startswith(("http://", "https://")) and not (out / "docs" / match.group(1)).is_file():
            continue
        lines.append(line)
    text = "".join(lines)
    while True:
        new = EMPTY_GROUP_RE.sub("", text)
        if new == text:
            return text
        text = new


def publish_changelog(text: str, version: str, date: dt.date | None) -> str:
    """CHANGELOG exportado: só a versão da release e as já publicadas (ver check_changelog.release_changelog).

    No desenvolvimento, a versão em preparo tem o cabeçalho ``## [X.Y.Z] — não publicada`` desde o
    commit submetido à aprovação; a árvore final recebe a data da release (``approved_on``). O commit
    aprovado não é alterado, e a árvore pública nunca descreve a versão publicada como pendente.
    """
    try:
        return release_changelog(text, version, date)
    except ValueError as exc:
        raise ExportError(str(exc)) from exc


def publish_page(text: str, approvers: list[str], date: dt.date, rel: str = "", human_review: str = "individual",
                 version: str = "") -> str:
    """Marca como publicada uma página do escopo aprovado que estava em revisão.

    A aprovação vale só para o que esta release publica. Página já publicada conserva o registro da
    release que a publicou: aqui, só os selos de itens do escopo podem mudar nela. Página em revisão que
    já traz ``approved_by`` interrompe a exportação, porque haveria duas aprovações para o mesmo texto.

    Não altera o Handbook (``docs/internal/``), que documenta os status, nem as linhas de
    tabela em que o selo é a primeira célula: são definições de status (legendas), não o
    estado de um item.

    "Revisado por <nome>" só é escrito quando a revisão humana foi individual. Nos outros casos, a
    página registra a aprovação da release e o processo de revisão, sem afirmar leitura item a item.
    """
    if rel.startswith("docs/internal/"):
        return text
    match = FRONT_MATTER_RE.match(text)
    front, body = (text[:match.end()], text[match.end():]) if match else ("", text)
    if STATUS_LINE_RE.search(front):
        if APPROVED_RE.search(front):
            raise ExportError(f"{rel or 'página'}: em revisão, mas já tem aprovação registrada (approved_by) — "
                              "retire o registro antigo antes de aprovar o texto novo")
        names = ", ".join(approvers)
        front = STATUS_LINE_RE.sub("status: published", front, count=1)
        if human_review == "individual":
            front = REVIEWED_RE.sub(f"reviewed_by: [{names}]", front, count=1)
            row = f"| Revisão técnica | Revisado por {names} — {date.isoformat()} |"
        else:
            front = REVIEWED_RE.sub(f"reviewed_by: []\napproved_by: [{names}]", front, count=1)
            link = posixpath.relpath("docs/about/editorial-process.md", posixpath.dirname(rel) or ".")
            row = (f"| Aprovação da release | {names} — v{version}, {date.isoformat()} |\n"
                   f"| Processo de revisão | {REVIEW_PROCESS}. [Entenda o processo]({link}) |")
        body = body.replace(REVIEW_ROW, row)
    lines = (front + body).split("\n")
    for i, line in enumerate(lines):
        if BADGE_IN_REVIEW in line and not line.lstrip().startswith("| " + BADGE_IN_REVIEW):
            lines[i] = line.replace(BADGE_IN_REVIEW, BADGE_PUBLISHED)
    return "\n".join(lines)


def check_human_review(release: dict[str, Any], label: str) -> None:
    """O alcance da revisão humana é obrigatório para publicar uma release.

    Sem ele, o exportador suporia revisão individual e escreveria "Revisado por" em cada página. Só a release
    que já estava publicada sem o campo (até a R3) pode ser reexportada assim: as páginas dela não mudam.
    """
    value = release.get("human_review")
    if value is None and release.get("published_on"):
        return
    if value not in HUMAN_REVIEW:
        raise ExportError(f"{label}: human_review é obrigatório no modo final (atual: {value!r}) — o mantenedor "
                          f"registra o alcance realizado: {' ou '.join(HUMAN_REVIEW)}")


def confirm_corrections(text: str, version: str) -> str:
    """Tira a marca "(prevista)" das correções desta versão: a partir da publicação, ela está no ar."""
    return re.sub(rf"^(\| Correção posterior \| v{re.escape(version)}) \(prevista\),", r"\1,", text, flags=re.MULTILINE)


def apply_publication_edits(out: Path, release_id: str, root: Path = ROOT) -> list[str]:
    """Aplica as trocas de ``curriculum/on-publication/<release>.yml``, que só valem com a release no ar.

    Cada trecho precisa aparecer uma única vez. Trecho já trocado na origem é aceito; qualquer outro caso para
    a exportação, porque a página mudou e a troca precisa ser refeita por alguém.
    """
    path = root / ON_PUBLICATION / f"{release_id}.yml"
    if not path.is_file():
        return []
    changed = []
    for edit in (load_yaml(path.read_text(encoding="utf-8")) or {}).get("edits") or []:
        page = out / edit["path"]
        if not page.is_file():
            raise ExportError(f"{path.name}: {edit['path']} não está na árvore exportada")
        text = page.read_text(encoding="utf-8")
        for pair in edit["replace"]:
            old, new = pair["from"], pair["to"]
            if text.count(old) == 1:
                text = text.replace(old, new)
            elif text.count(old) or text.count(new) != 1:
                raise ExportError(f"{path.name}: trecho não encontrado uma única vez em {edit['path']}: {old[:60]!r}")
        page.write_text(text, encoding="utf-8")
        changed.append(edit["path"])
    return changed


# ---------------------------------------------------------------- execução
def export(release_id: str, mode: str, out: Path, root: Path = ROOT) -> dict[str, Any]:
    if mode not in {"candidate", "final"}:
        raise ExportError("mode deve ser 'candidate' ou 'final'")
    manifest = load_manifest(root)
    release = next((r for r in manifest.get("releases") or [] if str(r.get("id")) == release_id), None)
    scope = cumulative_scope(manifest, release_id)
    pub = publication_target(release)
    label = f"{release_id} v{pub['version']}"
    if mode == "final":
        if pub.get("status") not in {"approved", "published"}:
            raise ExportError(f"{label}: modo final exige publicação 'approved' (atual: {pub.get('status')!r}) — "
                              "a aprovação é registrada pelo mantenedor no manifesto")
        if not pub.get("approved_by") or not isinstance(pub.get("approved_on"), dt.date):
            raise ExportError(f"{label}: approved_by e approved_on precisam estar preenchidos pelo mantenedor")
        check_human_review(release, label)
    if out.exists() and any(out.iterdir()):
        raise ExportError(f"{out} não está vazio — escolha um diretório novo")

    prefixes, out_modules = excluded_paths(manifest, scope)
    allow = load_allowlist(root)
    copied, skipped, not_allowed = [], [], []
    for rel in tracked_files(root):
        source = root / rel
        if not source.is_file():
            continue
        if not is_public(rel, allow):
            not_allowed.append(rel)
            continue
        if rel.startswith(("private-research/", "site/")) and rel != "private-research/README.md":
            skipped.append(rel)
            continue
        if is_excluded(rel, prefixes, out_modules):
            skipped.append(rel)
            continue
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
        copied.append(rel)
    for rel in unreferenced_shared_diagrams(out, allow):
        (out / rel).unlink()
        copied.remove(rel)
        skipped.append(rel)
    bib_path = out / "research" / "bibliography.yml"
    if bib_path.is_file():
        bib_path.write_text(transform_bibliography(bib_path.read_text(encoding="utf-8"), scope), encoding="utf-8")

    public_manifest = transform_manifest(yaml.safe_load((root / "curriculum" / "manifest.yml").read_text(encoding="utf-8")),
                                         scope, mode, release)
    header = ("# Manifesto público gerado por scripts/export_release.py — "
              f"escopo cumulativo até {release_id} ({mode}). Não editar: a fonte é o repositório de desenvolvimento.\n")
    (out / "curriculum" / "manifest.yml").write_text(
        header + yaml.safe_dump(public_manifest, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")
    kmap_path = root / "research" / "knowledge-map.yml"
    if kmap_path.is_file():
        public_kmap = transform_knowledge_map(yaml.safe_load(kmap_path.read_text(encoding="utf-8")), scope, out)
        (out / "research" / "knowledge-map.yml").write_text(
            f"# Mapa de conhecimento público gerado por scripts/export_release.py — escopo até {release_id}.\n"
            + yaml.safe_dump(public_kmap, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")
    (out / "zensical.toml").write_text(transform_nav((root / "zensical.toml").read_text(encoding="utf-8"), out),
                                       encoding="utf-8")
    if mode == "final":
        approvers = list(pub["approved_by"])
        for page in (out / "docs").rglob("*.md"):
            text = page.read_text(encoding="utf-8")
            new = publish_page(text, approvers, pub["approved_on"], page.relative_to(out).as_posix(),
                               release.get("human_review", "individual"), str(pub["version"]))
            if not page.relative_to(out).as_posix().startswith("docs/internal/"):
                new = confirm_corrections(new, str(pub["version"]))
            if new != text:
                page.write_text(new, encoding="utf-8")
        apply_publication_edits(out, release_id, root)

    changelog = out / "CHANGELOG.md"
    changelog.write_text(publish_changelog(changelog.read_text(encoding="utf-8"), str(pub["version"]),
                                           pub["approved_on"] if mode == "final" else None), encoding="utf-8")

    # Páginas geradas refletem o manifesto público antes do cálculo dos hashes.
    render = subprocess.run([sys.executable, "scripts/render_curriculum.py"], cwd=out, capture_output=True, text=True)
    if render.returncode != 0:
        raise ExportError(f"render_curriculum.py na árvore exportada: {render.stdout[-500:]}{render.stderr[-500:]}")
    for cache in out.rglob("__pycache__"):
        shutil.rmtree(cache)
    inventory, unclassified = classify_tree(out, public_manifest, scope, allow)
    if unclassified:
        raise ExportError("arquivos sem classificação de publicação (fail-closed): " + ", ".join(unclassified[:20])
                          + (f" … e mais {len(unclassified) - 20}" if len(unclassified) > 20 else ""))

    approved_commit = check_approved_commit(root, pub, copied) if mode == "final" else None
    head = git(root, "rev-parse", "HEAD")
    dirty = bool(git(root, "status", "--porcelain", "--untracked-files=no"))
    source = {"repository": PRIVATE_REPOSITORY, "commit": head, "dirty": dirty,
              "approved_source_commit": approved_commit}
    data = release_manifest(yaml.safe_load((out / "curriculum" / "manifest.yml").read_text(encoding="utf-8")),
                            release, scope, mode, out, source)
    (out / RELEASE_MANIFEST).write_text(
        "# Gerado por scripts/export_release.py — não editar. Verificado por scripts/verify_release_manifest.py.\n"
        + yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")
    return {"copied": copied, "skipped": skipped, "not_allowed": not_allowed, "scope": scope, "source": source,
            "inventory": inventory + [{"path": RELEASE_MANIFEST, "type": "yml", "item": "", "status": "",
                                       "reason": "manifesto da release (gerado, com o SHA-256 de cada arquivo)"}]}


def scope_findings(out: Path, mode: str) -> list[str]:
    """Verificações próprias da árvore exportada, além dos validadores do portal."""
    findings: list[str] = []
    for page in (out / "docs").rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(out).as_posix()
        if re.search(r"^status: draft$", text, re.MULTILINE):
            findings.append(f"{rel}: rascunho na árvore pública")
        if mode == "final" and re.search(r"^status: in-review$", text, re.MULTILINE):
            findings.append(f"{rel}: 'in-review' na árvore de publicação")
    for pattern in ("*.pdf", "*.epub"):
        findings += [f"{p.relative_to(out)}: obra de terceiros não pode ser publicada" for p in out.rglob(pattern)]
    return findings


def run_validations(out: Path, mode: str, python: str) -> list[tuple[str, int]]:
    release_flag = ["--release"] if mode == "final" else []
    steps = [
        ["scripts/verify_release_manifest.py", "--repository", PUBLIC_TREE,
         *(["--require-approval"] if mode == "final" else [])],
        # versão-alvo: a do RELEASE-MANIFEST.yml da árvore
        ["scripts/check_changelog.py", "--rules", "release" if mode == "final" else "development"],
        ["scripts/check_attribution.py", "--path", "."],
        ["scripts/check_structure.py", *release_flag],
        ["scripts/validate_manifest.py", *release_flag],
        ["scripts/render_curriculum.py", "--check"],
        ["scripts/check_assets.py"],
        ["scripts/check_contrast.py"],
        ["scripts/check_decision_matrices.py"],
        ["scripts/check_status_badges.py"],
        ["scripts/validate_references.py"],
        ["-m", "zensical", "build", "--clean"],
        ["scripts/check_links.py"],
        ["scripts/check_site_scope.py"],
        ["scripts/check_attribution.py", "--path", "site"],
        ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests", "examples"],
    ]
    results = []
    for step in steps:
        proc = subprocess.run([python, *step], cwd=out, capture_output=True, text=True)
        results.append((" ".join(step), proc.returncode))
        if proc.returncode != 0:
            sys.stdout.write(proc.stdout[-3000:] + proc.stderr[-3000:])
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--release", required=True, help="id da release (R1 a R6)")
    parser.add_argument("--mode", choices=["candidate", "final"], default="candidate")
    parser.add_argument("--out", required=True, type=Path, help="diretório de saída (novo ou vazio)")
    parser.add_argument("--no-validate", action="store_true", help="não executa as validações na árvore gerada")
    parser.add_argument("--inventory", type=Path, help="grava o inventário classificado (JSON) neste arquivo, fora da árvore")
    args = parser.parse_args(argv)
    try:
        result = export(args.release, args.mode, args.out.resolve())
    except ExportError as exc:
        print(f"[FALHOU] {exc}")
        return 2
    print(f"Árvore {args.mode} de {args.release} em {args.out}: {len(result['copied'])} arquivos copiados, "
          f"{len(result['skipped'])} fora do escopo da release, {len(result['not_allowed'])} fora da allowlist pública.")
    for rel in result["not_allowed"]:
        print(f"  só no desenvolvimento: {rel}")
    src = result["source"]
    print(f"  commit de origem: {src['commit']}{' (com alterações não commitadas)' if src['dirty'] else ''}")
    print(f"  inventário: {len(result['inventory'])} arquivos classificados, 0 sem classificação")
    if args.inventory:
        import json
        inv = args.inventory.resolve()
        if inv.is_relative_to(args.out.resolve()):
            print("[FALHOU] --inventory precisa ficar fora da árvore exportada")
            return 2
        inv.write_text(json.dumps(result["inventory"], ensure_ascii=False, indent=1), encoding="utf-8")
    for key in SCOPES:
        if result["scope"][key]:
            print(f"  {key}: {', '.join(sorted(result['scope'][key]))}")
    findings = scope_findings(args.out.resolve(), args.mode)
    for finding in findings:
        print("  ERRO:", finding)
    failed = bool(findings)
    if not args.no_validate:
        for step, code in run_validations(args.out.resolve(), args.mode, sys.executable):
            print(f"  [{'OK' if code == 0 else 'FALHOU'}] {step}")
            failed |= code != 0
    print("[FALHOU] Árvore de release inválida" if failed else "[OK] Árvore de release válida")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
