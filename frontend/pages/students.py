"""
Presence AI — Students Page (V2)
===================================
Split-view registration with form and camera capture.
"""

import streamlit as st
from database import DatabaseManager
from utils.helpers import generate_student_id
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.data_display import camera_placeholder


def render_students_page(db: DatabaseManager):
    """Render the student registration page."""
    page_header("Student Registration", "Register new students and capture their facial dataset.", "user-plus")

    if "current_registered_student" not in st.session_state:
        st.session_state["current_registered_student"] = None

    col_left, col_right = st.columns([1, 1.2], gap="large")

    with col_left:
        section_header("Registration Form", "users")
        with ui_card():
    
            with st.form("registration_form"):
                st.markdown("##### Personal Information")
                name = st.text_input("Full Name *", placeholder="John Doe")
                email = st.text_input("Email", placeholder="student@university.edu")
    
                spacer("8px")
                st.markdown("##### Academic Information")
                department = st.selectbox("Department *",
                                          ["Computer Science", "Electronics", "Mechanical", "Civil"])
                roll_number = st.text_input("Roll Number *", placeholder="CS2026")
    
                col_a, col_b = st.columns(2)
                with col_a:
                    semester = st.number_input("Semester", min_value=1, max_value=8, value=1)
                with col_b:
                    section = st.selectbox("Section", ["A", "B", "C"])
    
                spacer("8px")
                submitted = st.form_submit_button(
                    "Register Student", type="primary",
                    use_container_width=True, icon=":material/person_add:",
                )
    
                if submitted:
                    if not name or not roll_number:
                        st.error("Name and Roll Number are required.", icon=":material/error:")
                    else:
                        counter = db.generate_next_student_id(department)
                        student_id = generate_student_id(department, counter)
    
                        success = db.register_student(
                            student_id=student_id, roll_number=roll_number, name=name,
                            department=department, semester=semester, section=section, email=email,
                        )
    
                        if success:
                            st.session_state["current_registered_student"] = {
                                "id": student_id,
                                "name": name,
                                "dept": department,
                            }
                            st.success(
                                f"Registered {name} successfully! (ID: {student_id})",
                                icon=":material/check_circle:",
                            )
    

    with col_right:
        section_header("Facial Dataset Capture", "camera")
        with ui_card():
    
            curr_student = st.session_state["current_registered_student"]
            if not curr_student:
                st.info(
                    "Fill out the registration form on the left to activate camera capture.",
                    icon=":material/info:",
                )
                camera_placeholder("Camera Offline")
            else:
                st.success(
                    f"Ready to capture faces for **{curr_student['name']}**",
                    icon=":material/check_circle:",
                )
                num_images = st.slider("Images to Capture", 10, 100, 50)
                from modules.camera_feed import render_registration_capture
                render_registration_capture(
                    db,
                    curr_student["id"],
                    curr_student["dept"],
                    curr_student["name"],
                    num_images=num_images,
                )
    
