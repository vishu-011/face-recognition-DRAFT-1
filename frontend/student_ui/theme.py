"""Theme settings and CSS overrides for the Presence Student Portal."""

import streamlit as st

# Color Palette Definitions
PRIMARY = "#2563EB"
SECONDARY = "#4F46E5"
ACCENT = "#06B6D4"
BACKGROUND = "#F8FAFC"
SURFACE = "#FFFFFF"
TEXT_PRIMARY = "#0F172A"
TEXT_SECONDARY = "#64748B"
SUCCESS = "#22C55E"
WARNING = "#F59E0B"
DANGER = "#EF4444"
BORDER = "#E2E8F0"

# Dark Mode Color Palette Definitions
DARK_BACKGROUND = "#0F172A"
DARK_SURFACE = "#1E293B"
DARK_TEXT_PRIMARY = "#F8FAFC"
DARK_TEXT_SECONDARY = "#94A3B8"
DARK_BORDER = "#334155"


def get_theme_colors():
    """Retrieve theme color definitions based on active mode."""
    is_dark = st.session_state.get("dark_mode", False)
    if is_dark:
        return {
            "primary": PRIMARY,
            "secondary": SECONDARY,
            "accent": ACCENT,
            "background": DARK_BACKGROUND,
            "surface": DARK_SURFACE,
            "text_primary": DARK_TEXT_PRIMARY,
            "text_secondary": DARK_TEXT_SECONDARY,
            "success": SUCCESS,
            "warning": WARNING,
            "danger": DANGER,
            "border": DARK_BORDER,
            "shadow": "rgba(0, 0, 0, 0.3)",
        }
    else:
        return {
            "primary": PRIMARY,
            "secondary": SECONDARY,
            "accent": ACCENT,
            "background": BACKGROUND,
            "surface": SURFACE,
            "text_primary": TEXT_PRIMARY,
            "text_secondary": TEXT_SECONDARY,
            "success": SUCCESS,
            "warning": WARNING,
            "danger": DANGER,
            "border": BORDER,
            "shadow": "rgba(15, 23, 42, 0.05)",
        }


def inject_theme():
    """Inject custom CSS to override Streamlit defaults and enforce design system."""
    colors = get_theme_colors()
    
    # Base CSS styles
    css = f"""
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Reset & Typography */
    html, body, [class*="css"], .stApp {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
        background-color: {colors["background"]} !important;
        color: {colors["text_primary"]} !important;
    }}
    
    /* Clean backgrounds & dot grid */
    .stApp {{
        background-image: 
            radial-gradient(circle at 1px 1px, {colors["border"]} 1px, transparent 0) !important;
        background-size: 24px 24px !important;
    }}

    /* Hide standard Streamlit header, footer & sidebar */
    header[data-testid="stHeader"] {{
        display: none !important;
    }}
    footer {{
        display: none !important;
    }}
    [data-testid="stSidebar"] {{
        display: none !important;
    }}
    
    /* Container optimization */
    .main .block-container {{
        max-width: 800px !important;
        padding-top: 5rem !important;
        padding-bottom: 5rem !important;
        padding-left: 1.5rem !important;
        padding-right: 1.5rem !important;
    }}
    
    /* Hide top padding anchor */
    [data-testid="stHeader"] + div {{
        padding-top: 0px !important;
    }}
    
    /* Premium components styles */
    .ps-nav {{
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        height: 64px;
        background: {colors["surface"]}cc;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-bottom: 1px solid {colors["border"]}80;
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding: 0 2rem;
        z-index: 999;
    }}
    
    .ps-nav-logo {{
        font-weight: 700;
        font-size: 1.25rem;
        color: {colors["primary"]};
        display: flex;
        align-items: center;
        gap: 8px;
    }}
    
    .ps-nav-actions {{
        display: flex;
        align-items: center;
        gap: 16px;
    }}

    .ps-card {{
        background-color: {colors["surface"]};
        border: 1px solid {colors["border"]};
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 24px;
        box-shadow: 0 4px 6px -1px {colors["shadow"]}, 0 2px 4px -2px {colors["shadow"]};
        transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    
    .ps-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px {colors["shadow"]}, 0 4px 6px -4px {colors["shadow"]};
    }}
    
    /* Glassmorphism overrides */
    .ps-glass {{
        background: {colors["surface"]}80 !important;
        backdrop-filter: blur(16px) !important;
        -webkit-backdrop-filter: blur(16px) !important;
        border: 1px solid {colors["border"]}80 !important;
    }}
    
    /* Scrollbar */
    ::-webkit-scrollbar {{
        width: 6px;
        height: 6px;
    }}
    ::-webkit-scrollbar-track {{
        background: transparent;
    }}
    ::-webkit-scrollbar-thumb {{
        background: {colors["border"]};
        border-radius: 9999px;
    }}
    
    /* Quick stats grid */
    .ps-stats-grid {{
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 16px;
        margin-bottom: 24px;
    }}
    @media(min-width: 640px) {{
        .ps-stats-grid {{
            grid-template-columns: repeat(4, 1fr);
        }}
    }}
    
    /* Form fields styling */
    div[data-baseweb="input"] {{
        background-color: {colors["background"]} !important;
        border-radius: 8px !important;
        border: 1px solid {colors["border"]} !important;
    }}
    
    button[kind="primary"] {{
        background-color: {colors["primary"]} !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 20px !important;
        font-weight: 500 !important;
        transition: opacity 0.2s !important;
    }}
    button[kind="primary"]:hover {{
        opacity: 0.9 !important;
    }}
    """
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
