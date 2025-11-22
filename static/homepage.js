window.addEventListener('DOMContentLoaded', function () {
    const carouselContainer = document.getElementById('carousel-container');
    if (!carouselContainer) return;

    fetch('/api/popular-products')
        .then(response => {
            if (!response.ok) throw new Error("HTTP status " + response.status);
            return response.json();
        })
        .then(products => {
            if (products.length === 0) {
                carouselContainer.innerHTML = "<p>No products found.</p>";
                return;
            }

            let currentIndex = 0;
            const items = [];

            // Clear container first
            carouselContainer.innerHTML = '';

            // Create carousel items
            products.forEach((product, i) => {
                const item = document.createElement("div");
                item.className = "carousel-item";
                if (i === 0) item.classList.add("active");
                item.innerHTML = `
                    <img src="${product.image}" alt="${product.name}">
                    <h3>${product.name}</h3>
                `;
                carouselContainer.appendChild(item);
                items.push(item);
            });

            // Function to change items
            function showNextItem() {
                // Hide current 
                items[currentIndex].classList.remove("active");
                
                currentIndex = (currentIndex + 1) % items.length;
                
                // Reveal next
                items[currentIndex].classList.add("active");
            }

            // Start the rotation
            setInterval(showNextItem, 4000);
        })
        .catch(error => {
            console.error("Error fetching popular products:", error);
            carouselContainer.innerHTML = "<p style='text-align:center;color:red;'>Δεν φορτώθηκαν τα δημοφιλή προϊόντα.</p>";
        });
});