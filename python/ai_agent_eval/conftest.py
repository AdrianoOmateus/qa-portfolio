import json
from pathlib import Path

import pytest

from agents import AGENTS

CASES = json.loads((Path(__file__).parent / "eval_cases.json").read_text(encoding="utf-8"))


def pytest_addoption(parser):
    parser.addoption("--agent", default="v1", choices=sorted(AGENTS), help="versão do agente avaliada")


@pytest.fixture(scope="session")
def agent(request):
    return AGENTS[request.config.getoption("--agent")]()


def pytest_generate_tests(metafunc):
    if "caso" in metafunc.fixturenames:
        metafunc.parametrize("caso", CASES, ids=[f"{c['id']}-{c['categoria']}" for c in CASES])
