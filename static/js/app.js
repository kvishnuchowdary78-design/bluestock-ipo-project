// static/js/app.js

const API_BASE_URL = 'http://localhost:8000/api';

// Load IPOs based on status
async function loadIPOs(status = 'upcoming') {
    try {
        const response = await fetch(`${API_BASE_URL}/ipo/${status}/`);
        const data = await response.json();
        displayIPOs(data);
    } catch (error) {
        console.error('Error fetching IPOs:', error);
    }
}

// Display IPOs in the container
function displayIPOs(ipos) {
    const container = document.getElementById('ipo-container');
    container.innerHTML = '';
    
    if (ipos.length === 0) {
        container.innerHTML = '<p>No IPOs found</p>';
        return;
    }
    
    ipos.forEach(ipo => {
        const card = createIPOCard(ipo);
        container.appendChild(card);
    });
}

// Create IPO card element
function createIPOCard(ipo) {
    const card = document.createElement('div');
    card.className = 'ipo-card';
    
    let detailsHTML = `
        <h3>${ipo.company_name}</h3>
        <div class="ipo-details">
            <div class="detail-row">
                <span class="detail-label">Price Band:</span>
                <span class="detail-value">${ipo.price_band}</span>
            </div>
            <div class="detail-row">
                <span class="detail-label">Open Date:</span>
                <span class="detail-value">${formatDate(ipo.open_date)}</span>
            </div>
            <div class="detail-row">
                <span class="detail-label">Close Date:</span>
                <span class="detail-value">${formatDate(ipo.close_date)}</span>
            </div>
    `;
    
    if (ipo.listing_gain !== null) {
        const gainClass = ipo.listing_gain >= 0 ? 'positive' : 'negative';
        detailsHTML += `
            <div class="detail-row">
                <span class="detail-label">Listing Gain:</span>
                <span class="detail-value ${gainClass}">${ipo.listing_gain}%</span>
            </div>
        `;
    }
    
    if (ipo.current_return !== null) {
        const returnClass = ipo.current_return >= 0 ? 'positive' : 'negative';
        detailsHTML += `
            <div class="detail-row">
                <span class="detail-label">Current Return:</span>
                <span class="detail-value ${returnClass}">${ipo.current_return}%</span>
            </div>
        `;
    }
    
    detailsHTML += '</div>';
    card.innerHTML = detailsHTML;
    
    return card;
}

// Format date helper
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', { 
        day: 'numeric', 
        month: 'short', 
        year: 'numeric' 
    });
}

// Tab switching functionality
document.addEventListener('DOMContentLoaded', () => {
    const tabs = document.querySelectorAll('.tab');
    
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            // Remove active class from all tabs
            tabs.forEach(t => t.classList.remove('active'));
            // Add active class to clicked tab
            tab.classList.add('active');
            // Load IPOs for selected status
            const status = tab.getAttribute('data-status');
            loadIPOs(status);
        });
    });
    
    // Load upcoming IPOs by default
    loadIPOs('upcoming');
});