from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def test_conftest_nao_usa_banco_fixo_na_raiz():
    fonte = (RAIZ / "tests" / "escolinha" / "conftest.py").read_text()
    assert "test.db" not in fonte
    assert "tmp_path_factory" in fonte


def test_nenhum_banco_de_teste_na_raiz():
    assert not (RAIZ / "test.db").exists()
    assert not (RAIZ / "test-task2.db").exists()

