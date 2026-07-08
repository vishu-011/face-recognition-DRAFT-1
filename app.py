import streamlit as st
from database import DatabaseManager
from utils.auth import AuthManager
from dashboard import render_dashboard
from students import render_students_page
from train_model import train_classifier
from camera import render_attendance_feed, render_camera_test
from reports import render_reports
from config import APP_NAME

# Setup page layout
st.set_page_config(page_title=APP_NAME, page_icon="🎯", layout="wide", initial_sidebar_state="expanded")

# Inject Custom CSS for SaaS look
st.markdown("""
<style>
    /* Global Typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Clean Sidebar */
    [data-testid="stSidebar"] {
        background-color: #FAFAFB;
        border-right: 1px solid #EAEAEA;
    }
    
    /* Elegant Metric Cards */
    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 600 !important;
        color: #111827;
    }
    [data-testid="stMetricLabel"] {
        font-size: 0.9rem !important;
        color: #6B7280 !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Subtle Tables */
    .dataframe {
        border-collapse: collapse;
        width: 100%;
    }
    .dataframe th {
        text-align: left;
        background-color: #F9FAFB;
        color: #4B5563;
        font-weight: 600;
        padding: 12px;
        border-bottom: 2px solid #E5E7EB;
    }
    .dataframe td {
        padding: 12px;
        border-bottom: 1px solid #E5E7EB;
        color: #1F2937;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #111827;
        font-weight: 700;
    }
    
    .page-subtitle {
        color: #6B7280;
        font-size: 1.1rem;
        margin-top: -10px;
        margin-bottom: 20px;
    }
    
    /* Buttons */
    .stButton>button {
        border-radius: 6px;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

def render_login(auth: AuthManager):
    """Clean login screen."""
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.2, 1])
    
    with col2:
        st.markdown(f"<h1 style='text-align: center;'>🎯 {APP_NAME}</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #6B7280;'>Sign in to your workspace</p>", unsafe_allow_html=True)
        
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            
            if st.form_submit_button("Sign In", type="primary", use_container_width=True):
                user = auth.login(username, password)
                if user:
                    st.rerun()
                else:
                    st.error("Invalid credentials.")

def main():
    if "db_manager" not in st.session_state:
        st.session_state["db_manager"] = DatabaseManager()
    if "auth_manager" not in st.session_state:
        st.session_state["auth_manager"] = AuthManager()
        
    db: DatabaseManager = st.session_state["db_manager"]
    auth: AuthManager = st.session_state["auth_manager"]
    
    # Not logged in
    if not auth.is_authenticated():
        render_login(auth)
        return
        
    # User Profile Info
    role = auth.get_current_role()
    username = auth.get_current_user()
    
    with st.sidebar:
        st.markdown(f"### 🎯 {APP_NAME}")
        st.markdown(f"**{username}** · {role.title()}")
        st.markdown("<hr style='margin: 10px 0;'>", unsafe_allow_html=True)
        
        # Navigation
        pages = {
            "🏠 Dashboard": "dashboard",
            "👨‍🎓 Students": "students",
            "📷 Camera Test": "camera_test",
            "🤖 Train Model": "train",
            "✅ Attendance": "attendance",
            "📊 Reports": "reports",
        }
        
        selected = st.radio("Navigation", list(pages.keys()), label_visibility="collapsed")
        page_key = pages[selected]
        
        st.markdown("<br><br>", unsafe_allow_html=True)
        if st.button("🚪 Sign Out", use_container_width=True):
            auth.logout()
            st.rerun()
            
    # Page Routing
    if page_key == "dashboard":
        render_dashboard(db)
    elif page_key == "students":
        render_students_page(db)
    elif page_key == "train":
        st.markdown("## 🤖 Model Training")
        st.markdown('<div class="page-subtitle">Train the recognition model on the latest student datasets.</div>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.info("Training will process all captured faces and update the neural network weights.")
            progress_bar = st.empty()
            status_text = st.empty()
            
            if st.button("Start Training", type="primary"):
                train_classifier(db, progress_bar=progress_bar, status_text=status_text)
                
        with col2:
            metrics = db.get_latest_training_metrics()
            if metrics:
                st.markdown("#### Latest Model")
                st.metric("Accuracy", f"{metrics['accuracy']*100:.1f}%")
                st.metric("Classes", metrics['num_students'])
                st.metric("Epochs", metrics['epochs_run'])
            else:
                st.info("No models trained yet.")
                
    elif page_key == "camera_test":
        render_camera_test()
    elif page_key == "attendance":
        render_attendance_feed(db)
    elif page_key == "reports":
        render_reports(db)

if __name__ == "__main__":
    main()
