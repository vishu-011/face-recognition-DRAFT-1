"""Sidebar components."""
import streamlit as st
import textwrap
from frontend.ui.icons import get_lucide_svg
from constants import STATUS_OPERATIONAL, STATUS_OFFLINE, STATUS_WARNING

def ui_sidebar_profile(username: str, role: str):
    """Render the user profile card in the sidebar."""
    user_icon = get_lucide_svg("user", 16, "var(--primary)")
    st.markdown(textwrap.dedent(f"""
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
    """), unsafe_allow_html=True)

def ui_sidebar_label(text: str):
    """Render a sidebar section label."""
    st.markdown(f'<div class="pai-sidebar-label">{text}</div>', unsafe_allow_html=True)

def ui_sidebar_status(label: str, status: str = STATUS_OPERATIONAL):
    """Render a sidebar status indicator."""
    color = "var(--success)" if status == STATUS_OPERATIONAL else "var(--danger)" if status == STATUS_OFFLINE else "var(--warning)"
    st.markdown(textwrap.dedent(f"""
    <div class="pai-sidebar-status">
        <span class="pai-status-dot" style="background-color: {color};"></span>
        {label}
    </div>
    """), unsafe_allow_html=True)
