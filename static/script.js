function sendMessage() {

    let userInput = document.getElementById("user-input");

    let message = userInput.value;

    if (message.trim() === "") {
        return;
    }

    let chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `
        <div class="user-message">
            <b>You:</b> ${message}
        </div>
    `;

    fetch("/get", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: `msg=${message}`
    })
    .then(response => response.text())
    .then(data => {

        chatBox.innerHTML += `
            <div class="bot-message">
                <b>Bot:</b> ${data}
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;
    });

    userInput.value = "";
}