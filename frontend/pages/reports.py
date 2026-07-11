"""
Presence AI — Reports Page (V2)
==================================
Professional reporting with filters, charts, and export.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.data_display import empty_state
from frontend.theme.colors import Colors


def render_reports_page(db: DatabaseManager):
    """Render the reports and export page."""
    page_header("Attendance Reports",
                "Generate, view, and export comprehensive attendance data.",
                "file-text")

    # ── Filters ──
    section_header("Report Filters", "filter")
    with ui_card():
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

    spacer()

    # ── Data ──
    records = db.get_attendance()
    if not records:
        empty_state("No attendance records found",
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
        section_header("Attendance Heatmap", "grid")
        trend = df.groupby("date").size().reset_index(name="Count")
        fig = px.bar(trend, x="date", y="Count", template="plotly_white",
                     color="Count", color_continuous_scale="Blues")
        fig.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300)
        st.plotly_chart(fig, use_container_width=True)

        spacer("16px")

        # ── Detailed Records ──
        section_header("Detailed Records", "table")
        st.dataframe(
            df[["date", "time", "student_id", "name", "subject", "confidence"]],
            use_container_width=True,
            hide_index=True,
        )

    with col2:
        # ── Export Actions ──
        section_header("Export Actions", "download")
        with ui_card():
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

        spacer("16px")

        # ── Top Performers ──
        section_header("Top Performers", "award")
        with ui_card():
            top = (df.groupby(["student_id", "name"]).size()
                   .reset_index(name="Days Present")
                   .sort_values(by="Days Present", ascending=False)
                   .head(5))
            st.dataframe(top, use_container_width=True, hide_index=True)
