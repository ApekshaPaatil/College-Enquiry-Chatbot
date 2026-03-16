// Function to add user message to chat
// function addUserMessage(message) {
//     const userMessage = document.createElement('div');
//     userMessage.classList.add('user-message');
//     userMessage.textContent = message;
//     chatMessages.appendChild(userMessage);
// }

// Function to add bot message to chat
// function addBotMessage(message) {
//     const botMessage = document.createElement('div');
//     botMessage.classList.add('bot-message');
//     botMessage.textContent = message;
//     chatMessages.appendChild(botMessage);
// }

// Function to add bot message to chat
// function addBotMessage(message) {
//     const botMessage = document.createElement('div');
//     botMessage.classList.add('bot-message');
//     const messageContent = document.createElement('div');
//     messageContent.classList.add('message-content');
//     messageContent.textContent = message;
//     botMessage.appendChild(messageContent);
//     chatMessages.appendChild(botMessage);
// }

// Function to add user message to chat
// function addUserMessage(message) {
//     const userMessage = document.createElement('div');
//     userMessage.classList.add('user-message');
//     const messageContent = document.createElement('div');
//     messageContent.classList.add('message-content');
//     messageContent.textContent = message;
//     userMessage.appendChild(messageContent);
//     chatMessages.appendChild(userMessage);
// }


// Accessing elements
const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');

// Event listener for send button
sendBtn.addEventListener('click', function() {
    const message = userInput.value;
    addUserMessage(message); // Add user message to chat
    // Here you would typically send the user message to your backend for processing
    // and receive a response which you would then display as a bot message.
    // For this example, let's simulate a response after 1 second.
    setTimeout(function() {
        addBotMessage("Output message here"); // Simulated bot response
    }, 1000);
    userInput.value = ''; // Clear user input
});


// Function to add user message to chat
function addUserMessage(message) {
    const userMessage = document.createElement('div');
    userMessage.classList.add('user-message');
    const messageContent = document.createElement('div');
    messageContent.classList.add('message-content');
    messageContent.textContent = message;
    userMessage.appendChild(messageContent);
    chatMessages.appendChild(userMessage);
    scrollToBottom(); // Scroll to bottom after adding the message
}

// Function to add bot message to chat
function addBotMessage(message) {
    const botMessage = document.createElement('div');
    botMessage.classList.add('bot-message');
    const messageContent = document.createElement('pre');
    messageContent.classList.add('message-content');
    messageContent.textContent = message;
    botMessage.appendChild(messageContent);
    chatMessages.appendChild(botMessage);
    scrollToBottom(); // Scroll to bottom after adding the message
}

// Function to scroll to the bottom of the chat container
function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// document.addEventListener('DOMContentLoaded', function() {
//     const chatForm = document.getElementById('chat-form');
//     const userInput = document.getElementById('user-input');
//     const chatMessages = document.getElementById('chat-messages');

//     chatForm.addEventListener('submit', function(event) {
//         event.preventDefault(); // Prevent form submission

//         const message = userInput.value.trim(); // Get user message
//         if (message === '') return; // Do not proceed if message is empty

//         // Create a new div element to display the user message
//         const userMessage = document.createElement('div');
//         userMessage.textContent = message;
//         chatMessages.appendChild(userMessage);

//         // Send the message to Flask backend using fetch
//         fetch('/print_message', {
//             method: 'POST',
//             headers: {
//                 'Content-Type': 'application/json'
//             },
//             body: JSON.stringify({ message: message })
//         })
//         .catch(error => console.error('Error:', error));

//         userInput.value = ''; // Clear the input field
//     });
// });


// document.addEventListener('DOMContentLoaded', function() {
//     // Fetch welcome message from Flask
//     fetch('/welcome_message')
//         .then(response => response.json())
//         .then(data => {
//             // Add the welcome message to the chat interface
//             addBotMessage(data.message);
//             addBotMessage(data.topics);
//             // window.location.href = '/chat';
//         });

//     // Rest of your JavaScript code here...
// });

document.addEventListener('DOMContentLoaded', function() {
    // Fetch welcome message from Flask
    fetch('/welcome_message')
        .then(response => response.json())
        .then(data => {
            // Add the welcome message to the chat interface
            addBotMessage(data.message);
            data.topics.forEach(topic => addBotMessage(topic));
            // Redirect to /chat route after displaying welcome message
            // window.location.href = '/chat';
        });

    // Rest of your JavaScript code...
});
