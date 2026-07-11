import streamlit as st
import pandas as pd
from database import DatabaseManager
from modules.camera_feed import run_camera_feed
from components.ui import ui_section_header, ui_card_header

def render_attendance_feed(db: DatabaseManager):
    """Professional attendance console."""
    ui_section_header("Live Attendance Console", "Monitor live facial recognition and log attendance automatically.")
    
    col_left, col_right = st.columns([2, 1.5], gap="large")
    
    with col_left:
        st.markdown(ui_card_header("Recognition Feed", "video"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card' style='padding: 10px; background: #0F172A;'>", unsafe_allow_html=True)
        frame_window = st.image([])
        st.markdown("</div>", unsafe_allow_html=True)
        
        start_btn = st.button("Start Attendance Session", type="primary", use_container_width=True, icon=":material/play_circle:")
        
    with col_right:
        st.markdown(ui_card_header("Session Logs", "list"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card' style='height: 400px; overflow-y: auto;'>", unsafe_allow_html=True)
        log_ui = st.container()
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(ui_card_header("Today's Records", "table_chart"), unsafe_allow_html=True)
        
        from utils.helpers import get_date_str
        records = db.get_attendance(start_date=get_date_str(), end_date=get_date_str())
        if records:
            df = pd.DataFrame(records)[["time", "student_id", "name", "confidence"]]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No attendance logged today.", icon=":material/info:")
            
    if start_btn:
        run_camera_feed(frame_window, st.empty(), st.empty(), st.empty(), mode="attendance", db=db, log_ui=log_ui)
