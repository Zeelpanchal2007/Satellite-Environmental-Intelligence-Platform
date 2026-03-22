/**
 * Unified Environmental Intelligence Platform — Main JavaScript
 * Handles: Navigation, API calls, Charts, Maps, Image uploads, Toast notifications
 */

// ═══════════ UTILITY FUNCTIONS ═══════════

function showToast(message, type = 'info') {
    const existing = document.querySelector('.toast');
    if (existing) existing.remove();

    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `<span>${type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️'}</span> ${message}`;
    document.body.appendChild(toast);
    setTimeout(() => toast.remove(), 4000);
}

function setLoading(btn, loading) {
    if (loading) {
        btn.dataset.originalText = btn.innerHTML;
        btn.innerHTML = '<span class="loading-spinner"></span> Processing...';
        btn.disabled = true;
    } else {
        btn.innerHTML = btn.dataset.originalText || btn.innerHTML;
        btn.disabled = false;
    }
}

// ═══════════ NAVIGATION ═══════════

document.addEventListener('DOMContentLoaded', () => {
    // Highlight active nav link
    const currentPath = window.location.pathname;
    document.querySelectorAll('.nav-links a').forEach(a => {
        a.classList.toggle('active', a.getAttribute('href') === currentPath);
    });

    // Initialize page-specific features
    if (document.getElementById('landing-stats')) initLanding();
    if (document.getElementById('upload-form')) initUpload();
    if (document.getElementById('preprocessing-results')) initPreprocessing();
    if (document.getElementById('analytics-container')) initAnalytics();
    if (document.getElementById('llm-container')) initLLM();
    if (document.getElementById('city-input')) initCityInput();
});


// ═══════════ LANDING PAGE ═══════════

function initLanding() {
    // Animate stat counters
    document.querySelectorAll('.stat-value[data-count]').forEach(el => {
        const target = parseInt(el.dataset.count);
        animateCounter(el, 0, target, 1500);
    });
}

function animateCounter(el, start, end, duration) {
    const range = end - start;
    const startTime = performance.now();

    function update(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        el.textContent = Math.floor(start + range * eased);
        if (progress < 1) requestAnimationFrame(update);
    }
    requestAnimationFrame(update);
}

function selectCity(city) {
    sessionStorage.setItem('selectedCity', city);
    window.location.href = '/upload';
}


// ═══════════ UPLOAD PAGE ═══════════

function initUpload() {
    const selectedCity = sessionStorage.getItem('selectedCity');
    const citySelect = document.getElementById('city-select');
    if (selectedCity && citySelect) {
        citySelect.value = selectedCity;
    }

    // Drag & drop zones
    document.querySelectorAll('.upload-zone').forEach(zone => {
        const input = zone.querySelector('input[type="file"]');
        const preview = zone.querySelector('.preview');

        zone.addEventListener('click', () => input && input.click());

        zone.addEventListener('dragover', e => {
            e.preventDefault();
            zone.classList.add('dragover');
        });

        zone.addEventListener('dragleave', () => zone.classList.remove('dragover'));

        zone.addEventListener('drop', e => {
            e.preventDefault();
            zone.classList.remove('dragover');
            if (e.dataTransfer.files.length && input) {
                input.files = e.dataTransfer.files;
                showPreview(input, preview);
            }
        });

        if (input) {
            input.addEventListener('change', () => showPreview(input, preview));
        }
    });
}

function showPreview(input, previewEl) {
    if (!input.files[0] || !previewEl) return;
    const reader = new FileReader();
    reader.onload = e => {
        previewEl.innerHTML = `<img src="${e.target.result}" alt="Preview">`;
        previewEl.style.display = 'block';
    };
    reader.readAsDataURL(input.files[0]);
}

