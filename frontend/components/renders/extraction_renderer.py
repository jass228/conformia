"""Extraction Renderer Component - Modern Design with risk/finding cards."""
import json
from pathlib import Path
import streamlit as st
from backend.baml_access import extract_legal_info, extract_fire_safety_info
from frontend.utils.display import (
    display_json_view, risk_card_html, render_risk_metrics,
    finding_card_html, render_finding_metrics,
)
from config.domains import DomainType


def _parse_extracted(raw) -> dict:
    """Ensure extracted info is a dict."""
    if isinstance(raw, str):
        try:
            return json.loads(raw)
        except (json.JSONDecodeError, TypeError):
            return {}
    return raw if isinstance(raw, dict) else {}


# ─── Contract rendering helpers ───

def _render_contract_overview(data: dict) -> None:
    """Render a quick overview of the contract metadata."""
    title = data.get("documentTitle", "N/A")
    doc_type = data.get("documentType", "N/A")
    doc_date = data.get("documentDate", "N/A")
    parties = data.get("parties", "N/A")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Title:** {title}")
        st.markdown(f"**Type:** {doc_type}")
    with col2:
        st.markdown(f"**Date:** {doc_date}")
        st.markdown(f"**Parties:** {parties}")

    summary = data.get("summary", "")
    if summary:
        st.markdown("---")
        st.markdown(f"**Summary:** {summary}")


def _render_risk_cards(risks: list) -> None:
    """Render risk severity metrics and individual risk cards."""
    if not risks:
        st.info("No risks identified in this document.")
        return

    st.markdown(render_risk_metrics(risks), unsafe_allow_html=True)

    with st.container(height=500):
        cards_html = ""
        for risk in risks:
            cards_html += risk_card_html(risk)
        st.markdown(cards_html, unsafe_allow_html=True)


# ─── Fire Safety rendering helpers ───

def _render_fire_safety_overview(data: dict) -> None:
    """Render a quick overview of fire safety building metadata."""
    building_name = data.get("buildingName", "N/A")
    classification = data.get("buildingClassification", "N/A")
    erp_type = data.get("erpType", "N/A")
    inspection_date = data.get("inspectionDate", "N/A")
    inspector = data.get("inspector", "N/A")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Batiment:** {building_name}")
        st.markdown(f"**Classification:** {classification}")
        st.markdown(f"**Type ERP:** {erp_type}")
    with col2:
        st.markdown(f"**Date inspection:** {inspection_date}")
        st.markdown(f"**Inspecteur:** {inspector}")

    summary = data.get("summary", "")
    if summary:
        st.markdown("---")
        st.markdown(f"**Synthese:** {summary}")


def _render_finding_cards(findings: list) -> None:
    """Render fire safety finding metrics and individual finding cards."""
    if not findings:
        st.info("No findings identified in this document.")
        return

    st.markdown(render_finding_metrics(findings), unsafe_allow_html=True)

    with st.container(height=500):
        cards_html = ""
        for finding in findings:
            cards_html += finding_card_html(finding)
        st.markdown(cards_html, unsafe_allow_html=True)


# ─── Main renderer with domain dispatch ───

def render_extracted_info() -> None:
    """Render the extracted information section."""
    domain = st.session_state.get('domain', DomainType.CONTRACT)

    # Section header
    st.markdown(
        """<div class="section-header">
            <span class="section-icon">&#128269;</span>
            <p class="section-title">Extraction</p>
        </div>""",
        unsafe_allow_html=True,
    )

    # Check if OCR is done
    if not st.session_state.get('markdown_content'):
        st.markdown(
            """<div class="empty-state">
                <div class="empty-state-icon">&#128269;</div>
                <div class="empty-state-title">Waiting for OCR</div>
                <div class="empty-state-text">Upload a document to start the analysis pipeline.</div>
            </div>""",
            unsafe_allow_html=True,
        )
        return

    # Process extraction if needed
    if st.session_state.extracted_info is None:
        st.markdown(
            '<span class="status-badge status-processing">Extracting...</span>',
            unsafe_allow_html=True,
        )
        spinner_msg = (
            "Extracting fire safety information..."
            if domain == DomainType.FIRE_SAFETY
            else "Extracting legal information..."
        )
        with st.spinner(spinner_msg):
            try:
                if domain == DomainType.FIRE_SAFETY:
                    extracted = extract_fire_safety_info(st.session_state.markdown_content)
                else:
                    extracted = extract_legal_info(st.session_state.markdown_content)
                st.session_state.extracted_info = extracted
                st.rerun()
            except Exception as e:
                st.error(f"Extraction failed: {e}")
                return

    # Display results
    if st.session_state.get('extracted_info'):
        st.markdown(
            '<span class="status-badge status-success">Extraction Complete</span>',
            unsafe_allow_html=True,
        )
        st.markdown("")

        data = _parse_extracted(st.session_state.extracted_info)

        if domain == DomainType.FIRE_SAFETY:
            findings = data.get("findings", [])
            tab_overview, tab_findings, tab_json = st.tabs(
                ["Overview", f"Findings ({len(findings)})", "Raw JSON"]
            )
            with tab_overview:
                _render_fire_safety_overview(data)
            with tab_findings:
                _render_finding_cards(findings)
            with tab_json:
                display_json_view(st.session_state.extracted_info)
        else:
            risks = data.get("risks", [])
            tab_overview, tab_risks, tab_json = st.tabs(
                ["Overview", f"Risks ({len(risks)})", "Raw JSON"]
            )
            with tab_overview:
                _render_contract_overview(data)
            with tab_risks:
                _render_risk_cards(risks)
            with tab_json:
                display_json_view(st.session_state.extracted_info)

        # Download
        if st.session_state.get('current_file_name'):
            filename = Path(st.session_state.current_file_name).stem
        else:
            filename = "document"

        json_str = json.dumps(data, indent=2, ensure_ascii=False) if isinstance(data, dict) else str(st.session_state.extracted_info)
        st.download_button(
            label="Download Extraction (JSON)",
            data=json_str,
            file_name=f"extracted_{filename}.json",
            mime="application/json",
            use_container_width=True,
        )
