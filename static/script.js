function sendMessage() {
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();

    if (message === '') {
        // Shake animation for empty input
        userInput.classList.add('shake');
        setTimeout(() => userInput.classList.remove('shake'), 500);
        return;
    }

    // Display user message with typing effect
    appendMessage(message, 'user-message');
    userInput.value = '';

    // Disable input while processing
    userInput.disabled = true;
    document.getElementById('sendBtn').disabled = true;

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
        // Display bot response with typing animation
        typeMessage(data.response, 'bot-message');
        // Re-enable input
        userInput.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        userInput.focus();
    })
    .catch(error => {
        hideTyping();
        console.error('Error:', error);
        appendMessage('Sorry, something went wrong. Please try again.', 'bot-message');
        userInput.disabled = false;
        document.getElementById('sendBtn').disabled = false;
        userInput.focus();
    });
}

function appendMessage(text, className) {
    const chatBox = document.getElementById('chatBox');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;

    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    // Ensure proper encoding of HTML entities
    const escapedText = text.replace(/&/g, '&amp;')
                           .replace(/</g, '&lt;')
                           .replace(/>/g, '&gt;')
                           .replace(/"/g, '&quot;')
                           .replace(/'/g, '&#039;');
    messageContent.innerHTML = escapedText.replace(/\n/g, '<br>');

    messageDiv.appendChild(messageContent);
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Typing animation for bot messages
function typeMessage(text, className) {
    const chatBox = document.getElementById('chatBox');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;

    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';

    messageDiv.appendChild(messageContent);
    chatBox.appendChild(messageDiv);

    let index = 0;
    // Ensure proper encoding of HTML entities
    const escapedText = text.replace(/&/g, '&amp;')
                           .replace(/</g, '&lt;')
                           .replace(/>/g, '&gt;')
                           .replace(/"/g, '&quot;')
                           .replace(/'/g, '&#039;');
    const formattedText = escapedText.replace(/\n/g, '<br>');
    const tempDiv = document.createElement('div');
    tempDiv.innerHTML = formattedText;
    const plainText = tempDiv.textContent || tempDiv.innerText;

    function type() {
        if (index < plainText.length) {
            const currentText = plainText.substring(0, index + 1);
            // Ensure proper encoding during typing
            const escapedCurrentText = currentText.replace(/&/g, '&amp;')
                                                 .replace(/</g, '&lt;')
                                                 .replace(/>/g, '&gt;')
                                                 .replace(/"/g, '&quot;')
                                                 .replace(/'/g, '&#039;');
            messageContent.innerHTML = escapedCurrentText.replace(/\n/g, '<br>');
            index++;
            chatBox.scrollTop = chatBox.scrollHeight;
            setTimeout(type, 20); // Typing speed
        } else {
            // Once done, set full formatted text
            messageContent.innerHTML = formattedText;
            // Add a subtle bounce animation
            messageDiv.style.animation = 'slideIn 0.3s ease-out, bounce 0.5s ease-in-out 0.3s';
        }
    }

    type();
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
    // Ensure scroll position is at the top after clearing
    chatBox.scrollTop = 0;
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

    // Show welcome animation
    setTimeout(() => {
        const welcomeMsg = document.querySelector('.bot-message');
        if (welcomeMsg) {
            welcomeMsg.style.animation = 'slideIn 0.5s ease-out, bounce 1s ease-in-out 0.5s';
        }
    }, 500);
});
