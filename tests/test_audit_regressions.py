"""Regressões da auditoria independente da v0.5.0-rc1: afirmações inseguras não voltam ao texto.

São testes de conteúdo: mostram que a regra está escrita e que as contas fecham. Não provam uma arquitetura aplicada.
"""
from __future__ import annotations

import re

import pytest

from _common import DOCS
from test_level4_assessment import ANSWERS, PAGE, sections

MODULES = DOCS / "modules"


def read(rel: str) -> str:
    return (MODULES / rel).read_text(encoding="utf-8")


DATA = read("13-data-security/07-zero-trust-data.md")
KEYS = read("13-data-security/04-kms-hsm-key-rotation.md")
ENCRYPTION = read("13-data-security/02-encryption-rest-transit-use.md")
TOKENS = read("12-application-security/04-distributed-authn-authz.md")
PLATFORM = read("14-vulnerability-management/07-automation-kpis-dashboards.md")


def test_managed_key_is_not_presented_as_a_barrier_to_the_reader():
    """B01: com CMEK, o serviço decifra para quem tem permissão no recurso."""
    assert "quem não tem permissão na chave não lê o dado" not in DATA
    assert "### Quem decifra?" in DATA
    model = next(line for line in DATA.splitlines() if line.startswith("| **O serviço decifra em nome do leitor**"))
    assert "Cloud Storage" in model and "BigQuery" in model
    reader = next(line for line in DATA.splitlines() if line.startswith("| **A permissão do leitor é conferida na chave**"))
    assert "SSE-KMS" in reader and "kms:Decrypt" in reader
    assert "Retirar a permissão da identidade **do serviço** não prova isso" in DATA


def test_token_validation_accepts_both_types_and_an_algorithm_list():
    """M01: RFC 9068, Sec. 4; RFC 8725, Sec. 3.1; cache da introspecção, RFC 7662, Sec. 4."""
    for text in (TOKENS, sections(ANSWERS)[2][2]):
        assert "`at+jwt`" in text and "`application/at+jwt`" in text
        assert re.search(r"lista (configurada|permitida)", text.replace("**", ""))
    assert "revogação imediata em troca" not in TOKENS and "RFC 7662" in TOKENS
    assert "`cnf`" in TOKENS.split("**Entrega de referência:**", 1)[1]


def test_platform_administrator_boundary_is_declared_and_tested():
    """M02."""
    exercise = ENCRYPTION.split("## Exercício de tomada de decisão", 1)[1].split("### Atividade", 1)[0]
    assert "ninguém a testou" in exercise and "**Condição e teste:**" in exercise


def test_key_deletion_is_not_data_deletion():
    """M03 e M04."""
    assert "excluir uma chave é eliminar todos os dados" not in KEYS
    assert "Exclusão de chave não é eliminação de dados" in KEYS and "Mapeie as cópias" in KEYS
    assert "podem **excluir** o recurso" in KEYS and "**Premissas da nota de disponibilidade:**" in KEYS


def test_silence_does_not_close_a_finding():
    """M05."""
    assert "só fecha quando a fonte deixa de vê-lo" not in PLATFORM and "quando o scanner deixa de ver" not in PLATFORM
    rows = {m[0]: m[1].strip() for m in re.findall(r"^\| [^|]+ \| (?:\*\*)?([^|*]+?)(?:\*\*)?(?: —[^|]*)? \| ([^|]+)\|$", PLATFORM, re.M)}
    assert rows["Validado"] == "Sim" and rows["Não verificado"] == "Não" and rows["Não observável"] == "Não"
    assert "**Teste negativo:**" in PLATFORM


def test_no_deadline_while_personal_data_is_cross_readable():
    """B02: a contenção impede a leitura cruzada; cota e alerta, não."""
    answers, page = sections(ANSWERS), PAGE.read_text(encoding="utf-8")
    assert "Conceder prazo ou exceção com dados pessoais de um embarcador ainda ao alcance de outro" in page
    row = next(line for line in answers[4][2].splitlines() if line.startswith("| A6 |"))
    assert "conter **no mesmo dia**" in row
    assert "v1 **e** na v2" in answers[8][2] and "não impede que um deles leia o que é de outro" in answers[8][2]
    assert "**O que muda hoje.**" in answers[2][2]


def test_exposed_hmac_signature_is_never_accepted_alone():
    """M10."""
    answers = ANSWERS.read_text(encoding="utf-8")
    assert "com dupla assinatura por poucos dias" not in answers
    assert "a antiga, sozinha, nunca vale" in answers


