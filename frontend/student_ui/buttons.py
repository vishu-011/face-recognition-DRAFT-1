"""Branded button components for the Presence Student Portal."""

import streamlit as st
from frontend.student_ui.theme import get_theme_colors


def render_presence_scan_button():
    """
    Render the signature Presence Scan™ CTA button.
    Uses HTML wrapping and custom injected CSS to stylize a standard Streamlit button.
    """
    colors = get_theme_colors()
    
    # Custom styling specific to this button container
    button_css = f"""
    <style>
    .ps-scan-container {{
        width: 100%;
        text-align: center;
        margin: 32px 0;
    }}
    .ps-scan-container button {{
        background: linear-gradient(135deg, {colors["primary"]} 0%, {colors["secondary"]} 100%) !important;
        border: none !important;
        color: white !important;
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        padding: 20px 40px !important;
        border-radius: 50px !important;
        letter-spacing: 0.05em !important;
        box-shadow: 0 10px 25px -5px rgba(37, 99, 235, 0.4), 0 0 1px 1px {colors["accent"]}80 !important;
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 12px !important;
        height: auto !important;
        width: 100% !important;
        max-width: 320px !important;
    }}
    .ps-scan-container button:hover {{
        transform: translateY(-3px) scale(1.02) !important;
        box-shadow: 0 15px 30px -5px rgba(37, 99, 235, 0.6), 0 0 12px 2px {colors["accent"]}80 !important;
        color: white !important;
    }}
    .ps-scan-container button:active {{
        transform: translateY(-1px) scale(0.98) !important;
        box-shadow: 0 5px 15px -5px rgba(37, 99, 235, 0.4) !important;
    }}
    </style>
    """
    st.markdown(button_css, unsafe_allow_html=True)
    
    st.markdown('<div class="ps-scan-container">', unsafe_allow_html=True)
    clicked = st.button("🌌 Start Presence Scan™", key="presence_scan_btn_main")
    st.markdown('</div>', unsafe_allow_html=True)
    
    return clicked