async function submitUpload() {
    const btn = document.getElementById('upload-btn');
    const city = document.getElementById('city-select')?.value;
    const trueColor = document.getElementById('true-color-input')?.files[0];

    if (!city) {
        showToast('Please select a city', 'error');
        return;
    }
    if (!trueColor) {
        showToast('True Color image is required', 'error');
        return;
    }

    const formData = new FormData();
    formData.append('city', city);
    formData.append('true_color', trueColor);

    const falseColor = document.getElementById('false-color-input')?.files[0];
    const ndvi = document.getElementById('ndvi-input')?.files[0];
    if (falseColor) formData.append('false_color', falseColor);
    if (ndvi) formData.append('ndvi', ndvi);

    setLoading(btn, true);
    try {
        const res = await fetch('/api/upload-images', { method: 'POST', body: formData });
        const data = await res.json();

        if (data.success) {
            sessionStorage.setItem('preprocessingData', JSON.stringify(data));
            sessionStorage.setItem('selectedCity', city);
            showToast('Images processed successfully!', 'success');
            setTimeout(() => window.location.href = '/preprocessing', 800);
        } else {
            showToast(data.error || 'Upload failed', 'error');
        }
    } catch (err) {
        showToast('Network error: ' + err.message, 'error');
    } finally {
        setLoading(btn, false);
    }
}


// ═══════════ PREPROCESSING PAGE ═══════════

function initPreprocessing() {
    const data = JSON.parse(sessionStorage.getItem('preprocessingData') || 'null');
    if (!data) {
        document.getElementById('preprocessing-results').innerHTML =
            '<div class="card" style="text-align:center;padding:4rem"><h3>No Data</h3><p style="color:var(--text-muted);margin-top:1rem">Please <a href="/upload" style="color:var(--accent)">upload images</a> first.</p></div>';
        return;
    }

    renderPreprocessingResults(data);
}

