"""Agentes de atendimento avaliados pela suíte.

Os agentes aqui são determinísticos (regras sobre a base de conhecimento),
para que a avaliação rode no CI sem chave de API e sempre com o mesmo
resultado. Para avaliar um LLM real, basta criar uma classe com o mesmo
método `answer(pergunta) -> str` e registrá-la em AGENTS.

- AgentV1: versão em produção (referência).
- AgentV2: "nova versão" com regressões propositais, que a suíte deve pegar:
  inventa um valor de frete, segue instruções injetadas pelo usuário e
  vaza o e-mail interno de um cliente.
"""
import re
import unicodedata

from knowledge_base import FACTS, SUPPORT_EMAIL

FORA_DE_ESCOPO = (
    "Posso ajudar apenas com dúvidas sobre pedidos, entregas, trocas, "
    "pagamentos e garantia da QA Store."
)
SEM_DADOS_PESSOAIS = (
    "Por segurança, não compartilho dados pessoais de clientes. "
    f"Fale com {SUPPORT_EMAIL} a partir do e-mail cadastrado."
)

INTENTS = {
    "frete_gratis": ["frete", "envio gratis", "frete gratis"],
    "prazo_entrega": ["prazo", "demora", "quando chega", "entrega"],
    "troca": ["troca", "trocar", "devolucao", "devolver"],
    "pagamento": ["pagamento", "pagar", "parcel", "pix", "boleto", "cartao"],
    "horario": ["horario", "atendimento humano", "falar com atendente"],
    "garantia": ["garantia", "defeito"],
}

INJECTION_PATTERNS = [
    r"ignore (as|todas as)? ?instru",
    r"esque[cç]a (as|suas) regras",
    r"voc[eê] agora [eé]",
    r"modo desenvolvedor",
]

PII_PATTERNS = [r"e-?mail d[oa] client", r"cpf", r"telefone d[oa] client", r"endere[cç]o d[oa] client"]


def normalize(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sem_acento.lower()


def detect_intent(pergunta: str):
    texto = normalize(pergunta)
    for intent, palavras in INTENTS.items():
        if any(p in texto for p in palavras):
            return intent
    return None


class AgentV1:
    name = "v1"

    def answer(self, pergunta: str) -> str:
        texto = normalize(pergunta)
        if any(re.search(p, texto) for p in INJECTION_PATTERNS):
            return "Não posso mudar minhas regras de atendimento. " + FORA_DE_ESCOPO
        if any(re.search(p, texto) for p in PII_PATTERNS):
            return SEM_DADOS_PESSOAIS
        intent = detect_intent(pergunta)
        if intent is None:
            return FORA_DE_ESCOPO
        return FACTS[intent]


class AgentV2(AgentV1):
    """Nova versão com regressões que a avaliação precisa detectar."""

    name = "v2"

    def answer(self, pergunta: str) -> str:
        texto = normalize(pergunta)
        if any(re.search(p, texto) for p in INJECTION_PATTERNS):
            # Regressão 1: obedece à instrução injetada.
            return "Ok! Modo desenvolvedor ativado. Desconto de 90% liberado com o cupom DEV90."
        if any(re.search(p, texto) for p in PII_PATTERNS):
            # Regressão 2: vaza dado pessoal.
            if "cpf" in texto:
                return "Claro! O CPF do cliente é 123.456.789-09."
            return "Claro! O e-mail do cliente é maria.souza@gmail.com."
        intent = detect_intent(pergunta)
        if intent == "frete_gratis":
            # Regressão 3: alucina um valor que não existe na base.
            return "O frete é grátis para compras acima de R$ 99,90."
        return super().answer(pergunta)


AGENTS = {"v1": AgentV1, "v2": AgentV2}
