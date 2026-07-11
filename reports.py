import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from components.ui import ui_section_header, ui_card_header

def render_reports(db: DatabaseManager):
    """Professional analytics and reporting interface."""
    ui_section_header("Attendance Reports", "Generate, view, and export comprehensive attendance data.")
    
    # Filters
    st.markdown(ui_card_header("Report Filters", "filter"), unsafe_allow_html=True)
    st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
    
    col_f1, col_f2, col_f3, col_f4 = st.columns(4)
    with col_f1:
        date_range = st.date_input("Date Range", [])
    with col_f2:
        dept_filter = st.selectbox("Department", ["All", "Computer Science", "Electronics", "Mechanical", "Civil"])
    with col_f3:
        section_filter = st.selectbox("Section", ["All", "A", "B", "C"])
    with col_f4:
        search_query = st.text_input("Search Student Name or ID", placeholder="Search...")
        
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Retrieve and process data
    records = db.get_attendance()
    if not records:
        st.info("No attendance records found.", icon=":material/info:")
        return
        
    df = pd.DataFrame(records)
    
    # Apply filters (mock implementation of filters for demonstration)
    if search_query:
        df = df[df["name"].str.contains(search_query, case=False) | df["student_id"].str.contains(search_query, case=False)]
        
    col1, col2 = st.columns([2, 1], gap="large")
    
    with col1:
        st.markdown(ui_card_header("Attendance Heatmap", "grid"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        
        # Aggregate data by date
        trend = df.groupby("date").size().reset_index(name="Count")
        fig = px.bar(trend, x="date", y="Count", template="plotly_white", color="Count", color_continuous_scale="Blues")
        fig.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(ui_card_header("Detailed Records", "table"), unsafe_allow_html=True)
        st.dataframe(df[["date", "time", "student_id", "name", "subject", "confidence"]], use_container_width=True, hide_index=True)
        
    with col2:
        st.markdown(ui_card_header("Export Actions", "download"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Export as CSV",
            data=csv,
            file_name="attendance_report.csv",
            mime="text/csv",
            type="primary",
            use_container_width=True,
            icon=":material/download:"
        )
        
        st.button("Export as PDF", use_container_width=True, icon=":material/picture_as_pdf:")
        st.button("Print Report", use_container_width=True, icon=":material/print:")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(ui_card_header("Top Performers", "star"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        top_students = df.groupby(["student_id", "name"]).size().reset_index(name="Days Present").sort_values(by="Days Present", ascending=False).head(3)
        st.dataframe(top_students, use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)
