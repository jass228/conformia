"""Document Renderer Component - Domain-agnostic OCR display."""
from pathlib import Path
import streamlit as st
from streamlit.runtime.uploaded_file_manager import UploadedFile
from backend.ocr import ocr_mistral
from frontend.utils.utils import (
    save_file, reset_downstream, format_file_size, get_file_type_label,
    STEP_OCR,
)
from frontend.utils.display import display_pdf, display_markdown


def _render_file_info(uploaded_file: UploadedFile, file_bytes: bytes) -> None:
    """Render the file information card."""
    file_type = get_file_type_label(uploaded_file.type)
    file_size = format_file_size(len(file_bytes))

    st.markdown(
        f"""<div class="file-info-card">
            <div class="file-info-name">{uploaded_file.name}</div>
            <div class="file-info-meta">
                <span>{file_type}</span>
                <span>{file_size}</span>
            </div>
        </div>""",
        unsafe_allow_html=True,
    )


def render_document(file_bytes: bytes, uploaded_file: UploadedFile) -> None:
    """Render the document section with OCR processing."""

    # Detect new file and reset pipeline
    if st.session_state.current_file_name != uploaded_file.name:
        st.session_state.current_file_name = uploaded_file.name
        reset_downstream(STEP_OCR)

    # Section header
    st.markdown(
        """<div class="section-header">
            <span class="section-icon">&#128196;</span>
            <p class="section-title">Document</p>
        </div>""",
        unsafe_allow_html=True,
    )

    # File info
    _render_file_info(uploaded_file, file_bytes)

    # Status indicator
    if st.session_state.ocr_complete:
        st.markdown(
            '<span class="status-badge status-success">OCR Complete</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="status-badge status-processing">Processing...</span>',
            unsafe_allow_html=True,
        )

    st.markdown("")  # spacer

    # Content tabs
    tab_preview, tab_ocr = st.tabs(["Preview", "OCR Result"])

    with tab_preview:
        if uploaded_file.type == "application/pdf":
            display_pdf(file_bytes)
        else:
            st.info(f"Preview not available for {get_file_type_label(uploaded_file.type)} files.")
            st.caption(f"File size: {format_file_size(len(file_bytes))}")

    with tab_ocr:
        if st.session_state.ocr_complete and st.session_state.markdown_content:
            display_markdown(st.session_state.markdown_content)
            st.download_button(
                label="Download Markdown",
                data=st.session_state.markdown_content,
                file_name=f"{Path(uploaded_file.name).stem}.md",
                mime="text/markdown",
                use_container_width=True,
            )
        else:
            with st.spinner("Extracting text with OCR..."):
                try:
                    ocr_result = ocr_mistral(file_bytes, uploaded_file.type)
                    if ocr_result:
                        st.session_state.markdown_content = ocr_result
                        st.session_state.ocr_complete = True
                        save_file(ocr_result, uploaded_file.name)
                        st.rerun()
                    else:
                        st.error("OCR returned an empty result.")
                except Exception as e:
                    st.error(f"OCR failed: {e}")
