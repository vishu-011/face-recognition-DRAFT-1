import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from utils.helpers import get_date_str
from datetime import datetime, timedelta

def render_dashboard(db: DatabaseManager):
    """Render the modern SaaS-style dashboard."""
    st.markdown("## 🏠 System Dashboard")
    st.markdown('<div class="page-subtitle">Overview of system health and attendance metrics.</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ── Top Row: Metrics ──
    col1, col2, col3, col4 = st.columns(4)
    
    total_students = db.count_students()
    today_count = db.count_attendance_records(date=get_date_str())
    latest_training = db.get_latest_training_metrics()
    model_accuracy = f"{latest_training['accuracy'] * 100:.1f}%" if latest_training else "N/A"
    total_teachers = len([u for u in db.get_all_users() if u.get("role") != "admin"])
    
    with col1:
        st.metric("Total Students", total_students)
    with col2:
        st.metric("Today's Attendance", today_count)
    with col3:
        st.metric("Recognition Accuracy", model_accuracy)
    with col4:
        st.metric("Registered Teachers", total_teachers)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ── Middle Row: Charts ──
    col_chart1, col_chart2 = st.columns(2)
    
    end_date = get_date_str()
    start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    recent_records = db.get_attendance(start_date=start_date, end_date=end_date)
    
    with col_chart1:
        st.markdown("#### Attendance Trend (Last 7 Days)")
        if recent_records:
            df = pd.DataFrame(recent_records)
            trend = df.groupby("date").size().reset_index(name="Count")
            fig = px.area(trend, x="date", y="Count", template="plotly_white")
            fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No attendance records in the last 7 days.")
            
    with col_chart2:
        st.markdown("#### Department Distribution")
        students = db.get_all_students()
        if students:
            sdf = pd.DataFrame(students)
            dept_counts = sdf.groupby("department").size().reset_index(name="Count")
            fig2 = px.pie(dept_counts, names="department", values="Count", template="plotly_white", hole=0.6)
            fig2.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("No students registered yet.")
            
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ── Bottom Row: Recent Activity ──
    st.markdown("#### Latest Attendance Logs")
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
        st.info("No attendance logs available.")
