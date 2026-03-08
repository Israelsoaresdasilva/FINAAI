from .analyzer import detect_intent, extract_value

def generate_response(text: str):

    intent = detect_intent(text)
    value = extract_value(text)

    if intent == "investimento":
        if value:
            return f"💰 Ótima decisão! Investir R${value:.2f} pode gerar bons retornos no longo prazo."
        return "💰 Quanto você pretende investir?"

    if intent == "economia":
        return "📉 Posso te ajudar a criar um plano de economia. Quer definir uma meta mensal?"

    if intent == "controle_gastos":
        if value:
            return f"📊 Entendi. Você gastou R${value:.2f}. Quer que eu registre isso?"
        return "📊 Quanto foi o valor do gasto?"

    return "🤖 Ainda estou aprendendo. Pode me explicar melhor?"