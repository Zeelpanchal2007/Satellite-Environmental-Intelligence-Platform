import os
import io

FEATURE_1 = """
<!-- Multi-Satellite Feed Status Panel -->
<section class="satellite-feeds-section">
    <div class="container" style="max-width: 1400px; margin: 0 auto; padding: 2rem 4rem 0">
        <div class="section-header">
            <h2 style="font-family: 'Space Grotesk', sans-serif; margin-bottom: 0.5rem">
                🛰️ Live Satellite Data Feeds
            </h2>
            <p style="opacity: 0.6; font-size: 0.9rem">
                Real-time integration from 6 satellite missions · Updated every 4 hours
            </p>
        </div>
        
        <div class="satellite-grid">
            <div class="feed-card" data-satellite="modis">
                <div class="feed-header">
                    <div class="sat-icon" style="background: var(--sat-modis)">
                        <span style="font-size: 1.2rem">🌍</span>
                    </div>
                    <div class="feed-info">
                        <h4>MODIS Terra</h4>
                        <span class="feed-source">NASA · 1km resolution</span>
                    </div>
                </div>
                <div class="feed-status">
                    <span class="status-badge status-live">
                        <span class="pulse-dot"></span> Live
                    </span>
                    <span class="update-time">Updated 2h ago</span>
                </div>
                <div class="feed-metrics">
                    <div class="metric-item">
                        <span class="metric-label">Data Quality</span>
                        <div class="quality-bar"><div class="quality-fill" style="width: 94%"></div></div>
                        <span class="metric-value">94%</span>
                    </div>
                    <div class="metric-item">
                        <span class="metric-label">Parameters</span>
                        <div class="param-tags">
                            <span class="param-tag">LST</span>
                            <span class="param-tag">NDVI</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="feed-card" data-satellite="sentinel">
                <div class="feed-header">
                    <div class="sat-icon" style="background: var(--sat-sentinel)">
                        <span style="font-size: 1.2rem">🛰️</span>
                    </div>
                    <div class="feed-info">
                        <h4>Sentinel-2</h4>
                        <span class="feed-source">ESA Copernicus · 10m resolution</span>
                    </div>
                </div>
                <div class="feed-status">
                    <span class="status-badge status-live">
                        <span class="pulse-dot"></span> Live
                    </span>
                    <span class="update-time">Updated 4h ago</span>
                </div>
                <div class="feed-metrics">
                    <div class="metric-item">
                        <span class="metric-label">Data Quality</span>
                        <div class="quality-bar"><div class="quality-fill" style="width: 89%"></div></div>
                        <span class="metric-value">89%</span>
                    </div>
                    <div class="metric-item">
                        <span class="metric-label">Parameters</span>
                        <div class="param-tags">
                            <span class="param-tag">RGB</span>
                            <span class="param-tag">NDVI</span>
                            <span class="param-tag">NDWI</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="feed-card" data-satellite="landsat">
                <div class="feed-header">
                    <div class="sat-icon" style="background: var(--sat-landsat)">
                        <span style="font-size: 1.2rem">📡</span>
                    </div>
                    <div class="feed-info">
                        <h4>Landsat-8</h4>
                        <span class="feed-source">USGS · 30m resolution</span>
                    </div>
                </div>
                <div class="feed-status">
                    <span class="status-badge status-delayed">
                        <span class="pulse-dot"></span> Delayed
                    </span>
                    <span class="update-time">Updated 18h ago</span>
                </div>
                <div class="feed-metrics">
                    <div class="metric-item">
                        <span class="metric-label">Data Quality</span>
                        <div class="quality-bar"><div class="quality-fill" style="width: 76%"></div></div>
                        <span class="metric-value">76%</span>
                    </div>
                    <div class="metric-item">
                        <span class="metric-label">Parameters</span>
                        <div class="param-tags">
                            <span class="param-tag">LST</span>
                            <span class="param-tag">True Color</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="feed-card" data-satellite="resourcesat">
                <div class="feed-header">
                    <div class="sat-icon" style="background: var(--sat-resourcesat)">
                        <span style="font-size: 1.2rem">🇮🇳</span>
                    </div>
                    <div class="feed-info">
                        <h4>Resourcesat-2A</h4>
                        <span class="feed-source">ISRO · 5.8m resolution</span>
                    </div>
                </div>
                <div class="feed-status">
                    <span class="status-badge status-live">
                        <span class="pulse-dot"></span> Live
                    </span>
                    <span class="update-time">Updated 6h ago</span>
                </div>
                <div class="feed-metrics">
                    <div class="metric-item">
                        <span class="metric-label">Data Quality</span>
                        <div class="quality-bar"><div class="quality-fill" style="width: 92%"></div></div>
                        <span class="metric-value">92%</span>
                    </div>
                    <div class="metric-item">
                        <span class="metric-label">Parameters</span>
                        <div class="param-tags">
                            <span class="param-tag">LISS-IV</span>
                            <span class="param-tag">AWiFS</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="feed-card" data-satellite="insat">
                <div class="feed-header">
                    <div class="sat-icon" style="background: var(--sat-insat)">
                        <span style="font-size: 1.2rem">☁️</span>
                    </div>
                    <div class="feed-info">
                        <h4>INSAT-3D</h4>
                        <span class="feed-source">ISRO · Geostationary</span>
                    </div>
                </div>
                <div class="feed-status">
                    <span class="status-badge status-live">
                        <span class="pulse-dot"></span> Live
                    </span>
                    <span class="update-time">Updated 1h ago</span>
                </div>
                <div class="feed-metrics">
                    <div class="metric-item">
                        <span class="metric-label">Data Quality</span>
                        <div class="quality-bar"><div class="quality-fill" style="width: 88%"></div></div>
                        <span class="metric-value">88%</span>
                    </div>
                    <div class="metric-item">
                        <span class="metric-label">Parameters</span>
                        <div class="param-tags">
                            <span class="param-tag">Weather</span>
                            <span class="param-tag">Clouds</span>
                        </div>
                    </div>
                </div>
            </div>

            <div class="feed-card" data-satellite="smap">
                <div class="feed-header">
                    <div class="sat-icon" style="background: var(--data-moisture)">
                        <span style="font-size: 1.2rem">💧</span>
                    </div>
                    <div class="feed-info">
                        <h4>SMAP</h4>
                        <span class="feed-source">NASA · 9km resolution</span>
                    </div>
                </div>
                <div class="feed-status">
                    <span class="status-badge status-live">
                        <span class="pulse-dot"></span> Live
                    </span>
                    <span class="update-time">Updated 3h ago</span>
                </div>
                <div class="feed-metrics">
                    <div class="metric-item">
                        <span class="metric-label">Data Quality</span>
                        <div class="quality-bar"><div class="quality-fill" style="width: 91%"></div></div>
                        <span class="metric-value">91%</span>
                    </div>
                    <div class="metric-item">
                        <span class="metric-label">Parameters</span>
                        <div class="param-tags">
                            <span class="param-tag">Soil Moisture</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
"""

