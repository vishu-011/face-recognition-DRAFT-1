"""
Presence AI — Application Entry Point (V2)
=============================================
Thin routing shell. All UI lives in frontend/.
"""

import sys
# Triggering hot-reload for enterprise UI update
if sys.platform == "win32":
    import asyncio
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import streamlit as st
from database import DatabaseManager
from utils.auth import AuthManager
from config import APP_NAME
from frontend.theme.styles import generate_css

# ── Page Config ──
st.set_page_config(
    page_title=f"{APP_NAME} V2",
    page_icon="assets/logo.png",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Inject Generated CSS ──
st.markdown(f"<style>{generate_css()}</style>", unsafe_allow_html=True)


def main():
    """Application entry point."""
    # Initialize singletons
    if "db_manager" not in st.session_state:
        st.session_state["db_manager"] = DatabaseManager()
    if "auth_manager" not in st.session_state:
        st.session_state["auth_manager"] = AuthManager()

    db: DatabaseManager = st.session_state["db_manager"]
    auth: AuthManager = st.session_state["auth_manager"]

    # ── Authentication Gate ──
    if not auth.is_authenticated():
        from frontend.pages.login import render_login
        render_login(auth)
        return

    # ── Authenticated Shell ──
    role = auth.get_current_role()
    username = auth.get_current_user()

    # Remove login-active class styling if it was set
    st.markdown("""<style>
    .pai-login-active .block-container {
        position: relative !important;
        width: auto !important;
        max-width: 1400px !important;
        height: auto !important;
        display: block !important;
        padding-top: 5rem !important;
        padding-bottom: 3rem !important;
    }
    </style>""", unsafe_allow_html=True)

    # Top Navbar
    from frontend.components.navigation import top_navbar, sidebar_profile, sidebar_label, sidebar_status
    top_navbar(username, role)

    # Sidebar
    with st.sidebar:
        sidebar_profile(username, role)
        sidebar_label("Main Menu")

        pages = {
            ":material/dashboard: Dashboard": "dashboard",
            ":material/group: Students": "students",
            ":material/folder: Dataset": "dataset",
            ":material/videocam: Camera": "camera",
            ":material/memory: Training": "training",
            ":material/check_circle: Attendance": "attendance",
            ":material/description: Reports": "reports",
            ":material/analytics: Analytics": "analytics",
            ":material/desktop_windows: System Monitor": "monitor",
            ":material/settings: Settings": "settings",
        }

        selected = st.radio("Navigation", list(pages.keys()), label_visibility="collapsed")
        page_key = pages[selected]

        sidebar_label("System Status")
        sidebar_status("Database", "operational")
        sidebar_status("YOLOv8", "operational")
        sidebar_status("TensorFlow", "operational")
        sidebar_status("Camera", "offline")

        st.markdown('<div style="height:24px;"></div>', unsafe_allow_html=True)
        if st.button("Logout", use_container_width=True, icon=":material/logout:"):
            auth.logout()
            st.rerun()

    # ── Page Router ──
    if page_key == "dashboard":
        from frontend.pages.dashboard import render_dashboard
        render_dashboard(db)
    elif page_key == "students":
        from frontend.pages.students import render_students_page
        render_students_page(db)
    elif page_key == "dataset":
        from frontend.pages.dataset import render_dataset_manager
        render_dataset_manager(db)
    elif page_key == "camera":
        from frontend.pages.camera import render_camera_page
        render_camera_page(db)
    elif page_key == "training":
        from frontend.pages.training import render_training_page
        render_training_page(db)
    elif page_key == "attendance":
        from frontend.pages.attendance import render_attendance_page
        render_attendance_page(db)
    elif page_key == "reports":
        from frontend.pages.reports import render_reports_page
        render_reports_page(db)
    elif page_key == "analytics":
        from frontend.pages.analytics import render_analytics_page
        render_analytics_page(db)
    elif page_key == "monitor":
        from frontend.pages.monitor import render_monitor_page
        render_monitor_page(db)
    elif page_key == "settings":
        from frontend.pages.settings import render_settings_page
        render_settings_page(db)


if __name__ == "__main__":
    main()
