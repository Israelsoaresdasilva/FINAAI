# services/AI/recommender.py

def recommend(intent: str):

    responses = {
        "investimento": "Sugiro começar com renda fixa ou Tesouro Direto.",
        "economia": "Crie uma reserva de emergência equivalente a 6 meses.",
        "controle_gastos": "Registre seus gastos diários.",
        "desconhecido": "Pode reformular sua pergunta?"
    }

    return responses.get(intent)