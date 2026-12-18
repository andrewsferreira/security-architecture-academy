"""Regressões do L-09, registrado na rc11: páginas publicadas que prometiam mais do que o perímetro faz.

São testes de conteúdo: conferem o que o texto afirma. Não executam nenhum controle."""
from _common import DOCS

GCP = DOCS / "modules/10-azure-gcp/05-gcp-iam-orgpolicy-scc.md"
HSAB = DOCS / "artifacts/hybrid-security-architecture-blueprint.md"


def line(text, start):
    return next(row for row in text.splitlines() if row.startswith(start))


def test_board_message_does_not_promise_that_the_perimeter_stops_every_copy():
    text = GCP.read_text(encoding="utf-8")
    board = line(text, "- **Para a diretoria:**")
    assert "o perímetro impede" not in board
    assert "pelos serviços protegidos" in board and "regra de saída" in board
    assert "não controla o resultado" in board


def test_m10_l05_cites_the_limit_it_states():
    text = GCP.read_text(encoding="utf-8").split("## Referências", 1)[1]
    assert "vpc-service-controls/docs/supported-products" in text and "Parcialmente verificada" in text


def test_hreq_03_covers_copies_and_lists_query_results_as_residual():
    text = HSAB.read_text(encoding="utf-8")
    req = line(text, "| HREQ-03 |")
    assert "não saem do perímetro" not in req and "pelos serviços protegidos" in req
    residual = text.split("**9. Riscos residuais e decisões pedidas**", 1)[1].split("**Decisões pedidas:**", 1)[0]
    assert "resultado das consultas" in residual and "HREQ-03" in residual


def test_both_pages_record_the_later_correction_without_touching_the_approval():
    for page, words in ((GCP, "frase para a diretoria"), (HSAB, "HREQ-03")):
        text = page.read_text(encoding="utf-8")
        assert "| Aprovação da release | Andrews Ferreira — v0.4.0, 2026-12-16 |" in text
        assert any(words in row for row in text.splitlines() if row.startswith("| Correção posterior |")), page.name
