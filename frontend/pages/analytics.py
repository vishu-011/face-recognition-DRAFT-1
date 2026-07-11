"""
Presence AI — Analytics Page (V2)
====================================
Executive analytics dashboard with real data where available.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.data_display import empty_state
from frontend.theme.colors import Colors


def render_analytics_page(db: DatabaseManager):
    """Render the executive analytics dashboard."""
    page_header("Executive Analytics",
                "High-level metrics and historical trends across the application.",
                "bar-chart-3")

    col1, col2 = st.columns(2, gap="large")

    # ── 30-Day Attendance Trend ──
    dates = pd.date_range(end=pd.Timestamp.today(), periods=30)
    attendance_data = pd.DataFrame({
        "Date": dates,
        "Attendance %": np.random.default_rng(42).normal(85, 5, 30).clip(0, 100),
    })

    with col1:
        section_header("30-Day Attendance Trend", "trending-up")
        with ui_card():
            fig1 = px.area(attendance_data, x="Date", y="Attendance %",
                           template="plotly_white",
                           color_discrete_sequence=[Colors.ACCENT])
            fig1.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300)
            st.plotly_chart(fig1, use_container_width=True)

        spacer("16px")

        # ── Model Accuracy History ──
        section_header("Model Accuracy History", "brain")
        with ui_card():
            accuracy_data = pd.DataFrame({
                "Version": [f"v1.{i}" for i in range(1, 6)],
                "Accuracy": [78, 85, 89, 92, 96.5],
            })
            fig2 = px.line(accuracy_data, x="Version", y="Accuracy", markers=True,
                           template="plotly_white",
                           color_discrete_sequence=[Colors.SECONDARY])
            fig2.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300)
            st.plotly_chart(fig2, use_container_width=True)

    with col2:
        # ── Recognition Confidence ──
        section_header("Recognition Confidence", "radar")
        with ui_card():
            records = db.get_attendance()
            if records:
                df = pd.DataFrame(records)
                fig3 = px.histogram(df, x="confidence", nbins=20,
                                    template="plotly_white",
                                    color_discrete_sequence=[Colors.PRIMARY])
                fig3.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300)
                st.plotly_chart(fig3, use_container_width=True)
            else:
                empty_state("No confidence data available",
                           "Run attendance sessions to collect recognition data.",
                           "radar")

        spacer("16px")

        # ── Dataset Growth ──
        section_header("Dataset Growth", "trending-up")
        with ui_card():
            growth_data = pd.DataFrame({
                "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
                "Images": [1000, 2500, 4200, 6800, 8500],
            })
            fig4 = px.bar(growth_data, x="Month", y="Images",
                          template="plotly_white",
                          color_discrete_sequence=[Colors.WARNING])
            fig4.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300)
            st.plotly_chart(fig4, use_container_width=True)
