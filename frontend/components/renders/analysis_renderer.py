"""Analysis Renderer Component - Modern Design with domain dispatch."""
from pathlib import Path
import streamlit as st
from backend.baml_access import (
    analyse_contract_kcp, resume_contract,
    resume_fire_safety, analyse_fire_safety_regulatory,
)
from frontend.utils.display import display_summary
from frontend.utils.utils import load_kcp_file
from config.domains import DomainType


def _get_filename() -> str:
    """Get current filename safely."""
    return Path(st.session_state.get('current_file_name', 'document')).stem


def _get_checklist_path() -> Path:
    """Get checklist file path based on the active domain."""
    domain = st.session_state.get('domain', DomainType.CONTRACT)
    base = Path(__file__).parents[3] / "data"
    if domain == DomainType.FIRE_SAFETY:
        return base / "regulatory" / "erp_igh_checklist.md"
    return base / "kcp" / "kcp_example.md"


def render_analysis() -> None:
    """Render the analysis section with domain dispatch."""
    domain = st.session_state.get('domain', DomainType.CONTRACT)

    # Section header
    st.markdown(
        """<div class="section-header">
            <span class="section-icon">&#128202;</span>
            <p class="section-title">Analysis</p>
        </div>""",
        unsafe_allow_html=True,
    )

    if not st.session_state.get('extracted_info'):
        st.markdown(
            """<div class="empty-state">
                <div class="empty-state-icon">&#128202;</div>
                <div class="empty-state-title">Waiting for Extraction</div>
                <div class="empty-state-text">Information must be extracted before analysis can begin.</div>
            </div>""",
            unsafe_allow_html=True,
        )
        return

    # Show status
    has_summary = bool(st.session_state.get('resumed_content'))
    has_checklist = bool(st.session_state.get('kcp_analysis'))

    if has_summary and has_checklist:
        st.markdown(
            '<span class="status-badge status-success">Analysis Complete</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="status-badge status-processing">Analyzing...</span>',
            unsafe_allow_html=True,
        )

    st.markdown("")

    # Tab labels depend on domain
    if domain == DomainType.FIRE_SAFETY:
        tab_summary, tab_checklist = st.tabs(["Summary", "Regulatory Compliance"])
    else:
        tab_summary, tab_checklist = st.tabs(["Summary", "KCP Compliance"])

    # ── Summary tab ──
    with tab_summary:
        if not has_summary:
            spinner_msg = (
                "Generating fire safety summary..."
                if domain == DomainType.FIRE_SAFETY
                else "Generating contract summary..."
            )
            with st.spinner(spinner_msg):
                try:
                    if domain == DomainType.FIRE_SAFETY:
                        st.session_state.resumed_content = resume_fire_safety(
                            st.session_state.extracted_info
                        )
                    else:
                        st.session_state.resumed_content = resume_contract(
                            st.session_state.extracted_info
                        )
                    st.rerun()
                except Exception as e:
                    st.error(f"Summary generation failed: {e}")
                    return

        display_summary(st.session_state.resumed_content)
        st.download_button(
            label="Download Summary",
            data=st.session_state.resumed_content,
            file_name=f"summary_{_get_filename()}.md",
            mime="text/markdown",
            use_container_width=True,
        )

    # ── Checklist Compliance tab ──
    with tab_checklist:
        if not has_checklist:
            spinner_msg = (
                "Analyzing against regulatory checklist..."
                if domain == DomainType.FIRE_SAFETY
                else "Analyzing contract against KCP checklist..."
            )
            with st.spinner(spinner_msg):
                try:
                    checklist_content = load_kcp_file(str(_get_checklist_path()))
                    if domain == DomainType.FIRE_SAFETY:
                        st.session_state.kcp_analysis = analyse_fire_safety_regulatory(
                            st.session_state.extracted_info,
                            checklist_content,
                        )
                    else:
                        st.session_state.kcp_analysis = analyse_contract_kcp(
                            st.session_state.extracted_info,
                            checklist_content,
                        )
                    st.rerun()
                except Exception as e:
                    st.error(f"Checklist analysis failed: {e}")
                    return

        display_summary(st.session_state.kcp_analysis)
        label = (
            "Download Regulatory Analysis"
            if domain == DomainType.FIRE_SAFETY
            else "Download KCP Analysis"
        )
        st.download_button(
            label=label,
            data=st.session_state.kcp_analysis,
            file_name=f"compliance_analysis_{_get_filename()}.md",
            mime="text/markdown",
            use_container_width=True,
        )
