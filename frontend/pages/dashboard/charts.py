"""Charts for the dashboard."""
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
from utils.helpers import get_date_str
from frontend.ui.layout import ui_section_header, ui_spacer
from frontend.ui.feedback import ui_empty_state
from frontend.theme.colors import Colors

def render_dashboard_charts(db):
    """Renders the dashboard visualizations."""
    col_chart1, col_chart2 = st.columns(2, gap="large")

    end_date = get_date_str()
    start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    recent_records = db.get_attendance(start_date=start_date, end_date=end_date)

    with col_chart1:
        ui_section_header("Attendance Trend (Last 7 Days)", "bar-chart")
        if recent_records:
            df = pd.DataFrame(recent_records)
            trend = df.groupby("date").size().reset_index(name="Count")
            fig = px.area(trend, x="date", y="Count", template="plotly_white",
                          color_discrete_sequence=[Colors.PRIMARY])
            fig.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300,
                              plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            ui_empty_state("No attendance records", "Start an attendance session to see trends here.", "bar-chart")

    with col_chart2:
        ui_section_header("Department Distribution", "pie-chart")
        students = db.get_all_students()
        if students:
            sdf = pd.DataFrame(students)
            dept_counts = sdf.groupby("department").size().reset_index(name="Count")
            fig2 = px.pie(dept_counts, names="department", values="Count",
                          template="plotly_white", hole=0.6,
                          color_discrete_sequence=px.colors.qualitative.Pastel)
            fig2.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300,
                               plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig2, use_container_width=True)
        else:
            ui_empty_state("No students registered", "Register students to see distribution.", "users")

    ui_spacer()
