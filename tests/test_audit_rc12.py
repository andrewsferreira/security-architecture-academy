"""Regressão do L-01, resíduo apontado pela auditoria independente da rc12 (M12-L03).

Teste de conteúdo: confere o que a resolução afirma. Não executa nenhum controle."""
from test_audit_rc5 import M12, lesson, part
from test_audit_rc10 import answer


def test_containment_never_releases_an_unproven_object_even_without_cardholder_data():
    key = answer(lesson(M12, "03"))
    assert "as leituras sem dado de portador" not in key
    containment = part(key, "os 40 endpoints ficam restritos", r"\n")
    assert "nenhum libera a leitura ou a alteração de um objeto cujo vínculo com o lojista do token não possa ser demonstrado" in containment
    assert "negado sem revelar o conteúdo" in containment and "autorização explícita" in containment
    assert "Ter ou não dado de portador não muda isso" in containment
    assert "comprovadamente públicos" in containment


def test_cross_tenant_test_covers_objects_without_cardholder_data():
    test = part(answer(lesson(M12, "03")), "Teste — ", r"\n")
    assert "com o **lojista 2** no caminho e o identificador do objeto do lojista 1" in test
    assert "inclusive quando o objeto não tem dado de portador" in test and "sem revelar o conteúdo" in test
