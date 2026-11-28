"""Fixtures compartilhadas: cliente, massa de dados e limpeza automática.

Cada teste recebe dados únicos (uuid) e tudo o que é criado é removido no
teardown, para que a suíte possa rodar em paralelo e quantas vezes for preciso.
"""
import uuid

import pytest

from client import ServeRestClient


@pytest.fixture(scope="session")
def api():
    return ServeRestClient()


def _novo_usuario(admin: bool = True) -> dict:
    sufixo = uuid.uuid4().hex[:10]
    return {
        "nome": f"QA Automação {sufixo}",
        "email": f"qa.{sufixo}@teste.com",
        "password": "Senha@123",
        "administrador": "true" if admin else "false",
    }


@pytest.fixture
def dados_usuario():
    return _novo_usuario()


@pytest.fixture
def usuario_admin(api):
    """Cria um administrador para o teste e o exclui ao final."""
    dados = _novo_usuario(admin=True)
    resp = api.post("/usuarios", json=dados)
    assert resp.status_code == 201, resp.text
    dados["_id"] = resp.json()["_id"]
    yield dados
    api.delete(f"/usuarios/{dados['_id']}")


@pytest.fixture
def token_admin(api, usuario_admin):
    return api.login(usuario_admin["email"], usuario_admin["password"])


@pytest.fixture
def produto(api, token_admin):
    """Cria um produto válido e garante a exclusão no teardown."""
    dados = {
        "nome": f"Produto QA {uuid.uuid4().hex[:8]}",
        "preco": 150,
        "descricao": "Produto criado pela suíte pytest",
        "quantidade": 10,
    }
    resp = api.post("/produtos", json=dados, token=token_admin)
    assert resp.status_code == 201, resp.text
    dados["_id"] = resp.json()["_id"]
    yield dados
    api.delete(f"/produtos/{dados['_id']}", token=token_admin)
