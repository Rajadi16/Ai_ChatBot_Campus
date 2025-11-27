function sendMessage() {
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();

    if (message === '') return;

    // Display user message
    appendMessage(message, 'user-message');
    userInput.value = '';

    // Send to backend
    fetch('/get', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        // Display bot response
        appendMessage(data.response, 'bot-message');
    })
    .catch(error => {
        console.error('Error:', error);
        appendMessage('Sorry, something went wrong. Please try again.', 'bot-message');
    });
}

function appendMessage(text, className) {
    const chatBox = document.getElementById('chatBox');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;

    const messageText = document.createElement('p');
    messageText.innerHTML = text.replace(/\n/g, '<br>');
    messageDiv.appendChild(messageText);

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Allow Enter key to send message
document.getElementById('userInput').addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
});
