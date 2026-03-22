import os

JS_APPEND = """
// --- V4 NEW FEATURES LOGIC ---
if (window.location.pathname.includes('dashboard')) {
    // 1. Satellite Feeds Link
    function updateSatelliteFeeds() {
        // Just toggles a pulse randomly as simulation for now
        const qualities = document.querySelectorAll('.quality-fill');
        qualities.forEach(q => {
            let width = parseInt(q.style.width) || 90;
            width = Math.min(100, Math.max(70, width + (Math.random() * 6 - 3)));
            q.style.width = `${width}%`;
        });
    }
    setInterval(updateSatelliteFeeds, 3000);

    // 2. ML Mini Trend Chart
    const miniCtx = document.getElementById('mini-trend-chart');
    if (miniCtx) {
        new Chart(miniCtx, {
            type: 'line',
            data: {
                labels: ['Jan','Feb','Mar','Apr','May','Jun'],
                datasets: [{
                    label: 'NDVI Trend',
                    data: [0.55, 0.52, 0.48, 0.45, 0.42, 0.38],
                    borderColor: '#ef4444',
                    backgroundColor: 'rgba(239, 68, 68, 0.1)',
                    borderWidth: 2,
                    fill: true,
                    tension: 0.4,
                    pointRadius: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false }, tooltip: { enabled: false } },
                scales: { 
                    x: { display: false }, 
                    y: { display: false, min: 0.3, max: 0.6 } 
                }
            }
        });
    }

    // 3. Time Series Slider
    const tsSlider = document.getElementById('ts-slider');
    const dateLeft = document.getElementById('date-left');
    const tsDates = ['Jan 2024', 'Apr 2024', 'Jul 2024', 'Oct 2024', 'Mar 2025'];
    if (tsSlider) {
        tsSlider.addEventListener('input', (e) => {
            let val = parseInt(e.target.value);
            dateLeft.textContent = tsDates[val];
            // Simulate change value
            document.getElementById('change-indicator').innerHTML = `<span class="change-value">-${Math.abs(val * 3.1).toFixed(1)}%</span><span class="change-label">Change</span>`;
        });
    }

    // Refresh Btn
    const btnRefresh = document.querySelector('.btn-refresh');
    if (btnRefresh) {
        btnRefresh.addEventListener('click', () => {
            btnRefresh.style.transform = 'rotate(360deg)';
            setTimeout(() => { btnRefresh.style.transform = 'none'; }, 500);
        });
    }
}

// Action Plan PDF
const pdfBtn = document.querySelector('.btn-download-report');
if (pdfBtn) {
    pdfBtn.addEventListener('click', () => {
        if (!window.jspdf) {
            alert("PDF library loading, please try again in a few seconds.");
            return;
        }
        const { jsPDF } = window.jspdf;
        const doc = new jsPDF();
        doc.setFontSize(22);
        doc.text('EcoIntel Environmental Action Plan', 20, 30);
        doc.setFontSize(14);
        doc.text('Priority 1: Mitigate Industrial Zone-3 Urban Heat Island', 20, 50);
        doc.text('Priority 2: Address Eastern Corridor Vegetation Decline', 20, 60);
        doc.text('Priority 3: Improve Soil Moisture Management in Agricultural Periphery', 20, 70);
        doc.save('action-plan.pdf');
    });
}
"""

with open('static/script.js', 'a', encoding='utf-8') as f:
    f.write("\n" + JS_APPEND)

print("JS Updated")
