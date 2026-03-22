import os

CSS_APPEND = """
/* --- V4 NEW FEATURES --- */
/* Animations */
.stat-card { transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1); position: relative; overflow: hidden; }
.stat-card::before { content: ''; position: absolute; top: 0; left: -100%; width: 100%; height: 100%; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent); transition: left 0.5s; }
.stat-card:hover::before { left: 100%; }
.stat-card:hover { transform: translateY(-4px); box-shadow: var(--shadow-elevated); }
.dash-grid .card { opacity: 0; animation: fadeInUp 0.6s ease forwards; }
.dash-grid .card:nth-child(1) { animation-delay: 0.1s; }
.dash-grid .card:nth-child(2) { animation-delay: 0.2s; }
.dash-grid .card:nth-child(3) { animation-delay: 0.3s; }
.dash-grid .card:nth-child(4) { animation-delay: 0.4s; }
@keyframes fadeInUp { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
.skeleton { background: linear-gradient(90deg, rgba(255,255,255,0.05) 25%, rgba(255,255,255,0.1) 50%, rgba(255,255,255,0.05) 75%); background-size: 200% 100%; animation: shimmer 1.5s infinite; }
@keyframes shimmer { 0% { background-position: -200% 0; } 100% { background-position: 200% 0; } }

/* Responsive grid */
@media (max-width: 1400px) { .dash-grid { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); } }
@media (max-width: 768px) { .nav { padding: 1rem 2rem; } .dash-grid { padding: 1rem; grid-template-columns: 1fr; } .hero h1 { font-size: 2rem; } .map-controls-overlay { flex-direction: row; flex-wrap: wrap; bottom: 1rem; top: auto; } }
.nav { background: rgba(var(--bg-light-rgb), 0.8); box-shadow: 0 2px 12px rgba(0,0,0,0.03); }
[data-theme="dark"] .nav { background: rgba(18, 18, 18, 0.8); }

/* Export and Live elements */
.btn-export-data { display: flex; align-items: center; gap: 0.5rem; padding: 0.75rem 1.5rem; background: var(--surface-light); border: 2px solid var(--accent); color: var(--accent); border-radius: 0.75rem; font-weight: 600; cursor: pointer; transition: all 0.3s var(--ease); }
.btn-export-data:hover { background: var(--accent); color: white; transform: translateY(-2px); }
.live-data-indicator { display: flex; align-items: center; gap: 0.5rem; padding: 0.6rem 1rem; background: rgba(16, 185, 129, 0.1); border-radius: 2rem; font-size: 0.85rem; }
.indicator-dot { width: 8px; height: 8px; background: var(--status-low); border-radius: 50%; animation: pulse 2s infinite; }
.btn-refresh { width: 28px; height: 28px; background: var(--status-low); color: white; border: none; border-radius: 50%; cursor: pointer; font-size: 1.1rem; transition: transform 0.3s var(--ease); }
.btn-refresh:hover { transform: rotate(180deg); }

/* Satellite Feeds Section */
.satellite-feeds-section { margin-bottom: 2rem; }
.section-header { margin-bottom: 1.5rem; }
.satellite-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1rem; }
.feed-card { background: var(--surface-light); border-radius: 1rem; padding: 1.25rem; box-shadow: var(--card-shadow); border: 1px solid rgba(0,0,0,0.03); transition: all 0.3s var(--ease); }
.feed-card:hover { transform: translateY(-2px); box-shadow: var(--shadow-elevated); }
.feed-header { display: flex; gap: 0.75rem; justify-content: flex-start; align-items: flex-start; margin-bottom: 1rem; }
.sat-icon { width: 48px; height: 48px; border-radius: 12px; display: grid; place-items: center; flex-shrink: 0; }
.feed-info h4 { font-family: 'Space Grotesk', sans-serif; font-size: 1rem; font-weight: 600; margin-bottom: 0.25rem; }
.feed-source { font-size: 0.75rem; opacity: 0.6; }
.feed-status { display: flex; justify-content: space-between; align-items: center; padding: 0.75rem; background: rgba(0,0,0,0.02); border-radius: 0.75rem; margin-bottom: 1rem; }
.status-badge { display: inline-flex; align-items: center; gap: 0.4rem; padding: 0.4rem 0.8rem; border-radius: 2rem; font-size: 0.75rem; font-weight: 600; }
.status-live { background: rgba(16, 185, 129, 0.15); color: #059669; }
.status-delayed { background: rgba(245, 158, 11, 0.15); color: #d97706; }
.pulse-dot { width: 6px; height: 6px; border-radius: 50%; background: currentColor; animation: pulse 2s infinite; }
.update-time { font-size: 0.7rem; opacity: 0.5; }
.feed-metrics { display: flex; flex-direction: column; gap: 0.75rem; }
.metric-item { display: flex; flex-direction: column; gap: 0.4rem; }
.metric-label { font-size: 0.7rem; text-transform: uppercase; letter-spacing: 0.5px; opacity: 0.5; font-weight: 600; }
.quality-bar { height: 6px; background: rgba(0,0,0,0.05); border-radius: 3px; overflow: hidden; position: relative; }
.quality-fill { height: 100%; background: linear-gradient(90deg, var(--status-low), var(--status-normal)); border-radius: 3px; transition: width 1s ease; }
.metric-value { font-size: 0.85rem; font-weight: 600; color: var(--status-normal); }
.param-tags { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.param-tag { font-size: 0.65rem; padding: 0.25rem 0.6rem; background: rgba(37, 99, 235, 0.1); color: var(--accent); border-radius: 1rem; font-weight: 600; }
[data-theme="dark"] .feed-card { background: var(--surface-dark); border-color: rgba(255,255,255,0.05); }
[data-theme="dark"] .feed-status { background: rgba(255,255,255,0.03); }
[data-theme="dark"] .quality-bar { background: rgba(255,255,255,0.05); }

/* ML Analytics */
.ml-insights-section { margin-bottom: 2rem; }
.ml-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(380px, 1fr)); gap: 1.5rem; margin-bottom: 1.5rem; }
.ml-card { background: var(--surface-light); border-radius: 1.5rem; padding: 1.5rem; box-shadow: var(--card-shadow); border: 1px solid rgba(0,0,0,0.02); }
.ml-card-header { display: flex; align-items: center; gap: 1rem; margin-bottom: 1.5rem; padding-bottom: 1rem; border-bottom: 1px solid rgba(0,0,0,0.05); }
.ml-icon { width: 56px; height: 56px; border-radius: 14px; display: grid; place-items: center; flex-shrink: 0; }
.ml-card-header h3 { font-family: 'Space Grotesk', sans-serif; font-size: 1.1rem; font-weight: 600; margin-bottom: 0.25rem; }
.ml-model-tag { font-size: 0.7rem; padding: 0.25rem 0.6rem; background: rgba(37, 99, 235, 0.1); color: var(--accent); border-radius: 1rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }
.ml-findings { display: flex; flex-direction: column; gap: 1rem; }
.finding-item { padding: 1rem; border-radius: 1rem; border-left: 3px solid; }
.finding-item.critical { background: rgba(239, 68, 68, 0.05); border-color: var(--status-critical); }
.finding-item.medium { background: rgba(245, 158, 11, 0.05); border-color: var(--status-medium); }
.finding-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; }
.severity-badge { font-size: 0.65rem; padding: 0.3rem 0.7rem; border-radius: 1rem; font-weight: 700; letter-spacing: 0.5px; }
.severity-badge.critical { background: var(--status-critical); color: white; }
.severity-badge.medium { background: var(--status-medium); color: white; }
.finding-time { font-size: 0.7rem; opacity: 0.5; }
.finding-item h4 { font-size: 0.95rem; font-weight: 600; margin-bottom: 0.75rem; }
.finding-metrics { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.75rem; }
.metric-chip { display: inline-flex; align-items: center; gap: 0.4rem; padding: 0.4rem 0.8rem; background: rgba(0,0,0,0.03); border-radius: 1rem; font-size: 0.75rem; font-weight: 500; }
.metric-icon { font-size: 0.9rem; }
.finding-description { font-size: 0.85rem; line-height: 1.5; opacity: 0.7; margin-bottom: 0.75rem; }
.btn-investigate { padding: 0.6rem 1.2rem; background: var(--accent); color: white; border: none; border-radius: 0.75rem; font-size: 0.8rem; font-weight: 600; cursor: pointer; transition: all 0.3s var(--ease); }
.btn-investigate:hover { transform: translateX(4px); box-shadow: var(--shadow-interactive); }

.trend-item { padding: 1rem; background: rgba(37, 99, 235, 0.03); border-radius: 1rem; border: 1px solid rgba(37, 99, 235, 0.1); }
.trend-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; }
.trend-header h4 { font-size: 0.95rem; font-weight: 600; }
.trend-badge { font-size: 0.75rem; padding: 0.3rem 0.8rem; border-radius: 1rem; font-weight: 600; }
.trend-badge.declining { background: rgba(239, 68, 68, 0.15); color: var(--status-critical); }
.trend-badge.rising { background: rgba(245, 158, 11, 0.15); color: var(--status-medium); }
.trend-chart-mini { height: 120px; margin-bottom: 1rem; background: rgba(0,0,0,0.02); border-radius: 0.75rem; padding: 0.5rem; }
.trend-metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 0.75rem; margin-bottom: 1rem; }
.trend-metric { display: flex; flex-direction: column; gap: 0.25rem; }
.trend-metric .label { font-size: 0.7rem; opacity: 0.6; text-transform: uppercase; letter-spacing: 0.5px; }
.trend-metric .value { font-size: 0.95rem; font-weight: 700; color: var(--accent); }
.trend-metric .value.decline { color: var(--status-critical); }
.trend-metric .value.rise { color: var(--status-medium); }
.trend-insight { font-size: 0.85rem; line-height: 1.5; padding: 0.75rem; background: rgba(37, 99, 235, 0.05); border-radius: 0.75rem; border-left: 3px solid var(--accent); }

.cluster-summary { padding: 1rem; background: rgba(16, 185, 129, 0.05); border-radius: 1rem; margin-bottom: 1rem; }
.cluster-summary h4 { font-size: 0.95rem; font-weight: 600; margin-bottom: 1rem; }
.cluster-stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }
.cluster-stat { display: flex; flex-direction: column; align-items: center; gap: 0.25rem; }
.cluster-count { font-size: 1.5rem; font-weight: 700; color: var(--status-low); }
.cluster-label { font-size: 0.7rem; opacity: 0.6; text-align: center; }
.cluster-list { display: flex; flex-direction: column; gap: 0.75rem; }
.cluster-item { padding: 0.75rem; border-radius: 0.75rem; border-left: 3px solid; }
.cluster-item.high-risk { background: rgba(239, 68, 68, 0.05); border-color: var(--status-critical); }
.cluster-item.medium-risk { background: rgba(245, 158, 11, 0.05); border-color: var(--status-medium); }
.cluster-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; }
.cluster-badge { font-size: 0.7rem; padding: 0.3rem 0.7rem; border-radius: 1rem; font-weight: 700; }
.cluster-badge.high { background: var(--status-critical); color: white; }
.cluster-badge.medium { background: var(--status-medium); color: white; }
.cluster-area { font-size: 0.75rem; font-weight: 600; opacity: 0.6; }
.cluster-characteristics { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 0.5rem; }
.char-tag { font-size: 0.65rem; padding: 0.25rem 0.6rem; background: rgba(0,0,0,0.05); border-radius: 1rem; font-weight: 600; }
.cluster-description { font-size: 0.8rem; line-height: 1.4; opacity: 0.7; }
.ml-performance-card { background: var(--surface-light); border-radius: 1.5rem; padding: 1.5rem; box-shadow: var(--card-shadow); border: 1px solid rgba(0,0,0,0.02); }
.performance-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1.5rem; }
.perf-item { display: flex; flex-direction: column; gap: 0.5rem; }
.perf-label { font-size: 0.75rem; opacity: 0.6; font-weight: 600; }
.perf-bar { height: 8px; background: rgba(0,0,0,0.05); border-radius: 4px; overflow: hidden; }
.perf-fill { height: 100%; background: linear-gradient(90deg, var(--accent), var(--sat-sentinel)); border-radius: 4px; transition: width 1.5s ease; }
.perf-value { font-size: 0.85rem; font-weight: 700; color: var(--accent); }

[data-theme="dark"] .ml-card, [data-theme="dark"] .ml-performance-card { background: var(--surface-dark); border-color: rgba(255,255,255,0.05); }
[data-theme="dark"] .finding-item.critical { background: rgba(239, 68, 68, 0.1); }
[data-theme="dark"] .finding-item.medium { background: rgba(245, 158, 11, 0.1); }
[data-theme="dark"] .metric-chip { background: rgba(255,255,255,0.05); }

/* Time Series */
.time-series-card { background: var(--surface-light); border-radius: 1.5rem; padding: 2rem; }
.card-header-with-controls { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 2rem; }
.time-controls { display: flex; gap: 0.75rem; }
.ts-select { padding: 0.6rem 1rem; border-radius: 0.75rem; border: 1px solid rgba(0,0,0,0.1); background: var(--bg-light); font-family: inherit; font-size: 0.85rem; font-weight: 600; cursor: pointer; transition: all 0.3s var(--ease); }
.ts-select:hover { border-color: var(--accent); }
.timeline-container { margin-bottom: 2rem; position: relative; }
.timeline-labels { display: flex; justify-content: space-between; margin-bottom: 0.5rem; padding: 0 0.5rem; }
.timeline-label { font-size: 0.75rem; opacity: 0.5; font-weight: 600; }
.timeline-label.current { color: var(--accent); opacity: 1; }
.timeline-slider { width: 100%; height: 8px; -webkit-appearance: none; appearance: none; background: rgba(0,0,0,0.05); border-radius: 4px; outline: none; position: relative; z-index: 2; }
.timeline-slider::-webkit-slider-thumb { -webkit-appearance: none; appearance: none; width: 24px; height: 24px; background: var(--accent); border-radius: 50%; cursor: pointer; box-shadow: 0 2px 8px rgba(37,99,235,0.3); transition: all 0.3s var(--ease); }
.timeline-slider::-webkit-slider-thumb:hover { transform: scale(1.2); box-shadow: 0 4px 16px rgba(37,99,235,0.5); }
.timeline-slider::-moz-range-thumb { width: 24px; height: 24px; background: var(--accent); border-radius: 50%; border: none; cursor: pointer; box-shadow: 0 2px 8px rgba(37,99,235,0.3); }
.timeline-tick-marks { display: flex; justify-content: space-between; padding: 0 0.5rem; position: absolute; top: 24px; left: 0; right: 0; z-index: 1; }
.tick { width: 2px; height: 8px; background: rgba(0,0,0,0.1); border-radius: 1px; }

.comparison-view { display: grid; grid-template-columns: 1fr auto 1fr; gap: 1.5rem; margin-bottom: 2rem; }
.comparison-side { display: flex; flex-direction: column; gap: 0.75rem; }
.comparison-header { display: flex; justify-content: space-between; align-items: center; }
.comparison-header h4 { font-family: 'Space Grotesk', sans-serif; font-size: 1rem; font-weight: 600; }
.satellite-source { font-size: 0.7rem; padding: 0.3rem 0.7rem; background: rgba(139, 92, 246, 0.1); color: var(--sat-sentinel); border-radius: 1rem; font-weight: 600; }
.comparison-map-container { position: relative; height: 300px; border-radius: 1rem; overflow: hidden; background: #000; }
.comparison-map { width: 100%; height: 100%; }
.map-overlay-stats { position: absolute; bottom: 1rem; left: 1rem; right: 1rem; display: flex; gap: 0.5rem; }
.stat-pill { display: flex; flex-direction: column; gap: 0.25rem; padding: 0.6rem 1rem; background: rgba(255, 255, 255, 0.9); backdrop-filter: blur(10px); border-radius: 0.75rem; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.stat-pill .stat-label { font-size: 0.65rem; opacity: 0.6; text-transform: uppercase; letter-spacing: 0.5px; }
.stat-pill .stat-value { font-size: 1.1rem; font-weight: 700; color: var(--data-vegetation); }
[data-theme="dark"] .stat-pill { background: rgba(30, 30, 30, 0.9); color: #f0f0f0; }

.comparison-divider { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 1rem; }
.comparison-arrow { width: 48px; height: 48px; background: var(--accent); border-radius: 50%; display: grid; place-items: center; color: white; margin-top:20px; }
.change-indicator { display: flex; flex-direction: column; align-items: center; gap: 0.25rem; padding: 0.75rem 1rem; background: rgba(239, 68, 68, 0.1); border-radius: 1rem; border: 2px solid var(--status-critical); }
.change-value { font-size: 1.2rem; font-weight: 700; color: var(--status-critical); }
.change-label { font-size: 0.7rem; opacity: 0.6; text-transform: uppercase; letter-spacing: 0.5px; }

.analysis-summary { padding: 1.5rem; background: rgba(37, 99, 235, 0.03); border-radius: 1rem; border: 1px solid rgba(37, 99, 235, 0.1); }
.analysis-summary h4 { font-size: 0.95rem; font-weight: 600; margin-bottom: 1rem; }
.analysis-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem; }
.analysis-item { display: flex; gap: 1rem; padding: 1rem; border-radius: 0.75rem; border-left: 3px solid; }
.analysis-item.decline { background: rgba(239, 68, 68, 0.05); border-color: var(--status-critical); }
.analysis-item.rise { background: rgba(245, 158, 11, 0.05); border-color: var(--status-medium); }
.analysis-icon { font-size: 1.5rem; flex-shrink: 0; }
.analysis-content { display: flex; flex-direction: column; gap: 0.25rem; }
.analysis-label { font-size: 0.75rem; opacity: 0.6; text-transform: uppercase; letter-spacing: 0.5px; }
.analysis-value { font-size: 1.1rem; font-weight: 700; }
.analysis-item.decline .analysis-value { color: var(--status-critical); }
.analysis-item.rise .analysis-value { color: var(--status-medium); }
.analysis-detail { font-size: 0.8rem; opacity: 0.7; line-height: 1.4; }
@media (max-width: 1024px) {
    .comparison-view { grid-template-columns: 1fr; grid-template-rows: auto auto auto; }
    .comparison-divider { flex-direction: row; justify-content: center; }
    .comparison-arrow { transform: rotate(90deg); }
}

/* Pipeline Status */
.data-pipeline-section { margin-bottom: 3rem; }
.pipeline-card { background: var(--surface-light); border-radius: 1.5rem; padding: 2rem; box-shadow: var(--card-shadow); border: 1px solid rgba(0,0,0,0.02); }
.pipeline-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 2rem; padding-bottom: 1rem; border-bottom: 1px solid rgba(0,0,0,0.05); }
.pipeline-header h3 { font-family: 'Space Grotesk', sans-serif; font-size: 1.2rem; font-weight: 600; }
.status-badge-live { display: flex; align-items: center; gap: 0.5rem; padding: 0.5rem 1rem; background: rgba(16, 185, 129, 0.15); color: var(--status-low); border-radius: 2rem; font-size: 0.85rem; font-weight: 600; }
.pipeline-stages { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; margin-bottom: 2rem; }
.stage-item { display: flex; gap: 1rem; padding: 1.25rem; border-radius: 1rem; border-left: 3px solid; }
.stage-item.completed { background: rgba(16, 185, 129, 0.05); border-color: var(--status-low); }
.stage-item.warning { background: rgba(245, 158, 11, 0.05); border-color: var(--status-medium); }
.stage-icon { width: 40px; height: 40px; background: var(--status-low); color: white; border-radius: 50%; display: grid; place-items: center; font-weight: 700; font-size: 1.2rem; flex-shrink: 0; }
.stage-item.warning .stage-icon { background: var(--status-medium); }
.stage-content { display: flex; flex-direction: column; gap: 0.5rem; }
.stage-content h4 { font-size: 0.95rem; font-weight: 600; margin-bottom:0;}
.stage-content p { font-size: 0.85rem; opacity: 0.7; line-height: 1.4; margin:0;}
.stage-meta { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.25rem; }
.pipeline-metrics-summary { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1.5rem; padding: 1.5rem; background: rgba(37, 99, 235, 0.03); border-radius: 1rem; }
.summary-metric { display: flex; align-items: center; gap: 0.75rem; }
.summary-icon { font-size: 2rem; }
.summary-content { display: flex; flex-direction: column; gap: 0.25rem; }
.summary-value { font-size: 1.3rem; font-weight: 700; color: var(--accent); }
.summary-label { font-size: 0.75rem; opacity: 0.6; }
[data-theme="dark"] .pipeline-card { background: var(--surface-dark); border-color: rgba(255,255,255,0.05); }
[data-theme="dark"] .stage-item.completed { background: rgba(16, 185, 129, 0.1); }
[data-theme="dark"] .stage-item.warning { background: rgba(245, 158, 11, 0.1); }
"""