function renderPreprocessingResults(data) {
    const container = document.getElementById('preprocessing-results');

    // City header
    document.getElementById('pp-city')?.textContent && (document.getElementById('pp-city').textContent = data.city);

    // Stats cards
    const statsHtml = `
        <div class="stats-grid" style="padding:0;margin-bottom:2rem">
            <div class="card stat-card">
                <div class="stat-icon">🌿</div>
                <div class="stat-value">${(data.stats.ndvi.mean).toFixed(3)}</div>
                <div class="stat-label">Mean NDVI</div>
            </div>
            <div class="card stat-card">
                <div class="stat-icon">💧</div>
                <div class="stat-value">${(data.stats.ndwi.mean).toFixed(3)}</div>
                <div class="stat-label">Mean NDWI</div>
            </div>
            <div class="card stat-card">
                <div class="stat-icon">🌳</div>
                <div class="stat-value">${data.stats.vegetation_coverage.toFixed(1)}%</div>
                <div class="stat-label">Veg Coverage</div>
            </div>
            <div class="card stat-card">
                <div class="stat-icon">🌊</div>
                <div class="stat-value">${data.stats.water_coverage.toFixed(1)}%</div>
                <div class="stat-label">Water Coverage</div>
            </div>
        </div>
    `;

    // Overlays
    const overlaysHtml = `
        <h3 style="margin-bottom:1.5rem;font-family:'Space Grotesk',sans-serif">📷 Processed Overlays</h3>
        <div class="overlays-grid">
            <div class="card overlay-card">
                <img src="${data.overlays.ndvi}" alt="NDVI">
                <h4>NDVI Map</h4>
                <p style="font-size:0.75rem;color:var(--text-muted)">Min: ${data.stats.ndvi.min.toFixed(3)} | Max: ${data.stats.ndvi.max.toFixed(3)}</p>
            </div>
            <div class="card overlay-card">
                <img src="${data.overlays.ndwi}" alt="NDWI">
                <h4>NDWI Map</h4>
                <p style="font-size:0.75rem;color:var(--text-muted)">Min: ${data.stats.ndwi.min.toFixed(3)} | Max: ${data.stats.ndwi.max.toFixed(3)}</p>
            </div>
            <div class="card overlay-card">
                <img src="${data.overlays.vegetation}" alt="Vegetation">
                <h4>Vegetation Flag</h4>
                <p style="font-size:0.75rem;color:var(--text-muted)">${data.stats.vegetation_coverage.toFixed(1)}% coverage</p>
            </div>
            <div class="card overlay-card">
                <img src="${data.overlays.water}" alt="Water">
                <h4>Water Flag</h4>
                <p style="font-size:0.75rem;color:var(--text-muted)">${data.stats.water_coverage.toFixed(1)}% coverage</p>
            </div>
        </div>
    `;

    // Detailed stats
    const detailHtml = `
        <div class="card" style="margin-top:2rem">
            <h3 style="margin-bottom:1rem">📊 Detailed Statistics</h3>
            <div class="data-table-wrap" style="max-height:300px;overflow:auto">
                <table class="data-table">
                    <thead>
                        <tr>
                            <th>Metric</th><th>Min</th><th>Max</th><th>Mean</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr><td>NDVI</td><td>${data.stats.ndvi.min.toFixed(4)}</td><td>${data.stats.ndvi.max.toFixed(4)}</td><td>${data.stats.ndvi.mean.toFixed(4)}</td></tr>
                        <tr><td>NDWI</td><td>${data.stats.ndwi.min.toFixed(4)}</td><td>${data.stats.ndwi.max.toFixed(4)}</td><td>${data.stats.ndwi.mean.toFixed(4)}</td></tr>
                        <tr><td>Soil Moisture</td><td>${data.stats.soil_moisture.min.toFixed(4)}</td><td>${data.stats.soil_moisture.max.toFixed(4)}</td><td>${data.stats.soil_moisture.mean.toFixed(4)}</td></tr>
                        <tr><td>Heat Index</td><td>${data.stats.heat_index.min.toFixed(2)}</td><td>${data.stats.heat_index.max.toFixed(2)}</td><td>${data.stats.heat_index.mean.toFixed(2)}</td></tr>
                        <tr><td>Pollution Proxy</td><td>${data.stats.pollution_proxy.min.toFixed(2)}</td><td>${data.stats.pollution_proxy.max.toFixed(2)}</td><td>${data.stats.pollution_proxy.mean.toFixed(2)}</td></tr>
                        <tr><td>Env Score</td><td>${data.stats.env_score.min.toFixed(2)}</td><td>${data.stats.env_score.max.toFixed(2)}</td><td>${data.stats.env_score.mean.toFixed(2)}</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    `;

    // Pixel table
    const pixelRows = (data.pixel_data || []).map(p => `
        <tr>
            <td>${p.latitude}</td><td>${p.longitude}</td>
            <td>${p.ndvi.toFixed(4)}</td><td>${p.ndwi.toFixed(4)}</td>
            <td>${p.veg_flag}</td><td>${p.water_flag}</td>
            <td>${p.soil_moisture.toFixed(4)}</td><td>${p.pollution.toFixed(2)}</td>
            <td>${p.heat_index.toFixed(2)}</td><td>${p.env_score.toFixed(2)}</td>
        </tr>
    `).join('');

    const pixelTableHtml = `
        <div class="card" style="margin-top:2rem">
            <h3 style="margin-bottom:1rem">🗂️ Pixel-Level Features (${data.stats.resolution} · Sampled)</h3>
            <div class="data-table-wrap" style="max-height:400px;overflow:auto">
                <table class="data-table">
                    <thead>
                        <tr>
                            <th>Lat</th><th>Lng</th><th>NDVI</th><th>NDWI</th>
                            <th>Veg</th><th>Water</th><th>Moisture</th><th>Pollution</th>
                            <th>Heat Idx</th><th>Env Score</th>
                        </tr>
                    </thead>
                    <tbody>${pixelRows}</tbody>
                </table>
            </div>
        </div>
    `;

    container.innerHTML = statsHtml + overlaysHtml + detailHtml + pixelTableHtml;

    // ML Results card
    if (data.ml_results) {
        const ml = data.ml_results;
        const mlHtml = `
            <div class="card" style="margin-top:2rem;border-left:4px solid ${ml.risk_level === 'HIGH' ? 'var(--danger)' : ml.risk_level === 'MEDIUM' ? 'var(--warning)' : 'var(--success)'}">
                <h3 style="margin-bottom:1rem">🤖 ML Model Predictions</h3>
                <div class="stats-grid" style="padding:0;grid-template-columns:repeat(3,1fr)">
                    <div>
                        <div style="font-size:0.75rem;color:var(--text-muted);text-transform:uppercase">Risk Level</div>
                        <div style="font-size:1.5rem;font-weight:700;margin-top:0.25rem">${ml.risk_level}</div>
                    </div>
                    <div>
                        <div style="font-size:0.75rem;color:var(--text-muted);text-transform:uppercase">Hotspot Severity</div>
                        <div style="font-size:1.5rem;font-weight:700;margin-top:0.25rem">${ml.hotspot_severity}</div>
                    </div>
                    <div>
                        <div style="font-size:0.75rem;color:var(--text-muted);text-transform:uppercase">Anomaly</div>
                        <div style="font-size:1.5rem;font-weight:700;margin-top:0.25rem">${ml.anomaly_flag ? '⚠️ Yes' : '✅ No'}</div>
                    </div>
                </div>
            </div>
        `;
        container.innerHTML += mlHtml;
    }

    // Navigate button
    container.innerHTML += `
        <div style="display:flex;gap:1rem;margin-top:2rem;justify-content:center">
            <a href="/analytics" class="btn btn-primary btn-lg">View Analytics →</a>
            <a href="/llm-summary" class="btn btn-secondary btn-lg">Get Action Plan 🤖</a>
        </div>
    `;
}


