/**
 * Shop Common JavaScript
 * Contains all common shop functionality for product modals, cart, and orders
 */

// Global variables
let currentProductId = null;

// Quantity Management for Product Modal
function increaseModalQuantity() {
    const quantityInput = document.getElementById('modalQuantity');
    quantityInput.value = parseInt(quantityInput.value) + 1;
    updateModalTotal();
}

function decreaseModalQuantity() {
    const quantityInput = document.getElementById('modalQuantity');
    if (parseInt(quantityInput.value) > 1) {
        quantityInput.value = parseInt(quantityInput.value) - 1;
        updateModalTotal();
    }
}

function updateModalTotal() {
    const quantity = parseInt(document.getElementById('modalQuantity').value);
    const priceText = document.getElementById('modalPrice').innerText;
    const price = parseFloat(priceText.replace(/[^0-9.]/g, ''));
    const total = quantity * price;
    document.getElementById('modalTotal').innerText = total.toFixed(2);
}

// Product Modal Management
function openProductModal(id, brand, name, price, description, imageUrl) {
    currentProductId = id;
    document.getElementById('modalImage').src = imageUrl;
    document.getElementById('modalBrand').innerText = brand;
    document.getElementById('modalName').innerText = name;
    document.getElementById('modalPrice').innerText = price + " Pkr";
    document.getElementById('modalDescription').innerText = description;
    document.getElementById('modalQuantity').value = 1;
    document.getElementById('modalTotal').innerText = price;
    
    var productModal = new bootstrap.Modal(document.getElementById('productModal'));
    productModal.show();
}

// Cart Functions
function addToCart() {
    if (!isAuthenticated) {
        alert("Please login to add items to cart.");
        window.location.href = loginUrl;
        return;
    }

    const quantity = parseInt(document.getElementById('modalQuantity').value) || 1;

    fetch(`${addToCartUrl}${currentProductId}/`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken,
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ quantity: quantity })
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            document.getElementById('cart-count').innerText = data.cart_count;
            alert('Product added to cart!');
            bootstrap.Modal.getInstance(document.getElementById('productModal')).hide();
        }
    });
}

function openCartModal() {
    if (!isAuthenticated) {
        alert("Please login to view cart.");
        window.location.href = loginUrl;
        return;
    }
    
    var cartModal = new bootstrap.Modal(document.getElementById('cartModal'));
    cartModal.show();
    
    loadCartItems();
}

function loadCartItems() {
    fetch(getCartItemsUrl)
    .then(response => response.json())
    .then(data => {
        const container = document.getElementById('cartItemsContainer');
        container.innerHTML = '';
        let html = '<ul class="list-group">';
        
        if (data.items.length === 0) {
            html = '<p class="text-center">Your cart is empty.</p>';
        } else {
            data.items.forEach(item => {
                html += `
                    <li class="list-group-item d-flex justify-content-between align-items-center">
                        <div class="d-flex align-items-center">
                            <img src="${item.image_url}" style="width: 50px; height: 50px; object-fit: cover; margin-right: 10px;">
                            <div>
                                <h6 class="my-0">${item.product_name}</h6>
                                <small class="text-muted">${item.quantity} x ${item.product_price} Pkr</small>
                            </div>
                        </div>
                        <div class="d-flex align-items-center">
                            <span class="me-3">${item.total} Pkr</span>
                            <button class="btn btn-sm btn-danger" onclick="removeFromCart(${item.id})"><i class="bi bi-trash"></i></button>
                        </div>
                    </li>
                `;
            });
            html += '</ul>';
        }
        
        container.innerHTML = html;
        document.getElementById('cartTotal').innerText = data.total_price;
    });
}

function removeFromCart(itemId) {
    if (!confirm('Are you sure you want to remove this item?')) return;
    
    fetch(`${removeFromCartUrl}${itemId}/`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            document.getElementById('cart-count').innerText = data.cart_count;
            // Refresh cart modal content
            loadCartItems();
        }
    });
}

// Order Functions
function openOrderModal(isCartOrder = false) {
    if (!isAuthenticated) {
        alert("Please login to place order.");
        window.location.href = loginUrl;
        return;
    }
    
    if (isCartOrder) {
        document.getElementById('orderProductId').value = ''; // Clear product ID for cart order
        // Hide cart modal if open
        const cartModalEl = document.getElementById('cartModal');
        const cartModal = bootstrap.Modal.getInstance(cartModalEl);
        if (cartModal) cartModal.hide();
    } else {
        document.getElementById('orderProductId').value = currentProductId;
        // Hide product modal
        const productModalEl = document.getElementById('productModal');
        const productModal = bootstrap.Modal.getInstance(productModalEl);
        if (productModal) productModal.hide();
    }
    
    var orderModal = new bootstrap.Modal(document.getElementById('orderModal'));
    orderModal.show();
}

function placeOrder() {
    const formData = new FormData(document.getElementById('orderForm'));
    
    fetch(placeOrderUrl, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken
        },
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            alert(data.message);
            bootstrap.Modal.getInstance(document.getElementById('orderModal')).hide();
            document.getElementById('orderForm').reset();
            // If it was a cart order, update cart count
            if (!formData.get('product_id')) {
                 document.getElementById('cart-count').innerText = '0';
            }
        } else {
            alert(data.message);
        }
    });
}

// Star Rating System
function initializeStarRatings() {
    document.querySelectorAll('.star-rating').forEach(rating => {
        const stars = rating.querySelectorAll('.star');
        const productId = rating.dataset.product;
        
        // Load saved rating from localStorage
        const savedRating = localStorage.getItem(`rating_${productId}`);
        if (savedRating) {
            stars.forEach(star => {
                if (star.dataset.rating <= savedRating) {
                    star.classList.add('rated');
                }
            });
        }
        
        // Add hover effect
        stars.forEach(star => {
            star.addEventListener('mouseenter', () => {
                const hoverRating = star.dataset.rating;
                stars.forEach(s => {
                    if (s.dataset.rating <= hoverRating) {
                        s.classList.add('active');
                    } else {
                        s.classList.remove('active');
                    }
                });
            });
        });
        
        // Remove hover effect
        rating.addEventListener('mouseleave', () => {
            stars.forEach(star => {
                star.classList.remove('active');
            });
        });
        
        // Save rating on click
        stars.forEach(star => {
            star.addEventListener('click', () => {
                const clickedRating = star.dataset.rating;
                localStorage.setItem(`rating_${productId}`, clickedRating);
                
                stars.forEach(s => {
                    if (s.dataset.rating <= clickedRating) {
                        s.classList.add('rated');
                    } else {
                        s.classList.remove('rated');
                    }
                });
            });
        });
    });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeStarRatings();
});
