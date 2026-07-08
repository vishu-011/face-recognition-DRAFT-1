import streamlit as st
import pandas as pd
from database import DatabaseManager

def render_reports(db: DatabaseManager):
    """Render the Reports page with filtering and data export."""
    st.markdown("## 📊 Attendance Reports")
    st.markdown('<div class="page-subtitle">Generate and export attendance logs.</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    # ── Filters ──
    col1, col2, col3 = st.columns(3)
    
    with col1:
        date_filter = st.date_input("Select Date", value=None)
    with col2:
        dept_filter = st.selectbox("Department", ["All"] + list(set(s['department'] for s in db.get_all_students())))
    with col3:
        search_query = st.text_input("Search Student ID or Name")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Fetch Data
    records = db.get_attendance(
        start_date=date_filter.strftime("%Y-%m-%d") if date_filter else None,
        end_date=date_filter.strftime("%Y-%m-%d") if date_filter else None
    )
    
    if not records:
        st.info("No attendance records found for the selected criteria.")
        return
        
    df = pd.DataFrame(records)
    
    # Apply client-side filters
    if dept_filter != "All":
        # Need to join with students to get department
        students = pd.DataFrame(db.get_all_students())
        if not students.empty:
            df = df.merge(students[["student_id", "department"]], on="student_id", how="left")
            df = df[df["department"] == dept_filter]
            
    if search_query:
        query = search_query.lower()
        df = df[df["student_id"].str.lower().str.contains(query) | df["name"].str.lower().str.contains(query)]
        
    if df.empty:
        st.info("No attendance records match your search filters.")
        return
        
    # Formatting
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
    
    # Export
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name='attendance_report.csv',
        mime='text/csv',
    )
