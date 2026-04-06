"""Domain configuration for ConformIA."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import List

import streamlit as st


class DomainType(str, Enum):
    CONTRACT = "contract"
    FIRE_SAFETY = "fire_safety"


@dataclass(frozen=True)
class DomainConfig:
    domain: DomainType
    label: str
    icon: str
    file_types: List[str]
    checklist_subdir: str
    checklist_filename: str
    severity_levels: List[str]
    analysis_tab_labels: List[str]
    extraction_tab_labels: List[str]


CONTRACT_CONFIG = DomainConfig(
    domain=DomainType.CONTRACT,
    label="Contract Risk Analysis",
    icon="\u2696\ufe0f",
    file_types=["pdf", "docx", "pptx"],
    checklist_subdir="kcp",
    checklist_filename="kcp_example.md",
    severity_levels=["Critical", "High", "Medium", "Low"],
    analysis_tab_labels=["Summary", "KCP Compliance"],
    extraction_tab_labels=["Overview", "Risks", "Raw JSON"],
)

FIRE_SAFETY_CONFIG = DomainConfig(
    domain=DomainType.FIRE_SAFETY,
    label="Fire Safety Compliance",
    icon="\U0001F6E1\ufe0f",
    file_types=["pdf", "docx", "pptx"],
    checklist_subdir="regulatory",
    checklist_filename="erp_igh_checklist.md",
    severity_levels=["Conforme", "Observation", "NonConformeMineur", "NonConformeMajeur"],
    analysis_tab_labels=["Summary", "Regulatory Compliance"],
    extraction_tab_labels=["Overview", "Findings", "Raw JSON"],
)

DOMAIN_CONFIGS = {
    DomainType.CONTRACT: CONTRACT_CONFIG,
    DomainType.FIRE_SAFETY: FIRE_SAFETY_CONFIG,
}


def get_domain_config() -> DomainConfig:
    """Return the DomainConfig for the currently active domain."""
    domain = st.session_state.get("domain", DomainType.CONTRACT)
    return DOMAIN_CONFIGS[domain]
