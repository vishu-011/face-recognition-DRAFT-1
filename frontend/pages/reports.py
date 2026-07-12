"""Professional reporting with filters, charts, and export."""

import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from frontend.ui.layout import ui_page_header, ui_section_header, ui_spacer
from frontend.ui.feedback import ui_empty_state
from frontend.ui.charts import ui_attendance_heatmap
from frontend.ui.tables import ui_data_table
from frontend.theme.colors import Colors

def render_reports_page(db: DatabaseManager):
    """Render the reports and export page."""
    ui_page_header("Attendance Reports",
                "Generate, view, and export comprehensive attendance data.",
                "file-text")

    # ── Filters ──
    ui_section_header("Report Filters", "filter")
    with st.container(border=True):
        col_f1, col_f2, col_f3, col_f4 = st.columns(4)
        with col_f1:
            date_range = st.date_input("Date Range", [])
        with col_f2:
            dept_filter = st.selectbox("Department",
                                        ["All", "Computer Science", "Electronics",
                                         "Mechanical", "Civil"])
        with col_f3:
            section_filter = st.selectbox("Section", ["All", "A", "B", "C"])
        with col_f4:
            search_query = st.text_input("Search Student", placeholder="Name or ID...")

    ui_spacer()

    # ── Data ──
    records = db.get_attendance()
    if not records:
        ui_empty_state("No attendance records found",
                    "Attendance data will populate once sessions are recorded.",
                    "file-text")
        return

    df = pd.DataFrame(records)
    if search_query:
        df = df[
            df["name"].str.contains(search_query, case=False)
            | df["student_id"].str.contains(search_query, case=False)
        ]

    col1, col2 = st.columns([2, 1], gap="large")

    with col1:
        # ── Heatmap ──
        ui_section_header("Attendance Heatmap", "grid")
        ui_attendance_heatmap(df)

        ui_spacer("16px")

        # ── Detailed Records ──
        ui_section_header("Detailed Records", "table")
        ui_data_table(df, columns=["date", "time", "student_id", "name", "subject", "confidence"])

    with col2:
        # ── Export Actions ──
        ui_section_header("Export Actions", "download")
        with st.container(border=True):
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Export as CSV", data=csv,
                file_name="attendance_report.csv", mime="text/csv",
                type="primary", use_container_width=True,
                icon=":material/download:",
            )
            st.button("Export as PDF", use_container_width=True,
                      icon=":material/picture_as_pdf:")
            st.button("Print Report", use_container_width=True,
                      icon=":material/print:")

        ui_spacer("16px")

        # ── Top Performers ──
        ui_section_header("Top Performers", "award")
        with st.container(border=True):
            top = (df.groupby(["student_id", "name"]).size()
                   .reset_index(name="Days Present")
                   .sort_values(by="Days Present", ascending=False)
                   .head(5))
            ui_data_table(top)

