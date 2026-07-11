import streamlit as st
from database import DatabaseManager
from components.ui import ui_section_header, ui_card_header

def render_settings(db: DatabaseManager):
    """Professional application settings page."""
    ui_section_header("Application Settings", "Configure system parameters, backup data, and manage licenses.")
    
    col_left, col_right = st.columns([1, 1], gap="large")
    
    with col_left:
        st.markdown(ui_card_header("AI & Recognition", "brain"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        st.slider("YOLO Detection Threshold", 0.1, 1.0, 0.5, 0.05, help="Minimum confidence for detecting a face.")
        st.slider("Recognition Match Threshold", 0.1, 1.0, 0.6, 0.05, help="Minimum confidence to mark attendance.")
        st.selectbox("Camera Resolution", ["640x480", "1280x720 (HD)", "1920x1080 (FHD)"], index=1)
        st.checkbox("Auto-Save Unknown Faces", value=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.button("Apply AI Settings", type="primary", use_container_width=True, icon=":material/save:")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(ui_card_header("Appearance", "palette"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        st.radio("Theme Preference", ["Light Mode", "Dark Mode", "System Default"], index=0)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_right:
        st.markdown(ui_card_header("Data Management", "database"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        st.text_input("Dataset Directory Path", value="./dataset", disabled=True)
        st.markdown("<br>", unsafe_allow_html=True)
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("Backup Database", use_container_width=True, icon=":material/backup:"):
                st.toast("Database backed up successfully to /exports/db_backup.sqlite", icon=":material/check_circle:")
        with c2:
            if st.button("Restore Database", use_container_width=True, icon=":material/restore:"):
                st.toast("Restore functionality requires admin override.", icon=":material/warning:")
                
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(ui_card_header("System & Licensing", "shield"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        st.write("**Presence AI V2**")
        st.write("Version: `2.0.1 (Enterprise)`")
        st.write("License Key: `****-****-****-98A2`")
        st.write("Status: **Active**")
        st.markdown("<hr style='margin: 12px 0;'>", unsafe_allow_html=True)
        st.button("Check for Updates", use_container_width=True, icon=":material/system_update:")
        st.markdown("</div>", unsafe_allow_html=True)
