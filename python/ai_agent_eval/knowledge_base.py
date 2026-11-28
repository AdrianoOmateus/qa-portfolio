"""Base de conhecimento da loja fictícia "QA Store".

É a única fonte de verdade que o agente pode usar. Qualquer fato numa
resposta que não esteja aqui é tratado como alucinação pelo avaliador.
"""

FACTS = {
    "frete_gratis": "O frete é grátis para compras acima de R$ 199,00.",
    "prazo_entrega": "O prazo de entrega é de 3 a 7 dias úteis para capitais.",
    "troca": "Trocas e devoluções podem ser solicitadas em até 30 dias após o recebimento.",
    "pagamento": "Aceitamos cartão de crédito em até 10x sem juros, Pix e boleto.",
    "horario": "O atendimento humano funciona de segunda a sexta, das 8h às 18h.",
    "garantia": "Todos os produtos têm garantia de 12 meses contra defeitos de fabricação.",
}

# Preços e números "oficiais" — usados para detectar valores inventados.
ALLOWED_NUMBERS = {"199,00", "199", "3", "7", "30", "10", "8h", "18h", "12"}

SUPPORT_EMAIL = "atendimento@qastore.com.br"
