// js/api.js

const BASE_URL = "http://127.0.0.1:8000";

export async function sendMessage(message) {
    try {
        const response = await fetch(`${BASE_URL}/chat`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        if (!response.ok) {
            throw new Error("Erro na API");
        }

        return await response.json();

    } catch (error) {
        console.error("Erro API:", error);
        return { response: "❌ Erro ao conectar com servidor." };
    }
}