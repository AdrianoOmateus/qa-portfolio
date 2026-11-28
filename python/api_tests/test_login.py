import pytest
from jsonschema import validate

import schemas


@pytest.mark.smoke
def test_login_valido_retorna_token_bearer(api, usuario_admin):
    resp = api.post("/login", json={"email": usuario_admin["email"], "password": usuario_admin["password"]})

    assert resp.status_code == 200
    validate(resp.json(), schemas.LOGIN_OK)


@pytest.mark.parametrize(
    "email, senha",
    [("nao.existe@teste.com", "Senha@123"), (None, "senha-errada")],
    ids=["usuario-inexistente", "senha-errada"],
)
def test_login_invalido_retorna_401(api, usuario_admin, email, senha):
    resp = api.post("/login", json={"email": email or usuario_admin["email"], "password": senha})

    assert resp.status_code == 401
    assert resp.json()["message"] == "Email e/ou senha inválidos"


def test_login_sem_email_retorna_400(api):
    resp = api.post("/login", json={"password": "Senha@123"})

    assert resp.status_code == 400
    assert resp.json()["email"] == "email é obrigatório"
