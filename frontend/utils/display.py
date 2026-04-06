"""Display Utilities for ConformIA Streamlit frontend."""
import base64
import html
import json
import streamlit as st

SCROLL_HEIGHT = 600


def display_pdf(file_bytes: bytes) -> None:
    """Display a PDF file embedded in an iframe."""
    base64_pdf = base64.b64encode(file_bytes).decode('utf-8')
    pdf_display = (
        f'<iframe src="data:application/pdf;base64,{base64_pdf}" '
        f'width="100%" height="{SCROLL_HEIGHT}" type="application/pdf" '
        f'style="border-radius: 8px; border: 1px solid rgba(255,255,255,0.06);"></iframe>'
    )
    st.markdown(pdf_display, unsafe_allow_html=True)


def display_markdown(markdown_content: str) -> None:
    """Display markdown content in a scrollable native Streamlit container."""
    with st.container(height=SCROLL_HEIGHT):
        st.markdown(markdown_content)


def display_json_view(data) -> None:
    """Display JSON with native Streamlit component."""
    if isinstance(data, str):
        try:
            data = json.loads(data)
        except (json.JSONDecodeError, TypeError):
            pass
    st.json(data, expanded=False)


def display_summary(content: str) -> None:
    """Display summary/analysis content in a scrollable container."""
    with st.container(height=SCROLL_HEIGHT):
        st.markdown(content)


def severity_badge(severity: str) -> str:
    """Return an HTML badge for a risk severity level."""
    s = severity.lower() if severity else "low"
    labels = {
        "critical": "CRITICAL",
        "high": "HIGH",
        "medium": "MEDIUM",
        "low": "LOW",
    }
    label = labels.get(s, severity.upper())
    return f'<span class="severity-{s}">{html.escape(label)}</span>'


def risk_card_html(risk: dict) -> str:
    """Build HTML for a single risk card."""
    severity = (risk.get("severity") or "low").lower()
    category = html.escape(str(risk.get("category", "N/A")))
    description = html.escape(str(risk.get("description", "")))
    clause_ref = risk.get("clauseReference") or risk.get("contractReference", "")
    clause_ref = html.escape(str(clause_ref))
    mitigation = risk.get("mitigation", "")

    card = f"""
    <div class="risk-card risk-card-{severity}">
        <div class="risk-card-header">
            <span class="risk-card-category">{category}</span>
            {severity_badge(severity)}
        </div>
        <div class="risk-card-description">{description}</div>
    """
    if clause_ref:
        card += f'<div class="risk-card-ref">Ref: {clause_ref}</div>'
    if mitigation:
        card += f'<div class="risk-card-ref">Mitigation: {html.escape(str(mitigation))}</div>'
    card += "</div>"
    return card


def render_risk_metrics(risks: list) -> str:
    """Build HTML for risk severity metric cards."""
    counts = {"critical": 0, "high": 0, "medium": 0, "low": 0}
    for r in risks:
        s = (r.get("severity") or "low").lower()
        if s in counts:
            counts[s] += 1

    return f"""
    <div class="metric-row">
        <div class="metric-card metric-critical">
            <div class="metric-value">{counts["critical"]}</div>
            <div class="metric-label">Critical</div>
        </div>
        <div class="metric-card metric-high">
            <div class="metric-value">{counts["high"]}</div>
            <div class="metric-label">High</div>
        </div>
        <div class="metric-card metric-medium">
            <div class="metric-value">{counts["medium"]}</div>
            <div class="metric-label">Medium</div>
        </div>
        <div class="metric-card metric-low">
            <div class="metric-value">{counts["low"]}</div>
            <div class="metric-label">Low</div>
        </div>
    </div>
    """


# ─── Fire Safety helpers ───

_FIRE_SEVERITY_MAP = {
    "conforme": ("CONFORME", "conforme"),
    "observation": ("OBSERVATION", "observation"),
    "nonconformemineur": ("NC MINEUR", "non_conforme_mineur"),
    "nonconformemajeur": ("NC MAJEUR", "non_conforme_majeur"),
}


def fire_safety_severity_badge(severity: str) -> str:
    """Return an HTML badge for a fire safety severity level."""
    key = (severity or "conforme").lower().replace("_", "").replace(" ", "")
    label, css_class = _FIRE_SEVERITY_MAP.get(key, (severity, "conforme"))
    return f'<span class="severity-{html.escape(css_class)}">{html.escape(label)}</span>'


def finding_card_html(finding: dict) -> str:
    """Build HTML for a single fire safety finding card."""
    raw_severity = (finding.get("severity") or "Conforme")
    key = raw_severity.lower().replace("_", "").replace(" ", "")
    _, css_class = _FIRE_SEVERITY_MAP.get(key, (raw_severity, "conforme"))

    category = html.escape(str(finding.get("category", "N/A")))
    description = html.escape(str(finding.get("description", "")))
    reg_ref = html.escape(str(finding.get("regulatoryReference", "")))
    location = finding.get("location", "")
    recommendation = finding.get("recommendation", "")

    card = f"""
    <div class="finding-card finding-card-{css_class}">
        <div class="finding-card-header">
            <span class="finding-card-category">{category}</span>
            {fire_safety_severity_badge(raw_severity)}
        </div>
        <div class="finding-card-description">{description}</div>
    """
    if reg_ref:
        card += f'<div class="finding-card-ref">Ref: {reg_ref}</div>'
    if location:
        card += f'<div class="finding-card-ref">Localisation: {html.escape(str(location))}</div>'
    if recommendation:
        card += f'<div class="finding-card-ref">Recommandation: {html.escape(str(recommendation))}</div>'
    card += "</div>"
    return card


def render_finding_metrics(findings: list) -> str:
    """Build HTML for fire safety finding severity metric cards."""
    counts = {"conforme": 0, "observation": 0, "non_conforme_mineur": 0, "non_conforme_majeur": 0}
    for f in findings:
        raw = (f.get("severity") or "Conforme").lower().replace("_", "").replace(" ", "")
        _, css_class = _FIRE_SEVERITY_MAP.get(raw, ("", "conforme"))
        if css_class in counts:
            counts[css_class] += 1

    return f"""
    <div class="metric-row">
        <div class="metric-card metric-conforme">
            <div class="metric-value">{counts["conforme"]}</div>
            <div class="metric-label">Conforme</div>
        </div>
        <div class="metric-card metric-observation">
            <div class="metric-value">{counts["observation"]}</div>
            <div class="metric-label">Observation</div>
        </div>
        <div class="metric-card metric-non_conforme_mineur">
            <div class="metric-value">{counts["non_conforme_mineur"]}</div>
            <div class="metric-label">NC Mineur</div>
        </div>
        <div class="metric-card metric-non_conforme_majeur">
            <div class="metric-value">{counts["non_conforme_majeur"]}</div>
            <div class="metric-label">NC Majeur</div>
        </div>
    </div>
    """
