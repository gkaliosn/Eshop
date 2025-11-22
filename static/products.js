
document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const productList = document.getElementById('product-list');
    const searchInput = document.getElementById('search-input');
    const searchButton = document.getElementById('search-button');
    const searchResults = document.getElementById('search-results');
    const resultsContainer = document.getElementById('results-container');


    // Initial load
    fetchProducts();

    function displayProducts(products, container) {
        container.innerHTML = '';
        products.forEach(product => {
            const productDiv = document.createElement('div');
            productDiv.className = 'product';
            productDiv.dataset.id = product._id;

            productDiv.innerHTML = `
                <img src="${product.image}" alt="${product.name}" width="150" data-id="${product._id}">
                <h3>${product.name}</h3>
                <p class="description">${product.description}</p>
                <p><strong>Τιμή:</strong> €${product.price.toFixed(2)}</p>
                <p><strong>Likes👍:</strong> <span class="like-count">${product.likes || 0}</span></p>
                <button class="like-button">Like👍</button>
            `;
            container.appendChild(productDiv);

            // Add like feature
            productDiv.querySelector('img').addEventListener('click', () => {
                likeProduct(product._id, productDiv);
            });
        });
    }
     
    function likeProduct(productId, productDiv) {
        fetch('/api/like', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ id: productId })
        })
        .then(response => {
            if (!response.ok) throw new Error('Like failed');
            return response.json();
        })
        .then(data => {
            const likeSpan = productDiv.querySelector('.like-count');
            const likeButton = productDiv.querySelector('.like-button');
            
            // Update count
            likeSpan.textContent = parseInt(likeSpan.textContent) + 1;

            likeButton.textContent = 'Liked! 👍';
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Failed to like product');
        });
    }

    // Fetch from API
    function fetchProducts(searchTerm = '') {
        fetch(`/api/search?name=${encodeURIComponent(searchTerm)}`)
            .then(response => {
                if (!response.ok) throw new Error('Network error');
                return response.json();
            })
            .then(products => {
                if (searchTerm) {
                    productList.style.display = 'none';
                    searchResults.style.display = 'block';
                    displayProducts(products, resultsContainer);
                } else {
                    productList.style.display = 'flex';
                    searchResults.style.display = 'none';
                    displayProducts(products, productList);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Προέκυψε σφάλμα κατά την φόρτωση των προϊόντων');
            });
    }

    // Event Listener 
    //search work with click
    searchButton.addEventListener('click', () => {
        const term = searchInput.value.trim();
        fetchProducts(term);
    });

    //search work with enter
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            const term = searchInput.value.trim();
            fetchProducts(term);
        }
    });

    //like button photo and button
    document.addEventListener('click', function(event) {
        //if from button
        const likeButton = event.target.closest('.like-button');
        
        if (likeButton) {
            const productDiv = (likeButton).closest('.product');
            const productId = productDiv.dataset.id;
            likeProduct(productId, productDiv);
        }
    });
    
});