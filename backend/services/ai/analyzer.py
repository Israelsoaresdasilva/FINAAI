# services/AI/analyzer.py

import re

def detect_intent(text: str):
    text = text.lower()

    if "invest" in text:
        return "investimento"

    if "econom" in text:
        return "economia"

    if "gasto" in text or "gastei" in text:
        return "controle_gastos"

    return "desconhecido"


def extract_value(text: str):
    match = re.search(r'(\d+[.,]?\d*)', text)
    if match:
        return float(match.group(1).replace(",", "."))
    return None