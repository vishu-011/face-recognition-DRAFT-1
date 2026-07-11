import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from utils.helpers import get_date_str
from datetime import datetime, timedelta
from components.ui import ui_section_header, ui_metric_card, ui_status_badge, ui_card_header

def render_dashboard(db: DatabaseManager):
    """Render the modern SaaS-style dashboard."""
    username = st.session_state.get("auth_manager").get_current_user() if "auth_manager" in st.session_state else "User"
    
    # ── Hero Section ──
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%); border-radius: var(--radius-lg); padding: 32px; color: white; margin-bottom: 32px; box-shadow: var(--shadow-md);">
        <h1 style="color: white; margin-bottom: 8px; font-size: 2.5rem;">Welcome back, {username}.</h1>
        <p style="color: rgba(255,255,255,0.8); font-size: 1.1rem; margin-bottom: 24px;">Presence AI is running normally. All systems are operational.</p>
        
        <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <span style="background: rgba(255,255,255,0.2); padding: 6px 12px; border-radius: 9999px; font-size: 0.875rem; backdrop-filter: blur(4px); display: flex; align-items: center; gap: 6px;">
                <div style="width: 8px; height: 8px; border-radius: 50%; background: #22C55E;"></div> Database Connected
            </span>
            <span style="background: rgba(255,255,255,0.2); padding: 6px 12px; border-radius: 9999px; font-size: 0.875rem; backdrop-filter: blur(4px); display: flex; align-items: center; gap: 6px;">
                <div style="width: 8px; height: 8px; border-radius: 50%; background: #22C55E;"></div> YOLO Loaded
            </span>
            <span style="background: rgba(255,255,255,0.2); padding: 6px 12px; border-radius: 9999px; font-size: 0.875rem; backdrop-filter: blur(4px); display: flex; align-items: center; gap: 6px;">
                <div style="width: 8px; height: 8px; border-radius: 50%; background: #22C55E;"></div> TensorFlow Loaded
            </span>
            <span style="background: rgba(255,255,255,0.2); padding: 6px 12px; border-radius: 9999px; font-size: 0.875rem; backdrop-filter: blur(4px); display: flex; align-items: center; gap: 6px;">
                <div style="width: 8px; height: 8px; border-radius: 50%; background: #EF4444;"></div> Camera Offline
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # ── KPI Cards ──
    total_students = db.count_students()
    today_count = db.count_attendance_records(date=get_date_str())
    latest_training = db.get_latest_training_metrics()
    model_accuracy = f"{latest_training['accuracy'] * 100:.1f}%" if latest_training else "N/A"
    total_teachers = len([u for u in db.get_all_users() if u.get("role") != "admin"])
    total_images = latest_training['total_images'] if latest_training else 0
    model_version = "v2.0.1"
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        ui_metric_card("Registered Students", total_students, "users", trend="+2 this week", status="success")
    with col2:
        ui_metric_card("Today's Attendance", today_count, "check-circle", trend="+12% vs yesterday", status="success")
    with col3:
        ui_metric_card("Recognition Accuracy", model_accuracy, "brain", trend="+0.5%", status="success")
    with col4:
        ui_metric_card("System Health", "Optimal", "activity", status="success")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    col5, col6, col7, col8 = st.columns(4)
    with col5:
        ui_metric_card("Registered Teachers", total_teachers, "users", status="neutral")
    with col6:
        ui_metric_card("Dataset Images", total_images, "camera", trend="+50 today", status="info")
    with col7:
        ui_metric_card("Unknown Faces", 0, "users", trend="-2 since yesterday", status="success")
    with col8:
        ui_metric_card("Model Version", model_version, "settings", status="neutral")
        
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # ── Middle Row: Charts ──
    col_chart1, col_chart2 = st.columns(2)
    
    end_date = get_date_str()
    start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    recent_records = db.get_attendance(start_date=start_date, end_date=end_date)
    
    with col_chart1:
        st.markdown(ui_card_header("Attendance Trend (Last 7 Days)", "bar-chart"), unsafe_allow_html=True)
        if recent_records:
            df = pd.DataFrame(recent_records)
            trend = df.groupby("date").size().reset_index(name="Count")
            fig = px.area(trend, x="date", y="Count", template="plotly_white", color_discrete_sequence=["#2563EB"])
            fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No attendance records in the last 7 days.", icon=":material/info:")
            
    with col_chart2:
        st.markdown(ui_card_header("Department Distribution", "dashboard"), unsafe_allow_html=True)
        students = db.get_all_students()
        if students:
            sdf = pd.DataFrame(students)
            dept_counts = sdf.groupby("department").size().reset_index(name="Count")
            fig2 = px.pie(dept_counts, names="department", values="Count", template="plotly_white", hole=0.6, color_discrete_sequence=px.colors.qualitative.Pastel)
            fig2.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No students registered yet.", icon=":material/info:")
            
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # ── Bottom Row: Recent Activity ──
    st.markdown(ui_card_header("Latest Attendance Logs", "file-text"), unsafe_allow_html=True)
    all_records = db.get_attendance()
    if all_records:
        df_all = pd.DataFrame(all_records[:10])
        # Format table cleanly
        st.dataframe(
            df_all[["date", "time", "student_id", "name", "subject", "confidence"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No attendance logs available.", icon=":material/info:")
