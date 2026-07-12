"""Card components."""
import streamlit as st
import textwrap
from frontend.ui.icons import get_lucide_svg

def ui_metric_card(title: str, value: str | int, icon_name: str = "activity", trend: str = None, status: str = "neutral"):
    """Renders a SaaS metric card."""
    icon_svg = get_lucide_svg(icon_name, 16, "#64748B")
    
    trend_html = ""
    if trend:
        color = "var(--success)" if trend.startswith("+") else "var(--danger)"
        trend_html = f"<span style='color: {color}; font-size: 0.875rem; margin-left: 8px; font-weight: 500;'>{trend}</span>"
        
    html = textwrap.dedent(f"""
    <div class="pai-card" style="padding: 20px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
            <div style="font-size: 0.875rem; font-weight: 500; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.05em; display: flex; align-items: center; gap: 8px;">{icon_svg}{title}</div>
            <span class="pai-status-dot" style="background-color: var(--{status});"></span>
        </div>
        <div style="font-size: 2rem; font-weight: 700; color: var(--text-primary);">{value} {trend_html}</div>
    </div>
    """)
    st.markdown(html, unsafe_allow_html=True)

def ui_card_header(title: str, icon_name: str = None) -> str:
    """Returns a styled card header."""
    icon_svg = get_lucide_svg(icon_name, 20, "var(--text-primary)") if icon_name else ""
    return textwrap.dedent(f"""
    <div class="pai-card-header">{icon_svg}{title}</div>
    """)

def ui_info_card(title: str, message: str, icon_name: str = "info"):
    """Renders a simple info card (e.g. AI Insights)."""
    icon_svg = get_lucide_svg(icon_name, 20, "var(--primary)")
    html = textwrap.dedent(f"""
    <div class="pai-card" style="padding: 16px; display: flex; gap: 12px; align-items: flex-start; background-color: var(--surface-secondary);">
        <div style="margin-top: 2px;">{icon_svg}</div>
        <div>
            <div style="font-weight: 600; font-size: 0.9rem; margin-bottom: 4px;">{title}</div>
            <div style="font-size: 0.85rem; color: var(--text-secondary); line-height: 1.5;">{message}</div>
        </div>
    </div>
    """)
    st.markdown(html, unsafe_allow_html=True)
