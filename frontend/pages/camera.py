"""
Presence AI — Camera Page (V2)
=================================
Security monitoring interface with live feed and telemetry.
"""

import streamlit as st
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer


def render_camera_page(db: DatabaseManager):
    """Render the camera monitoring page."""
    page_header("Live Camera Monitor",
                "Test the YOLOv8 face detection and recognition pipeline in real-time.",
                "video")

    col1, col2 = st.columns([2.5, 1], gap="large")

    with col1:
        section_header("Live Camera Feed", "video")
        frame_window = st.image([])

    with col2:
        section_header("Telemetry", "activity")
        with ui_card():
            fps_metric = st.empty()
            faces_metric = st.empty()
            status_metric = st.empty()

        spacer("16px")
        start_btn = st.button("Initialize Camera", type="primary",
                               use_container_width=True, icon=":material/videocam:")

    if start_btn:
        from modules.camera_feed import run_camera_feed
        run_camera_feed(frame_window, fps_metric, faces_metric, status_metric,
                        mode="test", db=db)
