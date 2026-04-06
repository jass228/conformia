"""Custom CSS styles for ConformIA frontend."""

CUSTOM_CSS = """
<style>
/* ─── Global ─── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="st-"]:not([class*="material"]):not([class*="icon"]) {
    font-family: 'Inter', sans-serif;
}

/* Preserve Material Icons font */
.material-symbols-rounded,
.material-symbols-outlined,
.material-icons,
[data-testid="stIconMaterial"],
span[class*="material"] {
    font-family: 'Material Symbols Rounded', 'Material Symbols Outlined', 'Material Icons' !important;
}

/* Hide default Streamlit header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* ─── Hero Banner (compact) ─── */
.hero-banner {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    margin-bottom: 1rem;
    position: relative;
    overflow: hidden;
}

.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(94, 129, 244, 0.15) 0%, transparent 70%);
    border-radius: 50%;
}

.hero-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
}

.hero-left {
    display: flex;
    align-items: baseline;
    gap: 0.8rem;
}

.hero-title {
    font-size: 1.6rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0;
    letter-spacing: -0.5px;
}

.hero-subtitle {
    font-size: 0.85rem;
    color: #a0aec0;
    margin: 0;
    font-weight: 400;
}

/* ─── Pipeline Stepper ─── */
.pipeline-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1.2rem 1.5rem;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 12px;
    margin-bottom: 1.5rem;
}

.step {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    flex: 1;
}

.step-number {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 600;
    flex-shrink: 0;
}

.step-pending .step-number {
    background: rgba(255, 255, 255, 0.08);
    color: #718096;
    border: 2px solid #4a5568;
}

.step-active .step-number {
    background: linear-gradient(135deg, #5e81f4, #4c6ef5);
    color: #ffffff;
    border: 2px solid #5e81f4;
    box-shadow: 0 0 12px rgba(94, 129, 244, 0.4);
    animation: pulse-ring 2s ease-in-out infinite;
}

.step-done .step-number {
    background: linear-gradient(135deg, #38b2ac, #2f9e94);
    color: #ffffff;
    border: 2px solid #38b2ac;
}

@keyframes pulse-ring {
    0%, 100% { box-shadow: 0 0 8px rgba(94, 129, 244, 0.3); }
    50% { box-shadow: 0 0 16px rgba(94, 129, 244, 0.6); }
}

.step-label {
    font-size: 0.82rem;
    font-weight: 500;
}

.step-pending .step-label { color: #718096; }
.step-active .step-label { color: #5e81f4; }
.step-done .step-label { color: #38b2ac; }

.step-connector {
    flex: 0.5;
    height: 2px;
    margin: 0 0.5rem;
}

.step-connector-pending { background: #4a5568; }
.step-connector-done { background: linear-gradient(90deg, #38b2ac, #5e81f4); }

/* ─── Section Cards ─── */
.section-card {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}

.section-header {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 1rem;
    padding-bottom: 0.8rem;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}

.section-icon {
    font-size: 1.4rem;
}

.section-title {
    font-size: 1.1rem;
    font-weight: 600;
    color: #e2e8f0;
    margin: 0;
}

/* ─── File Info Card ─── */
.file-info-card {
    background: linear-gradient(135deg, rgba(94, 129, 244, 0.08), rgba(94, 129, 244, 0.03));
    border: 1px solid rgba(94, 129, 244, 0.15);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-bottom: 1rem;
}

.file-info-name {
    font-weight: 600;
    color: #e2e8f0;
    font-size: 0.95rem;
    margin-bottom: 0.4rem;
    word-break: break-all;
}

.file-info-meta {
    display: flex;
    gap: 1.2rem;
    font-size: 0.8rem;
    color: #a0aec0;
}

.file-info-meta span {
    display: flex;
    align-items: center;
    gap: 0.3rem;
}

/* ─── Status Badge ─── */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.25rem 0.7rem;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 500;
}

.status-success {
    background: rgba(56, 178, 172, 0.12);
    color: #38b2ac;
    border: 1px solid rgba(56, 178, 172, 0.25);
}

.status-processing {
    background: rgba(94, 129, 244, 0.12);
    color: #5e81f4;
    border: 1px solid rgba(94, 129, 244, 0.25);
}

.status-waiting {
    background: rgba(160, 174, 192, 0.1);
    color: #a0aec0;
    border: 1px solid rgba(160, 174, 192, 0.15);
}

/* ─── Risk Severity Badges ─── */
.severity-critical {
    background: rgba(245, 101, 101, 0.12);
    color: #fc8181;
    border: 1px solid rgba(245, 101, 101, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

.severity-high {
    background: rgba(237, 137, 54, 0.12);
    color: #ed8936;
    border: 1px solid rgba(237, 137, 54, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

.severity-medium {
    background: rgba(236, 201, 75, 0.12);
    color: #ecc94b;
    border: 1px solid rgba(236, 201, 75, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

.severity-low {
    background: rgba(72, 187, 120, 0.12);
    color: #48bb78;
    border: 1px solid rgba(72, 187, 120, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

/* ─── Risk Card ─── */
.risk-card {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 10px;
    padding: 1rem;
    margin-bottom: 0.8rem;
    border-left: 3px solid;
    transition: background 0.2s ease;
}

.risk-card:hover {
    background: rgba(255, 255, 255, 0.04);
}

.risk-card-critical { border-left-color: #fc8181; }
.risk-card-high { border-left-color: #ed8936; }
.risk-card-medium { border-left-color: #ecc94b; }
.risk-card-low { border-left-color: #48bb78; }

.risk-card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
}

.risk-card-category {
    font-size: 0.85rem;
    font-weight: 600;
    color: #e2e8f0;
}

.risk-card-description {
    font-size: 0.82rem;
    color: #a0aec0;
    line-height: 1.5;
}

.risk-card-ref {
    font-size: 0.75rem;
    color: #718096;
    margin-top: 0.4rem;
    font-style: italic;
}

/* ─── Metric Cards ─── */
.metric-row {
    display: flex;
    gap: 0.8rem;
    margin-bottom: 1.2rem;
}

.metric-card {
    flex: 1;
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 10px;
    padding: 0.6rem 0.4rem;
    text-align: center;
    min-width: 0;
}

.metric-value {
    font-size: 1.5rem;
    font-weight: 700;
    margin-bottom: 0.1rem;
}

.metric-label {
    font-size: 0.75rem;
    color: #a0aec0;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.metric-critical .metric-value { color: #fc8181; }
.metric-high .metric-value { color: #ed8936; }
.metric-medium .metric-value { color: #ecc94b; }
.metric-low .metric-value { color: #48bb78; }

/* ─── Empty State ─── */
.empty-state {
    text-align: center;
    padding: 3rem 2rem;
    color: #718096;
}

.empty-state-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    opacity: 0.5;
}

.empty-state-title {
    font-size: 1.1rem;
    font-weight: 600;
    color: #a0aec0;
    margin-bottom: 0.5rem;
}

.empty-state-text {
    font-size: 0.85rem;
    color: #718096;
}

/* ─── Download Button Override ─── */
div[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, #5e81f4, #4c6ef5) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    transition: all 0.2s ease !important;
}

div[data-testid="stDownloadButton"] > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(94, 129, 244, 0.35) !important;
}

/* ─── Tabs Override ─── */
button[data-baseweb="tab"] {
    font-weight: 500 !important;
    font-size: 0.85rem !important;
}

/* ─── Sidebar ─── */
section[data-testid="stSidebar"] {
    background: rgba(26, 26, 46, 0.95);
}

.sidebar-logo {
    text-align: center;
    padding: 1rem 0 1.5rem 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    margin-bottom: 1.5rem;
}

.sidebar-logo-text {
    font-size: 1.6rem;
    font-weight: 700;
    color: #e2e8f0;
    letter-spacing: -0.5px;
}

.sidebar-logo-sub {
    font-size: 0.78rem;
    color: #718096;
}

.sidebar-section-title {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #4a5568;
    font-weight: 600;
    margin: 1.5rem 0 0.8rem 0;
}

.sidebar-status-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.5rem 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.03);
    font-size: 0.82rem;
}

.sidebar-status-label {
    color: #a0aec0;
}

/* ─── Uploader Override ─── */
div[data-testid="stFileUploader"] > section {
    border: 2px dashed rgba(94, 129, 244, 0.25) !important;
    border-radius: 12px !important;
    background: rgba(94, 129, 244, 0.03) !important;
    transition: all 0.2s ease !important;
}

div[data-testid="stFileUploader"] > section:hover {
    border-color: rgba(94, 129, 244, 0.45) !important;
    background: rgba(94, 129, 244, 0.06) !important;
}

/* ─── Scrollable Content Area ─── */
.content-scroll {
    height: 500px;
    overflow-y: auto;
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 10px;
    padding: 1rem;
    background: rgba(0, 0, 0, 0.15);
}

/* ─── Fire Safety Severity Badges ─── */
.severity-conforme {
    background: rgba(72, 187, 120, 0.12);
    color: #48bb78;
    border: 1px solid rgba(72, 187, 120, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

.severity-observation {
    background: rgba(66, 153, 225, 0.12);
    color: #4299e1;
    border: 1px solid rgba(66, 153, 225, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

.severity-non_conforme_mineur {
    background: rgba(237, 137, 54, 0.12);
    color: #ed8936;
    border: 1px solid rgba(237, 137, 54, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

.severity-non_conforme_majeur {
    background: rgba(245, 101, 101, 0.12);
    color: #fc8181;
    border: 1px solid rgba(245, 101, 101, 0.25);
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
}

/* ─── Finding Card ─── */
.finding-card {
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid rgba(255, 255, 255, 0.06);
    border-radius: 10px;
    padding: 1rem;
    margin-bottom: 0.8rem;
    border-left: 3px solid;
    transition: background 0.2s ease;
}

.finding-card:hover {
    background: rgba(255, 255, 255, 0.04);
}

.finding-card-conforme { border-left-color: #48bb78; }
.finding-card-observation { border-left-color: #4299e1; }
.finding-card-non_conforme_mineur { border-left-color: #ed8936; }
.finding-card-non_conforme_majeur { border-left-color: #fc8181; }

.finding-card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.5rem;
}

.finding-card-category {
    font-size: 0.85rem;
    font-weight: 600;
    color: #e2e8f0;
}

.finding-card-description {
    font-size: 0.82rem;
    color: #a0aec0;
    line-height: 1.5;
}

.finding-card-ref {
    font-size: 0.75rem;
    color: #718096;
    margin-top: 0.4rem;
    font-style: italic;
}

/* ─── Fire Safety Metric Cards ─── */
.metric-conforme .metric-value { color: #48bb78; }
.metric-observation .metric-value { color: #4299e1; }
.metric-non_conforme_mineur .metric-value { color: #ed8936; }
.metric-non_conforme_majeur .metric-value { color: #fc8181; }

/* ─── Domain Selector ─── */
.domain-selector {
    display: flex;
    gap: 1rem;
    margin-bottom: 1.5rem;
}

/* ─── Section Divider ─── */
.section-divider {
    border: none;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    margin: 1.5rem 0;
}
</style>
"""
