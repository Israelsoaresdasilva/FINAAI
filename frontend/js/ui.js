// js/ui.js

export function addMessage(container, content, isUser = false) {
    const div = document.createElement("div");
    div.textContent = content;
    div.className = isUser ? "user-message" : "bot-message";
    container.appendChild(div);
}