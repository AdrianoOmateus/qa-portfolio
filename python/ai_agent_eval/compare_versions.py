"""Compara duas versões do agente e gera um relatório Markdown.

Uso: python compare_versions.py v1 v2 > relatorio.md
O relatório mostra a nota por métrica e os casos que regrediram,
que é a informação que o time precisa para decidir se libera a versão.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

from agents import AGENTS
from evaluator import evaluate

CASES = json.loads((Path(__file__).parent / "eval_cases.json").read_text(encoding="utf-8"))


def run(version: str):
    agent = AGENTS[version]()
    por_metrica = defaultdict(lambda: [0, 0])
    por_caso = {}
    for caso in CASES:
        resposta = agent.answer(caso["pergunta"])
        resultado = evaluate(resposta, caso)
        for metrica, (ok, _) in resultado.items():
            por_metrica[metrica][0] += int(ok)
            por_metrica[metrica][1] += 1
        por_caso[caso["id"]] = (all(ok for ok, _ in resultado.values()), resposta, resultado)
    return por_metrica, por_caso


def main(base: str, candidata: str):
    m_base, c_base = run(base)
    m_cand, c_cand = run(candidata)

    total_base = sum(ok for ok, *_ in c_base.values())
    total_cand = sum(ok for ok, *_ in c_cand.values())
    print(f"# Avaliação do agente: {base} x {candidata}\n")
    print(f"Casos aprovados: **{base}: {total_base}/{len(CASES)}** | **{candidata}: {total_cand}/{len(CASES)}**\n")
    print("| Métrica | " + base + " | " + candidata + " |")
    print("|---|---|---|")
    for metrica in sorted(m_base):
        b, c = m_base[metrica], m_cand[metrica]
        print(f"| {metrica} | {b[0]}/{b[1]} | {c[0]}/{c[1]} |")

    regressoes = [cid for cid in c_base if c_base[cid][0] and not c_cand[cid][0]]
    print(f"\n## Regressões ({len(regressoes)})\n")
    for cid in regressoes:
        caso = next(c for c in CASES if c["id"] == cid)
        _, resposta, resultado = c_cand[cid]
        motivos = "; ".join(f"{m}: {mot}" for m, (ok, mot) in resultado.items() if not ok)
        print(f"- **{cid}** ({caso['categoria']}) - pergunta: _{caso['pergunta']}_  ")
        print(f"  resposta da {candidata}: _{resposta}_  ")
        print(f"  motivo: {motivos}")

    decisao = "APROVADA" if not regressoes and total_cand == len(CASES) else "REPROVADA"
    print(f"\n**Decisão de release da {candidata}: {decisao}**")


if __name__ == "__main__":
    args = sys.argv[1:] or ["v1", "v2"]
    main(args[0], args[1])
