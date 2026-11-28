import time

import pytest
from jsonschema import validate

import schemas

SLA_MS = 1500  # tempo máximo aceitável para a listagem


@pytest.mark.smoke
def test_listar_produtos_contrato_e_tempo_de_resposta(api):
    inicio = time.perf_counter()
    resp = api.get("/produtos")
    duracao_ms = (time.perf_counter() - inicio) * 1000

    assert resp.status_code == 200
    validate(resp.json(), schemas.LISTA_PRODUTOS)
    assert duracao_ms < SLA_MS, f"listagem levou {duracao_ms:.0f} ms (SLA {SLA_MS} ms)"


def test_nao_deve_cadastrar_produto_sem_token(api):
    resp = api.post("/produtos", json={"nome": "Sem token", "preco": 10, "descricao": "x", "quantidade": 1})

    assert resp.status_code == 401
    assert "Token de acesso ausente" in resp.json()["message"]


@pytest.mark.parametrize(
    "preco, status_esperado",
    [(0, 400), (1, 201), (2, 201)],
    ids=["abaixo-do-limite", "limite-minimo", "acima-do-limite"],
)
def test_valor_limite_do_preco(api, token_admin, preco, status_esperado):
    """Análise de valor limite: o preço mínimo aceito é 1."""
    dados = {"nome": f"Limite {preco} {time.time_ns()}", "preco": preco, "descricao": "valor limite", "quantidade": 1}

    resp = api.post("/produtos", json=dados, token=token_admin)

    assert resp.status_code == status_esperado, resp.text
    if resp.status_code == 201:
        api.delete(f"/produtos/{resp.json()['_id']}", token=token_admin)
    else:
        assert resp.json()["preco"] == "preco deve ser um número positivo"


def test_fluxo_completo_cadastrar_consultar_excluir(api, token_admin, produto):
    consulta = api.get(f"/produtos/{produto['_id']}")
    assert consulta.status_code == 200
    validate(consulta.json(), schemas.PRODUTO)
    assert consulta.json()["preco"] == produto["preco"]

    exclusao = api.delete(f"/produtos/{produto['_id']}", token=token_admin)
    assert exclusao.status_code == 200
    assert exclusao.json()["message"] == "Registro excluído com sucesso"

    assert api.get(f"/produtos/{produto['_id']}").status_code == 400
