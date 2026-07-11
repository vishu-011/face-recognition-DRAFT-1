"""
Presence AI — Navigation Components
======================================
Top navbar and sidebar components.
"""

import streamlit as st
from datetime import datetime
from frontend.theme.icons import icon
from frontend.theme.colors import Colors


def top_navbar(username: str, role: str = ""):
    """Render the fixed top navigation bar."""
    bell_svg = icon("bell", 18, "var(--text-secondary)")
    settings_svg = icon("settings", 18, "var(--text-secondary)")
    moon_svg = icon("moon", 18, "var(--text-secondary)")
    current_time = datetime.now().strftime("%I:%M %p")
    initial = username[0].upper() if username else "U"

    st.markdown(f"""
    <div class="pai-navbar">
        <div class="pai-navbar-brand">
            <span style="color: var(--primary); font-weight: 700;">Presence</span>
            <span style="color: var(--text-secondary); font-weight: 400;">AI</span>
            <span style="font-size: var(--text-tiny); color: var(--text-tertiary);
                         background: var(--neutral-bg); padding: 2px 8px;
                         border-radius: var(--radius-full); font-weight: var(--weight-medium);">v2.0</span>
        </div>
        <div class="pai-navbar-actions">
            <span class="pai-navbar-time">{current_time}</span>
            <div class="pai-navbar-action" title="Toggle Dark Mode">{moon_svg}</div>
            <div class="pai-navbar-action" title="Notifications">{bell_svg}</div>
            <div class="pai-navbar-action" title="Settings">{settings_svg}</div>
            <div class="pai-navbar-avatar" title="{username} ({role})">{initial}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def sidebar_profile(username: str, role: str):
    """Render the user profile card in the sidebar."""
    user_icon = icon("user", 16, "var(--primary)")
    st.markdown(f"""
    <div class="pai-sidebar-profile">
        <div style="display:flex;align-items:center;gap:var(--space-3);">
            <div style="width:32px;height:32px;border-radius:var(--radius-full);
                        background:var(--primary-light);display:flex;align-items:center;
                        justify-content:center;">{user_icon}</div>
            <div>
                <div class="pai-sidebar-profile-name">{username}</div>
                <div class="pai-sidebar-profile-role">{role.title()} Account</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def sidebar_label(text: str):
    """Render a sidebar section label."""
    st.markdown(f'<div class="pai-sidebar-label">{text}</div>', unsafe_allow_html=True)


def sidebar_status(label: str, status: str = "operational"):
    """Render a sidebar status indicator."""
    color = {
        "operational": Colors.SUCCESS,
        "offline": Colors.DANGER,
        "degraded": Colors.WARNING,
    }.get(status, Colors.NEUTRAL)
    st.markdown(f"""
    <div class="pai-sidebar-status">
        <span class="pai-status-dot" style="background-color: {color};"></span>
        {label}
    </div>
    """, unsafe_allow_html=True)