def test_containment_does_not_wait_for_collection():
    """M08: revogar e exportar correm juntos; no roteirizador, isolar vem antes ou junto da coleta."""
    task6 = sections(ANSWERS)[6][2]
    assert "**antes** de qualquer outra ação" not in task6 and "**Conter e preservar ao mesmo tempo.**" in task6
    steps = dict(re.findall(r"^\| (\d) \| ([^|]+)\|", task6, re.M))
    assert "isolá-lo **sem desligar**" in steps["3"] and steps["4"].startswith("Em paralelo com o 3")


def test_detection_coverage_separates_confirmed_from_conditional():
    """M07."""
    task5 = sections(ANSWERS)[5][2]
    rows = re.findall(r"^\| \d\. [^|]+\|(?:[^|]+\|){3}([^|]+)\|([^|]+)\|$", task5, re.M)
    assert len(rows) == 6
    assert sum(r[0].strip() == "Sim" for r in rows) == 1 and sum("A confirmar" in r[0] for r in rows) == 1
    assert "**confirmado para 1 de 6**" in task5
    assert "Ninguém conferiu se os controladores" in PAGE.read_text(encoding="utf-8")


def test_recovery_plan_states_its_hypotheses():
    """M09: se o rastreamento depender do domínio, 7 horas (6 do domínio, mais 1 de verificação)."""
    task6 = sections(ANSWERS)[6][2]
    restored, domain, check = 3 / 2 + 6 / 2, 6, 1
    assert max(restored, domain) + check == 7 <= 12 and "pronto em 7 horas" in task6
    assert "nunca testou" in PAGE.read_text(encoding="utf-8") and "só crença do time" in task6


# Notas conferidas na calculadora do FIRST em 2026-12-16. A suíte confere o texto, e não recalcula.
@pytest.mark.parametrize("score", ["6,5", "4,5", "8,9", "8,1"])
def test_cvss_alternatives_are_listed(score):
    """M06."""
    task4 = sections(ANSWERS)[4][2]
    assert f"| **{score}** |" in task4
    assert "/E:U/CR:L/IR:L/AR:L`" in task4 and "/MAV:A`" not in task4


def test_rubric_matrix_is_monotonic_and_states_the_real_minimum():
    """N04."""
    text = PAGE.read_text(encoding="utf-8")
    assert "72 é, na prática, o **menor** total aprovado" in text
    order = {"Insuficiente": 0, "Adequado": 1, "Excelente": 2}
    table = text.split("| Critérios atendidos |", 1)[1].split("\n\n", 1)[0]
    rows = [[order[c.strip().split(",")[0]] for c in line.strip("|").split("|")[1:]] for line in table.splitlines()[2:]]
    assert len(rows) == 4
    assert all(r == sorted(r, reverse=True) for r in rows)
    assert all(list(col) == sorted(col, reverse=True) for col in zip(*rows))


def test_pci_scope_of_unsupported_servers_is_conditional():
    """P01."""
    adr = (DOCS / "case-studies/case-e-jatoba/adr-003-store-coverage.md").read_text(encoding="utf-8")
    assert "**não** cumprem" not in adr and "não está definido no caso" in adr and "| 12.3.4 |" in adr


def test_directive_table_covers_the_sixteen_combinations():
    """P02: as 16 linhas da Tabela 1 da BOD 26-04, pela regra resumida na aula."""
    official = [3, 3, 3, 14, 3, 14, 14, 60, 3, 14, 14, 14, 60, 60, 0, 0]
    triage = {0, 2, 8}

    def rule(exposed, kev, auto, total):
        if kev and total and (exposed or auto):
            return 3, True
        if exposed and auto and (kev or total):
            return 3, False
        if kev or (exposed and (auto or total)):
            return 14, False
        if exposed or auto:
            return 60, False
        return 0, False

    combos = [(e, k, a, t) for e in (1, 0) for k in (1, 0) for a in (1, 0) for t in (1, 0)]
    assert [rule(*c)[0] for c in combos] == official
    assert {i for i, c in enumerate(combos) if rule(*c)[1]} == triage
    lesson = read("14-vulnerability-management/05-prioritization-cvss-epss-kev.md")
    for label in ("**3 dias, com triagem forense**", "**3 dias**", "**14 dias**", "**60 dias**", "**Próxima grande atualização"):
        assert f"| {label}" in lesson