// ═══════════ ANALYTICS PAGE ═══════════

function initAnalytics() {
    loadCityComparison();
    const city = sessionStorage.getItem('selectedCity');
    if (city) loadCityAnalytics(city);
}

async function loadCityComparison() {
    try {
        const res = await fetch('/api/city-comparison');
        const data = await res.json();
        if (data.success) renderComparison(data.cities);
    } catch (err) {
        console.error('Comparison error:', err);
    }
}

function renderComparison(cities) {
    const container = document.getElementById('comparison-container');
    if (!container) return;

    container.innerHTML = cities.map(c => `
        <div class="card card-glow city-comparison-card" onclick="loadCityAnalytics('${c.city.toLowerCase()}')" style="cursor:pointer">
            <div class="city-header">
                <div class="city-icon">🏙️</div>
                <div>
                    <div class="city-name">${c.city}</div>
                    <span class="badge ${c.risk_level === 'HIGH' ? 'badge-critical' : c.risk_level === 'MEDIUM' ? 'badge-high' : 'badge-low'}">${c.risk_level}</span>
                </div>
            </div>
            <div class="city-metric"><span class="metric-label">Temperature</span><span class="metric-value">${c.temperature}°C</span></div>
            <div class="city-metric"><span class="metric-label">Pollution Index</span><span class="metric-value">${c.pollution_index.toFixed(1)}</span></div>
            <div class="city-metric"><span class="metric-label">Vegetation</span><span class="metric-value">${c.vegetation_index}</span></div>
            <div class="city-metric"><span class="metric-label">Soil Moisture</span><span class="metric-value">${c.soil_moisture}</span></div>
            <div class="city-metric"><span class="metric-label">Heat Index</span><span class="metric-value">${c.heat_index}</span></div>
            <div class="city-metric"><span class="metric-label">Risk Score</span><span class="metric-value">${c.risk_score}</span></div>
            ${c.is_anomaly ? '<div style="margin-top:0.5rem;color:var(--danger);font-size:0.8rem">⚠️ Anomaly Detected</div>' : ''}
        </div>
    `).join('');
}

async function loadCityAnalytics(city) {
    sessionStorage.setItem('selectedCity', city);
    const detailContainer = document.getElementById('city-detail');
    if (!detailContainer) return;

    detailContainer.innerHTML = '<div style="text-align:center;padding:2rem"><span class="loading-spinner"></span> Loading analytics...</div>';

    const formData = new FormData();
    formData.append('city', city);

    try {
        const res = await fetch('/analyze', { method: 'POST', body: formData });
        const data = await res.json();

        if (data.success) {
            sessionStorage.setItem('analysisResults', JSON.stringify(data));
            renderCityAnalytics(data, detailContainer);
        } else {
            detailContainer.innerHTML = `<div class="card" style="color:var(--danger)">${data.error}</div>`;
        }
    } catch (err) {
        detailContainer.innerHTML = `<div class="card" style="color:var(--danger)">${err.message}</div>`;
    }
}