FEATURE_2 = """
<!-- ML Analytics Insights Panel -->
<section class="ml-insights-section">
    <div class="container" style="max-width: 1400px; margin: 0 auto; padding: 2rem 4rem">
        <div class="section-header">
            <h2 style="font-family: 'Space Grotesk', sans-serif; margin-bottom: 0.5rem">
                🤖 ML-Driven Environmental Analytics
            </h2>
            <p style="opacity: 0.6; font-size: 0.9rem">
                AI-powered anomaly detection, trend forecasting & spatial clustering
            </p>
        </div>

        <div class="ml-grid">
            <div class="ml-card ml-anomaly">
                <div class="ml-card-header">
                    <div class="ml-icon" style="background: var(--gradient-critical)">
                        <span style="font-size: 1.5rem">⚠️</span>
                    </div>
                    <div>
                        <h3>Anomaly Detection</h3>
                        <span class="ml-model-tag">Isolation Forest</span>
                    </div>
                </div>
                <div class="ml-findings">
                    <div class="finding-item critical">
                        <div class="finding-header">
                            <span class="severity-badge critical">CRITICAL</span>
                            <span class="finding-time">Detected 2h ago</span>
                        </div>
                        <h4>Industrial Zone-3 Temperature Spike</h4>
                        <div class="finding-metrics">
                            <div class="metric-chip">
                                <span class="metric-icon">🌡️</span>
                                <span>+4.2°C above baseline</span>
                            </div>
                            <div class="metric-chip">
                                <span class="metric-icon">📊</span>
                                <span>Anomaly Score: 0.87</span>
                            </div>
                        </div>
                        <p class="finding-description">
                            LST readings show unprecedented deviation from 3-year seasonal average. 
                            Likely cause: Reduced vegetation buffer + increased industrial activity.
                        </p>
                        <button class="btn-investigate">View on Map →</button>
                    </div>

                    <div class="finding-item medium">
                        <div class="finding-header">
                            <span class="severity-badge medium">MEDIUM</span>
                            <span class="finding-time">Detected 6h ago</span>
                        </div>
                        <h4>Eastern Corridor NDVI Drop</h4>
                        <div class="finding-metrics">
                            <div class="metric-chip">
                                <span class="metric-icon">🌿</span>
                                <span>-0.18 NDVI change</span>
                            </div>
                            <div class="metric-chip">
                                <span class="metric-icon">📊</span>
                                <span>Anomaly Score: 0.64</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="ml-card ml-trend">
                <div class="ml-card-header">
                    <div class="ml-icon" style="background: var(--gradient-data)">
                        <span style="font-size: 1.5rem">📈</span>
                    </div>
                    <div>
                        <h3>Predictive Trend Analysis</h3>
                        <span class="ml-model-tag">LSTM Time-Series</span>
                    </div>
                </div>
                <div class="ml-findings">
                    <div class="trend-item">
                        <div class="trend-header">
                            <h4>Vegetation Health Trajectory</h4>
                            <span class="trend-badge declining">↓ Declining</span>
                        </div>
                        <div class="trend-chart-mini">
                            <!-- In script.js we'll link this canvas -->
                            <canvas id="mini-trend-chart"></canvas>
                        </div>
                        <div class="trend-metrics">
                            <div class="trend-metric">
                                <span class="label">Current (Mar 2025)</span>
                                <span class="value">NDVI: 0.42</span>
                            </div>
                            <div class="trend-metric">
                                <span class="label">YoY Change</span>
                                <span class="value decline">-8.2%</span>
                            </div>
                            <div class="trend-metric">
                                <span class="label">Forecast (Mar 2026)</span>
                                <span class="value decline">-15.4%</span>
                            </div>
                        </div>
                        <p class="trend-insight">
                            🔮 <strong>Model Prediction:</strong> Without intervention, vegetation 
                            loss will accelerate. Critical threshold projected in 8 months.
                        </p>
                    </div>

                    <div class="trend-item">
                        <div class="trend-header">
                            <h4>Urban Heat Island Intensity</h4>
                            <span class="trend-badge rising">↑ Rising</span>
                        </div>
                        <div class="trend-metrics">
                            <div class="trend-metric">
                                <span class="label">Current Intensity</span>
                                <span class="value">+3.8°C</span>
                            </div>
                            <div class="trend-metric">
                                <span class="label">6-Month Forecast</span>
                                <span class="value rise">+4.6°C</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="ml-card ml-cluster">
                <div class="ml-card-header">
                    <div class="ml-icon" style="background: var(--gradient-success)">
                        <span style="font-size: 1.5rem">🔥</span>
                    </div>
                    <div>
                        <h3>Hotspot Clustering</h3>
                        <span class="ml-model-tag">DBSCAN Spatial Analysis</span>
                    </div>
                </div>
                <div class="ml-findings">
                    <div class="cluster-summary">
                        <h4>Identified Risk Clusters</h4>
                        <div class="cluster-stats">
                            <div class="cluster-stat">
                                <span class="cluster-count">3</span>
                                <span class="cluster-label">High-Risk Zones</span>
                            </div>
                            <div class="cluster-stat">
                                <span class="cluster-count">7</span>
                                <span class="cluster-label">Medium-Risk Zones</span>
                            </div>
                            <div class="cluster-stat">
                                <span class="cluster-count">12.4 km²</span>
                                <span class="cluster-label">Affected</span>
                            </div>
                        </div>
                    </div>

                    <div class="cluster-list">
                        <div class="cluster-item high-risk">
                            <div class="cluster-header">
                                <span class="cluster-badge high">Cluster A</span>
                                <span class="cluster-area">4.2 km²</span>
                            </div>
                            <div class="cluster-characteristics">
                                <span class="char-tag">High NO₂</span>
                                <span class="char-tag">Low Vegetation</span>
                                <span class="char-tag">Heat Island</span>
                            </div>
                        </div>

                        <div class="cluster-item medium-risk">
                            <div class="cluster-header">
                                <span class="cluster-badge medium">Cluster C</span>
                                <span class="cluster-area">2.1 km²</span>
                            </div>
                            <div class="cluster-characteristics">
                                <span class="char-tag">Vegetation Stress</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <div class="ml-performance-card">
            <h4 style="margin-bottom: 1rem; opacity: 0.7; font-size: 0.85rem">⚙️ Model Performance Metrics</h4>
            <div class="performance-grid">
                <div class="perf-item">
                    <span class="perf-label">Isolation Forest Accuracy</span>
                    <div class="perf-bar"><div class="perf-fill" style="width: 94%"></div></div>
                    <span class="perf-value">94%</span>
                </div>
                <div class="perf-item">
                    <span class="perf-label">LSTM Forecast MAE</span>
                    <div class="perf-bar"><div class="perf-fill" style="width: 87%"></div></div>
                    <span class="perf-value">0.04°C</span>
                </div>
                <div class="perf-item">
                    <span class="perf-label">DBSCAN Validity</span>
                    <div class="perf-bar"><div class="perf-fill" style="width: 91%"></div></div>
                    <span class="perf-value">0.82 Silhouette</span>
                </div>
            </div>
        </div>
    </div>
</section>
"""

