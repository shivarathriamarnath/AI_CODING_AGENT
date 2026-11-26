
const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const chatMessages = document.getElementById("chat-messages");

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message) return;

    addMessage("You", message);
    messageInput.value = "";

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

        addMessage("AI", data.response);

        if (data.success && data.code) {
            addCode(data.code);
            addMessage("Saved file", data.file_path);
        }

    } catch (error) {
        addMessage("AI Error", error.message);
        console.error(error);
    }
});


function addMessage(sender, message) {
    const element = document.createElement("p");
    element.textContent = sender + ": " + message;
    chatMessages.appendChild(element);
}


function addCode(code) {
    const pre = document.createElement("pre");
    const codeElement = document.createElement("code");

    codeElement.textContent = code;

    pre.appendChild(codeElement);
    chatMessages.appendChild(pre);
}