function renderCityAnalytics(data, container) {
    const env = data.environmental_data;
    const ml = data.ml_results;

    let html = `
        <div class="section-header" style="text-align:left;margin-bottom:1.5rem">
            <h2>📍 ${data.city.charAt(0).toUpperCase() + data.city.slice(1)} — Detailed Analysis</h2>
            <p>${data.location.zone_name} · Zone ${data.location.zone}</p>
        </div>

        <div class="stats-grid" style="padding:0;margin-bottom:2rem">
            <div class="card stat-card"><div class="stat-icon">🌡️</div><div class="stat-value">${env.temperature}°C</div><div class="stat-label">Temperature</div></div>
            <div class="card stat-card"><div class="stat-icon">🌿</div><div class="stat-value">${env.vegetation_index}</div><div class="stat-label">Vegetation</div></div>
            <div class="card stat-card"><div class="stat-icon">🏭</div><div class="stat-value">${env.pollution_index.toFixed(0)}</div><div class="stat-label">Pollution AQI</div></div>
            <div class="card stat-card"><div class="stat-icon">⚠️</div><div class="stat-value">${ml.risk.risk_level}</div><div class="stat-label">Risk Level</div></div>
        </div>
    `;

    // Issues
    if (data.issues && data.issues.length) {
        html += '<div class="card" style="margin-bottom:2rem"><h3 style="margin-bottom:1rem">⚡ Detected Issues</h3>';
        data.issues.forEach(issue => {
            const severity = issue.severity === 'CRITICAL' ? 'critical' : issue.severity === 'HIGH' ? 'high' : issue.severity === 'MODERATE' ? 'moderate' : 'low';
            html += `
                <div class="action-plan-card ${severity}" style="margin-bottom:0.75rem">
                    <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.25rem">
                        <span class="badge badge-${severity}">${issue.severity}</span>
                        <h4>${issue.title}</h4>
                    </div>
                    <p>${issue.detail}</p>
                </div>
            `;
        });
        html += '</div>';
    }

    // Map
    html += `
        <div class="analytics-grid" style="margin-bottom:2rem">
            <div class="card">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem">
                    <h3 style="margin:0">🗺️ Location Map</h3>
                </div>
                <div class="map-controls">
                    <button class="map-btn" onclick="toggleMapLayer(event, 'hotspot')">🔥 Hotspots</button>
                    <button class="map-btn" onclick="toggleMapLayer(event, 'vegetation')">🌿 Vegetation</button>
                    <button class="map-btn" onclick="toggleMapLayer(event, 'risk')">⚠️ Risk Zones</button>
                    <button class="map-btn" onclick="toggleMapLayer(event, 'pollution')">🏭 Pollution</button>
                </div>
                <div id="analytics-map" class="viz-container"></div>
            </div>
            <div class="card">
                <h3 style="margin-bottom:1rem">📈 Temperature Trend</h3>
                <div class="chart-wrap"><canvas id="analytics-temp-chart"></canvas></div>
            </div>
        </div>
    `;

    // Pollution breakdown
    html += `
        <div class="card" style="margin-bottom:2rem">
            <h3 style="margin-bottom:1rem">📊 Pollution Breakdown</h3>
            <div class="chart-wrap"><canvas id="analytics-poll-chart"></canvas></div>
        </div>
    `;

    // Action Plan button
    html += `
        <div style="display:flex;gap:1rem;margin-top:2rem;justify-content:center">
            <a href="/llm-summary" class="btn btn-primary btn-lg">🤖 View Action Plan →</a>
            <a href="/upload" class="btn btn-secondary btn-lg">📤 Upload Images</a>
        </div>
    `;

    container.innerHTML = html;

    // Init map
    setTimeout(() => {
        try {
            if (window._appMap) {
                window._appMap.remove();
                window._appMap = null;
            }
            const map = L.map('analytics-map').setView([data.location.latitude, data.location.longitude], 12);
            window._appMap = map;

            // Use Esri World Imagery for colorful satellite view
            L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
                attribution: 'Tiles &copy; Esri &mdash; Source: Esri, i-cubed, USDA, USGS, AEX, GeoEye, Getmapping, Aerogrid, IGN, IGP, UPR-EGP, and the GIS User Community',
                maxZoom: 18
            }).addTo(map);

            L.marker([data.location.latitude, data.location.longitude])
                .addTo(map)
                .bindPopup(`<b>${data.city.toUpperCase()}</b><br>Temp: ${env.temperature}°C<br>AQI: ${env.pollution_index.toFixed(0)}`);
        } catch (e) { console.log('Map error:', e); }
    }, 200);

    // Temp chart
    if (ml.temperature_trend) {
        const ctx = document.getElementById('analytics-temp-chart');
        if (ctx) {
            const history = ml.temperature_trend.last_3_months || [];
            const preds = ml.temperature_trend.predictions_15d || [];
            new Chart(ctx, {
                type: 'line',
                data: {
                    labels: [...history.map(d => d.label), ...preds.map(d => d.label)],
                    datasets: [{
                        label: 'Historical',
                        data: [...history.map(d => d.temperature), ...Array(preds.length).fill(null)],
                        borderColor: '#3b82f6',
                        backgroundColor: 'rgba(59,130,246,0.1)',
                        fill: true, tension: 0.4
                    }, {
                        label: 'Predicted',
                        data: [...Array(history.length).fill(null), ...preds.map(d => d.temperature)],
                        borderColor: '#f59e0b',
                        borderDash: [5, 5],
                        tension: 0.4
                    }]
                },
                options: {
                    responsive: true, maintainAspectRatio: false,
                    plugins: { legend: { labels: { color: '#94a3b8' } } },
                    scales: {
                        x: { ticks: { color: '#64748b', maxTicksLimit: 10 }, grid: { color: 'rgba(255,255,255,0.03)' } },
                        y: { ticks: { color: '#64748b' }, grid: { color: 'rgba(255,255,255,0.03)' } }
                    }
                }
            });
        }
    }

    // Pollution chart
    if (env.pollution_details) {
        const pctx = document.getElementById('analytics-poll-chart');
        if (pctx) {
            new Chart(pctx, {
                type: 'bar',
                data: {
                    labels: Object.keys(env.pollution_details),
                    datasets: [{
                        label: 'Concentration',
                        data: Object.values(env.pollution_details),
                        backgroundColor: ['#ef4444', '#f59e0b', '#3b82f6', '#8b5cf6', '#06b6d4'],
                        borderRadius: 8,
                    }]
                },
                options: {
                    responsive: true, maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { ticks: { color: '#94a3b8' }, grid: { display: false } },
                        y: { ticks: { color: '#64748b' }, grid: { color: 'rgba(255,255,255,0.03)' } }
                    }
                }
            });
        }
    }
}


