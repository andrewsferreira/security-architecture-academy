"""Regressões da auditoria independente da rc10 (L-01 a L-08).

São testes de conteúdo: conferem o que o texto afirma e as contas. Não executam nenhum controle."""
import re

import pytest

from _common import DOCS, ROOT
from test_audit_rc5 import CASE, EXAM, KEY, M12, M13, M14, lesson, part
from test_audit_rc6 import scores

ADR = CASE / "adr-002-prioritization.md"
ARTIFACT = DOCS / "artifacts/vulnerability-management-program.md"


def question(text):
    return part(text, '!!! question "', r"\n\*\*Objetivos avaliados")


def answer(text):
    return part(text.split('!!! question "', 1)[1], '??? success "Resolução de referência"', r"\n## |\n### ")


# ------------------------------------------------------------------ L-01
def test_matching_tenant_is_not_object_authorization():
    text = lesson(M12, "03")
    assert "**Identificar o lojista não é autorizar o objeto.**" in text and "na mesma consulta" in text
    key = answer(text)
    assert "dispensariam a consulta ao dono" not in key
    assert "contenção **parcial**" in key and "os 40 endpoints ficam restritos" in key
    assert "com o **lojista 2** no caminho e o identificador do objeto do lojista 1" in key
    for where in ("leitura", "alteração", "listagens", "chamada entre serviços"):
        assert where in part(key, "Teste — ", r"\n"), where


# ------------------------------------------------------------------ L-02
def test_perimeter_is_not_credited_with_controlling_query_results():
    text = lesson(M13, "07")
    assert "impedem a saída de dados de serviços gerenciados para fora do perímetro" not in text
    table = part(text, "| Canal | O perímetro barra? |", r"\n\n")
    local = next(line for line in table.splitlines() if "arquivo local" in line)
    assert "**Não.**" in local and "regra de entrada" in local


def test_both_controlled_options_face_the_same_filter():
    text = lesson(M13, "07")
    assert "Em A e em B, o projeto da pesquisa fica num perímetro de serviço **sem regra de entrada**" in question(text)
    assert "nada foi testado" in question(text)
    key = answer(text)
    assert "A e B passam **sob condição**" in key and "**Teste do filtro, com um leitor autorizado:**" in key
    trial = part(key, "**Teste do filtro", r"\n")
    for channel in ("computador comum", "arquivo local", "biblioteca", "bucket", "internet", "colar", "sem a aprovação"):
        assert channel in trial, channel
    assert "A mesma lista vale para B" in trial and "as duas impedem a exportação pelos serviços" not in key
    letter, rows = scores(text)
    assert letter == "A" and [sum(r[0] * r[i] for r in rows) for i in (1, 2, 3)] == [19, 18, 14]


# ------------------------------------------------------------------ L-03
def rows_of(text):
    """Condição de cada categoria: nas tabelas, a segunda célula; no ADR, o que vem entre parênteses."""
    table = {}
    for category, condition in re.findall(r"^\| \**(Agir|Atender)\** \| ([^|]+) \| ", text, re.M):
        table.setdefault(category, condition)  # a primeira tabela é a do modelo; a das exceções vem depois
    return table or dict(re.findall(r"\*\*(Agir|Atender)\*\* \((.+?); (?:3|14) dias", text))


def decide(conditions, *, confirmed, kev, exposed, segmented):
    """Aplica só as linhas de exploração confirmada, lidas do texto de cada documento."""
    def covers(condition):
        head = re.split(r"; ou|, ou", condition)[0].lower()
        any_source = "exploração confirmada" in head
        return (kev or (confirmed and any_source)) and (("ativo exposto" in head) == exposed) and (("ativo interno" in head) == (not exposed))
    if covers(conditions["Agir"]):
        return "Agir"
    if covers(conditions["Atender"]):
        return "Atender" if segmented else "Agir"
    return "Acompanhar"


DOCUMENTS = {"M14-L05": None, "Caso E": CASE / "solution.md", "ADR-002": ADR, "ART-VMP": ARTIFACT}


@pytest.mark.parametrize("name", DOCUMENTS)
def test_confirmed_exploitation_outside_kev_is_never_routine(name):
    text = lesson(M14, "05") if name == "M14-L05" else DOCUMENTS[name].read_text(encoding="utf-8")
    conditions = rows_of(text[text.index("Meridiana Distribuidora"):] if name == "ART-VMP" else text)
    assert set(conditions) == {"Agir", "Atender"}
    assert decide(conditions, confirmed=True, kev=False, exposed=False, segmented=True) == "Atender"
    assert decide(conditions, confirmed=True, kev=False, exposed=True, segmented=True) == "Agir"
    assert decide(conditions, confirmed=True, kev=True, exposed=False, segmented=True) == "Atender"
    if name != "M14-L05":
        assert decide(conditions, confirmed=True, kev=False, exposed=False, segmented=False) == "Agir"
        assert re.search(r"onde ela falta, vale o prazo de \"?Agir", text)
    assert decide(conditions, confirmed=False, kev=False, exposed=False, segmented=True) == "Acompanhar"
    assert "aviso do fabricante, de um CERT ou inteligência própria" in text


