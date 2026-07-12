"""Table components."""
import streamlit as st
import pandas as pd

def ui_data_table(df: pd.DataFrame, columns: list = None, hide_index: bool = True):
    """Renders a styled dataframe."""
    if columns:
        df = df[columns]
    st.dataframe(df, use_container_width=True, hide_index=hide_index)