// ═══════════ LLM SUMMARY PAGE ═══════════

function initLLM() {
    const city = sessionStorage.getItem('selectedCity');
    const select = document.getElementById('llm-city-select');
    if (city && select) {
        // Capitalize first letter to match option values
        const formatted = city.charAt(0).toUpperCase() + city.slice(1).toLowerCase();
        // Try to match the option
        for (let i = 0; i < select.options.length; i++) {
            if (select.options[i].value.toLowerCase() === city.toLowerCase()) {
                select.value = select.options[i].value;
                // Auto-generate the action plan
                setTimeout(() => generateSummary(), 300);
                break;
            }
        }
    }
}

async function generateSummary() {
    const city = document.getElementById('llm-city-select')?.value;
    const btn = document.getElementById('generate-btn');
    const container = document.getElementById('llm-results');

    if (!city) {
        showToast('Please select a city', 'error');
        return;
    }

    setLoading(btn, true);
    container.innerHTML = '<div style="text-align:center;padding:3rem"><span class="loading-spinner"></span> Generating AI summary...</div>';

    try {
        const res = await fetch('/api/llm-summary', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ city })
        });
        const data = await res.json();

        if (data.success) {
            renderLLMResults(data, container);
            showToast('Action plan generated!', 'success');
        } else {
            container.innerHTML = `<div class="card" style="color:var(--danger)">${data.error}</div>`;
        }
    } catch (err) {
        container.innerHTML = `<div class="card" style="color:var(--danger)">Error: ${err.message}</div>`;
    } finally {
        setLoading(btn, false);
    }
}

