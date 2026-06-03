/**
 * Contact Form JavaScript
 * Handles form validation and submission
 */

document.addEventListener('DOMContentLoaded', function() {
    const contactForm = document.getElementById('contactForm');
    
    if (contactForm) {
        contactForm.addEventListener('submit', handleContactFormSubmit);
    }
});

async function handleContactFormSubmit(e) {
    e.preventDefault();
    
    const form = e.target;
    const nameInput = document.getElementById('contactName');
    const emailInput = document.getElementById('contactEmail');
    const messageInput = document.getElementById('contactMessage');
    const submitBtn = form.querySelector('button[type="submit"]');
    const messageDiv = document.getElementById('formMessage');
    
    // Get values and trim whitespace
    const name = nameInput.value.trim();
    const email = emailInput.value.trim();
    const message = messageInput.value.trim();
    
    // Clear previous messages
    hideMessage(messageDiv);
    clearErrors([nameInput, emailInput, messageInput]);
    
    // Validation
    let hasError = false;
    
    if (!name) {
        showError(nameInput, 'Name is required');
        hasError = true;
    } else if (name.length < 2) {
        showError(nameInput, 'Name must be at least 2 characters');
        hasError = true;
    }
    
    if (!email) {
        showError(emailInput, 'Email is required');
        hasError = true;
    } else if (!isValidEmail(email)) {
        showError(emailInput, 'Please enter a valid email address');
        hasError = true;
    }
    
    if (!message) {
        showError(messageInput, 'Message is required');
        hasError = true;
    } else if (message.length < 10) {
        showError(messageInput, 'Message must be at least 10 characters');
        hasError = true;
    }
    
    if (hasError) {
        return;
    }
    
    // Disable submit button
    const originalText = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="bi bi-hourglass-split me-2"></i>Sending...';
    
    try {
        // Get CSRF token
        const csrfToken = getCookie('csrftoken');
        
        // Send data to server
        const response = await fetch('/contact/submit/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken
            },
            body: JSON.stringify({
                name: name,
                email: email,
                message: message
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage(messageDiv, data.message, 'success');
            // Clear form
            form.reset();
        } else {
            showMessage(messageDiv, data.message || 'An error occurred', 'error');
        }
        
    } catch (error) {
        console.error('Error submitting form:', error);
        showMessage(messageDiv, 'An error occurred. Please try again later.', 'error');
    } finally {
        // Re-enable submit button
        submitBtn.disabled = false;
        submitBtn.innerHTML = originalText;
    }
}

function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function showError(input, message) {
    input.classList.add('is-invalid');
    
    // Remove existing error message
    const existingError = input.parentElement.querySelector('.invalid-feedback');
    if (existingError) {
        existingError.remove();
    }
    
    // Add new error message
    const errorDiv = document.createElement('div');
    errorDiv.className = 'invalid-feedback d-block';
    errorDiv.textContent = message;
    input.parentElement.appendChild(errorDiv);
}

function clearErrors(inputs) {
    inputs.forEach(input => {
        input.classList.remove('is-invalid');
        const errorDiv = input.parentElement.querySelector('.invalid-feedback');
        if (errorDiv) {
            errorDiv.remove();
        }
    });
}

function showMessage(messageDiv, text, type) {
    messageDiv.textContent = text;
    messageDiv.className = `form-message ${type}`;
    messageDiv.style.display = 'block';
    
    // Auto-hide success messages after 5 seconds
    if (type === 'success') {
        setTimeout(() => {
            hideMessage(messageDiv);
        }, 5000);
    }
}

function hideMessage(messageDiv) {
    messageDiv.style.display = 'none';
    messageDiv.textContent = '';
    messageDiv.className = 'form-message';
}

function getCookie(name) {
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
