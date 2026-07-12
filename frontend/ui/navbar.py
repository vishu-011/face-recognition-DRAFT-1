"""Navbar components."""
import streamlit as st
import textwrap
from datetime import datetime
from frontend.ui.icons import get_lucide_svg

def ui_top_navbar(username: str, role: str = ""):
    """Render the fixed top navigation bar with a live system status ribbon."""
    bell_svg = get_lucide_svg("bell", 18, "var(--text-secondary)")
    settings_svg = get_lucide_svg("settings", 18, "var(--text-secondary)")
    moon_svg = get_lucide_svg("moon", 18, "var(--text-secondary)")
    current_time = datetime.now().strftime("%I:%M %p")
    initial = username[0].upper() if username else "U"

    st.markdown(textwrap.dedent(f"""
    <div class="pai-navbar">
        <div class="pai-navbar-brand">
            <span style="color: var(--primary); font-weight: 700;">Presence</span>
            <span style="color: var(--text-secondary); font-weight: 400;">AI</span>
        </div>
        <!-- Live System Status Ribbon -->
        <div style="display: flex; gap: 12px; margin-left: 24px; flex: 1;">
             <span style="font-size: 0.75rem; display: flex; align-items: center; gap: 4px; color: var(--text-secondary);">
                 <span class="pai-status-dot" style="background-color: var(--success);"></span> Core
             </span>
             <span style="font-size: 0.75rem; display: flex; align-items: center; gap: 4px; color: var(--text-secondary);">
                 <span class="pai-status-dot" style="background-color: var(--success);"></span> YOLO
             </span>
        </div>
        <div class="pai-navbar-actions">
            <span class="pai-navbar-time">{current_time}</span>
            <div class="pai-navbar-avatar" title="{username} ({role})">{initial}</div>
        </div>
    </div>
    """), unsafe_allow_html=True)
