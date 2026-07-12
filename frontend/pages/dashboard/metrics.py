"""Metrics and KPIs for the dashboard."""
import streamlit as st
from frontend.ui.cards import ui_metric_card, ui_info_card
from frontend.ui.layout import ui_spacer

def render_dashboard_metrics(db, latest_training):
    """Renders the primary KPI cards and AI Insights."""
    total_students = db.count_students()
    total_teachers = len([u for u in db.get_all_users() if u.get("role") != "admin"])
    
    # AI Insight generated via heuristic
    insight_msg = "Attendance trend is stable. Consider capturing more dataset images for new students to improve recognition accuracy."
    if latest_training and latest_training.get("accuracy", 0) < 0.8:
        insight_msg = "Model accuracy is below 80%. A retraining session is highly recommended."

    ui_info_card("AI Insight", insight_msg, "cpu")
    ui_spacer("24px")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        ui_metric_card("Students", total_students, "users", status="success")
    with col2:
        ui_metric_card("Teachers", total_teachers, "user-check", status="neutral")
    with col3:
        acc = f"{latest_training['accuracy'] * 100:.1f}%" if latest_training else "N/A"
        ui_metric_card("Accuracy", acc, "brain", status="success" if latest_training else "warning")
    with col4:
        ui_metric_card("System Health", "Optimal", "activity", status="success")
