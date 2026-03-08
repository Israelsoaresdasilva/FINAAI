#logica da IA financeira 
def analyze_user_input(text: str):
    text = text.lower()

    if "economizar" in text or "guardar" in text:
        return {"intent": "save_money"}

    elif "investir" in text:
        return {"intent": "invest"}

    elif "renda extra" in text or "ganhar dinheiro" in text:
        return {"intent": "extra_income"}

    else:
        return {"intent": "unknown"}