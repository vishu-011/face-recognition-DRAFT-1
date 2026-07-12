"""Activity timeline and tables for dashboard."""
import streamlit as st
import pandas as pd
from frontend.ui.layout import ui_section_header
from frontend.ui.feedback import ui_empty_state
from frontend.ui.tables import ui_data_table

def render_dashboard_activity(db):
    """Renders the latest activity log table."""
    ui_section_header("Latest Attendance Logs", "clipboard-list")
    all_records = db.get_attendance()
    if all_records:
        df_all = pd.DataFrame(all_records[:10])
        ui_data_table(df_all, columns=["date", "time", "student_id", "name", "subject", "confidence"])
    else:
        ui_empty_state("No attendance logs", "Attendance will appear here once sessions begin.", "file-text")
