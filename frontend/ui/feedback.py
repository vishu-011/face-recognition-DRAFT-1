"""Feedback components."""
import streamlit as st
import textwrap
from frontend.ui.icons import get_lucide_svg

def ui_empty_state(title: str, message: str, icon_name: str = "box"):
    """Render a subtle empty state for missing data."""
    icon_html = get_lucide_svg(icon_name, 48, "var(--text-tertiary)")
    html = textwrap.dedent(f"""
    <div class="pai-empty-state">
        <div class="pai-empty-state-icon">{icon_html}</div>
        <div class="pai-empty-state-title">{title}</div>
        <div class="pai-empty-state-text">{message}</div>
    </div>
    """)
    st.markdown(html, unsafe_allow_html=True)

def ui_notification(message: str, variant: str = "success"):
    """Displays a standardized toast notification."""
    st.toast(message)
