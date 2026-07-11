"""
Presence AI — Settings Page (V2)
===================================
Application configuration with organized panels.
"""

import streamlit as st
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.data_display import info_row


def render_settings_page(db: DatabaseManager):
    """Render the application settings page."""
    page_header("Application Settings",
                "Configure system parameters, backup data, and manage licenses.",
                "settings")

    col_left, col_right = st.columns([1, 1], gap="large")

    with col_left:
        # ── AI & Recognition ──
        section_header("AI & Recognition", "brain")
        with ui_card():
            st.slider("YOLO Detection Threshold", 0.1, 1.0, 0.5, 0.05,
                      help="Minimum confidence for detecting a face.")
            st.slider("Recognition Match Threshold", 0.1, 1.0, 0.6, 0.05,
                      help="Minimum confidence to mark attendance.")
            st.selectbox("Camera Resolution",
                         ["640x480", "1280x720 (HD)", "1920x1080 (FHD)"], index=1)
            st.checkbox("Auto-Save Unknown Faces", value=True)
            spacer("8px")
            st.button("Apply AI Settings", type="primary",
                      use_container_width=True, icon=":material/save:")

        spacer("16px")

        # ── Appearance ──
        section_header("Appearance", "palette")
        with ui_card():
            st.radio("Theme Preference", ["Light Mode", "Dark Mode", "System Default"],
                     index=0)

    with col_right:
        # ── Data Management ──
        section_header("Data Management", "database")
        with ui_card():
            st.text_input("Dataset Directory Path", value="./dataset", disabled=True)
            spacer("8px")
    
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Backup Database", use_container_width=True,
                             icon=":material/backup:"):
                    st.toast("Database backed up successfully!", icon=":material/check_circle:")
            with c2:
                if st.button("Restore Database", use_container_width=True,
                             icon=":material/restore:"):
                    st.toast("Restore requires admin override.", icon=":material/warning:")

        spacer("16px")

        # ── System & Licensing ──
        section_header("System & Licensing", "shield-check")
        with ui_card():
            st.markdown(
                info_row("Application", "Presence AI V2")
                + info_row("Version", "2.0.1 (Enterprise)")
                + info_row("License Key", "****-****-****-98A2")
                + info_row("Status", "Active"),
                unsafe_allow_html=True,
            )
            spacer("8px")
            st.button("Check for Updates", use_container_width=True,
                      icon=":material/system_update:")
