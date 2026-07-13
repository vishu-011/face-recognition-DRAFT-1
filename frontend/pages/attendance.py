"""Live attendance console with camera feed and session logs."""

import streamlit as st
import pandas as pd
from database import DatabaseManager
from utils.helpers import get_date_str
from frontend.ui.layout import ui_page_header, ui_section_header, ui_spacer
from frontend.ui.feedback import ui_empty_state
from frontend.ui.tables import ui_data_table

def render_attendance_page(db: DatabaseManager):
    """Render the live attendance console."""
    ui_page_header("Live Attendance Console",
                "Monitor live facial recognition and log attendance automatically.",
                "check-circle")

    col_left, col_right = st.columns([2, 1.5], gap="large")

    with col_left:
        ui_section_header("Recognition Feed", "video")
        
        from modules.camera_feed import run_camera_feed
        run_camera_feed(mode="attendance", db=db)
        
        ui_spacer("16px")
        
        col_btn, col_gauge = st.columns([1, 1])
        with col_btn:
            st.info("Ensure you grant camera permissions.")

    with col_right:
        ui_section_header("Session Logs", "list")
        st.markdown("Attendance is automatically logged to the database when a face is confidently recognized in the feed.")

        ui_spacer("16px")

        ui_section_header("Today's Records", "clipboard-list")
        if st.button("Refresh Records", icon=":material/refresh:"):
            st.rerun()
            
        records = db.get_attendance(start_date=get_date_str(), end_date=get_date_str())
        if records:
            df = pd.DataFrame(records)
            ui_data_table(df, columns=["time", "student_id", "name", "confidence"])
        else:
            ui_empty_state("No attendance logged today",
                       "Start an attendance session to begin recording.",
                       "check-circle")
