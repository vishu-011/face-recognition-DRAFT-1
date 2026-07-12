"""Student registration page controller."""
import streamlit as st
from database import DatabaseManager
from frontend.ui.layout import ui_page_header
from .registration import render_registration_form
from .camera import render_camera_capture

def render_students_page(db: DatabaseManager):
    """Main entry point for the students page."""
    ui_page_header("Student Registration", "Register new students and capture their facial dataset.", "user-plus")

    if "current_registered_student" not in st.session_state:
        st.session_state["current_registered_student"] = None

    col_left, col_right = st.columns([1, 1.2], gap="large")

    with col_left:
        render_registration_form(db)

    with col_right:
        render_camera_capture(db)
