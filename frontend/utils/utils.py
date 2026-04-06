import os
from datetime import datetime
from pathlib import Path
import streamlit as st
from config.settings import DATA_DIR
from config.domains import DomainType

# Pipeline step constants
STEP_UPLOAD = 0
STEP_OCR = 1
STEP_EXTRACT = 2
STEP_ANALYZE = 3

STEP_LABELS = ["Upload", "OCR", "Extraction", "Analysis"]


def initialize_session_state() -> None:
    """Initialize all session state variables."""
    defaults = {
        'uploaded_file': None,
        'markdown_content': None,
        'extracted_info': None,
        'resumed_content': None,
        'kcp_analysis': None,
        'saved_path': None,
        'ocr_complete': False,
        'current_file_name': None,
        'pipeline_step': STEP_UPLOAD,
        'domain': DomainType.CONTRACT,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_pipeline_step() -> int:
    """Compute the current pipeline step based on session state."""
    if st.session_state.get('resumed_content') or st.session_state.get('kcp_analysis'):
        return STEP_ANALYZE
    if st.session_state.get('extracted_info'):
        return STEP_EXTRACT
    if st.session_state.get('ocr_complete'):
        return STEP_OCR
    if st.session_state.get('current_file_name'):
        return STEP_UPLOAD
    return STEP_UPLOAD


def reset_downstream(from_step: int) -> None:
    """Reset all session state downstream of a given pipeline step."""
    if from_step <= STEP_OCR:
        st.session_state.markdown_content = None
        st.session_state.ocr_complete = False
    if from_step <= STEP_EXTRACT:
        st.session_state.extracted_info = None
    if from_step <= STEP_ANALYZE:
        st.session_state.resumed_content = None
        st.session_state.kcp_analysis = None


def reset_all() -> None:
    """Reset the entire pipeline state (used when switching domains)."""
    st.session_state.uploaded_file = None
    st.session_state.markdown_content = None
    st.session_state.extracted_info = None
    st.session_state.resumed_content = None
    st.session_state.kcp_analysis = None
    st.session_state.saved_path = None
    st.session_state.ocr_complete = False
    st.session_state.current_file_name = None
    st.session_state.pipeline_step = STEP_UPLOAD


def format_file_size(size_bytes: int) -> str:
    """Format bytes into a human-readable size string."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"


def get_file_type_label(mime_type: str) -> str:
    """Return a short human-readable label for a MIME type."""
    mapping = {
        'application/pdf': 'PDF',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document': 'Word (DOCX)',
        'application/vnd.openxmlformats-officedocument.presentationml.presentation': 'PowerPoint (PPTX)',
    }
    return mapping.get(mime_type, mime_type)


def save_file(content: str, original_filename: str) -> None:
    """Save the OCR content to a markdown file."""
    if not content or not original_filename:
        return

    output_dir_path = Path(DATA_DIR) / "ocr"
    output_dir_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_name = original_filename.rsplit('.', 1)[0]
    save_path = output_dir_path / f"{base_name}_ocr_{timestamp}.md"

    with open(save_path, 'w', encoding='utf-8') as f:
        f.write(content)

    st.session_state.saved_path = str(save_path)
    st.session_state.current_file_name = original_filename


def load_kcp_file(filepath: str) -> str:
    """Load KCP markdown file from the given path."""
    kcp_file = Path(filepath)
    if not kcp_file.exists():
        raise FileNotFoundError(f"KCP file not found: {kcp_file}")
    with open(kcp_file, 'r', encoding='utf-8') as f:
        return f.read()
