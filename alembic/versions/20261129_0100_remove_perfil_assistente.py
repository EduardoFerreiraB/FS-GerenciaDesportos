"""remove o perfil assistente

Exclui os usuarios com role 'assistente' e reduz o enum de role para
admin/coordenador/professor. Antes da exclusao, limpa explicitamente as
referencias (o SQLite pode estar com foreign_keys desligado): apaga os
refresh tokens e anula o responsavel nas tabelas de auditoria esportiva.
Se algum assistente estiver vinculado a um professor, a migracao aborta.

Revision ID: 20261129_0100
Revises: 20261015_0400
Create Date: 2026-11-29 16:00:00
"""

from typing import Sequence, Union

from alembic import context, op
import sqlalchemy as sa

revision: str = "20261129_0100"
down_revision: Union[str, Sequence[str], None] = "20261015_0400"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

ROLES_ANTIGOS = ("admin", "coordenador", "professor", "assistente")
ROLES_NOVOS = ("admin", "coordenador", "professor")

ASSISTENTES = "SELECT id_usuario FROM usuarios WHERE role = 'assistente'"

REFERENCIAS_AUDITORIA = (
    ("suspensoes_competicao", "id_usuario_responsavel"),
    ("cumprimentos_suspensao", "id_usuario_responsavel"),
    ("decisoes_classificacao", "id_usuario_responsavel"),
    ("auditoria_competicao", "id_usuario_responsavel"),
    ("ocorrencias_partida", "id_usuario_autor"),
)


def _alterar_enum(de: tuple, para: tuple) -> None:
    with op.batch_alter_table("usuarios") as batch_op:
        batch_op.alter_column(
            "role",
            existing_type=sa.Enum(*de),
            type_=sa.Enum(*para),
            existing_nullable=False,
            nullable=False,
        )


def upgrade() -> None:
    if not context.is_offline_mode():
        vinculados = op.get_bind().execute(
            sa.text(
                "SELECT u.username FROM usuarios u "
                "JOIN professores p ON p.id_usuario = u.id_usuario "
                "WHERE u.role = 'assistente'"
            )
        ).scalars().all()
        if vinculados:
            raise RuntimeError(
                "Migração abortada: usuários com perfil assistente vinculados a "
                f"professores ({', '.join(vinculados)}). Desvincule ou altere o "
                "perfil desses usuários antes de aplicar a migração."
            )

    op.execute(f"DELETE FROM refresh_tokens WHERE id_usuario IN ({ASSISTENTES})")
    for tabela, coluna in REFERENCIAS_AUDITORIA:
        op.execute(f"UPDATE {tabela} SET {coluna} = NULL WHERE {coluna} IN ({ASSISTENTES})")
    op.execute("DELETE FROM usuarios WHERE role = 'assistente'")

    _alterar_enum(ROLES_ANTIGOS, ROLES_NOVOS)


def downgrade() -> None:
    # Os usuarios excluidos nao voltam; so o valor do enum e restaurado.
    _alterar_enum(ROLES_NOVOS, ROLES_ANTIGOS)
