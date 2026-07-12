"""Student Profile component containing avatar and academic registration metrics."""

import streamlit as st
from frontend.student_ui.theme import get_theme_colors


def render_student_profile(student_data):
    """
    Render a clean professional card showing student photo avatar,
    biometrics telemetry, department details, and Presence Score™ level.
    """
    colors = get_theme_colors()
    
    name = student_data.get("name", "Vishwajit Chaturvedi")
    student_id = student_data.get("student_id", "COM-003")
    roll = student_data.get("roll_number", "269")
    dept = student_data.get("department", "Computer Science")
    sem = student_data.get("semester", 1)
    sec = student_data.get("section", "A")
    score = student_data.get("presence_score", 94)
    att_pct = student_data.get("attendance_pct", 92.0)
    acc_pct = student_data.get("accuracy_pct", 98.7)
    
    # Establish score label level
    if score >= 95:
        level = "Excellent"
        level_color = colors["success"]
    elif score >= 85:
        level = "Great"
        level_color = colors["success"]
    elif score >= 75:
        level = "Good"
        level_color = colors["warning"]
    else:
        level = "Needs Attention"
        level_color = colors["danger"]
        
    profile_html = f"""
    <div class="ps-card anim-slide-up" style="display: flex; flex-direction: column; gap: 20px; align-items: center; text-align: center;">
        <div style="position: relative; width: 80px; height: 80px;">
            <!-- Profile Avatar Circle -->
            <div style="width: 80px; height: 80px; border-radius: 50%; background: linear-gradient(135deg, {colors["primary"]} 0%, {colors["secondary"]} 100%); color: white; display: flex; align-items: center; justify-content: center; font-size: 2.25rem; font-weight: 700; border: 4px solid {colors["border"]}; box-shadow: 0 4px 10px {colors["shadow"]};">
                {name[0].upper() if name else 'S'}
            </div>
            <!-- Verification Dot Indicator -->
            <div style="position: absolute; bottom: 0; right: 0; width: 22px; height: 22px; border-radius: 50%; background: {colors["success"]}; border: 3px solid {colors["surface"]}; display: flex; align-items: center; justify-content: center; font-size: 0.65rem; color: white; font-weight: bold;">
                ✓
            </div>
        </div>
        
        <div>
            <h3 style="margin: 0; font-size: 1.25rem; font-weight: 700; color: {colors["text_primary"]};">{name}</h3>
            <p style="font-size: 0.8rem; color: {colors["text_secondary"]}; margin: 4px 0 0 0;">ID: {student_id} | Roll: {roll}</p>
        </div>
        
        <!-- Info Grid -->
        <div style="width: 100%; display: grid; grid-template-columns: repeat(3, 1fr); border-top: 1px solid {colors["border"]}80; border-bottom: 1px solid {colors["border"]}80; padding: 16px 0; margin: 4px 0;">
            <div>
                <div style="font-size: 0.7rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase;">Department</div>
                <div style="font-size: 0.85rem; font-weight: 700; color: {colors["text_primary"]}; margin-top: 4px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;">{dept}</div>
            </div>
            <div style="border-left: 1px solid {colors["border"]}80; border-right: 1px solid {colors["border"]}80;">
                <div style="font-size: 0.7rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase;">Semester</div>
                <div style="font-size: 0.85rem; font-weight: 700; color: {colors["text_primary"]}; margin-top: 4px;">{sem} - {sec}</div>
            </div>
            <div>
                <div style="font-size: 0.7rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase;">Status</div>
                <div style="font-size: 0.85rem; font-weight: 700; color: {colors["success"]}; margin-top: 4px;">Active</div>
            </div>
        </div>
        
        <!-- Score Bar Grid -->
        <div style="width: 100%; display: flex; flex-direction: column; gap: 12px; text-align: left;">
            <div>
                <div style="display: flex; justify-content: space-between; font-size: 0.8rem; font-weight: 600; color: {colors["text_secondary"]};">
                    <span>Presence Score™</span>
                    <span style="color: {level_color}; font-weight: 700;">{score} ({level})</span>
                </div>
                <div style="width: 100%; height: 6px; background: {colors["border"]}; border-radius: 3px; margin-top: 6px;">
                    <div style="width: {score}%; height: 6px; background: {level_color}; border-radius: 3px; transition: width 0.3s ease;"></div>
                </div>
            </div>
            
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 4px;">
                <div>
                    <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 500;">Attendance Rate</div>
                    <div style="font-size: 1.1rem; font-weight: 700; color: {colors["text_primary"]}; margin-top: 2px;">{att_pct}%</div>
                </div>
                <div>
                    <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 500;">Face Scanner Match</div>
                    <div style="font-size: 1.1rem; font-weight: 700; color: {colors["text_primary"]}; margin-top: 2px;">{acc_pct}%</div>
                </div>
            </div>
        </div>
    </div>
    """
    st.markdown(profile_html, unsafe_allow_html=True)
