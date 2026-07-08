import streamlit as st
from database import DatabaseManager
from utils.helpers import generate_student_id
from camera import render_registration_capture

def render_students_page(db: DatabaseManager):
    """Render the student registration and dataset capture page."""
    st.markdown("## 👨‍🎓 Student Management")
    st.markdown('<div class="page-subtitle">Register new students and capture their face data.</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["📝 Register", "📷 Capture Dataset"])
    
    with tab1:
        st.markdown("#### Personal & Academic Details")
        with st.form("registration_form"):
            col1, col2 = st.columns(2)
            with col1:
                name = st.text_input("Full Name *", placeholder="John Doe")
                department = st.selectbox("Department *", ["Computer Science", "Electronics", "Mechanical", "Civil"])
                email = st.text_input("Email", placeholder="student@university.edu")
            with col2:
                roll_number = st.text_input("Roll Number *", placeholder="CS2026")
                semester = st.number_input("Semester", min_value=1, max_value=8, value=1)
                section = st.selectbox("Section", ["A", "B", "C"])
                
            submitted = st.form_submit_button("Register Student", type="primary")
            
            if submitted:
                if not name or not roll_number:
                    st.error("Name and Roll Number are required.")
                else:
                    counter = db.generate_next_student_id(department)
                    student_id = generate_student_id(department, counter)
                    
                    success = db.register_student(
                        student_id=student_id, roll_number=roll_number, name=name, 
                        department=department, semester=semester, section=section, email=email
                    )
                    
                    if success:
                        st.success(f"Registered {name} successfully! (ID: {student_id})")
                        st.info("Please proceed to the 'Capture Dataset' tab.")
                        
    with tab2:
        students = db.get_all_students()
        if not students:
            st.info("No students registered yet. Register a student first.")
        else:
            options = {f"{s['name']} ({s['student_id']})": s for s in students}
            selected_label = st.selectbox("Select Student", list(options.keys()))
            selected_student = options[selected_label]
            
            st.markdown(f"**Current Images:** {selected_student['image_count']}")
            num_images = st.slider("Images to Capture", 10, 100, 50)
            
            render_registration_capture(
                db, 
                selected_student['student_id'], 
                selected_student['department'], 
                selected_student['name'],
                num_images=num_images
            )
