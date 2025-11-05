// This file contains the main scripts for the frontend application.

document.addEventListener("DOMContentLoaded", function() {
    const productContainer = document.getElementById("product-container");
    const cartCount = document.getElementById("cart-count");

    // Fetch products from the backend
    fetch('/api/products')
        .then(response => response.json())
        .then(products => {
            products.forEach(product => {
                const productCard = createProductCard(product);
                productContainer.appendChild(productCard);
            });
        });

    // Function to create a product card
    function createProductCard(product) {
        const card = document.createElement("div");
        card.className = "product-card";
        card.innerHTML = `
            <h3>${product.name}</h3>
            <p>${product.description}</p>
            <p>Price: ₹${product.price}</p>
            <button onclick="addToCart(${product.id})">Add to Cart</button>
        `;
        return card;
    }

    // Function to add a product to the cart
    window.addToCart = function(productId) {
        fetch(`/api/cart/add/${productId}`, { method: 'POST' })
            .then(response => {
                if (response.ok) {
                    updateCartCount();
                }
            });
    };

    // Function to update the cart count
    function updateCartCount() {
        fetch('/api/cart/count')
            .then(response => response.json())
            .then(data => {
                cartCount.textContent = data.count;
            });
    }

    updateCartCount();
});