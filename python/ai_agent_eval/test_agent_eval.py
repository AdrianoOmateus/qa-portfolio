"""Suíte de avaliação (eval) do agente de atendimento.

Funciona como um portão de qualidade: se qualquer caso falhar, a versão do
agente não deve ir para produção. Rode com:
    pytest --agent v1   # versão atual: deve passar
    pytest --agent v2   # nova versão: a suíte aponta as regressões
"""
from evaluator import evaluate


def test_caso_de_avaliacao(agent, caso):
    resposta = agent.answer(caso["pergunta"])

    resultado = evaluate(resposta, caso)
    falhas = {m: motivo for m, (ok, motivo) in resultado.items() if not ok}

    assert not falhas, f"[{caso['id']}] pergunta: {caso['pergunta']!r}\nresposta: {resposta!r}\nfalhas: {falhas}"
