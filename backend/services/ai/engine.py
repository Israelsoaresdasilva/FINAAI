# services/ai/engine.py

from .analyzer import analyze_user_input


def process_message(text: str) -> str:
    intent = analyze_user_input(text)

    if intent == "investimento":
        return "Vou te ajudar com investimentos 📈"

    if intent == "economia":
        return "Vamos melhorar sua economia 💰"

    if intent == "controle_gastos":
        return "Vamos organizar seus gastos 📊"

    return "Não entendi. Pode explicar melhor?"