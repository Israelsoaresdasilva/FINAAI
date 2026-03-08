// js/chat.js

import { sendMessage } from "./api.js";

export async function handleUserMessage(message) {
    const data = await sendMessage(message);
    return data.response;
}