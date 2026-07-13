"""Dataset management actions."""
import streamlit as st
from frontend.ui.layout import ui_section_header
from frontend.ui.cards import ui_info_card

def render_dataset_manager_actions(db, students):
    """Renders the dataset deletion and management controls."""
    ui_section_header("Dataset Actions", "settings")
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        with st.container(border=True):
            options = {f"{s['name']} ({s['student_id']})": s for s in students}
            selected_label = st.selectbox("Select Student", list(options.keys()))
            selected_student = options[selected_label]
    
            st.warning(f"Actions for {selected_student['name']}", icon=":material/warning:")
            if st.button("Delete Dataset", type="primary", icon=":material/delete:"):
                db.update_student_dataset(selected_student["student_id"], 0, "")
                st.success("Dataset deleted from database record.", icon=":material/check_circle:")

    with col_b:
        with st.container(border=True):
            ui_info_card(
                "Manual Verification",
                "In a full production environment, this panel would display a gallery "
                "of the student's face thumbnails allowing manual deletion of blurry or "
                "poor-quality images."
            )