FEATURE_3 = """
        <!-- Time-Series Comparison Card -->
        <div class="card time-series-card" style="grid-column: 1 / -1;">
            <div class="card-header-with-controls">
                <div>
                    <h3>📅 Historical Time-Series Analysis</h3>
                    <p style="font-size: 0.8rem; opacity: 0.6; margin-top: 0.25rem">
                        Compare environmental parameters across time · Powered by multi-satellite archives
                    </p>
                </div>
                <div class="time-controls">
                    <select id="ts-parameter" class="ts-select">
                        <option value="ndvi">Vegetation (NDVI)</option>
                        <option value="lst">Land Surface Temp</option>
                        <option value="no2">NO₂ Pollution</option>
                        <option value="moisture">Soil Moisture</option>
                    </select>
                </div>
            </div>

            <div class="timeline-container">
                <div class="timeline-labels">
                    <span class="timeline-label">Jan 2024</span>
                    <span class="timeline-label">Apr 2024</span>
                    <span class="timeline-label">Jul 2024</span>
                    <span class="timeline-label">Oct 2024</span>
                    <span class="timeline-label current">Mar 2025</span>
                </div>
                <input type="range" id="ts-slider" min="0" max="4" value="4" class="timeline-slider">
                <div class="timeline-tick-marks">
                    <span class="tick"></span><span class="tick"></span><span class="tick"></span>
                    <span class="tick"></span><span class="tick"></span>
                </div>
            </div>

            <div class="comparison-view">
                <div class="comparison-side">
                    <div class="comparison-header">
                        <h4 id="date-left">Jan 2024</h4>
                        <span class="satellite-source">Sentinel-2</span>
                    </div>
                    <div class="comparison-map-container" style="background: url('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/9/228/361') center/cover;">
                        <div class="map-overlay-stats">
                            <div class="stat-pill">
                                <span class="stat-label">Avg NDVI</span>
                                <span class="stat-value" id="ndvi-left">0.54</span>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="comparison-divider">
                    <div class="comparison-arrow">→</div>
                    <div class="change-indicator" id="change-indicator">
                        <span class="change-value">-12.3%</span>
                        <span class="change-label">Change</span>
                    </div>
                </div>

                <div class="comparison-side">
                    <div class="comparison-header">
                        <h4 id="date-right">Mar 2025</h4>
                        <span class="satellite-source">Sentinel-2</span>
                    </div>
                    <div class="comparison-map-container" style="background: url('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/9/228/362') center/cover;">
                        <div class="map-overlay-stats">
                            <div class="stat-pill">
                                <span class="stat-label">Avg NDVI</span>
                                <span class="stat-value" id="ndvi-right">0.47</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <div class="analysis-summary">
                <h4>📊 Quantified Changes</h4>
                <div class="analysis-grid">
                    <div class="analysis-item decline">
                        <span class="analysis-icon">🌿</span>
                        <div class="analysis-content">
                            <span class="analysis-label">Vegetation Loss</span>
                            <span class="analysis-value">-12.3% NDVI</span>
                            <span class="analysis-detail">Primarily in eastern industrial zone</span>
                        </div>
                    </div>
                    <div class="analysis-item rise">
                        <span class="analysis-icon">🌡️</span>
                        <div class="analysis-content">
                            <span class="analysis-label">Temperature Rise</span>
                            <span class="analysis-value">+2.8°C</span>
                            <span class="analysis-detail">Urban heat island intensification</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
"""

