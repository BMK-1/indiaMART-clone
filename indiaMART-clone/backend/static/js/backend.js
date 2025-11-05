document.addEventListener("DOMContentLoaded", function() {
    const productContainer = document.getElementById("product-container");
    
    // Fetch products from the backend
    fetch('/api/products')
        .then(response => response.json())
        .then(data => {
            data.forEach(product => {
                const productCard = document.createElement("div");
                productCard.className = "product-card";
                productCard.innerHTML = `
                    <h3>${product.name}</h3>
                    <p>${product.description}</p>
                    <p>Price: ₹${product.price}</p>
                    <button onclick="addToCart(${product.id})">Add to Cart</button>
                `;
                productContainer.appendChild(productCard);
            });
        })
        .catch(error => console.error('Error fetching products:', error));

    // Function to add product to cart
    window.addToCart = function(productId) {
        fetch(`/api/cart/add/${productId}`, { method: 'POST' })
            .then(response => {
                if (response.ok) {
                    alert('Product added to cart!');
                } else {
                    alert('Failed to add product to cart.');
                }
            })
            .catch(error => console.error('Error adding to cart:', error));
    };
});