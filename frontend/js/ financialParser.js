// js/financialParser.js

export function parseFinancialInput(text) {
    const pattern = /gastei\s+(\d+(?:[.,]\d{2})?)\s+em\s+(\w+)/i;

    const match = text.match(pattern);

    if (!match) return null;

    return {
        amount: parseFloat(match[1].replace(",", ".")),
        category: match[2].toLowerCase()
    };
}