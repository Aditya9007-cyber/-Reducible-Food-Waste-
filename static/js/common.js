// Common utility functions

const API_BASE = "";

// Fetch API wrapper
async function apiCall(endpoint, method = "GET", data = null) {
    try {
        const options = {
            method: method,
            headers: {
                "Content-Type": "application/json"
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(API_BASE + endpoint, options);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        return await response.json();
    } catch (error) {
        console.error("API Error:", error);
        throw error;
    }
}

// Show alert
function showAlert(message, type = "success") {
    const alertDiv = document.createElement("div");
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;

    const container = document.querySelector(".container") || document.body;
    container.insertBefore(alertDiv, container.firstChild);

    setTimeout(() => {
        alertDiv.remove();
    }, 4000);
}

// Load live counter
async function loadLiveCounter() {
    try {
        const stats = await apiCall("/api/stats");
        const counterEl = document.getElementById("liveMeals");
        if (counterEl) {
            // Animate counter
            animateCounter(counterEl, parseInt(counterEl.textContent), stats.meals_provided, 2000);
        }
    } catch (error) {
        console.error("Failed to load stats", error);
    }
}

// Animate counter
function animateCounter(element, start, end, duration = 2000) {
    const range = end - start;
    const increment = end > start ? 1 : -1;
    const stepTime = Math.abs(Math.floor(duration / range));
    let current = start;

    const timer = setInterval(() => {
        current += increment;
        element.textContent = current.toLocaleString();

        if (current === end) {
            clearInterval(timer);
        }
    }, stepTime);
}

// Format number with commas
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

// Format currency
function formatCurrency(amount) {
    return "₹" + formatNumber(Math.round(amount));
}

// Get city options
function getCityOptions() {
    return [
        "Delhi",
        "Mumbai",
        "Bangalore",
        "Pune",
        "Chennai",
        "Hyderabad",
        "Ahmedabad",
        "Jaipur",
        "Lucknow",
        "Kolkata",
        "Chandigarh",
        "Indore"
    ];
}

// Populate city dropdown
function populateCityDropdown(selectElement) {
    const cities = getCityOptions();
    cities.forEach(city => {
        const option = document.createElement("option");
        option.value = city;
        option.textContent = city;
        selectElement.appendChild(option);
    });
}

// Get today's date
function getTodayDate() {
    const today = new Date();
    const yyyy = today.getFullYear();
    const mm = String(today.getMonth() + 1).padStart(2, '0');
    const dd = String(today.getDate()).padStart(2, '0');
    return `${yyyy}-${mm}-${dd}`;
}

// Format date for display
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-IN', options);
}

// Validate email
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

// Validate phone
function isValidPhone(phone) {
    const re = /^[0-9]{10}$/;
    return re.test(phone.replace(/\D/g, ''));
}

// Load page on document ready
document.addEventListener("DOMContentLoaded", function() {
    loadLiveCounter();
    
    // Refresh counter every 30 seconds
    setInterval(loadLiveCounter, 30000);
});
