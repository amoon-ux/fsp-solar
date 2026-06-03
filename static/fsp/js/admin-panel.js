/**
 * Admin Panel JavaScript
 * Handles theme toggle and customer order totals calculation
 */

// Theme Toggle Functionality
const themeToggle = document.getElementById('themeToggle');
const themeIcon = document.getElementById('themeIcon');
const htmlElement = document.documentElement;

// Check local storage for saved theme
const currentTheme = localStorage.getItem('theme') || 'light';
htmlElement.setAttribute('data-bs-theme', currentTheme);
updateIcon(currentTheme);

// Add click event for theme toggle
themeToggle.addEventListener('click', () => {
    const newTheme = htmlElement.getAttribute('data-bs-theme') === 'light' ? 'dark' : 'light';
    htmlElement.setAttribute('data-bs-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    updateIcon(newTheme);
});

function updateIcon(theme) {
    if (theme === 'dark') {
        themeIcon.classList.remove('bi-moon-fill');
        themeIcon.classList.add('bi-sun-fill');
    } else {
        themeIcon.classList.remove('bi-sun-fill');
        themeIcon.classList.add('bi-moon-fill');
    }
}

// Calculate and display customer totals
function calculateCustomerTotals() {
    // Find all order list groups
    const listGroups = document.querySelectorAll('.list-group');
    
    listGroups.forEach(listGroup => {
        let totalAmount = 0;
        
        // Get all badge elements with bg-success class (order totals)
        const orderBadges = listGroup.querySelectorAll('.badge.bg-success');
        
        orderBadges.forEach(badge => {
            // Extract number from "XXX.XX Pkr"
            const priceText = badge.textContent.trim();
            const price = parseFloat(priceText.replace(/[^0-9.]/g, ''));
            totalAmount += price;
        });
        
        // Find the customer total display for this section
        const parentDiv = listGroup.closest('.p-4');
        if (parentDiv) {
            const customerTotalSpan = parentDiv.querySelector('[class*="customer-total-"]');
            if (customerTotalSpan) {
                customerTotalSpan.textContent = totalAmount.toFixed(2);
            }
        }
    });
}

// Run on page load
document.addEventListener('DOMContentLoaded', calculateCustomerTotals);
