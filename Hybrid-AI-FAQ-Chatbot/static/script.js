const chatBox = document.getElementById("chat-box");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const clearBtn = document.getElementById("clear-chat");
const suggestions = document.querySelectorAll(".suggestion-btn");

let isProcessing = false;

// Automatically scroll to the latest message
function scrollToBottom() {
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Display messages
function addMessage(message, sender) {
    const messageDiv = document.createElement("div");

    messageDiv.classList.add(
        "message",
        `${sender}-message`
    );

    if (sender === "bot") {
        const avatar = document.createElement("span");
        avatar.className = "avatar";
        avatar.textContent = "🤖";
        messageDiv.appendChild(avatar);
    }

    const content = document.createElement("div");
    content.className = "message-content";
    content.textContent = message;

    messageDiv.appendChild(content);
    chatBox.appendChild(messageDiv);

    scrollToBottom();
}

// Show typing animation
function showTyping() {
    const typingDiv = document.createElement("div");

    typingDiv.id = "typing";
    typingDiv.className = "message bot-message";

    typingDiv.innerHTML = `
        <span class="avatar">🤖</span>
        <div class="message-content">
            <div class="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    chatBox.appendChild(typingDiv);
    scrollToBottom();
}

// Remove typing animation
function hideTyping() {
    const typing = document.getElementById("typing");

    if (typing) {
        typing.remove();
    }
}

// Send message to Flask backend
async function sendMessage(message) {
    message = message.trim();

    if (!message || isProcessing) return;

    isProcessing = true;
    sendBtn.disabled = true;
    clearBtn.disabled = true;

    addMessage(message, "user");

    userInput.value = "";

    showTyping();

    try {
        const response = await fetch("/chat", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();

        hideTyping();

        addMessage(data.response, "bot");

    } catch (error) {
        hideTyping();

        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );

        console.error(error);

    } finally {
        isProcessing = false;
        sendBtn.disabled = false;
        clearBtn.disabled = false;
        userInput.focus();
    }
}

// Send message using form
chatForm.addEventListener("submit", function (event) {
    event.preventDefault();
    sendMessage(userInput.value);
});

// Suggested questions
suggestions.forEach(function (button) {
    button.addEventListener("click", function () {
        sendMessage(button.textContent);
    });
});

// Clear conversation
clearBtn.addEventListener("click", function () {
    if (isProcessing) return;

    chatBox.innerHTML = "";

    const dateLabel = document.createElement("div");
    dateLabel.className = "date-label";
    dateLabel.textContent = "Today";

    chatBox.appendChild(dateLabel);

    addMessage(
        "Hello! 👋 I'm your AI FAQ Assistant. How can I help you today?",
        "bot"
    );

    userInput.focus();
});

// Focus on message input
userInput.focus();