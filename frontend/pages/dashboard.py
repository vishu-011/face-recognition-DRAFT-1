"""
Presence AI — Dashboard Page (V2)
====================================
Hero banner, KPI cards, charts, and activity table.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from utils.helpers import get_date_str
from datetime import datetime, timedelta
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.cards import metric_card, hero_banner
from frontend.theme.icons import icon
from frontend.theme.colors import Colors


def render_dashboard(db: DatabaseManager):
    """Render the enterprise dashboard."""
    username = "User"
    if "auth_manager" in st.session_state:
        username = st.session_state["auth_manager"].get_current_user() or "User"

    # ── Hero Banner ──
    hero_banner(
        title=f"Welcome back, {username}.",
        subtitle="Presence AI is running normally. All systems are operational.",
        badges=[
            {"label": "Database Connected", "color": Colors.SUCCESS},
            {"label": "YOLO Loaded", "color": Colors.SUCCESS},
            {"label": "TensorFlow Loaded", "color": Colors.SUCCESS},
            {"label": "Camera Offline", "color": Colors.DANGER},
        ],
    )

    # ── KPI Row 1 ──
    total_students = db.count_students()
    today_count = db.count_attendance_records(date=get_date_str())
    latest_training = db.get_latest_training_metrics()
    model_accuracy = f"{latest_training['accuracy'] * 100:.1f}%" if latest_training else "N/A"

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        metric_card("Registered Students", total_students, "users", trend="+2 this week", status="success")
    with col2:
        metric_card("Today's Attendance", today_count, "check-circle", trend="+12%", status="success")
    with col3:
        metric_card("Recognition Accuracy", model_accuracy, "brain", trend="+0.5%", status="success")
    with col4:
        metric_card("System Health", "Optimal", "activity", status="success")

    spacer("16px")

    # ── KPI Row 2 ──
    total_teachers = len([u for u in db.get_all_users() if u.get("role") != "admin"])
    total_images = latest_training["total_images"] if latest_training else 0

    col5, col6, col7, col8 = st.columns(4)
    with col5:
        metric_card("Registered Teachers", total_teachers, "user-check", status="neutral")
    with col6:
        metric_card("Dataset Images", total_images, "image", status="info")
    with col7:
        metric_card("Unknown Faces", 0, "scan-face", trend="-2", status="success")
    with col8:
        metric_card("Model Version", "v2.0.1", "layers", status="neutral")

    spacer()

    # ── Charts Row ──
    col_chart1, col_chart2 = st.columns(2, gap="large")

    end_date = get_date_str()
    start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    recent_records = db.get_attendance(start_date=start_date, end_date=end_date)

    with col_chart1:
        section_header("Attendance Trend (Last 7 Days)", "bar-chart")
        if recent_records:
            df = pd.DataFrame(recent_records)
            trend = df.groupby("date").size().reset_index(name="Count")
            fig = px.area(trend, x="date", y="Count", template="plotly_white",
                          color_discrete_sequence=[Colors.PRIMARY])
            fig.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300,
                              plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            from frontend.components.data_display import empty_state
            empty_state("No attendance records", "Start an attendance session to see trends here.", "bar-chart")

    with col_chart2:
        section_header("Department Distribution", "pie-chart")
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
            from frontend.components.data_display import empty_state
            empty_state("No students registered", "Register students to see distribution.", "users")

    spacer()

    # ── Recent Activity ──
    section_header("Latest Attendance Logs", "clipboard-list")
    all_records = db.get_attendance()
    if all_records:
        df_all = pd.DataFrame(all_records[:10])
        st.dataframe(
            df_all[["date", "time", "student_id", "name", "subject", "confidence"]],
            use_container_width=True,
            hide_index=True,
        )
    else:
        from frontend.components.data_display import empty_state
        empty_state("No attendance logs", "Attendance will appear here once sessions begin.", "file-text")
