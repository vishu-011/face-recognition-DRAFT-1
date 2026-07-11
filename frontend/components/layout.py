"""
Presence AI — Layout Components
=================================
Standardized page structure components.
Every page uses these instead of raw st.markdown.
"""

import streamlit as st
from frontend.theme.icons import icon


def page_header(title: str, subtitle: str = "", icon_name: str = ""):
    """Render a consistent page header with title, subtitle, and optional icon."""
    icon_html = icon(icon_name, 28, "var(--primary)") if icon_name else ""
    st.markdown(f"""
    <div class="pai-page-header">
        <div class="pai-page-title">{icon_html} {title}</div>
        {"<div class='pai-page-subtitle'>" + subtitle + "</div>" if subtitle else ""}
    </div>
    """, unsafe_allow_html=True)


def section_header(title: str, icon_name: str = ""):
    """Render a section divider with title and icon."""
    icon_html = icon(icon_name, 20, "var(--text-primary)") if icon_name else ""
    st.markdown(f"""
    <div class="pai-section-header">
        {icon_html} {title}
    </div>
    """, unsafe_allow_html=True)


def card_header(title: str, icon_name: str = "") -> str:
    """Return HTML for a card header (used inside cards)."""
    icon_html = icon(icon_name, 18, "var(--text-primary)") if icon_name else ""
    return f'<div class="pai-card-header">{icon_html} {title}</div>'


def card(content: str = "", header: str = "", icon_name: str = "", compact: bool = False):
    """Render a card container with optional header.

    This replaces all manual <div class='saas-card'> open/close patterns.
    """
    compact_class = " pai-card-compact" if compact else ""
    header_html = card_header(header, icon_name) if header else ""
    st.markdown(f"""
    <div class="pai-card{compact_class}">
        {header_html}
        {content}
    </div>
    """, unsafe_allow_html=True)


import contextlib

@contextlib.contextmanager
def ui_card(header: str = "", icon_name: str = "", compact: bool = False):
    """Context manager for a styled card containing Streamlit widgets.
    
    This must be used with `with ui_card(...):` and replaces `card_open()` / `card_close()`.
    """
    header_html = card_header(header, icon_name) if header else ""
    with st.container():
        st.html(f'<span class="pai-card-marker" style="display:none;"></span>{header_html}')
        yield


def spacer(size: str = "24px"):
    """Add vertical spacing. Replaces all <br> tags."""
    st.markdown(f'<div style="height: {size};"></div>', unsafe_allow_html=True)
