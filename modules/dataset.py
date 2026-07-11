import streamlit as st
import pandas as pd
from database import DatabaseManager
from components.ui import ui_section_header, ui_card_header

def render_dataset_manager(db: DatabaseManager):
    """Render the Dataset Manager page."""
    ui_section_header("Dataset Manager", "Manage facial recognition datasets, verify quality, and remove invalid samples.")
    
    students = db.get_all_students()
    if not students:
        st.info("No students registered yet.", icon=":material/info:")
        return
        
    col1, col2, col3 = st.columns(3)
    
    total_images = sum(s.get('image_count', 0) for s in students)
    avg_images = total_images / len(students) if students else 0
    missing_datasets = sum(1 for s in students if s.get('image_count', 0) == 0)
    
    with col1:
        st.metric(":material/image: Total Images", total_images)
    with col2:
        st.metric(":material/functions: Average per Student", f"{avg_images:.1f}")
    with col3:
        st.metric(":material/warning: Missing Datasets", missing_datasets)
        
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(ui_card_header("Registered Students", "users"), unsafe_allow_html=True)
    
    df = pd.DataFrame(students)
    df = df[["student_id", "name", "department", "image_count", "dataset_path"]]
    
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "student_id": "ID",
            "name": "Name",
            "department": "Department",
            "image_count": st.column_config.ProgressColumn("Dataset Size", format="%f", min_value=0, max_value=100),
            "dataset_path": "Path"
        }
    )
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### Dataset Actions")
    col_a, col_b = st.columns(2)
    with col_a:
        options = {f"{s['name']} ({s['student_id']})": s for s in students}
        selected_label = st.selectbox("Select Student for Actions", list(options.keys()))
        selected_student = options[selected_label]
        
        st.warning(f"Actions for {selected_student['name']}", icon=":material/warning:")
        if st.button("Delete Dataset", type="primary", icon=":material/delete:"):
            db.update_student_dataset(selected_student['student_id'], 0, "")
            st.success("Dataset deleted from database record. (Note: physical files not deleted in this demo)", icon=":material/check_circle:")
    with col_b:
        st.info("In a full production environment, this panel would display a gallery of the student's face thumbnails allowing manual deletion of blurry or poor-quality images.", icon=":material/info:")
