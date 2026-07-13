"""Data table viewer for datasets."""
import streamlit as st
import pandas as pd
from frontend.ui.layout import ui_section_header
from frontend.ui.tables import ui_data_table

def render_dataset_viewer(students):
    """Renders the table of registered students and their dataset sizes."""
    ui_section_header("Registered Students", "users")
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
