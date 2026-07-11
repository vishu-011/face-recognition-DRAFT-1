"""
Presence AI — Dataset Manager Page (V2)
==========================================
Dataset health overview, student list, and management actions.
"""

import streamlit as st
import pandas as pd
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.cards import metric_card
from frontend.components.data_display import empty_state


def render_dataset_manager(db: DatabaseManager):
    """Render the dataset management page."""
    page_header("Dataset Manager",
                "Manage facial recognition datasets, verify quality, and remove invalid samples.",
                "folder-open")

    students = db.get_all_students()
    if not students:
        empty_state("No students registered",
                    "Register students first to manage their facial datasets.",
                    "users")
        return

    # ── Summary Metrics ──
    total_images = sum(s.get("image_count", 0) for s in students)
    avg_images = total_images / len(students) if students else 0
    missing_datasets = sum(1 for s in students if s.get("image_count", 0) == 0)

    col1, col2, col3 = st.columns(3)
    with col1:
        metric_card("Total Images", total_images, "image", status="success")
    with col2:
        metric_card("Average per Student", f"{avg_images:.1f}", "target", status="info")
    with col3:
        metric_card("Missing Datasets", missing_datasets, "alert-triangle",
                     status="danger" if missing_datasets > 0 else "success")

    spacer()

    # ── Student Dataset Table ──
    section_header("Registered Students", "users")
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
            "image_count": st.column_config.ProgressColumn(
                "Dataset Size", format="%f", min_value=0, max_value=100
            ),
            "dataset_path": "Path",
        },
    )

    spacer()

    # ── Dataset Actions ──
    section_header("Dataset Actions", "settings")
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        with ui_card():
            options = {f"{s['name']} ({s['student_id']})": s for s in students}
            selected_label = st.selectbox("Select Student", list(options.keys()))
            selected_student = options[selected_label]
    
            st.warning(f"Actions for {selected_student['name']}", icon=":material/warning:")
            if st.button("Delete Dataset", type="primary", icon=":material/delete:"):
                db.update_student_dataset(selected_student["student_id"], 0, "")
                st.success("Dataset deleted from database record.", icon=":material/check_circle:")

    with col_b:
        with ui_card():
            st.info(
                "In a full production environment, this panel would display a gallery "
                "of the student's face thumbnails allowing manual deletion of blurry or "
                "poor-quality images.",
                icon=":material/info:",
            )
