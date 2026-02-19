document.addEventListener('DOMContentLoaded', function () {
    const inputField = document.getElementById('message-input');
    const chatContainer = document.querySelector('.chat-container');

    function sendMessage() {
        const message = inputField.value;
        if (!message) return;

        displayMessage('You', message);
        fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ session_id: generateSessionId(), message })
        })
            .then(response => response.json())
            .then(data => {
                displayMessage('Fred', data.response);
            });

        inputField.value = '';
    }

    function displayMessage(sender, message) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message');
        messageElement.innerHTML = `<strong>${sender}:</strong> ${message}`;
        chatContainer.appendChild(messageElement);
        chatContainer.scrollTop = chatContainer.scrollHeight;
    }

    function generateSessionId() {
        return 'session-' + Math.random().toString(36).substr(2, 9);
    }

    document.getElementById('send-button').addEventListener('click', sendMessage);

    inputField.addEventListener('keypress', function (e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
});