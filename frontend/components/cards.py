"""
Presence AI — Card Components
================================
Specialized card variants: metric cards, hero banner, system health.
"""

import streamlit as st
from frontend.theme.icons import icon
from frontend.theme.colors import Colors


def metric_card(title: str, value, icon_name: str = "activity",
                trend: str = "", status: str = "neutral"):
    """Render a KPI metric card with optional trend indicator."""
    icon_html = icon(icon_name, 16, "var(--text-secondary)")

    trend_html = ""
    if trend:
        direction = "up" if trend.startswith("+") else "down"
        trend_html = f'<span class="pai-metric-trend {direction}">{trend}</span>'

    dot_color = {
        "success": Colors.SUCCESS,
        "warning": Colors.WARNING,
        "danger": Colors.DANGER,
        "info": Colors.INFO,
    }.get(status, Colors.NEUTRAL)

    html_str = f'<div class="pai-metric"><div class="pai-metric-label"><span style="display:flex;align-items:center;gap:8px;">{icon_html} {title}</span><span class="pai-status-dot" style="background-color: {dot_color};"></span></div><div class="pai-metric-value">{value} {trend_html}</div></div>'
    st.markdown(html_str, unsafe_allow_html=True)


def hero_banner(title: str, subtitle: str, badges: list[dict] = None):
    """Render a full-width hero banner with status badges.

    Args:
        title: Main greeting text.
        subtitle: Descriptive text.
        badges: List of dicts with 'label', 'color' (CSS color), 'icon_name'.
    """
    badges = badges or []
    badges_html = ""
    for b in badges:
        dot_color = b.get("color", Colors.SUCCESS)
        b_icon = icon(b.get("icon_name", ""), 14, "white") if b.get("icon_name") else ""
        badge_icon = b_icon if b_icon else f'<span class="pai-status-dot" style="background-color: {dot_color};"></span>'
        badges_html += f'<div class="pai-hero-badge">{badge_icon} {b["label"]}</div>'

    html_str = f'<div class="pai-hero"><div class="pai-hero-title">{title}</div><div class="pai-hero-subtitle">{subtitle}</div><div class="pai-hero-badges">{badges_html}</div></div>'
    st.markdown(html_str, unsafe_allow_html=True)


def system_health_card(services: list[dict]):
    """Render a grid of service status items.

    Args:
        services: List of dicts with 'name', 'status' ('operational'/'offline'/'degraded').
    """
    items_html = ""
    for svc in services:
        status = svc.get("status", "operational")
        color = {
            "operational": Colors.SUCCESS,
            "offline": Colors.DANGER,
            "degraded": Colors.WARNING,
        }.get(status, Colors.NEUTRAL)
        label = status.capitalize()
        items_html += f'<div style="text-align:center;"><div style="font-size:var(--text-caption);font-weight:var(--weight-semibold);color:var(--text-primary);margin-bottom:var(--space-2);">{svc["name"]}</div><div style="display:flex;align-items:center;justify-content:center;gap:var(--space-2);font-size:var(--text-tiny);color:{color};font-weight:var(--weight-semibold);"><span class="pai-status-dot" style="background-color:{color};"></span> {label}</div></div>'

    html_str = f'<div class="pai-card" style="padding:var(--space-5);"><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:var(--space-5);">{items_html}</div></div>'
    st.markdown(html_str, unsafe_allow_html=True)
