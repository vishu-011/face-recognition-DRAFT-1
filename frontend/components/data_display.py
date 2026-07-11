"""
Presence AI — Data Display Components
========================================
Empty states, data tables, and data formatting utilities.
"""

import streamlit as st
from frontend.theme.icons import icon


def empty_state(title: str = "No data available",
                description: str = "",
                icon_name: str = "inbox"):
    """Render a styled empty state placeholder.

    Replaces bare st.info() calls for empty data sections.
    """
    icon_html = icon(icon_name, 48, "var(--text-tertiary)")
    desc_html = f'<div class="pai-empty-state-text">{description}</div>' if description else ""
    st.markdown(f"""
    <div class="pai-empty-state">
        <div class="pai-empty-state-icon">{icon_html}</div>
        <div class="pai-empty-state-title">{title}</div>
        {desc_html}
    </div>
    """, unsafe_allow_html=True)


def camera_placeholder(message: str = "Camera Offline"):
    """Render a camera feed placeholder."""
    cam_icon = icon("camera", 48, "var(--text-tertiary)")
    st.markdown(f"""
    <div class="pai-empty-state" style="height:300px;">
        <div class="pai-empty-state-icon">{cam_icon}</div>
        <div class="pai-empty-state-title">{message}</div>
    </div>
    """, unsafe_allow_html=True)


def info_row(label: str, value: str) -> str:
    """Return HTML for a labeled info row inside a card."""
    return f"""
    <div style="display:flex;justify-content:space-between;align-items:center;
                padding:var(--space-2) 0;border-bottom:1px solid var(--border);">
        <span style="font-size:var(--text-caption);color:var(--text-secondary);font-weight:var(--weight-medium);">{label}</span>
        <span style="font-size:var(--text-caption);font-weight:var(--weight-semibold);color:var(--text-primary);">{value}</span>
    </div>
    """