FEATURE_5 = """
<!-- Data Pipeline Status Panel -->
<section class="data-pipeline-section">
    <div class="container" style="max-width: 1400px; margin: 0 auto; padding: 2rem 4rem">
        <div class="pipeline-card">
            <div class="pipeline-header">
                <h3>🔧 Data Harmonization Pipeline Status</h3>
                <span class="status-badge-live">
                    <span class="pulse-dot"></span> All Systems Operational
                </span>
            </div>
            
            <div class="pipeline-stages">
                <div class="stage-item completed">
                    <div class="stage-icon">✓</div>
                    <div class="stage-content">
                        <h4>Coordinate Harmonization</h4>
                        <p>All datasets unified to WGS84</p>
                    </div>
                </div>
                <div class="stage-item completed">
                    <div class="stage-icon">✓</div>
                    <div class="stage-content">
                        <h4>Temporal Alignment</h4>
                        <p>Cloud-free composites</p>
                    </div>
                </div>
                <div class="stage-item completed">
                    <div class="stage-icon">✓</div>
                    <div class="stage-content">
                        <h4>Spatial Resampling</h4>
                        <p>30m resolution grid</p>
                    </div>
                </div>
                <div class="stage-item warning">
                    <div class="stage-icon">⚠</div>
                    <div class="stage-content">
                        <h4>Cloud Mask</h4>
                        <p>87% accuracy (QA pending)</p>
                    </div>
                </div>
            </div>

            <div class="pipeline-metrics-summary">
                <div class="summary-metric">
                    <span class="summary-icon">📦</span>
                    <div class="summary-content">
                        <span class="summary-value">2.4 TB</span>
                        <span class="summary-label">Processed Data</span>
                    </div>
                </div>
                <div class="summary-metric">
                    <span class="summary-icon">⚡</span>
                    <div class="summary-content">
                        <span class="summary-value">4.2 hrs</span>
                        <span class="summary-label">Avg Latency</span>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>
"""

