"""
Presence AI — Login Page (V2)
================================
Complete rebuild. Master grid layout for pixel-perfect alignment.
"""

import base64
import streamlit as st
from utils.auth import AuthManager
from frontend.theme.icons import icon
from frontend.theme.colors import Colors


def render_login(auth: AuthManager):
    """Render the enterprise login page."""

    # Load logo
    try:
        with open("assets/logo.png", "rb") as f:
            logo_src = f"data:image/png;base64,{base64.b64encode(f.read()).decode()}"
    except Exception:
        logo_src = ""

    # Scope CSS to login page
    st.markdown('<style>header[data-testid="stHeader"] { display: none !important; }</style>', unsafe_allow_html=True)
    
    st.markdown("""
    <style>
    /* MASTER CONTAINER: .block-container */
    .block-container {
        max-width: 1400px !important;
        width: 100% !important;
        height: 100vh !important;
        margin: 0 auto !important;
        padding: 64px !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: center !important;
        overflow: hidden !important;
    }
    
    /* GRID LAYOUT: Force the top-level horizontal block to be a perfect Grid */
    div:has(> div[data-testid="column"] > div > .pai-login-brand-col) {
        display: grid !important;
        grid-template-columns: 1fr 1fr !important;
        gap: 80px !important;
        align-items: stretch !important;
        justify-content: center !important;
        width: 100% !important;
        max-width: 1200px !important;
        margin: 0 auto !important;
    }
    
    /* LEFT PANEL: Branding Card */
    .pai-login-brand-col {
        display: flex !important;
        flex-direction: column !important;
        justify-content: space-between !important;
        align-items: flex-start !important;
        max-width: 520px !important;
        width: 100% !important;
        margin: 0 auto !important;
        padding: 40px !important;
        background-color: #0B1121 !important;
        background-image: 
            radial-gradient(circle at 15% 50%, rgba(67, 97, 238, 0.12), transparent 50%),
            radial-gradient(circle at 85% 30%, rgba(58, 12, 163, 0.12), transparent 50%),
            linear-gradient(135deg, rgba(11, 17, 33, 1) 0%, rgba(15, 23, 42, 1) 100%) !important;
        border-radius: 20px !important;
        box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.2) !important;
        color: #F8FAFC !important;
        min-height: 580px !important;
        box-sizing: border-box !important;
    }
    
    /* Inherit text color inside Left Panel */
    .pai-login-brand-col * {
        color: inherit !important;
    }
    
    /* RIGHT PANEL: Login Form Container */
    div[data-testid="column"]:has(.pai-login-auth-col) {
        display: flex !important;
        flex-direction: column !important;
        justify-content: stretch !important;
        align-items: center !important;
        margin: 0 auto !important;
        width: 100% !important;
        max-width: 460px !important;
        min-height: 580px !important;
    }
    
    /* LOGIN FORM CARD */
    div[data-testid="column"]:has(.pai-login-auth-col) form {
        width: 100% !important;
        max-width: 430px !important;
        height: 100% !important;
        min-height: 580px !important;
        padding: 40px !important;
        border-radius: 20px !important;
        border: 1px solid rgba(0, 0, 0, 0.04) !important;
        box-shadow: 0 15px 35px -5px rgba(0, 0, 0, 0.08), 0 8px 10px -6px rgba(0, 0, 0, 0.02) !important;
        background: var(--surface) !important;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    
    /* NATIVE CSS GRID FOR FEATURE CARDS */
    .feature-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 16px;
        width: 100%;
        margin-bottom: 24px;
    }
    .pai-feat-card {
        padding: 16px;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        transition: transform 0.2s ease, background 0.2s ease;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
    }
    .pai-feat-card:hover {
        background: rgba(255, 255, 255, 0.05);
        transform: translateY(-2px);
    }
    .pai-feat-icon {
        color: var(--primary-light);
        margin-bottom: 8px;
    }
    .pai-feat-title {
        font-weight: 600;
        font-size: 1rem;
        margin-bottom: 4px;
        color: #F8FAFC;
    }
    .pai-feat-desc {
        font-size: 0.8rem;
        color: #94A3B8;
        line-height: 1.4;
    }
    
    /* RESPONSIVENESS */
    @media (max-width: 1024px) {
        div:has(> div[data-testid="column"] > div > .pai-login-brand-col) {
            display: flex !important;
            flex-direction: column !important;
            gap: 40px !important;
        }
        .block-container {
            height: auto !important;
            overflow: visible !important;
        }
        div[data-testid="column"]:has(.pai-login-brand-col),
        div[data-testid="column"]:has(.pai-login-auth-col) form {
            min-height: auto !important;
        }
    }
    
    /* Reset nested columns inside the form */
    form div[data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        gap: 16px !important;
    }
    form div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
        width: 100% !important;
        max-width: none !important;
        min-height: auto !important;
        padding: 0 !important;
        background: transparent !important;
        box-shadow: none !important;
        border-radius: 0 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    col_brand, col_auth = st.columns(2)

    with col_brand:
        # Pre-render icons to variables for interpolation
        icon_scan = icon("scan-face", 20, "#818CF8")
        icon_chart = icon("bar-chart", 20, "#34D399")
        icon_brain = icon("brain", 20, "#F472B6")
        icon_lock = icon("lock", 20, "#FBBF24")
        
        logo_html = f'<img src="{logo_src}" alt="Presence AI Logo" style="max-width: 160px; height: auto; filter: invert(1); mix-blend-mode: screen;">' if logo_src else icon("shield-check", 40, "#fff")

        html_content = f"""
        <div class="pai-login-brand-col" style="display:flex; flex-direction:column; justify-content:space-between; height:100%;">
            <div>
                <div style="margin-bottom: 24px;">{logo_html}</div>
                <h1 style="font-size: 2.5rem; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 8px; line-height: 1.1; background: linear-gradient(180deg, #FFFFFF 0%, #CBD5E1 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Presence AI</h1>
                <div style="font-size: 1.125rem; font-weight: 500; color: #94A3B8; margin-bottom: 16px; letter-spacing: 0.01em;">Enterprise Attendance & Security Platform</div>
                <p style="font-size: 0.95rem; color: #64748B; line-height: 1.6; margin-bottom: 32px;">Automate campus attendance, ensure structural security, and unlock actionable intelligence with our privacy-first computer vision architecture.</p>
            </div>
            
            <div class="feature-grid">
                <div class="pai-feat-card"><div class="pai-feat-icon">{icon_scan}</div><div class="pai-feat-title">YOLOv8 Edge AI</div><div class="pai-feat-desc">Ultra-fast multi-face detection at 30+ FPS.</div></div>
                <div class="pai-feat-card"><div class="pai-feat-icon">{icon_chart}</div><div class="pai-feat-title">Smart Analytics</div><div class="pai-feat-desc">Real-time attendance insights & reporting.</div></div>
                <div class="pai-feat-card"><div class="pai-feat-icon">{icon_brain}</div><div class="pai-feat-title">Deep Verification</div><div class="pai-feat-desc">TF-powered facial embedding for security.</div></div>
                <div class="pai-feat-card"><div class="pai-feat-icon">{icon_lock}</div><div class="pai-feat-title">Privacy-First</div><div class="pai-feat-desc">Data resides entirely on-premise.</div></div>
            </div>
            
            <div style="font-size: 0.8rem; color: #475569; margin-top: auto;">Version 2.0.0 &bull; &copy; 2026 Presence AI Solutions</div>
        </div>
        """
        st.html(html_content)

    with col_auth:
        with st.form("login_form", clear_on_submit=False):
            st.markdown("""
            <div class="pai-login-auth-col" style="text-align:left; margin-bottom:32px;">
                <h2 style="font-size:1.5rem; font-weight:700; color:var(--text-primary); margin-bottom:8px;">
                    Welcome Back
                </h2>
                <p style="font-size:0.95rem; color:var(--text-secondary); margin:0;">
                    Sign in to your account
                </p>
            </div>
            """, unsafe_allow_html=True)

            username = st.text_input("Username", placeholder="admin")
            password = st.text_input("Password", type="password", placeholder="••••••••")

            st.markdown('<div style="height:8px;"></div>', unsafe_allow_html=True)

            c_rem, c_for = st.columns([1, 1])
            with c_rem:
                st.checkbox("Keep me signed in", value=True)
            with c_for:
                st.markdown(
                    "<div style='text-align:right; padding-top:10px;'>"
                    "<a href='#' style='color:var(--primary); font-size:0.9rem; text-decoration:none; font-weight:500;'>Forgot password?</a></div>",
                    unsafe_allow_html=True,
                )

            st.markdown('<div style="height:24px;"></div>', unsafe_allow_html=True)
            
            submit = st.form_submit_button("Sign In →", type="primary", use_container_width=True)

            if submit:
                user = auth.login(username, password)
                if user:
                    st.rerun()
                else:
                    st.error("Invalid credentials. Please verify and try again.", icon=":material/error:")
                    
            st.markdown("""
            <div style="display:flex; justify-content:center; gap:24px; margin-top:auto; padding-top:24px; border-top:1px solid var(--border);">
                <div style="font-size:0.85rem; color:var(--text-tertiary); display:flex; align-items:center; gap:8px;">
                    <span style="display:inline-block; width:6px; height:6px; border-radius:50%; background-color:var(--success);"></span> DB Operational
                </div>
                <div style="font-size:0.85rem; color:var(--text-tertiary); display:flex; align-items:center; gap:8px;">
                    <span style="display:inline-block; width:6px; height:6px; border-radius:50%; background-color:var(--success);"></span> ML Active
                </div>
            </div>
            """, unsafe_allow_html=True)