def test_adr_residual_is_missing_intelligence_not_a_known_event():
    residual = part(ADR.read_text(encoding="utf-8"), "## Risco residual", r"\n## ")
    assert "de que ninguém avisou a Jatobá" in residual and "lacuna de inteligência" in residual


# ------------------------------------------------------------------ L-04
def test_external_key_does_not_meet_confidentiality_against_the_provider():
    text = lesson(M13, "02")
    assert "ou chave externa (Aula 04) — passaria a filtro" not in text
    table = part(text, "| Requisito | Chave do cliente no KMS do provedor |", r"\n\n")
    custody, _, secrecy = [[c.strip() for c in line.strip("|").split("|")] for line in table.splitlines()[2:]]
    assert custody[2] == "Atende" and secrecy[2].startswith("**Não atende:**")
    assert secrecy[3] == "Atende" and "premissas" in secrecy[4] and "atestação" in secrecy[4]
    cases = part(answer(text), "**Duas situações para conferir esse filtro:**", r"\n")
    assert "**não basta**" in cases and "**pode bastar**" in cases and "depois da atestação" in cases


# ------------------------------------------------------------------ L-05
def test_slsa_level_three_names_its_root_of_trust():
    text = lesson(M12, "07")
    level = next(line for line in text.splitlines() if line.startswith("| **Build L3"))
    assert "**Não** cobre o comprometimento da própria plataforma" in level and "inclusive por *insiders*" not in level
    assert "ou por *insider*." not in text
    assert "Nenhum nível trata o administrador da plataforma de build" in answer(text)


# ------------------------------------------------------------------ L-06
@pytest.mark.parametrize("number,properties", [
    ("04", ("Onde a credencial é aceita", "Uma cópia funciona em outro processo?", "De onde vem o lojista", "De onde vem o serviço chamador")),
    ("05", ("**Autenticação** de quem chama", "**Autorização** pela identidade de quem chama", "**Restrição de tráfego** na rede")),
], ids=["M12-L04", "M12-L05"])
def test_mechanisms_of_the_three_options_are_in_the_statement(number, properties):
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in question(lesson(M12, number)).splitlines() if line.strip().startswith("|")]
    table = {row[0]: row[1:] for row in rows}
    for name in properties:
        assert len(table[name]) == 3 and all(table[name]), name


def test_mechanisms_are_not_presumed_from_the_component_name():
    assert "`audience`, `scope` e `actor_token` são opcionais" in lesson(M12, "04")
    assert "Supor que instalar a malha já traz política" in lesson(M12, "05")


# ------------------------------------------------------------------ L-07
def test_system_lineage_does_not_prove_the_field():
    text = lesson(M13, "06")
    key = answer(text)
    assert "pela linhagem, no portal, no CRM, na ferramenta de marketing e na planilha do parceiro, além dos backups" not in key
    table = part(key, "| Lugar | O que o cenário mostra | Hipótese |", r"\n\n")
    places = [line.strip().strip("|").split("|")[0].strip() for line in table.splitlines()[2:]]
    assert places == ["Portal", "CRM", "Ferramenta de marketing", "Planilha do parceiro", "Data lake e arquivo de pesquisa", "Backups"]


def test_access_has_two_legal_modalities():
    key = answer(lesson(M13, "06"))
    assert "**de imediato** (art. 19, I)" in key and "em até 15 dias do requerimento (art. 19, II)" in key
    assert "acesso, até 15 dias, pelo art. 19" not in key


# ------------------------------------------------------------------ L-08
def test_asvs_requirements_are_complete_identifiers():
    text = lesson(M12, "02")
    table = part(answer(text), "| Requisito | Ameaça | Verificação | Critério de aceite |", r"\n\n")
    assert re.findall(r"`(v5\.0\.0-\d+\.\d+\.\d+)`", table) == ["v5.0.0-8.2.2", "v5.0.0-16.3.2"]
    assert all(len([c for c in line.strip().strip("|").split("|") if c.strip()]) == 4 for line in table.splitlines() if line.strip().startswith("|"))
    concept = part(text, "| Ameaça (modelo da aplicação) |", r"\n\n")
    assert len(re.findall(r"`v5\.0\.0-\d+\.\d+\.\d+`", concept)) == 4
    assert "(V8), contra" not in text and "(V16), contra" not in text
    # os mesmos identificadores do gabarito da AS-N4
    assert "`v5.0.0-8.2.2`" in KEY.read_text(encoding="utf-8") and "`v5.0.0-16.3.2`" in KEY.read_text(encoding="utf-8")
