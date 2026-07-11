"""
Presence AI — Feedback Components
====================================
Toasts, loading screens, skeleton loaders, progress indicators.
"""

import streamlit as st
from frontend.theme.icons import icon
from frontend.theme.colors import Colors


def toast_html(message: str, variant: str = "success") -> str:
    """Return HTML for a toast notification.

    Note: For actual use, call st.toast() which Streamlit supports natively.
    This provides consistent icon mapping.
    """
    icons_map = {
        "success": ("check-circle", Colors.SUCCESS),
        "warning": ("alert-triangle", Colors.WARNING),
        "danger": ("x-circle", Colors.DANGER),
        "info": ("info", Colors.INFO),
    }
    icon_name, color = icons_map.get(variant, ("info", Colors.NEUTRAL))
    icon_html = icon(icon_name, 18, color)
    return f"""
    <div class="pai-toast" style="border-left: 3px solid {color};">
        {icon_html}
        <span>{message}</span>
    </div>
    """


def loading_status(message: str = "Processing...", icon_name: str = "loader"):
    """Render a loading status message."""
    icon_html = icon(icon_name, 18, "var(--primary)")
    st.markdown(f"""
    <div style="display:flex;align-items:center;gap:var(--space-3);
                padding:var(--space-4);color:var(--text-secondary);
                font-size:var(--text-caption);font-weight:var(--weight-medium);">
        <span class="pai-animate-pulse">{icon_html}</span>
        {message}
    </div>
    """, unsafe_allow_html=True)


def progress_card(title: str, value: float, max_value: float = 100.0,
                  label: str = ""):
    """Render a progress indicator card."""
    pct = min(100, (value / max_value) * 100) if max_value > 0 else 0
    display_label = label or f"{value:.0f}/{max_value:.0f}"
    st.markdown(f"""
    <div class="pai-card pai-card-compact">
        <div style="display:flex;justify-content:space-between;margin-bottom:var(--space-2);">
            <span style="font-size:var(--text-caption);font-weight:var(--weight-semibold);
                         color:var(--text-primary);">{title}</span>
            <span style="font-size:var(--text-tiny);color:var(--text-secondary);">{display_label}</span>
        </div>
        <div class="pai-progress-bar-bg">
            <div class="pai-progress-bar-fill" style="width:{pct}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
