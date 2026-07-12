"""CSS keyframes and transitions for the Presence Student Portal."""

import streamlit as st


def inject_animations():
    """Inject animation and transition keyframes into the page."""
    animation_css = """
    <style>
    /* Keyframes */
    @keyframes presenceFadeIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes pulseRing {
        0% { transform: scale(0.95); opacity: 0.2; box-shadow: 0 0 0 0 rgba(37, 99, 235, 0.4); }
        70% { transform: scale(1); opacity: 0.6; box-shadow: 0 0 0 20px rgba(37, 99, 235, 0); }
        100% { transform: scale(0.95); opacity: 0.2; box-shadow: 0 0 0 0 rgba(37, 99, 235, 0); }
    }
    
    @keyframes scanningLine {
        0% { top: 10%; }
        50% { top: 90%; }
        100% { top: 10%; }
    }
    
    @keyframes checkmarkPop {
        0% { transform: scale(0.8); opacity: 0; }
        50% { transform: scale(1.1); }
        100% { transform: scale(1.0); opacity: 1; }
    }
    
    @keyframes textSlideUp {
        from { transform: translateY(20px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }

    @keyframes rotateSpinner {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Utility Animation Classes */
    .anim-fade-in {
        animation: presenceFadeIn 0.4s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    
    .anim-slide-up {
        animation: textSlideUp 0.5s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }
    
    .pulse-ring-active {
        animation: pulseRing 2s infinite ease-in-out;
    }
    
    .scan-line {
        position: absolute;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, transparent, #06B6D4, transparent);
        box-shadow: 0 0 10px #06B6D4;
        animation: scanningLine 3s infinite linear;
        z-index: 10;
        pointer-events: none;
    }
    
    .success-checkmark {
        animation: checkmarkPop 0.4s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
    }
    
    .rotating-loader {
        border: 3px solid rgba(37, 99, 235, 0.1);
        border-top: 3px solid #2563EB;
        border-radius: 50%;
        width: 32px;
        height: 32px;
        animation: rotateSpinner 1s linear infinite;
    }
    
    /* Interactive States */
    .interactive-hover {
        transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.2s cubic-bezier(0.16, 1, 0.3, 1);
    }
    
    .interactive-hover:hover {
        transform: translateY(-2px);
    }
    
    .interactive-hover:active {
        transform: translateY(0);
    }
    </style>
    """
    st.markdown(animation_css, unsafe_allow_html=True)
