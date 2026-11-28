import pytest
from jsonschema import validate

import schemas


@pytest.mark.smoke
def test_listar_usuarios_respeita_contrato(api):
    resp = api.get("/usuarios")

    assert resp.status_code == 200
    validate(resp.json(), schemas.LISTA_USUARIOS)


def test_cadastrar_usuario_e_consultar_por_id(api, dados_usuario):
    resp = api.post("/usuarios", json=dados_usuario)
    assert resp.status_code == 201
    validate(resp.json(), schemas.CADASTRO_OK)
    user_id = resp.json()["_id"]

    try:
        consulta = api.get(f"/usuarios/{user_id}")
        assert consulta.status_code == 200
        validate(consulta.json(), schemas.USUARIO)
        assert consulta.json()["email"] == dados_usuario["email"]
    finally:
        api.delete(f"/usuarios/{user_id}")


def test_nao_deve_cadastrar_email_duplicado(api, usuario_admin):
    duplicado = {**usuario_admin, "nome": "Outro nome"}
    duplicado.pop("_id")

    resp = api.post("/usuarios", json=duplicado)

    assert resp.status_code == 400
    assert resp.json()["message"] == "Este email já está sendo usado"


@pytest.mark.parametrize(
    "campo, valor, mensagem_esperada",
    [
        ("email", "email-invalido", "email deve ser um email válido"),
        ("email", "", "email não pode ficar em branco"),
        ("nome", "", "nome não pode ficar em branco"),
        ("password", "", "password não pode ficar em branco"),
        ("administrador", "sim", "administrador deve ser 'true' ou 'false'"),
    ],
    ids=["email-formato", "email-vazio", "nome-vazio", "senha-vazia", "admin-invalido"],
)
def test_validacoes_de_campos_obrigatorios(api, dados_usuario, campo, valor, mensagem_esperada):
    dados_usuario[campo] = valor

    resp = api.post("/usuarios", json=dados_usuario)

    assert resp.status_code == 400
    assert resp.json()[campo] == mensagem_esperada
