"""Layout components."""
import streamlit as st
import textwrap
from frontend.ui.icons import get_lucide_svg

def ui_page_header(title: str, subtitle: str = "", icon_name: str = ""):
    """Render a consistent page header with title, subtitle, and optional icon."""
    icon_html = get_lucide_svg(icon_name, 28, "var(--primary)") if icon_name else ""
    st.markdown(textwrap.dedent(f"""
    <div class="pai-page-header">
        <div class="pai-page-title">{icon_html} {title}</div>{"<div class='pai-page-subtitle'>" + subtitle + "</div>" if subtitle else ""}
    </div>
    """), unsafe_allow_html=True)

def ui_section_header(title: str, icon_name: str = ""):
    """Render a section divider with title and icon."""
    icon_html = get_lucide_svg(icon_name, 20, "var(--text-primary)") if icon_name else ""
    st.markdown(textwrap.dedent(f"""
    <div class="pai-section-header">{icon_html} {title}</div>
    """), unsafe_allow_html=True)

def ui_hero_banner(title: str, subtitle: str, badges: list = None):
    """Render a large hero banner for the dashboard."""
    badges_html = ""
    if badges:
        badges_html = '<div class="pai-hero-badges">' + "".join([
            f'<div class="pai-hero-badge">{b}</div>' for b in badges
        ]) + '</div>'
    
    html = textwrap.dedent(f"""
    <div class="pai-hero">
        <div class="pai-hero-title">{title}</div>
        <div class="pai-hero-subtitle">{subtitle}</div>{badges_html}
    </div>
    """)
    st.markdown(html, unsafe_allow_html=True)

def ui_spacer(size: str = "24px"):
    """Add vertical spacing. Replaces all <br> tags."""
    st.markdown(f'<div style="height: {size};"></div>', unsafe_allow_html=True)
