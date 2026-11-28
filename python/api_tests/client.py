"""Cliente HTTP fino para a API ServeRest.

Centraliza URL base, timeout e cabeçalhos, para que os testes fiquem
focados no comportamento esperado e não em detalhes de requisição.
"""
import os

import requests

BASE_URL = os.getenv("SERVEREST_URL", "http://localhost:3000")
TIMEOUT = 15


class ServeRestClient:
    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path, **kw):
        return self.session.get(self._url(path), timeout=TIMEOUT, **kw)

    def post(self, path, json=None, token=None, **kw):
        headers = {"Authorization": token} if token else {}
        return self.session.post(self._url(path), json=json, headers=headers, timeout=TIMEOUT, **kw)

    def delete(self, path, token=None, **kw):
        headers = {"Authorization": token} if token else {}
        return self.session.delete(self._url(path), headers=headers, timeout=TIMEOUT, **kw)

    def login(self, email: str, password: str) -> str:
        resp = self.post("/login", json={"email": email, "password": password})
        resp.raise_for_status()
        return resp.json()["authorization"]