with open('static/style.css', 'a', encoding='utf-8') as f:
    f.write(CSS_APPEND)

# I also need to update the :root block for colors. Let's do a simple read/replace.
with open('static/style.css', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace :root
old_root = """:root {
    --bg-light: #f5f3f0;
    --bg-dark: #121212;
    --surface-light: #ffffff;
    --surface-dark: #1e1e1e;
    --text-light: #2d2d2d;
    --text-dark: #f0f0f0;
    --accent: #2563eb;
    --accent-glow: rgba(37,99,235,0.1);
    --cream: #fdfbf7;
    --grey-grad: linear-gradient(135deg, #f5f3f0 0%, #e2e8f0 100%);
    --card-shadow: 0 4px 24px rgba(0,0,0,0.04);
    --ease: cubic-bezier(0.4, 0, 0.2, 1);
}"""

new_root = """:root {
    --bg-light: #f5f3f0;
    --bg-dark: #121212;
    --surface-light: #ffffff;
    --surface-dark: #1e1e1e;
    --text-light: #2d2d2d;
    --text-dark: #f0f0f0;
    --accent: #2563eb;
    --accent-glow: rgba(37,99,235,0.1);
    --cream: #fdfbf7;
    --grey-grad: linear-gradient(135deg, #f5f3f0 0%, #e2e8f0 100%);
    --card-shadow: 0 4px 24px rgba(0,0,0,0.04);
    --ease: cubic-bezier(0.4, 0, 0.2, 1);
    --status-critical: #ef4444;    --status-high: #f97316;    --status-medium: #f59e0b;    --status-low: #10b981;    --status-normal: #3b82f6;
    --data-temperature: #dc2626;    --data-vegetation: #16a34a;    --data-pollution: #7c3aed;    --data-moisture: #0891b2;
    --sat-modis: #3b82f6;    --sat-sentinel: #8b5cf6;    --sat-landsat: #ec4899;    --sat-resourcesat: #f59e0b;    --sat-insat: #06b6d4;
    --gradient-critical: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
    --gradient-success: linear-gradient(135deg, #10b981 0%, #059669 100%);
    --gradient-data: linear-gradient(135deg, rgba(59,130,246,0.1) 0%, rgba(139,92,246,0.1) 100%);
    --shadow-elevated: 0 8px 32px rgba(0,0,0,0.08);
    --shadow-interactive: 0 4px 16px rgba(37,99,235,0.15);
    --glow-accent: 0 0 24px rgba(37,99,235,0.3);
}"""
content = content.replace(old_root, new_root)

# Replace dark mode root
old_dark = """[data-theme="dark"] {
    --bg-light: #121212;
    --surface-light: #1e1e1e;
    --text-light: #f0f0f0;
    --grey-grad: linear-gradient(135deg, #121212 0%, #1a202c 100%);
    --card-shadow: 0 4px 24px rgba(0,0,0,0.4);
}"""

new_dark = """[data-theme="dark"] {
    --bg-light: #121212;
    --surface-light: #1e1e1e;
    --text-light: #f0f0f0;
    --grey-grad: linear-gradient(135deg, #121212 0%, #1a202c 100%);
    --card-shadow: 0 4px 24px rgba(0,0,0,0.4);
    --status-critical: #fca5a5;    --status-high: #fdba74;    --status-medium: #fcd34d;    --status-low: #6ee7b7;    --status-normal: #93c5fd;
}"""
content = content.replace(old_dark, new_dark)

# Add .stat-card class to the 4 stats boxes in dashboard html, etc.
# Actually I will just do it properly.
with open('static/style.css', 'w', encoding='utf-8') as f:
    f.write(content)

print("CSS updated.")