with open('templates/dashboard.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ADD SATELLITE FEEDS & ML INSIGHTS BEFORE DASH-GRID
if "<!-- Stats Boxes -->" in html:
    html = html.replace('<!-- Stats Boxes -->', f"{FEATURE_1}\n{FEATURE_2}\n<!-- Stats Boxes -->")

# ADD TIME SERIES INSIDE DASH-GRID
if "</div>\n\n    <!-- Main Visualization Row -->" in html:
    html = html.replace('</div>\n\n    <!-- Main Visualization Row -->', f"{FEATURE_3}\n    </div>\n\n    <!-- Main Visualization Row -->")

# ADD PIPELINE AT BOTTOM
if "</body>" in html:
    html = html.replace('</body>', f"{FEATURE_5}\n</body>")

# Replace stats boxes with stat-card skeleton etc.
html = html.replace('class="card"', 'class="card stat-card"')

# Add buttons to header!
header_tgt = '<h1>Dashboard Analysis</h1>'
header_repl = '''<h1>Dashboard Analysis</h1>
            <div style="margin-top:10px;"><button class="btn-export-data"><span>📥</span> Export Dataset</button></div>'''
if header_tgt in html:
    html = html.replace(header_tgt, header_repl)

nav_tgt = '<div class="theme-toggle" onclick="toggleTheme()">'
nav_repl = '''<div class="live-data-indicator" style="margin-right:15px;">
        <span class="indicator-dot"></span>
        <span class="indicator-text">Live · Last updated 2m ago</span>
        <button class="btn-refresh">↻</button>
    </div>
    <div class="theme-toggle" onclick="toggleTheme()">'''
if nav_tgt in html:
    html = html.replace(nav_tgt, nav_repl)

# Add jsPDF source
head_tgt = '</head>'
head_repl = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>\n</head>'
if head_tgt in html:
    html = html.replace(head_tgt, head_repl)

with open('templates/dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Dashboard Updated")
