function sendMessage() {
    var message = document.getElementById('user-input').value.trim();
    if (message !== '') {
        appendMessage(message, 'user');
        document.getElementById('user-input').value = '';

        // Send message to Flask app
        fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
            },
            body: 'message=' + encodeURIComponent(message),
        })
        .then(response => response.json())
        .then(data => {
            appendMessage(data.message, 'bot');
        })
        .catch(error => {
            console.error('Error:', error);
        });
    }
}

// function appendMessage(message, sender) {
//     var chatBox = document.getElementById('chat-box');
//     var messageDiv = document.createElement('div');
//     messageDiv.classList.add('message', sender);
//     messageDiv.innerText = message;
//     chatBox.appendChild(messageDiv);
//     chatBox.scrollTop = chatBox.scrollHeight;
// }


// function appendMessage(message, sender) {
//     var chatBox = document.getElementById('chat-box');
//     var messageDiv = document.createElement('div');
//     messageDiv.classList.add('message', sender);

//     // Check if the message contains a URL
//     var urlRegex = /(https?:\/\/[^\s]+)/g;
//     var messageWithLinks = message.replace(urlRegex, function(url) {
//         return '<a href="' + url + '" target="_blank">' + url + '</a>';
//     });

//     messageDiv.innerHTML = messageWithLinks; // Use innerHTML to render links as clickable
//     chatBox.appendChild(messageDiv);
//     chatBox.scrollTop = chatBox.scrollHeight;
// }


function appendMessage(message, sender) {
    var chatBox = document.getElementById('chat-box');
    var messageDiv = document.createElement('div');
    messageDiv.classList.add('message', sender);

    // Process line breaks
    var lines = message.split('\n');
    lines.forEach(function(line) {
        // Check if the line contains a URL
        var urlRegex = /(https?:\/\/[^\s]+)/g;
        var lineWithLinks = line.replace(urlRegex, function(url) {
            return '<a href="' + url + '" target="_blank">' + url + '</a>';
        });

        // Wrap the line in a div with a specific class for styling
        var lineWrapper = document.createElement('div');
        lineWrapper.classList.add('message-line');
        lineWrapper.innerHTML = lineWithLinks;

        messageDiv.appendChild(lineWrapper);
    });

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}




document.getElementById("user-input").addEventListener("keypress", function(event) {
        if (event.key === "Enter") {
            sendMessage();
        }
    });