"""Chart components using Plotly."""
import plotly.express as px
import pandas as pd
import streamlit as st

def ui_attendance_heatmap(df: pd.DataFrame):
    """Renders a GitHub-style heatmap of attendance over time."""
    if df.empty:
        st.info("No data available for heatmap.")
        return
        
    trend = df.groupby("date").size().reset_index(name="Count")
    fig = px.bar(trend, x="date", y="Count", template="plotly_white",
                 color="Count", color_continuous_scale="Blues")
    fig.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=300,
                      plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True)

import plotly.graph_objects as go

def ui_confidence_gauge(value: float, title: str = "Confidence"):
    """Renders a circular gauge for confidence levels."""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = value,
        title = {'text': title},
        domain = {'x': [0, 1], 'y': [0, 1]},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "var(--primary)"},
            'steps': [
                {'range': [0, 50], 'color': "var(--surface-secondary)"},
                {'range': [50, 75], 'color': "var(--warning-light)"},
                {'range': [75, 100], 'color': "var(--success-light)"}
            ]
        }
    ))
    fig.update_layout(margin=dict(l=20, r=20, t=30, b=20), height=200, 
                      paper_bgcolor="rgba(0,0,0,0)", font={'color': "var(--text-primary)"})
    st.plotly_chart(fig, use_container_width=True)
