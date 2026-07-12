"""Registration form for new students."""
import streamlit as st
from utils.helpers import generate_student_id
from frontend.ui.layout import ui_section_header, ui_spacer
from frontend.ui.cards import ui_card_header
from constants import DEPARTMENTS, SECTIONS, SEMESTERS

def render_registration_form(db):
    """Renders the left column registration form."""
    ui_section_header("Registration Form", "users")
    
    with st.container(border=True):
        st.markdown(ui_card_header("Student Details", "user"), unsafe_allow_html=True)
        ui_spacer("12px")
        
        with st.form("registration_form"):
            st.markdown("##### Personal Information")
            name = st.text_input("Full Name *", placeholder="John Doe")
            email = st.text_input("Email", placeholder="student@university.edu")

            ui_spacer("8px")
            st.markdown("##### Academic Information")
            department = st.selectbox("Department *", DEPARTMENTS)
            roll_number = st.text_input("Roll Number *", placeholder="CS2026")

            col_a, col_b = st.columns(2)
            with col_a:
                semester = st.selectbox("Semester", SEMESTERS)
            with col_b:
                section = st.selectbox("Section", SECTIONS)

            ui_spacer("8px")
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
