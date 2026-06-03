/**
 * Chatbot Functionality
 * Handles chatbot interactions and responses
 */

class FSPChatbot {
    constructor() {
        this.chatWindow = null;
        this.messagesContainer = null;
        this.inputField = null;
        this.sendButton = null;
        this.typingIndicator = null;
        this.isTyping = false;
        
        this.init();
    }

    init() {
        // Wait for DOM to be ready
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', () => this.setup());
        } else {
            this.setup();
        }
    }

    setup() {
        // Get DOM elements
        const toggleBtn = document.getElementById('chatbot-toggle');
        this.chatWindow = document.getElementById('chatbot-window');
        const closeBtn = document.getElementById('chatbot-close');
        this.messagesContainer = document.getElementById('chatbot-messages');
        this.inputField = document.getElementById('chatbot-input');
        this.sendButton = document.getElementById('chatbot-send');
        this.typingIndicator = document.getElementById('typing-indicator');

        // Check if elements exist
        if (!toggleBtn || !this.chatWindow) {
            return;
        }

        // Event listeners
        toggleBtn.addEventListener('click', () => this.toggleChat());
        closeBtn.addEventListener('click', () => this.closeChat());
        this.sendButton.addEventListener('click', () => this.sendMessage());
        this.inputField.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });

        // Send welcome message
        setTimeout(() => {
            this.addBotMessage("👋 Hello! Welcome to FSP Solar Solutions. How can I help you today?");
        }, 500);
    }

    toggleChat() {
        this.chatWindow.classList.toggle('active');
        if (this.chatWindow.classList.contains('active')) {
            this.inputField.focus();
        }
    }

    closeChat() {
        this.chatWindow.classList.remove('active');
    }

    sendMessage() {
        const message = this.inputField.value.trim();
        
        if (message === '' || this.isTyping) {
            return;
        }

        // Add user message
        this.addUserMessage(message);
        this.inputField.value = '';

        // Show typing indicator
        this.showTyping();

        // Send message to backend API
        this.getBotResponseFromAPI(message);
    }

    addUserMessage(text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message user';
        messageDiv.innerHTML = `
            <div class="message-content">${this.escapeHtml(text)}</div>
            <div class="message-avatar"><i class="bi bi-person-fill"></i></div>
        `;
        this.messagesContainer.appendChild(messageDiv);
        this.scrollToBottom();
    }

    addBotMessage(text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message bot';
        messageDiv.innerHTML = `
            <div class="message-avatar"><i class="bi bi-robot"></i></div>
            <div class="message-content">${text}</div>
        `;
        this.messagesContainer.appendChild(messageDiv);
        this.scrollToBottom();
    }

    showTyping() {
        this.isTyping = true;
        this.typingIndicator.classList.add('active');
        this.sendButton.disabled = true;
        this.scrollToBottom();
    }

    hideTyping() {
        this.isTyping = false;
        this.typingIndicator.classList.remove('active');
        this.sendButton.disabled = false;
    }

    scrollToBottom() {
        setTimeout(() => {
            this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
        }, 100);
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    async getBotResponseFromAPI(userMessage) {
        try {
            const response = await fetch('/chatbot/message/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCsrfToken()
                },
                body: JSON.stringify({
                    message: userMessage
                })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            
            this.hideTyping();
            
            if (data.response) {
                this.addBotMessage(data.response);
            } else {
                this.addBotMessage("I'm sorry, I couldn't process that request. Please try again.");
            }
        } catch (error) {
            console.error('Error:', error);
            this.hideTyping();
            this.addBotMessage("I'm having trouble connecting right now. Please try again later.");
        }
    }

    getCsrfToken() {
        // Try to get CSRF token from global variable first
        if (typeof csrfToken !== 'undefined') {
            return csrfToken;
        }
        
        // Fallback: get from cookie
        const name = 'csrftoken';
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
}

// Initialize chatbot when script loads
const fspChatbot = new FSPChatbot();
