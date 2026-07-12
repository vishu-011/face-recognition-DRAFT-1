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
        frame_window = st.image([])
        
        ui_spacer("16px")
        
        col_btn, col_gauge = st.columns([1, 1])
        with col_btn:
            start_btn = st.button("Start Attendance Session", type="primary",
                                use_container_width=True, icon=":material/play_circle:")
        with col_gauge:
            gauge_container = st.empty()

    with col_right:
        ui_section_header("Session Logs", "list")
        with st.container(border=True):
            log_ui = st.container()

        ui_spacer("16px")

        ui_section_header("Today's Records", "clipboard-list")
        records = db.get_attendance(start_date=get_date_str(), end_date=get_date_str())
        if records:
            df = pd.DataFrame(records)
            ui_data_table(df, columns=["time", "student_id", "name", "confidence"])
        else:
            ui_empty_state("No attendance logged today",
                       "Start an attendance session to begin recording.",
                       "check-circle")

    if start_btn:
        from modules.camera_feed import run_camera_feed
        run_camera_feed(
            frame_window, st.empty(), st.empty(), st.empty(),
            mode="attendance", db=db, log_ui=log_ui, gauge_ui=gauge_container
        )
