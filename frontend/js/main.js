// js/main.js

import { handleUserMessage } from "./chat.js";
import { addMessage } from "./ui.js";

const form = document.getElementById("chat-form");
const input = document.getElementById("user-input");
const messages = document.getElementById("messages");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const text = input.value.trim();
    if (!text) return;

    addMessage(messages, text, true);
    input.value = "";

    const response = await handleUserMessage(text);
    addMessage(messages, response);
});