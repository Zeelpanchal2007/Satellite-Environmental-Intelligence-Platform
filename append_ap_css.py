import os

CSS_APPEND_AP = """
/* --- ACTION PLAN SPECIFIC UI --- */
.page-fade { animation: pageFadeIn 0.5s ease; }
@keyframes pageFadeIn { from { opacity: 0; } to { opacity: 1; } }

.executive-summary-card { background: var(--surface-light); border-radius: 1.5rem; padding: 2.5rem; box-shadow: var(--card-shadow); margin-bottom: 2rem; border-top: 4px solid var(--accent); }
.summary-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; flex-wrap: wrap; gap: 1rem; }
.summary-header h2 { font-size: 1.5rem; margin: 0; font-family: 'Space Grotesk', sans-serif; display: flex; align-items: center; gap: 0.75rem; }
.btn-download-report { background: var(--text-light); color: var(--bg-light); padding: 0.75rem 1.5rem; border-radius: 2rem; border: none; font-weight: 600; font-size: 0.9rem; cursor: pointer; display: flex; align-items: center; gap: 0.5rem; transition: transform 0.2s, box-shadow 0.2s; }
.btn-download-report:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.summary-content { }
.summary-text { font-size: 1.05rem; line-height: 1.7; opacity: 0.8; margin-bottom: 2rem; }
.summary-stats { display: flex; gap: 2rem; flex-wrap: wrap; }
.summary-stat { display: flex; flex-direction: column; }
.summary-stat .stat-number { font-size: 1.7rem; font-weight: 800; color: var(--accent); }
.summary-stat .stat-label { font-size: 0.75rem; text-transform: uppercase; letter-spacing: 1px; opacity: 0.6; font-weight: 600; margin-top: 0.25rem; }

.action-plan-step { background: var(--surface-light); border-radius: 1.5rem; padding: 2.5rem; margin-bottom: 2rem; box-shadow: var(--card-shadow); position: relative; overflow: hidden; }
.action-plan-step::before { content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 6px; }
.priority-critical::before { background: var(--status-critical); }
.priority-high::before { background: var(--status-high); }
.priority-medium::before { background: var(--status-medium); }

.priority-badge { display: inline-flex; align-items: center; gap: 0.5rem; padding: 0.4rem 1rem; border-radius: 2rem; font-size: 0.75rem; font-weight: 700; letter-spacing: 1px; margin-bottom: 1rem; }
.priority-badge.critical { background: rgba(239, 68, 68, 0.1); color: var(--status-critical); }
.priority-badge.high { background: rgba(249, 115, 22, 0.1); color: var(--status-high); }
.priority-badge.medium { background: rgba(245, 158, 11, 0.1); color: var(--status-medium); }

.action-plan-step h2 { font-size: 1.4rem; font-family: 'Space Grotesk', sans-serif; margin-bottom: 2rem; }

/* Satellite Evidence */
.satellite-evidence-section { margin-bottom: 2.5rem; }
.satellite-evidence-section h3 { font-size: 1.1rem; border-bottom: 1px solid rgba(0,0,0,0.05); padding-bottom: 0.75rem; margin-bottom: 1.5rem; display: flex; align-items: center; gap: 0.5rem; }
.evidence-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 1.5rem; margin-bottom: 1.5rem; }
.evidence-item { background: var(--bg-light); border-radius: 1rem; overflow: hidden; border: 1px solid rgba(0,0,0,0.03); }
.evidence-header { display: flex; justify-content: space-between; padding: 1rem; border-bottom: 1px solid rgba(0,0,0,0.05); }
.evidence-source { font-size: 0.8rem; font-weight: 700; color: var(--accent); }
.evidence-date { font-size: 0.75rem; opacity: 0.6; }
.evidence-image-container { position: relative; height: 180px; background: #000; overflow: hidden; }
.evidence-image-placeholder { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); color: rgba(255,255,255,0.7); }
.evidence-image-placeholder p { font-size: 0.8rem; margin-top: 0.5rem; font-weight: 600; letter-spacing: 0.5px; }
.evidence-overlay-stats { position: absolute; bottom: 1rem; left: 1rem; right: 1rem; display: flex; gap: 0.5rem; }
.overlay-stat { background: rgba(0,0,0,0.6); backdrop-filter: blur(4px); padding: 0.5rem 0.75rem; border-radius: 0.5rem; color: white; display: flex; flex-direction: column; gap: 0.2rem; }
.overlay-stat .overlay-label { font-size: 0.65rem; opacity: 0.8; text-transform: uppercase; letter-spacing: 0.5px; }
.overlay-stat .overlay-value { font-size: 0.95rem; font-weight: 700; }
.overlay-stat .overlay-value.critical { color: var(--status-critical); }
.evidence-caption { padding: 1rem; font-size: 0.85rem; line-height: 1.5; opacity: 0.8; margin: 0; background: var(--surface-light); }

/* Coordinates Box */
.coordinates-box { background: rgba(37, 99, 235, 0.03); border: 1px solid rgba(37, 99, 235, 0.1); border-radius: 1rem; padding: 1.5rem; }
.coordinates-box h4 { font-size: 0.9rem; margin-bottom: 1rem; font-weight: 600; }
.coord-display { display: flex; align-items: center; gap: 1rem; margin-bottom: 0.75rem; }
.coord-display:last-child { margin-bottom: 0; }
.coord-label { font-size: 0.85rem; opacity: 0.6; width: 100px; font-weight: 600; }
.coord-value { font-family: monospace; font-size: 0.9rem; font-weight: 600; background: rgba(0,0,0,0.05); padding: 0.4rem 0.8rem; border-radius: 0.5rem; letter-spacing: 0.5px; }
.btn-view-map-small { background: transparent; border: 1px solid var(--accent); color: var(--accent); padding: 0.4rem 0.8rem; border-radius: 0.5rem; font-size: 0.75rem; font-weight: 600; cursor: pointer; transition: all 0.2s; }
.btn-view-map-small:hover { background: var(--accent); color: white; }

/* Recommended Actions */
.recommendation-section { margin-bottom: 2.5rem; }
.recommendation-section h3 { font-size: 1.1rem; border-bottom: 1px solid rgba(0,0,0,0.05); padding-bottom: 0.75rem; margin-bottom: 1.5rem; display: flex; align-items: center; gap: 0.5rem; }
.action-items { display: flex; flex-direction: column; gap: 1rem; }
.action-item { background: var(--bg-light); border-radius: 1rem; padding: 1.5rem; display: flex; flex-direction: column; gap: 0.75rem; border: 1px solid rgba(0,0,0,0.02); transition: transform 0.2s; }
.action-item:hover { transform: translateX(4px); box-shadow: 0 4px 12px rgba(0,0,0,0.03); }
.action-header { display: flex; align-items: center; gap: 1rem; }
.action-number { width: 28px; height: 28px; background: var(--accent); color: white; border-radius: 50%; display: grid; place-items: center; font-weight: 700; font-size: 0.85rem; flex-shrink: 0; }
.action-header h4 { font-size: 1rem; margin: 0; font-weight: 600; }
.action-description { font-size: 0.9rem; line-height: 1.6; opacity: 0.8; margin-left: 3.5rem; margin-top: 0; margin-bottom: 0.5rem;}
.action-metrics { display: flex; gap: 1.5rem; margin-left: 3.5rem; flex-wrap: wrap; }
.action-metric { display: flex; align-items: center; gap: 0.4rem; font-size: 0.8rem; font-weight: 600; background: rgba(0,0,0,0.04); padding: 0.3rem 0.75rem; border-radius: 1rem; }

/* Impact Projection */
.impact-projection { background: rgba(16, 185, 129, 0.05); border-radius: 1rem; padding: 1.5rem; border: 1px dashed rgba(16, 185, 129, 0.3); }
.impact-projection h3 { font-size: 1rem; color: var(--status-low); margin-bottom: 1.5rem; display: flex; align-items: center; gap: 0.5rem; }
.projection-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 1rem; }
.projection-card { background: var(--surface-light); padding: 1rem; border-radius: 0.75rem; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.5rem; box-shadow: 0 2px 8px rgba(0,0,0,0.02); text-align: center; }
.projection-icon { font-size: 1.5rem; }
.projection-value { font-size: 1.25rem; font-weight: 800; color: var(--status-low); }
.projection-label { font-size: 0.75rem; opacity: 0.7; font-weight: 600; }

/* Implementation Timeline Framework */
.implementation-timeline-card { background: var(--surface-light); border-radius: 1.5rem; padding: 2.5rem; margin-bottom: 2rem; box-shadow: var(--card-shadow); }
.implementation-timeline-card h2 { font-size: 1.4rem; margin-bottom: 2rem; font-family: 'Space Grotesk', sans-serif; }
.timeline-visual { display: flex; flex-direction: column; gap: 1.5rem; border-left: 3px solid rgba(0,0,0,0.05); margin-left: 1rem; padding-left: 2rem; }
.timeline-month { position: relative; }
.timeline-month::before { content: ''; position: absolute; left: -2.7rem; top: 0.2rem; width: 14px; height: 14px; border-radius: 50%; background: var(--surface-light); border: 3px solid var(--accent); }
.month-label { font-size: 0.85rem; font-weight: 700; color: var(--accent); margin-bottom: 0.75rem; text-transform: uppercase; letter-spacing: 1px; }
.month-tasks { display: flex; flex-wrap: wrap; gap: 0.75rem; }
.task-pill { padding: 0.5rem 1rem; background: var(--bg-light); border-radius: 0.5rem; font-size: 0.85rem; font-weight: 600; border: 1px solid rgba(0,0,0,0.05); }
.task-pill.critical { border-left: 4px solid var(--status-critical); }
.task-pill.high { border-left: 4px solid var(--status-high); }
.task-pill.medium { border-left: 4px solid var(--status-medium); }

/* Technical Note */
.technical-note-card { background: var(--bg-dark); color: var(--text-dark); border-radius: 1.5rem; padding: 2.5rem; margin-bottom: 4rem; text-align: center; }
.pipeline-status-grid { display: flex; justify-content: center; flex-wrap: wrap; gap: 2rem; margin-top: 1.5rem; }
.pipeline-step { display: flex; align-items: center; gap: 0.75rem; opacity: 0.8; }
.step-icon { width: 24px; height: 24px; background: rgba(255,255,255,0.1); border-radius: 50%; display: grid; place-items: center; font-size: 0.7rem; }
.pipeline-step:has(> .step-icon:contains("✓")) { opacity: 1; color: var(--status-low); }
.pipeline-step:has(> .step-icon:contains("✓")) .step-icon { background: rgba(16, 185, 129, 0.2); }
.pipeline-step:has(> .step-icon:contains("⚠")) { color: var(--status-medium); }
.pipeline-step:has(> .step-icon:contains("⚠")) .step-icon { background: rgba(245, 158, 11, 0.2); }
.step-label { font-size: 0.85rem; font-weight: 600; }

[data-theme="dark"] .executive-summary-card, [data-theme="dark"] .action-plan-step, [data-theme="dark"] .implementation-timeline-card { background: var(--surface-dark); border-color: rgba(255,255,255,0.05); }
[data-theme="dark"] .action-item, [data-theme="dark"] .evidence-item { background: var(--bg-light); border-color: rgba(255,255,255,0.05); }
[data-theme="dark"] .btn-download-report { background: var(--accent); color: white; }
[data-theme="dark"] .evidence-caption { background: var(--surface-dark); }
"""

with open('static/style.css', 'a', encoding='utf-8') as f:
    f.write(CSS_APPEND_AP)

print("Action Plan CSS updated")
