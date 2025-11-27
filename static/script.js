function sendMessage() {
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();

    if (message === '') return;

    // Display user message
    appendMessage(message, 'user-message');
    userInput.value = '';

    // Show typing indicator
    showTyping();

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
        // Hide typing indicator
        hideTyping();
        // Display bot response
        appendMessage(data.response, 'bot-message');
    })
    .catch(error => {
        hideTyping();
        console.error('Error:', error);
        appendMessage('Sorry, something went wrong. Please try again.', 'bot-message');
    });
}

function appendMessage(text, className) {
    const chatBox = document.getElementById('chatBox');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;

    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    messageContent.innerHTML = text.replace(/\n/g, '<br>');

    messageDiv.appendChild(messageContent);
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function showTyping() {
    const indicator = document.getElementById('typingIndicator');
    indicator.style.display = 'flex';
    const chatBox = document.getElementById('chatBox');
    chatBox.scrollTop = chatBox.scrollHeight;
}

function hideTyping() {
    const indicator = document.getElementById('typingIndicator');
    indicator.style.display = 'none';
}

function clearChat() {
    const chatBox = document.getElementById('chatBox');
    chatBox.innerHTML = `
        <div class="message bot-message">
            <div class="message-content">
                <p><strong>👋 Welcome to College Helpdesk!</strong></p>
                <p>I'm your AI college assistant. I can help you with:</p>
                <div class="features-grid">
                    <div class="feature-item">📝 Admission Process</div>
                    <div class="feature-item">📅 Exam Schedules</div>
                    <div class="feature-item">📚 Course Information</div>
                    <div class="feature-item">💰 Fee Structure</div>
                    <div class="feature-item">🎓 Scholarships</div>
                    <div class="feature-item">📞 Contact Details</div>
                </div>
                <p class="help-text">Try: "How to apply?", "When are exams?", or "Tell me about CSE course" 😊</p>
            </div>
        </div>
    `;
}

function quickQuery(query) {
    document.getElementById('userInput').value = query;
    sendMessage();
}

// Allow Enter key to send message
document.getElementById('userInput').addEventListener('keypress', function(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
});

// Auto-focus input on page load
window.addEventListener('load', () => {
    document.getElementById('userInput').focus();
});
