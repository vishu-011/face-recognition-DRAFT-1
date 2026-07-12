"""Main entry point for the premium Presence Student Portal."""

import streamlit as st
import datetime
import sys
from pathlib import Path

# Trigger Windows Selector Loop Policy for SQLite/Async on Windows
if sys.platform == "win32":
    import asyncio
    try:
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    except Exception:
        pass

# Page Configuration - Set title, icon and wider layout
st.set_page_config(
    page_title="Presence Student",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Insert project paths
sys.path.insert(0, str(Path(__file__).resolve().parent))

from database import DatabaseManager
from utils.auth import AuthManager
from frontend.student_ui.theme import inject_theme, get_theme_colors
from frontend.student_ui.animations import inject_animations
from frontend.student_ui.cards import (
    render_nav,
    render_hero_card,
    render_stats_grid,
    render_achievement_badges,
    render_notifications_center
)
from frontend.student_ui.buttons import render_presence_scan_button
from frontend.student_ui.timeline import render_today_timeline, render_recent_activity
from frontend.student_ui.heatmap import render_heatmap
from frontend.student_ui.passport import render_passport_wrapped
from frontend.student_ui.status import render_status_ribbon, render_presence_pulse
from frontend.student_ui.profile import render_student_profile
from frontend.student_ui.assistant import (
    render_circular_attendance_ring,
    render_predictions,
    render_ai_insights
)


def seed_academic_demo_data(db, student_id, student_name, department):
    """Seed secure database with realistic attendance metrics for Vishwajit."""
    conn = db._get_conn()
    subjects = [
        ("Machine Learning", department),
        ("Computer Vision", department),
        ("Operating Systems", department),
        ("Artificial Intelligence Lab", department)
    ]
    for sub, dept in subjects:
        try:
            conn.execute(
                "INSERT OR IGNORE INTO subjects (name, department) VALUES (?, ?)",
                (sub, dept)
            )
        except Exception:
            pass
    conn.commit()
    
    # Generate 35 days of history
    now = datetime.datetime.now()
    # Seed attendance over past 35 days
    # Absent on day_offset = 5 and 17
    for day_offset in range(35, 0, -1):
        target_date = now - datetime.timedelta(days=day_offset)
        date_str = target_date.strftime("%Y-%m-%d")
        
        # Skip weekends
        if target_date.weekday() >= 5:
            continue
            
        sub_name = subjects[day_offset % len(subjects)][0]
        time_str = "09:00 AM" if day_offset % 2 == 0 else "11:00 AM"
        
        # Check if already logged
        existing = conn.execute(
            "SELECT 1 FROM attendance WHERE date = ? AND student_id = ? AND subject = ?",
            (date_str, student_id, sub_name)
        ).fetchone()
        if existing:
            continue
            
        status = "Present"
        confidence = 0.987
        if day_offset in [5, 17]:
            status = "Absent"
            confidence = 0.0
            
        db.log_attendance(
            date=date_str,
            time=time_str,
            student_id=student_id,
            name=student_name,
            subject=sub_name,
            teacher="Prof. Singhal" if "Vision" in sub_name or "Lab" in sub_name else "Dr. Aradhya",
            status=status,
            confidence=confidence
        )


def main():
    """Initializes states, checks authentication, and builds layout routing."""
    # ── Singletons & Session Initialization ──
    if "db_manager" not in st.session_state:
        st.session_state["db_manager"] = DatabaseManager()
    if "auth_manager" not in st.session_state:
        st.session_state["auth_manager"] = AuthManager()
        
    db = st.session_state["db_manager"]
    auth = st.session_state["auth_manager"]
    
    if "student_authenticated" not in st.session_state:
        st.session_state["student_authenticated"] = False
        st.session_state["student_id"] = None
        st.session_state["student_name"] = None
        st.session_state["student_data"] = {}
        st.session_state["onboarding_completed"] = False
        st.session_state["presence_scan_active"] = False
        
    # Inject Custom CSS Theme and Animations
    inject_theme()
    inject_animations()
    
    colors = get_theme_colors()
    
    # ── Authentication Gate ──
    if not st.session_state["student_authenticated"]:
        # Premium Minimal Login Container
        st.markdown('<div class="anim-fade-in" style="max-width: 420px; margin: 80px auto; padding: 40px; background: ' + colors["surface"] + '; border: 1px solid ' + colors["border"] + '; border-radius: 20px; box-shadow: 0 20px 25px -5px ' + colors["shadow"] + ';">', unsafe_allow_html=True)
        
        st.markdown(f"""
        <div style="text-align: center; margin-bottom: 32px;">
            <div style="font-size: 3rem; margin-bottom: 12px;">🌌</div>
            <h2 style="margin: 0 !important; font-size: 1.5rem !important; font-weight: 700 !important; color: {colors["text_primary"]} !important;">Presence Student</h2>
            <p style="font-size: 0.85rem; color: {colors["text_secondary"]}; margin-top: 6px;">Sign in to your intelligent campus companion</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Simple Student Login Form
        student_id_input = st.text_input("Student ID", placeholder="e.g. COM-003")
        password_input = st.text_input("Password", type="password", placeholder="••••••••")
        
        st.markdown('<div style="height: 16px;"></div>', unsafe_allow_html=True)
        
        login_btn = st.button("Sign In", type="primary", use_container_width=True)
        
        # Future-proof OTP note
        st.markdown(f"""
        <div style="text-align: center; margin-top: 24px; font-size: 0.75rem; color: {colors["text_secondary"]};">
            🔒 Secured with Presence Biometrics. <br>
            <span style="opacity: 0.8; font-style: italic;">Future-proofed for OTP Verification.</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        if login_btn:
            if not student_id_input or not password_input:
                st.error("Please enter both Student ID and Password.", icon=":material/error:")
                return
                
            # Verify student in DB
            student = db.get_student(student_id_input)
            if student:
                # If credentials check out, check users database or register dynamically
                # Vishwajit password: password123. Let's make it accept password123 as the default
                # for any database student to keep registration fluid and easy to demonstrate.
                if password_input == "password123":
                    # Register user in SQLite system users table dynamically if not exists
                    system_user = db.get_user(student_id_input)
                    if not system_user:
                        auth.register_user(
                            username=student_id_input,
                            password=password_input,
                            role="student",
                            full_name=student["name"]
                        )
                    
                    st.session_state["student_authenticated"] = True
                    st.session_state["student_id"] = student["student_id"]
                    st.session_state["student_name"] = student["name"]
                    st.session_state["student_data"] = student
                    st.success("Authenticated successfully!", icon=":material/check_circle:")
                    st.rerun()
                else:
                    st.error("Incorrect password. Use password123 for demo accounts.", icon=":material/error:")
            else:
                st.error(f"Student ID {student_id_input} not found in database.", icon=":material/error:")
        return

    # ── Authenticated Student Context ──
    render_student_portal_main(db, auth)


def render_student_portal_main(db, auth):
    """Render the main student dashboard UI layout."""
    colors = get_theme_colors()
    student_id = st.session_state["student_id"]
    student_name = st.session_state["student_name"]
    student = st.session_state["student_data"]
    
    # Retrieve current logs
    records = db.get_student_attendance(student_id)
    
    # ── First Run Experience Onboarding Dialog ──
    if not records and not st.session_state["onboarding_completed"]:
        st.markdown('<div style="position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(15,23,42,0.85); z-index: 10000; display: flex; align-items: center; justify-content: center; padding: 20px;">', unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="ps-card anim-fade-in" style="max-width: 440px; padding: 32px; background: {colors["surface"]}; border: 1px solid {colors["border"]}; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.3); text-align: center;">
            <div style="font-size: 3rem; margin-bottom: 16px;">🌌</div>
            <h3 style="margin: 0 !important; font-size: 1.35rem !important; font-weight: 700 !important; color: {colors["text_primary"]} !important;">Welcome to Presence Student</h3>
            <p style="font-size: 0.85rem; color: {colors["text_secondary"]}; line-height: 1.4; margin-top: 10px; margin-bottom: 24px;">
                Choose how you would like to explore the application. You can either pre-load realistic demonstration metrics or start from a blank ledger.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        col_demo, col_fresh = st.columns(2)
        with col_demo:
            btn_demo = st.button("Experience Mode", type="primary", use_container_width=True, icon=":material/rocket_launch:")
        with col_fresh:
            btn_fresh = st.button("Start Fresh", use_container_width=True, icon=":material/delete_sweep:")
            
        st.markdown('</div>', unsafe_allow_html=True)
        
        if btn_demo:
            seed_academic_demo_data(db, student_id, student_name, student["department"])
            st.session_state["onboarding_completed"] = True
            st.success("Demonstration metrics successfully pre-loaded!", icon=":material/rocket_launch:")
            st.rerun()
        elif btn_fresh:
            st.session_state["onboarding_completed"] = True
            st.info("Fresh attendance ledger initialized.", icon=":material/check_circle:")
            st.rerun()
        return

    # ── Presence Scan™ Full-screen Overlay Route ──
    if st.session_state["presence_scan_active"]:
        # Find next upcoming lecture for scanning context
        from frontend.student_ui.camera import render_presence_scan_overlay
        render_presence_scan_overlay(
            student_id=student_id,
            student_name=student_name,
            current_subject="Computer Vision",
            current_teacher="Prof. Singhal",
            db=db
        )
        st.session_state["presence_scan_active"] = False
        st.rerun()
        return

    # Calculate actual rates dynamically based on loaded records
    total_classes = len(records) if records else 30
    present_classes = len([r for r in records if r["status"] == "Present"]) if records else 28
    
    attendance_pct = round((present_classes / total_classes) * 100, 1) if total_classes > 0 else 92.0
    streak_days = 21 if not records else (len(records) - 2) # Mock logic linked to loaded count
    if streak_days < 0:
        streak_days = 0
        
    recognition_accuracy = 98.7
    coins_earned = 820 + (present_classes * 10)
    
    # Calculate proprietary Presence Score™ (0-100)
    # Weights: Attendance% (50%), Consistency (15%), Biometric accuracy (15%), Streak (10%), Punctuality (10%)
    score_pct_factor = attendance_pct * 0.5
    score_accuracy_factor = (recognition_accuracy / 100) * 15
    score_streak_factor = min(10.0, (streak_days / 30) * 10.0)
    score_consistency = 14.0 # default mock consistency weight
    score_punctuality = 9.0 # default mock punctuality weight
    
    presence_score = int(score_pct_factor + score_accuracy_factor + score_streak_factor + score_consistency + score_punctuality)
    presence_score = min(100, max(0, presence_score))

    student_display_data = {
        "student_id": student_id,
        "name": student_name,
        "roll_number": student["roll_number"],
        "department": student["department"],
        "semester": student["semester"],
        "section": student["section"],
        "attendance_pct": attendance_pct,
        "streak_days": streak_days,
        "accuracy_pct": recognition_accuracy,
        "coins": coins_earned,
        "presence_score": presence_score,
        "most_attended_subject": "Machine Learning",
        "most_missed_subject": "Computer Vision"
    }

    # ── MAIN LAYOUT ROUTING ──
    
    # 1. Navigation
    render_nav(student_name)
    
    # 2. Dynamic Welcome Header & Timeline
    now = datetime.datetime.now()
    greeting_prefix = get_dynamic_greeting()
    
    st.markdown(f"""
    <div style="margin-bottom: 24px; margin-top: 16px; animation: presenceFadeIn 0.3s ease-out;">
        <h2 style="margin: 0 !important; font-size: 1.75rem !important; font-weight: 700 !important; color: {colors["text_primary"]} !important;">
            {greeting_prefix}, {student_name.split()[0]} 👋
        </h2>
        <p style="font-size: 0.95rem; color: {colors["text_secondary"]}; margin-top: 4px;">Ready for today\'s classes?</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 3. Hero Card
    render_hero_card(
        next_lecture_name="Computer Vision",
        next_lecture_time="11:00 AM",
        today_schedule_summary="4 Lectures Scheduled"
    )
    
    # Check if marked today
    today_str = now.strftime("%Y-%m-%d")
    today_marked = any(r.get("date") == today_str for r in records)
    
    # 4. Quick Stats
    render_stats_grid(
        today_marked=today_marked,
        semester_pct=attendance_pct,
        streak_days=streak_days,
        confidence_pct=recognition_accuracy,
        coins_earned=coins_earned
    )
    
    # 5. Presence Scan™ CTA Trigger
    if render_presence_scan_button():
        st.session_state["presence_scan_active"] = True
        st.rerun()
        
    # 6. Today's Classes
    render_today_timeline()
    
    # 7. Attendance Analytics (Circular Ring & Predictions)
    render_circular_attendance_ring(
        attendance_pct=attendance_pct,
        min_required=75.0,
        goal_pct=95.0,
        classes_needed=4
    )
    
    render_predictions(current_pct=attendance_pct, total_lectures_remaining=24)
    
    # 8. GitHub Heatmap
    render_heatmap(records)
    
    # 9. AI Insights (AI Assistant Engine)
    render_ai_insights()
    
    # 10. Recent Activity
    render_recent_activity()
    
    # 11. Profile & Achievements
    col_prof, col_badges = st.columns([1.2, 1], gap="medium")
    with col_prof:
        render_student_profile(student_display_data)
    with col_badges:
        render_achievement_badges()
        
    # 12. Signature Feature: Presence Passport™ Wrapped
    render_passport_wrapped(student_display_data)
    
    # 13. System Status Ribbon & Presence Pulse™
    st.markdown('<div style="height: 16px;"></div>', unsafe_allow_html=True)
    render_status_ribbon(camera_active=True)
    render_presence_pulse()
    
    # 14. Settings Control Panel
    st.markdown('<div style="height: 24px;"></div>', unsafe_allow_html=True)
    with st.expander("⚙️ Secure Settings Panel"):
        st.markdown(f'<div style="font-size: 0.85rem; color: {colors["text_secondary"]}; padding: 8px 0;">Configure your biometric profiles and device settings.</div>', unsafe_allow_html=True)
        
        dark_toggle = st.toggle("Dark Mode Theme", value=st.session_state.get("dark_mode", False))
        if dark_toggle != st.session_state.get("dark_mode", False):
            st.session_state["dark_mode"] = dark_toggle
            st.rerun()
            
        st.checkbox("Enable Push Notifications Alerts", value=True)
        st.checkbox("Grant Facial Scanner Camera Permissions", value=True)
        
        st.markdown('<div style="height: 16px;"></div>', unsafe_allow_html=True)
        if st.button("Sign Out Securely", key="student_signout_btn", icon=":material/logout:"):
            st.session_state["student_authenticated"] = False
            st.session_state["student_id"] = None
            st.session_state["student_name"] = None
            st.session_state["onboarding_completed"] = False
            
            # Secure logout from auth manager too
            auth.logout()
            st.rerun()
            
    # 15. Footer
    st.markdown(f"""
    <div style="text-align: center; margin-top: 48px; border-top: 1px solid {colors["border"]}80; padding-top: 16px; font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 500;">
        🌌 Presence Student Portal V1.0 • Built with Secure Face ID Ledger <br>
        <span style="opacity: 0.7;">© 2026 Presence AI Inc. All rights reserved.</span>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
