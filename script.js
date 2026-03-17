// JavaScript for NMC Complaint Website

// Form submission handler
document.addEventListener('DOMContentLoaded', function() {
    const form = document.querySelector('form');
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Get form data
            const name = document.getElementById('name').value;
            const email = document.getElementById('email').value;
            const complaint = document.getElementById('complaint').value;
            
            // Basic validation
            if (!name || !email || !complaint) {
                alert('Please fill in all fields.');
                return;
            }
            
            // Simulate submission (replace with actual backend call)
            alert(`Complaint submitted!\nName: ${name}\nEmail: ${email}\nDetails: ${complaint}`);
            
            // Clear form
            form.reset();
        });
    }
});

// Navigation highlight (simple)
const currentPage = window.location.pathname.split('/').pop();
const navLinks = document.querySelectorAll('nav a');
navLinks.forEach(link => {
    if (link.getAttribute('href') === currentPage) {
        link.style.backgroundColor = '#007bff';
    }
});