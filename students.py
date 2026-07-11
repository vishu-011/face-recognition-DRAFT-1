import streamlit as st
from database import DatabaseManager
from utils.helpers import generate_student_id
from modules.camera_feed import render_registration_capture
from components.ui import ui_section_header, ui_card_header

def render_students_page(db: DatabaseManager):
    """Render the student registration page (split view)."""
    ui_section_header("Student Registration", "Register new students and capture their facial dataset.")
    
    # Check if a student was just registered so we can show capture UI
    if "current_registered_student" not in st.session_state:
        st.session_state["current_registered_student"] = None
        
    col_left, col_right = st.columns([1, 1.2], gap="large")
    
    with col_left:
        st.markdown(ui_card_header("Registration Form", "users"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        
        with st.form("registration_form"):
            st.markdown("##### Basic Information")
            name = st.text_input("Full Name *", placeholder="John Doe")
            email = st.text_input("Email", placeholder="student@university.edu")
            
            st.markdown("<hr style='margin: 16px 0;'>", unsafe_allow_html=True)
            st.markdown("##### Academic Information")
            department = st.selectbox("Department *", ["Computer Science", "Electronics", "Mechanical", "Civil"])
            roll_number = st.text_input("Roll Number *", placeholder="CS2026")
            
            col_a, col_b = st.columns(2)
            with col_a:
                semester = st.number_input("Semester", min_value=1, max_value=8, value=1)
            with col_b:
                section = st.selectbox("Section", ["A", "B", "C"])
                
            st.markdown("<br>", unsafe_allow_html=True)
            submitted = st.form_submit_button("Register Student", type="primary", use_container_width=True, icon=":material/person_add:")
            
            if submitted:
                if not name or not roll_number:
                    st.error("Name and Roll Number are required.", icon=":material/error:")
                else:
                    counter = db.generate_next_student_id(department)
                    student_id = generate_student_id(department, counter)
                    
                    success = db.register_student(
                        student_id=student_id, roll_number=roll_number, name=name, 
                        department=department, semester=semester, section=section, email=email
                    )
                    
                    if success:
                        st.session_state["current_registered_student"] = {
                            "id": student_id,
                            "name": name,
                            "dept": department
                        }
                        st.success(f"Registered {name} successfully! (ID: {student_id})", icon=":material/check_circle:")
                        
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_right:
        st.markdown(ui_card_header("Facial Dataset Capture", "camera"), unsafe_allow_html=True)
        st.markdown("<div class='saas-card'>", unsafe_allow_html=True)
        
        curr_student = st.session_state["current_registered_student"]
        if not curr_student:
            st.info("Fill out the registration form on the left to activate camera capture.", icon=":material/info:")
            st.markdown("""
            <div style="height: 300px; background: #F1F5F9; border-radius: 8px; display: flex; align-items: center; justify-content: center; color: #94A3B8; border: 2px dashed #CBD5E1;">
                <div style="text-align: center;">
                    <span style="font-size: 2rem;">📷</span><br>
                    Camera Offline
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.success(f"Ready to capture faces for **{curr_student['name']}**", icon=":material/check_circle:")
            num_images = st.slider("Images to Capture", 10, 100, 50)
            
            render_registration_capture(
                db, 
                curr_student['id'], 
                curr_student['dept'], 
                curr_student['name'],
                num_images=num_images
            )
            
        st.markdown("</div>", unsafe_allow_html=True)
