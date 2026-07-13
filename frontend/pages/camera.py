"""Security monitoring interface with live feed and telemetry."""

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
        from modules.camera_feed import run_camera_feed
        run_camera_feed(mode="test", db=db)

    with col2:
        section_header("Instructions", "activity")
        with ui_card():
            st.markdown(
                """
                - Click **START** on the video player to begin.
                - Telemetry (FPS, Faces Detected) will be drawn directly on the video feed.
                - Ensure you grant browser camera permissions.
                """
            )
