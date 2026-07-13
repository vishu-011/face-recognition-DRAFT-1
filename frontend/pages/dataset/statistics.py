"""Summary metrics for the dataset page."""
import streamlit as st
from frontend.ui.cards import ui_metric_card

def render_dataset_statistics(students):
    """Renders the top KPI metrics for datasets."""
    total_images = sum(s.get("image_count", 0) for s in students)
    avg_images = total_images / len(students) if students else 0
    missing_datasets = sum(1 for s in students if s.get("image_count", 0) == 0)

    col1, col2, col3 = st.columns(3)
    with col1:
        ui_metric_card("Total Images", total_images, "image", status="success")
    with col2:
        ui_metric_card("Average per Student", f"{avg_images:.1f}", "target", status="info")
    with col3:
        ui_metric_card("Missing Datasets", missing_datasets, "alert-triangle",
                     status="danger" if missing_datasets > 0 else "success")
