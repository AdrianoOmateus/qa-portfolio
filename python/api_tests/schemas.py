"""Contratos (JSON Schema) das respostas da API.

Validar o contrato pega quebras que um assert de status code não pega:
campo renomeado, tipo trocado, campo obrigatório que sumiu.
"""

USUARIO = {
    "type": "object",
    "required": ["nome", "email", "password", "administrador", "_id"],
    "properties": {
        "nome": {"type": "string"},
        "email": {"type": "string", "format": "email"},
        "password": {"type": "string"},
        "administrador": {"type": "string", "enum": ["true", "false"]},
        "_id": {"type": "string", "minLength": 1},
    },
}

LISTA_USUARIOS = {
    "type": "object",
    "required": ["quantidade", "usuarios"],
    "properties": {
        "quantidade": {"type": "integer", "minimum": 0},
        "usuarios": {"type": "array", "items": USUARIO},
    },
}

PRODUTO = {
    "type": "object",
    "required": ["nome", "preco", "descricao", "quantidade", "_id"],
    "properties": {
        "nome": {"type": "string"},
        "preco": {"type": "integer", "minimum": 1},
        "descricao": {"type": "string"},
        "quantidade": {"type": "integer", "minimum": 0},
        "_id": {"type": "string"},
    },
}

LISTA_PRODUTOS = {
    "type": "object",
    "required": ["quantidade", "produtos"],
    "properties": {
        "quantidade": {"type": "integer"},
        "produtos": {"type": "array", "items": PRODUTO},
    },
}

LOGIN_OK = {
    "type": "object",
    "required": ["message", "authorization"],
    "properties": {
        "message": {"const": "Login realizado com sucesso"},
        "authorization": {"type": "string", "pattern": "^Bearer .+"},
    },
}

CADASTRO_OK = {
    "type": "object",
    "required": ["message", "_id"],
    "properties": {
        "message": {"const": "Cadastro realizado com sucesso"},
        "_id": {"type": "string", "minLength": 1},
    },
}
