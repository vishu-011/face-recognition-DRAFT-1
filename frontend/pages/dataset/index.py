"""Dataset management page controller."""
import streamlit as st
from database import DatabaseManager
from frontend.ui.layout import ui_page_header, ui_spacer
from frontend.ui.feedback import ui_empty_state
from .statistics import render_dataset_statistics
from .viewer import render_dataset_viewer
from .manager import render_dataset_manager_actions

def render_dataset_manager(db: DatabaseManager):
    """Main entry point for the dataset page."""
    ui_page_header("Dataset Manager",
                "Manage facial recognition datasets, verify quality, and remove invalid samples.",
                "folder-open")

    students = db.get_all_students()
    if not students:
        ui_empty_state("No students registered",
                    "Register students first to manage their facial datasets.",
                    "users")
        return

    # Metrics
    render_dataset_statistics(students)
    ui_spacer()

    # Table
    render_dataset_viewer(students)
    ui_spacer()

    # Actions
    render_dataset_manager_actions(db, students)
