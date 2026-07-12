"""Dashboard controller."""
import streamlit as st
from database import DatabaseManager
from frontend.ui.layout import ui_spacer
from .hero import render_dashboard_hero
from .metrics import render_dashboard_metrics
from .charts import render_dashboard_charts
from .activity import render_dashboard_activity

def render_dashboard(db: DatabaseManager):
    """Main entry point for the dashboard page."""
    username = "User"
    if "auth_manager" in st.session_state:
        username = st.session_state["auth_manager"].get_current_user() or "User"

    # Hero Section
    render_dashboard_hero(username)
    ui_spacer("16px")

    # Metrics Row
    latest_training = db.get_latest_training_metrics()
    render_dashboard_metrics(db, latest_training)
    ui_spacer()

    # Charts Row
    render_dashboard_charts(db)

    # Activity Table
    render_dashboard_activity(db)
