"""Erratas E-06 a E-10: o que a chave controla, e o que ela não controla, nas páginas já publicadas.

São testes de conteúdo: mostram que a regra está escrita, que figura e texto dizem o mesmo e que as contas fecham.
Não provam o comportamento de um serviço de nuvem nem a eficácia de um controle.
"""
from __future__ import annotations

import re

import pytest

from _common import DOCS, ROOT, read_front_matter

PRINCIPLES = DOCS / "modules/01-security-fundamentals/02-secure-design-principles.md"
AWS = DOCS / "modules/09-aws/05-kms-secrets-manager.md"
MAP = next((DOCS / "modules/10-azure-gcp").glob("06-*.md"))
KEYS = DOCS / "modules/11-hybrid-multicloud/05-secrets-certs-keys.md"
PLACEMENT = DOCS / "modules/11-hybrid-multicloud/10-responsibility-sovereignty-lockin.md"
TEXT = {p: p.read_text(encoding="utf-8") for p in (PRINCIPLES, AWS, MAP, KEYS, PLACEMENT)}


def diagram(name: str) -> str:
    return (ROOT / "assets/diagrams" / f"{name}.mmd").read_text(encoding="utf-8")


def row(page, start: str) -> list[str]:
    found = [line.strip() for line in TEXT[page].splitlines() if line.strip().startswith(start)]
    assert len(found) == 1, (start, len(found))
    return [cell.strip() for cell in found[0].strip("|").split("|")]


