"""ConformIA - Compliance Analysis Interface (Contracts & Fire Safety)."""
import streamlit as st
from frontend.styles import CUSTOM_CSS
from frontend.utils.utils import (
    initialize_session_state,
    get_pipeline_step,
    reset_all,
    STEP_LABELS,
)
from frontend.components.renders.document_renderer import render_document
from frontend.components.renders.extraction_renderer import render_extracted_info
from frontend.components.renders.analysis_renderer import render_analysis
from config.domains import DomainType, get_domain_config

# ─── Page Config ───
st.set_page_config(
    page_title="ConformIA",
    page_icon="\U0001F6E1",
    layout="wide",
    initial_sidebar_state="expanded",
)


def _inject_styles() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def _render_sidebar() -> None:
    """Render the sidebar with branding and pipeline status."""
    with st.sidebar:
        # Logo / Branding
        st.markdown(
            """<div class="sidebar-logo">
                <div class="sidebar-logo-text">ConformIA</div>
                <div class="sidebar-logo-sub">Compliance Analysis Platform</div>
            </div>""",
            unsafe_allow_html=True,
        )

        # Pipeline status
        st.markdown(
            '<div class="sidebar-section-title">Pipeline Status</div>',
            unsafe_allow_html=True,
        )

        current_step = get_pipeline_step()
        for i, label in enumerate(STEP_LABELS):
            if i < current_step:
                icon = "&#9989;"  # checkmark
                badge = '<span class="status-badge status-success">Done</span>'
            elif i == current_step:
                icon = "&#9654;"  # play
                badge = '<span class="status-badge status-processing">Active</span>'
            else:
                icon = "&#9711;"  # circle
                badge = '<span class="status-badge status-waiting">Pending</span>'

            st.markdown(
                f"""<div class="sidebar-status-item">
                    <span class="sidebar-status-label">{icon} {label}</span>
                    {badge}
                </div>""",
                unsafe_allow_html=True,
            )

        # Info section
        st.markdown(
            '<div class="sidebar-section-title">About</div>',
            unsafe_allow_html=True,
        )
        domain_cfg = get_domain_config()
        st.caption(
            "ConformIA analyses documents for compliance: "
            "contract risk analysis and fire safety regulatory compliance."
        )
        st.markdown(
            f'<div class="sidebar-section-title">Active Domain</div>',
            unsafe_allow_html=True,
        )
        st.caption(f"{domain_cfg.icon} {domain_cfg.label}")

        st.markdown(
            '<div class="sidebar-section-title">Supported Formats</div>',
            unsafe_allow_html=True,
        )
        st.caption("PDF, Word (DOCX), PowerPoint (PPTX)")


def _render_pipeline_stepper() -> None:
    """Render the horizontal pipeline stepper bar."""
    current_step = get_pipeline_step()
    steps_html = ""

    for i, label in enumerate(STEP_LABELS):
        if i < current_step:
            state = "done"
            number = "&#10003;"
        elif i == current_step:
            state = "active"
            number = str(i + 1)
        else:
            state = "pending"
            number = str(i + 1)

        steps_html += f"""
        <div class="step step-{state}">
            <div class="step-number">{number}</div>
            <div class="step-label">{label}</div>
        </div>
        """
        # Connector between steps (not after last)
        if i < len(STEP_LABELS) - 1:
            conn_state = "done" if i < current_step else "pending"
            steps_html += f'<div class="step-connector step-connector-{conn_state}"></div>'

    st.markdown(
        f'<div class="pipeline-container">{steps_html}</div>',
        unsafe_allow_html=True,
    )


def _render_hero_with_domain() -> None:
    """Render the compact hero banner with inline domain selector."""
    current_domain = st.session_state.get('domain', DomainType.CONTRACT)

    # Compact hero banner with title on the left
    st.markdown(
        """<div class="hero-banner">
            <div class="hero-row">
                <div class="hero-left">
                    <p class="hero-title">ConformIA</p>
                    <p class="hero-subtitle">Compliance Analysis Platform</p>
                </div>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )

    # Domain selector buttons right below the hero (compact row)
    col_left, col_btn1, col_btn2, col_right = st.columns([2, 1.5, 1.5, 2])
    with col_btn1:
        contract_type = "primary" if current_domain == DomainType.CONTRACT else "secondary"
        if st.button(
            "Contract Risk",
            use_container_width=True,
            type=contract_type,
            key="btn_contract",
        ):
            if current_domain != DomainType.CONTRACT:
                st.session_state.domain = DomainType.CONTRACT
                reset_all()
                st.rerun()

    with col_btn2:
        fire_type = "primary" if current_domain == DomainType.FIRE_SAFETY else "secondary"
        if st.button(
            "Fire Safety",
            use_container_width=True,
            type=fire_type,
            key="btn_fire_safety",
        ):
            if current_domain != DomainType.FIRE_SAFETY:
                st.session_state.domain = DomainType.FIRE_SAFETY
                reset_all()
                st.rerun()


def _render_upload_zone():
    """Render the file upload zone and return the uploaded file."""
    domain_cfg = get_domain_config()
    return st.file_uploader(
        f"Upload a document for {domain_cfg.label}",
        type=domain_cfg.file_types,
        help=f"Supported: {', '.join(t.upper() for t in domain_cfg.file_types)}",
        label_visibility="collapsed",
    )


def main() -> None:
    initialize_session_state()
    _inject_styles()
    _render_sidebar()
    _render_hero_with_domain()
    _render_pipeline_stepper()

    # Upload area
    uploaded_file = _render_upload_zone()

    if uploaded_file is None:
        # Empty state
        st.markdown(
            """<div class="empty-state">
                <div class="empty-state-icon">&#128195;</div>
                <div class="empty-state-title">No document uploaded</div>
                <div class="empty-state-text">
                    Drag and drop a document above or click Browse files to get started.
                </div>
            </div>""",
            unsafe_allow_html=True,
        )
        return

    file_bytes = uploaded_file.read()

    # Row 1: Document (45%) | Extraction (55%)
    col_doc, col_extract = st.columns([4.5, 5.5], gap="large")

    with col_doc:
        render_document(file_bytes, uploaded_file)

    with col_extract:
        render_extracted_info()

    # Divider between rows
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # Row 2: Analysis (full width)
    render_analysis()


if __name__ == "__main__":
    main()
