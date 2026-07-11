import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
from components.ui import ui_section_header, ui_card_header

def render_analytics(db: DatabaseManager):
    """Executive analytics dashboard."""
    ui_section_header("Executive Analytics", "High-level metrics and historical trends across the application.")
    
    col1, col2 = st.columns(2, gap="large")
    
    # Generate mock analytical data for demonstration of enterprise UI
    import numpy as np
    dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
    attendance_data = pd.DataFrame({
        "Date": dates,
        "Attendance %": np.random.normal(85, 5, 30).clip(0, 100)
    })
    
    with col1:
        st.markdown(ui_card_header("30-Day Attendance Trend", "trending_up"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        fig1 = px.area(attendance_data, x="Date", y="Attendance %", template="plotly_white", color_discrete_sequence=["#06B6D4"])
        fig1.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
        st.plotly_chart(fig1, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(ui_card_header("Model Accuracy History", "memory"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        accuracy_data = pd.DataFrame({
            "Version": [f"v1.{i}" for i in range(1, 6)],
            "Accuracy": [78, 85, 89, 92, 96.5]
        })
        fig2 = px.line(accuracy_data, x="Version", y="Accuracy", markers=True, template="plotly_white", color_discrete_sequence=["#4F46E5"])
        fig2.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown(ui_card_header("Recognition Confidence", "radar"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        records = db.get_attendance()
        if records:
            df = pd.DataFrame(records)
            fig3 = px.histogram(df, x="confidence", nbins=20, template="plotly_white", color_discrete_sequence=["#2563EB"])
            fig3.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
            st.plotly_chart(fig3, use_container_width=True)
        else:
            st.info("No confidence data available.", icon=":material/info:")
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown(ui_card_header("Dataset Growth", "dataset"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        growth_data = pd.DataFrame({
            "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
            "Images": [1000, 2500, 4200, 6800, 8500]
        })
        fig4 = px.bar(growth_data, x="Month", y="Images", template="plotly_white", color_discrete_sequence=["#F59E0B"])
        fig4.update_layout(margin=dict(l=0, r=0, t=0, b=0), height=300)
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
