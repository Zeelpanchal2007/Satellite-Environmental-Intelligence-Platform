import os

ACTION_PLAN_HTML = """
<!-- Enhanced Action Plan Content -->
<div class="container" style="max-width: 900px; margin: 0 auto; padding: 2rem">
    
    <!-- Executive Summary -->
    <div class="executive-summary-card">
        <div class="summary-header">
            <h2>🎯 Executive Summary</h2>
            <button class="btn-download-report">
                <span>📥</span>
                Download Full Report (PDF)
            </button>
        </div>
        <div class="summary-content">
            <p class="summary-text">
                Based on multi-satellite environmental analysis of <strong id="city-name-summary">Ahmedabad</strong>, 
                this action plan identifies <strong>3 critical intervention zones</strong> requiring immediate 
                action. Satellite data from MODIS, Sentinel-2, and Landsat-8 reveals accelerating environmental 
                degradation patterns that demand coordinated municipal response within the next 6 months.
            </p>
            <div class="summary-stats">
                <div class="summary-stat">
                    <span class="stat-number">₹12.4 Cr</span>
                    <span class="stat-label">Estimated Budget</span>
                </div>
                <div class="summary-stat">
                    <span class="stat-number">6-12</span>
                    <span class="stat-label">Months Timeline</span>
                </div>
                <div class="summary-stat">
                    <span class="stat-number">18.2 km²</span>
                    <span class="stat-label">Area Covered</span>
                </div>
            </div>
        </div>
    </div>

    <!-- Priority 1: CRITICAL -->
    <div class="action-plan-step priority-critical">
        <div class="priority-badge critical">
            <span class="priority-icon">🚨</span>
            <span>PRIORITY 1 - CRITICAL</span>
        </div>
        
        <h2>Mitigate Industrial Zone-3 Urban Heat Island</h2>
        
        <div class="satellite-evidence-section">
            <h3>📡 Satellite Evidence</h3>
            <div class="evidence-grid">
                <div class="evidence-item">
                    <div class="evidence-header">
                        <span class="evidence-source">MODIS Terra LST</span>
                        <span class="evidence-date">March 15, 2025</span>
                    </div>
                    <div class="evidence-image-container">
                        <div class="evidence-image-placeholder">
                            <span style="font-size: 3rem">🛰️</span>
                            <p>Thermal Satellite Imagery</p>
                        </div>
                        <div class="evidence-overlay-stats">
                            <div class="overlay-stat">
                                <span class="overlay-label">Peak LST</span>
                                <span class="overlay-value">48.2°C</span>
                            </div>
                            <div class="overlay-stat">
                                <span class="overlay-label">vs Baseline</span>
                                <span class="overlay-value critical">+6.8°C</span>
                            </div>
                        </div>
                    </div>
                    <p class="evidence-caption">
                        Land Surface Temperature anomaly +6.8°C above seasonal baseline. 
                        Hotspot area: 4.2 km² industrial belt.
                    </p>
                </div>

                <div class="evidence-item">
                    <div class="evidence-header">
                        <span class="evidence-source">Sentinel-2 NDVI</span>
                        <span class="evidence-date">March 15, 2025</span>
                    </div>
                    <div class="evidence-image-container">
                        <div class="evidence-image-placeholder">
                            <span style="font-size: 3rem">🌿</span>
                            <p>Vegetation Index Map</p>
                        </div>
                        <div class="evidence-overlay-stats">
                            <div class="overlay-stat">
                                <span class="overlay-label">Avg NDVI</span>
                                <span class="overlay-value">0.18</span>
                            </div>
                            <div class="overlay-stat">
                                <span class="overlay-label">Classification</span>
                                <span class="overlay-value critical">Barren</span>
                            </div>
                        </div>
                    </div>
                    <p class="evidence-caption">
                        NDVI: 0.18 indicates severe vegetation deficit. 
                        Green cover < 12% within thermal hotspot zone.
                    </p>
                </div>
            </div>

            <div class="coordinates-box">
                <h4>📍 Precise Location Coordinates</h4>
                <div class="coord-display">
                    <span class="coord-label">Center Point:</span>
                    <span class="coord-value">23.0408°N, 72.5675°E</span>
                    <button class="btn-view-map-small">View on Map →</button>
                </div>
                <div class="coord-display">
                    <span class="coord-label">Affected Area:</span>
                    <span class="coord-value">4.2 km² polygon</span>
                    <button class="btn-view-map-small">Download KML →</button>
                </div>
            </div>
        </div>

        <div class="recommendation-section">
            <h3>💡 Recommended Actions</h3>
            <div class="action-items">
                <div class="action-item">
                    <div class="action-header">
                        <span class="action-number">1</span>
                        <h4>Emergency Green Belt Installation</h4>
                    </div>
                    <p class="action-description">
                        Plant 15,000 native tree saplings in 500m buffer zone around industrial perimeter. 
                    </p>
                    <div class="action-metrics">
                        <div class="action-metric"><span class="metric-icon">💰</span><span class="metric-text">Cost: ₹4.2 Cr</span></div>
                        <div class="action-metric"><span class="metric-icon">⏱️</span><span class="metric-text">Timeline: 3 months</span></div>
                        <div class="action-metric"><span class="metric-icon">📊</span><span class="metric-text">Impact: -2.5°C LST</span></div>
                    </div>
                </div>
                <div class="action-item">
                    <div class="action-header">
                        <span class="action-number">2</span>
                        <h4>Cool Roof Initiative for Industrial Units</h4>
                    </div>
                    <p class="action-description">
                        Mandate high-albedo reflective coatings on 180 industrial rooftops (total area: 2.1 km²). Target: 70% solar reflectance.
                    </p>
                    <div class="action-metrics">
                        <div class="action-metric"><span class="metric-icon">💰</span><span class="metric-text">Cost: ₹3.8 Cr</span></div>
                        <div class="action-metric"><span class="metric-icon">⏱️</span><span class="metric-text">Timeline: 6 months</span></div>
                        <div class="action-metric"><span class="metric-icon">📊</span><span class="metric-text">Impact: -1.8°C LST</span></div>
                    </div>
                </div>
                <div class="action-item">
                    <div class="action-header">
                        <span class="action-number">3</span>
                        <h4>Real-Time Satellite Monitoring Dashboard</h4>
                    </div>
                    <p class="action-description">
                        Deploy automated LST & NDVI tracking system with monthly Sentinel-2 updates. 
                    </p>
                    <div class="action-metrics">
                        <div class="action-metric"><span class="metric-icon">💰</span><span class="metric-text">Cost: ₹0.8 Cr</span></div>
                        <div class="action-metric"><span class="metric-icon">⏱️</span><span class="metric-text">Timeline: 1 month</span></div>
                    </div>
                </div>
            </div>
        </div>

        <div class="impact-projection">
            <h3>📈 Projected Impact (12 months)</h3>
            <div class="projection-grid">
                <div class="projection-card"><span class="projection-icon">🌡️</span><span class="projection-value">-4.3°C</span><span class="projection-label">LST Reduction</span></div>
                <div class="projection-card"><span class="projection-icon">🌿</span><span class="projection-value">+28%</span><span class="projection-label">Green Cover</span></div>
                <div class="projection-card"><span class="projection-icon">💨</span><span class="projection-value">-18%</span><span class="projection-label">PM Level</span></div>
                <div class="projection-card"><span class="projection-icon">💧</span><span class="projection-value">+12%</span><span class="projection-label">Water Recharge</span></div>
            </div>
        </div>
    </div>

    <!-- Priority 2: HIGH -->
    <div class="action-plan-step priority-high">
        <div class="priority-badge high">
            <span class="priority-icon">⚠️</span>
            <span>PRIORITY 2 - HIGH</span>
        </div>
        
        <h2>Address Eastern Corridor Vegetation Decline</h2>
        
        <div class="satellite-evidence-section">
            <h3>📡 Satellite Evidence</h3>
            <div class="evidence-grid">
                <div class="evidence-item">
                    <div class="evidence-header"><span class="evidence-source">Sentinel-2 Time-Series</span><span class="evidence-date">Jan 2024 - Mar 2025</span></div>
                    <div class="evidence-image-container">
                        <div class="evidence-image-placeholder"><span style="font-size: 3rem">📉</span><p>NDVI Trend Analysis</p></div>
                        <div class="evidence-overlay-stats">
                            <div class="overlay-stat"><span class="overlay-label">NDVI Change</span><span class="overlay-value critical">-18%</span></div>
                            <div class="overlay-stat"><span class="overlay-label">Area</span><span class="overlay-value">3.8 km²</span></div>
                        </div>
                    </div>
                    <p class="evidence-caption">14-month NDVI series shows vegetation degradation. Avg decline: 18%.</p>
                </div>
                <div class="evidence-item">
                    <div class="evidence-header"><span class="evidence-source">Landsat-8 Land Use</span><span class="evidence-date">March 2025</span></div>
                    <div class="evidence-image-container">
                        <div class="evidence-image-placeholder"><span style="font-size: 3rem">🏗️</span><p>Land Cover Change Map</p></div>
                        <div class="evidence-overlay-stats">
                            <div class="overlay-stat"><span class="overlay-label">Green → Urban</span><span class="overlay-value critical">2.4 km²</span></div>
                        </div>
                    </div>
                    <p class="evidence-caption">Land use analysis reveals 2.4 km² vegetation loss to urban sprawl.</p>
                </div>
            </div>

            <div class="coordinates-box">
                <h4>📍 Precise Location Coordinates</h4>
                <div class="coord-display">
                    <span class="coord-label">Center Point:</span>
                    <span class="coord-value">23.0289°N, 72.5892°E</span>
                    <button class="btn-view-map-small">View on Map →</button>
                </div>
            </div>
        </div>

        <div class="recommendation-section">
            <h3>💡 Recommended Actions</h3>
            <div class="action-items">
                <div class="action-item">
                    <div class="action-header"><span class="action-number">1</span><h4>Enforce Development Moratorium in Green Zones</h4></div>
                    <p class="action-description">Halt all new construction permits in identified vegetation stress zones.</p>
                </div>
                <div class="action-item">
                    <div class="action-header"><span class="action-number">2</span><h4>Community Afforestation Drive</h4></div>
                    <p class="action-description">Partner with local communities to plant 8,000 saplings in degraded patches.</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Priority 3: MEDIUM -->
    <div class="action-plan-step priority-medium">
        <div class="priority-badge medium">
            <span class="priority-icon">⚡</span>
            <span>PRIORITY 3 - MEDIUM</span>
        </div>
        
        <h2>Improve Soil Moisture in Agriculture Zone</h2>
        <div class="satellite-evidence-section">
            <h3>📡 Satellite Evidence</h3>
            <div class="evidence-grid">
                <div class="evidence-item">
                    <div class="evidence-header"><span class="evidence-source">SMAP Soil Moisture</span><span class="evidence-date">March 2025</span></div>
                    <div class="evidence-image-container">
                        <div class="evidence-image-placeholder"><span style="font-size: 3rem">💧</span><p>Soil Moisture Map</p></div>
                        <div class="evidence-overlay-stats">
                            <div class="overlay-stat"><span class="overlay-label">Avg Moisture</span><span class="overlay-value">14% v/v</span></div>
                            <div class="overlay-stat"><span class="overlay-label">vs Optimal</span><span class="overlay-value critical">-22%</span></div>
                        </div>
                    </div>
                    <p class="evidence-caption">Data shows deficit of 22% below optimal levels. Affects 6.8 km².</p>
                </div>
            </div>
        </div>
    </div>

    <!-- Implementation Timeline -->
    <div class="implementation-timeline-card">
        <h2>📅 12-Month Implementation Roadmap</h2>
        <div class="timeline-visual">
            <div class="timeline-month">
                <div class="month-label">Month 1-2</div>
                <div class="month-tasks"><div class="task-pill critical">Setup satellite monitor</div><div class="task-pill high">Moratorium</div></div>
            </div>
            <div class="timeline-month">
                <div class="month-label">Month 3-5</div>
                <div class="month-tasks"><div class="task-pill critical">Green belt install</div><div class="task-pill high">Afforestation</div></div>
            </div>
            <div class="timeline-month">
                <div class="month-label">Month 6-9</div>
                <div class="month-tasks"><div class="task-pill critical">Cool roof scale</div><div class="task-pill medium">Irrigation system</div></div>
            </div>
            <div class="timeline-month">
                <div class="month-label">Month 10-12</div>
                <div class="month-tasks"><div class="task-pill medium">Recharge pipes</div><div class="task-pill">Impact assess</div></div>
            </div>
        </div>
    </div>

    <div class="technical-note-card">
        <h3>🔧 Data Harmonization & Processing Pipeline</h3>
        <p style="margin-bottom: 1rem; opacity: 0.8">Harmonizing 6 satellite missions w/ WGS84</p>
        <div class="pipeline-status-grid">
            <div class="pipeline-step"><span class="step-icon">✓</span><div class="step-content"><span class="step-label">Coordinate Harm.</span></div></div>
            <div class="pipeline-step"><span class="step-icon">✓</span><div class="step-content"><span class="step-label">Temporal Align.</span></div></div>
            <div class="pipeline-step"><span class="step-icon">✓</span><div class="step-content"><span class="step-label">Spatial Resamp.</span></div></div>
            <div class="pipeline-step"><span class="step-icon">⚠</span><div class="step-content"><span class="step-label">Cloud Mask</span></div></div>
        </div>
    </div>
</div>
"""

with open('templates/action_plan.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re

# We will replace from <div class="container" ... id="plan-content"> to </div> right before <footer ...>
start_idx = html.find('<div class="container" style="max-width: 800px; margin: 0 auto; min-height: 400px" id="plan-content">')
end_idx = html.find('<footer style="')
if start_idx != -1 and end_idx != -1:
    html = html[:start_idx] + ACTION_PLAN_HTML + "\n\n" + html[end_idx:]

# add jspdf
head_tgt = '</head>'
head_repl = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>\n</head>'
if head_tgt in html:
    html = html.replace(head_tgt, head_repl)

with open('templates/action_plan.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Action Plan HTML updated.")
