import models
from security import get_password_hash


def _criar_usuario_e_logar(client, db, username: str, role: str, must_change_password: bool = False):
    usuario = models.Usuario(
        username=username,
        password_hash=get_password_hash("senha123"),
        role=role,
        must_change_password=must_change_password,
    )
    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    resp = client.post("/token", data={"username": username, "password": "senha123"})
    assert resp.status_code == 200
    dados = resp.json()
    headers = {"Authorization": f"Bearer {dados['access_token']}"}
    return usuario, dados, headers


def _extrair_payload_erro(resp):
    body = resp.json()
    if isinstance(body.get("detail"), dict):
        return body["detail"]
    return body


def test_usuario_com_troca_pendente_bloqueado_na_api(client, db):
    _, _, headers = _criar_usuario_e_logar(
        client, db, "admin_pendente", "admin", must_change_password=True
    )

    for rota in ("/alunos", "/turmas", "/users"):
        resp = client.get(rota, headers=headers)
        assert resp.status_code == 403, f"Esperado 403 em {rota}, obtido {resp.status_code}"
        payload = _extrair_payload_erro(resp)
        assert payload.get("codigo") == "SENHA_TROCA_OBRIGATORIA"
        assert payload.get("detail") == "Troque sua senha para continuar."


def test_usuario_com_troca_pendente_pode_trocar_senha_e_ver_me(client, db):
    _, tokens, headers = _criar_usuario_e_logar(
        client, db, "prof_pendente", "professor", must_change_password=True
    )

    # GET /users/me continua liberado
    resp_me = client.get("/users/me", headers=headers)
    assert resp_me.status_code == 200
    assert resp_me.json()["username"] == "prof_pendente"
    assert resp_me.json()["must_change_password"] is True

    # POST /refresh continua liberado
    resp_refresh = client.post("/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert resp_refresh.status_code == 200
    novo_headers = {"Authorization": f"Bearer {resp_refresh.json()['access_token']}"}

    # Ainda bloqueado antes de trocar a senha
    resp_bloqueado = client.get("/alunos", headers=novo_headers)
    assert resp_bloqueado.status_code == 403

    # POST /change-password continua liberado e desbloqueia a conta
    resp_troca = client.post(
        "/change-password",
        json={
            "old_password": "senha123",
            "new_password": "novasenha123",
            "confirm_password": "novasenha123",
        },
        headers=novo_headers,
    )
    assert resp_troca.status_code == 200

    resp_me_pos = client.get("/users/me", headers=novo_headers)
    assert resp_me_pos.status_code == 200
    assert resp_me_pos.json()["must_change_password"] is False

    # Agora a API esta liberada
    resp_alunos = client.get("/alunos", headers=novo_headers)
    assert resp_alunos.status_code == 200


def test_gestao_de_usuarios_exclusiva_do_admin(client, db):
    """Listar, criar, alterar perfil e excluir usuários: só o administrador."""
    _, _, headers_coord = _criar_usuario_e_logar(client, db, "coord_bloq", "coordenador")
    _, _, headers_prof = _criar_usuario_e_logar(client, db, "prof_bloq", "professor")
    alvo, _, _ = _criar_usuario_e_logar(client, db, "alvo_bloq", "professor")

    for headers in (headers_coord, headers_prof):
        assert client.get("/users", headers=headers).status_code == 403
        assert (
            client.post(
                "/register",
                json={"username": "novo_bloq", "password": "password123", "role": "professor"},
                headers=headers,
            ).status_code
            == 403
        )
        assert (
            client.put(
                "/users/alvo_bloq/role", json={"role": "coordenador"}, headers=headers
            ).status_code
            == 403
        )
        assert client.delete(f"/users/{alvo.id_usuario}", headers=headers).status_code == 403

    assert db.query(models.Usuario).filter(models.Usuario.username == "novo_bloq").first() is None
    db.refresh(alvo)
    assert alvo.role == "professor"


def test_admin_gerencia_todos_os_perfis(client, db):
    _, _, headers_admin = _criar_usuario_e_logar(client, db, "admin_gestor", "admin")

    resp_lista = client.get("/users", headers=headers_admin)
    assert resp_lista.status_code == 200
    assert "admin_gestor" in {u["username"] for u in resp_lista.json()}

    for role in ("admin", "coordenador", "professor"):
        resp = client.post(
            "/register",
            json={"username": f"novo_{role}_admin", "password": "password123", "role": role},
            headers=headers_admin,
        )
        assert resp.status_code == 201
        assert resp.json()["role"] == role
        assert resp.json()["must_change_password"] is True

    resp_role = client.put(
        "/users/novo_professor_admin/role", json={"role": "coordenador"}, headers=headers_admin
    )
    assert resp_role.status_code == 200
    assert resp_role.json()["role"] == "coordenador"

    alvo = db.query(models.Usuario).filter(models.Usuario.username == "novo_coordenador_admin").first()
    assert client.delete(f"/users/{alvo.id_usuario}", headers=headers_admin).status_code == 204


def test_perfil_assistente_nao_existe_mais(client, db):
    _, _, headers_admin = _criar_usuario_e_logar(client, db, "admin_sem_assist", "admin")
    alvo, _, _ = _criar_usuario_e_logar(client, db, "alvo_sem_assist", "professor")

    resp = client.post(
        "/register",
        json={"username": "novo_assist", "password": "password123", "role": "assistente"},
        headers=headers_admin,
    )
    assert resp.status_code == 422
    resp = client.put("/users/alvo_sem_assist/role", json={"role": "assistente"}, headers=headers_admin)
    assert resp.status_code == 422
    db.refresh(alvo)
    assert alvo.role == "professor"