def totals(page) -> list[int]:
    """Refaz a soma da matriz de decisão e devolve os totais escritos."""
    table = []
    for line in TEXT[page].split("## Exercício de tomada de decisão", 1)[1].splitlines():
        cells = [c.strip().replace("*", "") for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and re.fullmatch(r"\d", cells[1]):
            table.append([int(c) for c in cells[1:]])
        if cells[0] == "Total ponderado":
            written = [int(c) for c in cells[2:]]
            assert [sum(r[0] * r[i] for r in table) for i in (1, 2, 3)] == written
            return written
    raise AssertionError("matriz não encontrada")


# ------------------------------------------------------------------ E-06
def test_encryption_is_not_drawn_as_a_barrier_to_the_application():
    figure = diagram("m01-l02-defense-in-depth")
    assert "barra a cópia do disco" in figure and "e não a aplicação" in figure
    assert "não barra quem comprometeu a aplicação" in re.search(r"accDescr: (.+)", figure)[1]
    assert "cifrados com chave no KMS" not in figure
    caption = re.search(r"<figcaption>(.+?)</figcaption>", TEXT[PRINCIPLES])[1]
    assert "não barra a aplicação" in caption and "Camadas independentes" not in caption


def test_each_layer_says_against_whom_it_counts():
    assert "chave fora do servidor" not in TEXT[PRINCIPLES]
    invaded, copied = row(PRINCIPLES, "| Com a aplicação comprometida |"), row(PRINCIPLES, "| Com uma cópia do disco")
    assert "Cifragem" in invaded[2] and "Cifragem" not in invaded[1]
    assert "Cifragem" in copied[1]


# ------------------------------------------------------------------ E-07
def test_aws_lesson_separates_what_the_key_controls():
    for start in ("| **Autorização de leitura** |", "| **Política da chave** |", "| **S3 Bucket Key** |", "| **Chave desativada** |"):
        assert len(row(AWS, start)) == 3, start
    assert "não chamam o KMS nem conferem a política da chave" in row(AWS, "| **S3 Bucket Key** |")[1]
    assert "com réplica de leitura" in row(AWS, "| **Chave desativada** |")[2]
    assert "**Nenhuma revogação pela chave é instantânea:**" in TEXT[AWS]


def test_partner_cut_starts_at_the_resource():
    text = TEXT[AWS]
    cut = next(line for line in text.splitlines() if "**Acesso e corte:**" in line)
    assert cut.index("anexar uma negação ao papel") < cut.index("A retirada na chave vem em seguida") < cut.index("Desabilitar a chave do parceiro")
    assert "é a medida mais forte" not in text and "mais ampla, e não a mais rápida" in cut


# ------------------------------------------------------------------ E-08
def test_key_user_and_data_reader_are_different_identities():
    user, reader = row(KEYS, "| Quem usa a chave? |"), row(KEYS, "| Quem consulta os dados? |")
    assert "conta de serviço" in user[1] and "não a pessoa" in user[2]
    assert "BigQuery" in reader[2]
    for limit in ("**O registro do BigQuery nem sempre chega à pessoa.**", "Alguns serviços não registram a segunda",
                  "Painel, notebook ou pipeline", "Chave de conta de serviço compartilhada"):
        assert limit in TEXT[KEYS], limit
    assert "Essa política governa a **conta de serviço do BigQuery**, e não cada pesquisador" in TEXT[KEYS]


# ------------------------------------------------------------------ E-09
def test_same_function_does_not_mean_same_authorization():
    expected = {"| Amazon S3 com SSE-KMS |": "Não", "| Amazon RDS com chave do cliente |": "Sim",
                "| Cloud Storage e BigQuery com CMEK |": "Sim", "| BigQuery com cifragem de coluna": "Não",
                "| Azure Storage com chave do cliente |": "Sim"}
    for start, answer in expected.items():
        assert row(MAP, start)[2].startswith(answer), start
    assert "**A tabela não vale para o provedor inteiro.**" in TEXT[MAP]


# ------------------------------------------------------------------ E-10
def test_external_manager_is_not_exclusive_control_of_everything():
    text = TEXT[PLACEMENT]
    for start in ("| **Custódia**", "| **Autorização de uso**", "| **Negar sem depender do provedor**", "| **Acesso ao que já foi decifrado**"):
        assert len(row(PLACEMENT, start)) == 3, start
    assert "Também não controla" in row(PLACEMENT, "| **Acesso ao que já foi decifrado**")[2]
    assert "**não atende** a esse requisito" in row(PLACEMENT, "| **Controle de chaves**")[2]
    for page in (PLACEMENT, KEYS):
        assert "chaves externas dão controle exclusivo" not in TEXT[page]
    assert "**não garante, sozinho, controle exclusivo sobre os dados**" in text
    figure = diagram("m11-l10-placement")
    assert "Controle exclusivo" not in figure and "não controla o dado que o serviço já decifrou" in figure


# ------------------------------------------------------------------ registros, matrizes e fontes
@pytest.mark.parametrize(("page", "expected"), [(PRINCIPLES, [11, 18, 19]), (AWS, [21, 28, 17]), (KEYS, [17, 16, 16]),
                                                (MAP, [17, 22, 14])], ids=lambda v: v.stem if hasattr(v, "stem") else "")
def test_decision_matrices_did_not_change(page, expected):
    assert totals(page) == expected


def test_placement_matrix_did_not_change():
    assert [c.replace("*", "") for c in row(PLACEMENT, "| **Total ponderado** |")[2:]] == ["22", "32", "28"]


@pytest.mark.parametrize("page", TEXT, ids=lambda p: p.stem)
def test_original_record_stays_and_the_correction_is_added(page):
    original = "| Revisão técnica | Andrews Ferreira — 2026-10-27 |" if page is PRINCIPLES else "| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |"
    assert TEXT[page].count(original) == 1 and TEXT[page].count("| Correção posterior |") == 1


def test_only_documentary_verification_is_declared():
    for page in (AWS, MAP, KEYS, PLACEMENT):
        assert "A verificação foi documental: nenhum serviço foi testado." in TEXT[page], page.name
    used = {s for p in TEXT for s in read_front_matter(p)[0]["sources"]}
    assert {"AWS-S3-BUCKET-KEY", "AWS-KMS-DISABLE", "AWS-RDS-ENCRYPTION", "GCP-BQ-AUDIT-LOGS", "GCP-SA-AUDIT-EXAMPLES",
            "GCP-KAJ", "AZURE-STORAGE-CMK"} <= used
