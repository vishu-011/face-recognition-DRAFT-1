"""Camera capture for new students."""
import streamlit as st
from frontend.ui.layout import ui_section_header
from frontend.ui.cards import ui_card_header
from frontend.ui.feedback import ui_empty_state
from modules.camera_feed import render_registration_capture

def render_camera_capture(db):
    """Renders the right column facial capture component."""
    ui_section_header("Facial Dataset Capture", "camera")
    
    with st.container(border=True):
        st.markdown(ui_card_header("Capture Setup", "video"), unsafe_allow_html=True)
        
        curr_student = st.session_state.get("current_registered_student")
        if not curr_student:
            st.info(
                "Fill out the registration form on the left to activate camera capture.",
                icon=":material/info:",
            )
            ui_empty_state("Camera Offline", "Awaiting student registration.", "video")
        else:
            st.success(
                f"Ready to capture faces for **{curr_student['name']}**",
                icon=":material/check_circle:",
            )
            num_images = st.slider("Images to Capture", 10, 100, 50)
            render_registration_capture(
                db,
                curr_student["id"],
                curr_student["dept"],
                curr_student["name"],
                num_images=num_images,
            )