function renderLLMResults(data, container) {
    const plan = data.action_plan;
    const env = data.environmental_data;

    let html = `
        <div class="card" style="margin-bottom:2rem;border-left:4px solid ${plan.risk_level === 'HIGH' ? 'var(--danger)' : plan.risk_level === 'MEDIUM' ? 'var(--warning)' : 'var(--success)'}">
            <h3 style="margin-bottom:1rem">${plan.summary}</h3>
            <div class="stats-grid" style="padding:0;grid-template-columns:repeat(4,1fr)">
                <div><div style="font-size:0.7rem;color:var(--text-muted)">Temperature</div><div style="font-weight:700">${env.temperature}°C</div></div>
                <div><div style="font-size:0.7rem;color:var(--text-muted)">Pollution</div><div style="font-weight:700">${env.pollution_index.toFixed(0)}</div></div>
                <div><div style="font-size:0.7rem;color:var(--text-muted)">Vegetation</div><div style="font-weight:700">${env.vegetation_index}</div></div>
                <div><div style="font-size:0.7rem;color:var(--text-muted)">Moisture</div><div style="font-weight:700">${env.soil_moisture}</div></div>
            </div>
        </div>
    `;

    // Problems
    if (plan.problems && plan.problems.length) {
        html += '<h3 style="margin-bottom:1rem">🔍 Identified Problems</h3>';
        plan.problems.forEach((prob, i) => {
            html += `<div class="card action-plan-card" style="margin-bottom:1rem"><h4>${prob}</h4>`;
            if (plan.causes[i]) html += `<p style="margin-top:0.5rem"><strong>Cause:</strong> ${plan.causes[i]}</p>`;
            if (plan.impacts[i]) html += `<p><strong>Impact:</strong> ${plan.impacts[i]}</p>`;
            html += '</div>';
        });
    }

    // Solutions
    if (plan.solutions && plan.solutions.length) {
        html += '<h3 style="margin:2rem 0 1rem">✅ Recommended Actions</h3>';
        plan.solutions.forEach(sol => {
            html += `<div class="card action-plan-card low" style="margin-bottom:0.75rem"><p>${sol}</p></div>`;
        });
    }

    // Download button
    html += `
        <div style="display:flex;gap:1rem;margin-top:2rem;justify-content:center">
            <button class="btn btn-primary" onclick="downloadSummaryCSV()">📥 Download CSV</button>
            <button class="btn btn-secondary" onclick="window.print()">🖨️ Print Report</button>
        </div>
    `;

    container.innerHTML = html;
}

