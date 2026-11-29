"""Migração 20261129_0100: remove o perfil assistente."""

from __future__ import annotations

from io import StringIO

from alembic import command
import pytest
from sqlalchemy import create_engine, text

from tests.migracoes.test_schema_migrations import alembic_config

ANTERIOR = "20261015_0400"
ALVO = "20261129_0100"


def _banco_na_revisao_anterior(tmp_path):
    url = f"sqlite:///{tmp_path / 'assistente.sqlite'}"
    command.upgrade(alembic_config(url), ANTERIOR)
    return url, create_engine(url)


def _inserir_usuario(conexao, username, role):
    conexao.execute(
        text(
            "INSERT INTO usuarios (username, password_hash, role, must_change_password) "
            "VALUES (:u, 'hash', :r, 0)"
        ),
        {"u": username, "r": role},
    )
    return conexao.execute(
        text("SELECT id_usuario FROM usuarios WHERE username = :u"), {"u": username}
    ).scalar_one()


def test_upgrade_exclui_assistentes_e_limpa_referencias(tmp_path):
    url, engine = _banco_na_revisao_anterior(tmp_path)
    with engine.begin() as conexao:
        id_assist = _inserir_usuario(conexao, "assist", "assistente")
        id_prof = _inserir_usuario(conexao, "prof", "professor")
        for id_usuario, token in ((id_assist, "tok-assist"), (id_prof, "tok-prof")):
            conexao.execute(
                text(
                    "INSERT INTO refresh_tokens (id_usuario, token, expires_at, revoked) "
                    "VALUES (:i, :t, '2099-01-01 00:00:00', 0)"
                ),
                {"i": id_usuario, "t": token},
            )
        conexao.execute(
            text(
                "INSERT INTO auditoria_competicao "
                "(entidade, id_entidade, acao, id_usuario_responsavel, responsavel_nome) "
                "VALUES ('partida', 1, 'teste', :i, 'assist')"
            ),
            {"i": id_assist},
        )

    command.upgrade(alembic_config(url), ALVO)

    with engine.connect() as conexao:
        assert conexao.execute(text("SELECT username FROM usuarios")).scalars().all() == ["prof"]
        assert conexao.execute(text("SELECT token FROM refresh_tokens")).scalars().all() == ["tok-prof"]
        assert conexao.execute(
            text("SELECT id_usuario_responsavel FROM auditoria_competicao")
        ).scalars().all() == [None]


def test_upgrade_aborta_se_assistente_vinculado_a_professor(tmp_path):
    url, engine = _banco_na_revisao_anterior(tmp_path)
    with engine.begin() as conexao:
        id_assist = _inserir_usuario(conexao, "assist_docente", "assistente")
        conexao.execute(
            text(
                "INSERT INTO professores (nome, cpf, contato, id_usuario) "
                "VALUES ('Fulano', '000.000.000-00', '0000', :i)"
            ),
            {"i": id_assist},
        )

    with pytest.raises(RuntimeError, match="assist_docente"):
        command.upgrade(alembic_config(url), ALVO)

    with engine.connect() as conexao:
        assert conexao.execute(text("SELECT count(*) FROM usuarios")).scalar_one() == 1


def test_mysql_offline_reduz_enum_de_role():
    saida = StringIO()
    config = alembic_config("mysql+pymysql://user:password@localhost/gerencia", saida)

    command.upgrade(config, f"{ANTERIOR}:{ALVO}", sql=True)

    ddl = saida.getvalue().lower()
    assert "delete from usuarios where role = 'assistente'" in ddl
    assert "enum('admin','coordenador','professor')" in ddl
