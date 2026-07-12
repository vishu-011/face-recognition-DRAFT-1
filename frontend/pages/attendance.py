"""
Presence AI — Attendance Page (V2)
=====================================
Live attendance console with camera feed and session logs.
"""

import streamlit as st
import pandas as pd
from database import DatabaseManager
from utils.helpers import get_date_str
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.data_display import empty_state


def render_attendance_page(db: DatabaseManager):
    """Render the live attendance console."""
    page_header("Live Attendance Console",
                "Monitor live facial recognition and log attendance automatically.",
                "check-circle")

    col_left, col_right = st.columns([2, 1.5], gap="large")

    with col_left:
        section_header("Recognition Feed", "video")
        frame_window = st.image([])

        spacer("8px")
        start_btn = st.button("Start Attendance Session", type="primary",
                               use_container_width=True, icon=":material/play_circle:")

    with col_right:
        section_header("Session Logs", "list")
        with ui_card():
            log_ui = st.container()

        spacer("16px")

        section_header("Today's Records", "clipboard-list")
        records = db.get_attendance(start_date=get_date_str(), end_date=get_date_str())
        if records:
            df = pd.DataFrame(records)[["time", "student_id", "name", "confidence"]]
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            empty_state("No attendance logged today",
                       "Start an attendance session to begin recording.",
                       "check-circle")

    if start_btn:
        from modules.camera_feed import run_camera_feed
        run_camera_feed(
            frame_window, st.empty(), st.empty(), st.empty(),
            mode="attendance", db=db, log_ui=log_ui,
        )