function downloadSummaryCSV() {
    const city = document.getElementById('llm-city-select')?.value || 'unknown';
    const rows = [
        ['City', 'Section', 'Content'],
    ];

    // Get the rendered text
    document.querySelectorAll('.action-plan-card').forEach(card => {
        const h = card.querySelector('h4')?.textContent || '';
        const p = card.querySelector('p')?.textContent || '';
        rows.push([city, h, p.replace(/,/g, ';')]);
    });

    const csv = rows.map(r => r.join(',')).join('\n');
    const blob = new Blob([csv], { type: 'text/csv' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${city}_action_plan.csv`;
    a.click();
    showToast('CSV downloaded!', 'success');
}


// ═══════════ CITY INPUT (HOME PAGE) ═══════════

function initCityInput() {
    const input = document.getElementById('city-input');
    const list = document.getElementById('city-list');
    if (!input || !list) return;

    const cities = ['Ahmedabad', 'Surat', 'Vadodara', 'Rajkot'];

    input.addEventListener('input', () => {
        const val = input.value.toLowerCase();
        const filtered = cities.filter(c => c.toLowerCase().includes(val));
        list.innerHTML = filtered.map(c =>
            `<div style="padding:0.75rem 1rem;cursor:pointer;font-size:0.9rem;border-bottom:1px solid rgba(255,255,255,0.05)" 
                  onmouseover="this.style.background='rgba(59,130,246,0.1)'" 
                  onmouseout="this.style.background=''" 
                  onclick="document.getElementById('city-input').value='${c}';document.getElementById('city-list').innerHTML=''">${c}</div>`
        ).join('');
    });

    input.addEventListener('blur', () => setTimeout(() => list.innerHTML = '', 200));
}

function submitAnalysis() {
    const city = document.getElementById('city-input')?.value;
    if (!city) {
        showToast('Enter a city name', 'error');
        return;
    }
    sessionStorage.setItem('selectedCity', city);
    window.location.href = '/analytics';
}

// ═══════════ MAP CONTROLS ═══════════

function generateCircleData(lat, lng, type, envData, mlData) {
    const circles = [];
    let spread = 0.08;
    let count = 10;
    let radiusBase = 1500; // base radius in meters

    if (type === 'hotspot') {
        count = 5;
        spread = 0.05;
        radiusBase = 2000;
    } else if (type === 'vegetation') {
        count = 15;
        radiusBase = 800;
    } else if (type === 'pollution') {
        count = 8;
        spread = 0.1;
        radiusBase = 2500;
    } else if (type === 'risk') {
        count = 6;
        spread = 0.07;
        radiusBase = 3000;
    }

    // Use actual metrics to bias the High/Medium/Low distribution
    let score = 0.5; // 0 to 1, higher means worse (more red)
    const temp = envData.temperature || 30;
    const aqi = envData.pollution_index || 60;
    const veg = envData.vegetation_index || 0.4;
    const riskLevel = (mlData.risk && mlData.risk.risk_level) ? mlData.risk.risk_level : 'MEDIUM';

    if (type === 'hotspot') score = temp > 35 ? 0.8 : (temp > 28 ? 0.5 : 0.2);
    if (type === 'pollution') score = aqi > 100 ? 0.9 : (aqi > 50 ? 0.6 : 0.2);
    if (type === 'vegetation') score = veg < 0.2 ? 0.9 : (veg < 0.5 ? 0.5 : 0.1); // Low veg is bad (red)
    if (type === 'risk') score = riskLevel === 'HIGH' ? 0.9 : (riskLevel === 'MEDIUM' ? 0.5 : 0.1);

    for (let i = 0; i < count; i++) {
        const offsetLat = (Math.random() - 0.5) * spread;
        const offsetLng = (Math.random() - 0.5) * spread;
        const radius = radiusBase * (0.5 + Math.random());
        
        const rnd = Math.random();
        let level = 'LOW';
        let color = '#22c55e'; // green
        let fillColor = '#4ade80';

        if (rnd < score) {
            level = 'HIGH';
            color = '#ef4444'; // red
            fillColor = '#f87171';
        } else if (rnd < score + 0.3) {
            level = 'MEDIUM';
            color = '#eab308'; // yellow
            fillColor = '#fde047';
        }

        circles.push({
            lat: lat + offsetLat,
            lng: lng + offsetLng,
            radius: radius,
            color: color,
            fillColor: fillColor,
            level: level
        });
    }
    return circles;
}

window.toggleMapLayer = function(event, layerType) {
    if (!window._appMap) return;
    
    // Remove existing layer
    if (window._currentCircles) {
        window._appMap.removeLayer(window._currentCircles);
    }

    // Toggle button active state
    document.querySelectorAll('.map-btn').forEach(btn => btn.classList.remove('active'));
    if (event && event.target) {
        event.target.classList.add('active');
    }

    const data = JSON.parse(sessionStorage.getItem('analysisResults') || '{}');
    if (!data.location) return;

    const lat = data.location.latitude;
    const lng = data.location.longitude;
    const envData = data.environmental_data || {};
    const mlData = data.ml_results || {};

    const circleData = generateCircleData(lat, lng, layerType, envData, mlData);
    
    // Create FeatureGroup for circles
    const circleLayer = L.featureGroup();

    circleData.forEach(c => {
        const circle = L.circle([c.lat, c.lng], {
            color: c.color,
            fillColor: c.fillColor,
            fillOpacity: 0.5,
            weight: 2,
            radius: c.radius
        });

        const labelStr = layerType.charAt(0).toUpperCase() + layerType.slice(1);
        circle.bindPopup(`<b>${labelStr} Zone</b><br>Severity Classification: <strong style="color:${c.color}">${c.level}</strong>`);
        
        circle.addTo(circleLayer);
    });

    circleLayer.addTo(window._appMap);
    window._currentCircles = circleLayer;
};
