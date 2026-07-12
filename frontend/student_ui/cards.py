"""Visual cards for Presence Student portal, designed with premium design systems."""

import streamlit as st
import datetime
from frontend.student_ui.theme import get_theme_colors


def render_nav(student_name, has_notifications=True):
    """Render a premium glassmorphic top navigation bar."""
    colors = get_theme_colors()
    
    avatar_color = colors["primary"]
    bg_avatar = colors["border"]
    
    badge_html = f'<span style="position: absolute; top: 12px; right: 12px; width: 8px; height: 8px; background: {colors["danger"]}; border-radius: 50%;"></span>' if has_notifications else ''
    
    nav_html = f"""
    <div class="ps-nav ps-glass">
        <div class="ps-nav-logo">
            <span style="font-size: 1.5rem;">🌌</span> Presence Student
        </div>
        <div class="ps-nav-actions">
            <div style="position: relative; cursor: pointer; padding: 8px;">
                <span style="font-size: 1.25rem;">🔔</span>
                {badge_html}
            </div>
            <div style="display: flex; align-items: center; gap: 8px;">
                <div style="width: 32px; height: 32px; border-radius: 50%; background: {colors["primary"]}; color: white; display: flex; align-items: center; justify-content: center; font-weight: 600; font-size: 0.85rem; border: 2px solid {colors["border"]};">
                    {student_name[0].upper() if student_name else 'S'}
                </div>
                <span style="font-weight: 500; font-size: 0.9rem; color: {colors["text_primary"]};">{student_name}</span>
            </div>
        </div>
    </div>
    """
    st.markdown(nav_html, unsafe_allow_html=True)


def get_dynamic_greeting():
    """Determine dynamic greeting based on system hour."""
    now = datetime.datetime.now()
    hour = now.hour
    if hour < 12:
        return "Good Morning"
    elif hour < 17:
        return "Good Afternoon"
    elif hour < 21:
        return "Good Evening"
    else:
        return "Good Night"


def render_hero_card(next_lecture_name="Machine Learning", next_lecture_time="09:00 AM", today_schedule_summary="4 Lectures Scheduled"):
    """Render a premium hero banner showing schedule, date, and live countdown timer."""
    colors = get_theme_colors()
    greeting = get_dynamic_greeting()
    
    # Live JS Countdown
    # Machine Learning is at 9:00 AM. Let's calculate the target timestamp in JS.
    # For a robust demo, we can set target to today at 9:00 AM or 11:00 AM or next hour.
    now = datetime.datetime.now()
    target_hour = 9
    target_minute = 0
    if next_lecture_time == "11:00 AM":
        target_hour = 11
    elif next_lecture_time == "02:00 PM":
        target_hour = 14
    elif next_lecture_time == "04:00 PM":
        target_hour = 16
        
    js_target = now.replace(hour=target_hour, minute=target_minute, second=0, microsecond=0)
    # If the target has already passed today, set to tomorrow
    if js_target < now:
        js_target += datetime.timedelta(days=1)
        
    epoch_ms = int(js_target.timestamp() * 1000)
    
    date_str = now.strftime("%A, %B %d, %Y")
    
    hero_html = f"""
    <div class="ps-card anim-fade-in" style="background: linear-gradient(135deg, {colors["primary"]} 0%, {colors["secondary"]} 100%); border: none; color: white; padding: 32px; position: relative; overflow: hidden; margin-top: 16px;">
        <!-- Glowing background blob -->
        <div style="position: absolute; top: -50px; right: -50px; width: 180px; height: 180px; background: radial-gradient(circle, rgba(6,182,212,0.3) 0%, transparent 70%); border-radius: 50%;"></div>
        
        <div style="position: relative; z-index: 2;">
            <div style="opacity: 0.85; font-size: 0.9rem; font-weight: 500; letter-spacing: 0.05em; text-transform: uppercase;">Presence Student</div>
            <h1 style="color: white !important; margin: 8px 0 24px 0 !important; font-size: 2.25rem !important; font-weight: 700 !important; letter-spacing: -0.02em;">
                Your Intelligent Campus Companion
            </h1>
            
            <div style="display: grid; grid-template-columns: 1fr; gap: 24px; margin-bottom: 8px;">
                <div style="background: rgba(255, 255, 255, 0.1); border-radius: 12px; padding: 16px; border: 1px solid rgba(255, 255, 255, 0.15);">
                    <div style="font-size: 0.8rem; opacity: 0.8; text-transform: uppercase; font-weight: 600; letter-spacing: 0.05em; margin-bottom: 4px;">Next Lecture</div>
                    <div style="font-size: 1.2rem; font-weight: 700; display: flex; align-items: center; gap: 8px; margin-bottom: 6px;">
                        <span>📚</span> {next_lecture_name} <span style="font-size: 0.9rem; opacity: 0.75; font-weight: 400;">at {next_lecture_time}</span>
                    </div>
                    <!-- Countdown timer container -->
                    <div style="font-size: 0.85rem; font-weight: 500; color: #06B6D4;" id="lecture-countdown">
                        Calculating countdown...
                    </div>
                </div>
            </div>
            
            <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid rgba(255, 255, 255, 0.15); padding-top: 16px; margin-top: 16px; font-size: 0.85rem; opacity: 0.9;">
                <div>🗓️ {date_str}</div>
                <div>⚡ {today_schedule_summary}</div>
            </div>
        </div>
    </div>
    
    <script>
    (function() {{
        const targetTime = {epoch_ms};
        function updateTimer() {{
            const now = new Date().getTime();
            const distance = targetTime - now;
            
            if (distance < 0) {{
                document.getElementById("lecture-countdown").innerHTML = "🟢 Lecture in progress / starting now";
                return;
            }}
            
            const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
            const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
            const seconds = Math.floor((distance % (1000 * 60)) / 1000);
            
            let timeString = "⏳ Starts in ";
            if (hours > 0) timeString += hours + "h ";
            timeString += minutes + "m " + seconds + "s";
            
            document.getElementById("lecture-countdown").innerHTML = timeString;
        }}
        updateTimer();
        setInterval(updateTimer, 1000);
    }})();
    </script>
    """
    st.markdown(hero_html, unsafe_allow_html=True)


def render_stats_grid(today_marked=False, semester_pct=92.0, streak_days=21, confidence_pct=98.7, coins_earned=820):
    """Render the quick metrics dashboard grid."""
    colors = get_theme_colors()
    
    today_status_badge = f'<span style="background: {colors["success"]}20; color: {colors["success"]}; padding: 2px 8px; border-radius: 9999px; font-size: 0.75rem; font-weight: 600;">VERIFIED</span>' if today_marked else f'<span style="background: {colors["warning"]}20; color: {colors["warning"]}; padding: 2px 8px; border-radius: 9999px; font-size: 0.75rem; font-weight: 600;">PENDING</span>'
    
    stats_html = f"""
    <div class="ps-stats-grid anim-slide-up">
        <div class="ps-card" style="margin-bottom: 0px; padding: 16px;">
            <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;">Today\'s State</div>
            <div style="font-size: 1.25rem; font-weight: 700; color: {colors["text_primary"]}; margin-bottom: 8px;">
                {"Present" if today_marked else "Absent"}
            </div>
            {today_status_badge}
        </div>
        <div class="ps-card" style="margin-bottom: 0px; padding: 16px;">
            <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;">Streak</div>
            <div style="font-size: 1.25rem; font-weight: 700; color: {colors["text_primary"]}; margin-bottom: 8px;">
                🔥 {streak_days} Days
            </div>
            <span style="font-size: 0.75rem; color: {colors["success"]}; font-weight: 600;">Active Streak</span>
        </div>
        <div class="ps-card" style="margin-bottom: 0px; padding: 16px;">
            <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;">Coins</div>
            <div style="font-size: 1.25rem; font-weight: 700; color: {colors["text_primary"]}; margin-bottom: 8px;">
                🪙 {coins_earned}
            </div>
            <span style="font-size: 0.75rem; color: {colors["accent"]}; font-weight: 600;">Presence Store</span>
        </div>
        <div class="ps-card" style="margin-bottom: 0px; padding: 16px;">
            <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 600; text-transform: uppercase; margin-bottom: 8px;">AI Precision</div>
            <div style="font-size: 1.25rem; font-weight: 700; color: {colors["text_primary"]}; margin-bottom: 8px;">
                🎯 {confidence_pct}%
            </div>
            <span style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 500;">Face Scan Match</span>
        </div>
    </div>
    """
    st.markdown(stats_html, unsafe_allow_html=True)


def render_achievement_badges(badges=None):
    """Render achievement badges in a premium clean card row."""
    if not badges:
        badges = [
            {"icon": "🏆", "title": "Attendance Master", "desc": "Maintain >95% attendance for 30 consecutive days"},
            {"icon": "🔥", "title": "30 Day Streak", "desc": "Attend class for 30 days without any breaks"},
            {"icon": "⏰", "title": "Early Bird", "desc": "Mark presence in the first 5 mins of 10 lectures"},
            {"icon": "📈", "title": "Top Performer", "desc": "Rank in the top 10% attendance of your department"},
        ]
        
    colors = get_theme_colors()
    
    badges_items_html = ""
    for badge in badges:
        badges_items_html += f"""
        <div style="display: flex; gap: 12px; align-items: flex-start; padding: 12px; border-radius: 8px; border: 1px solid {colors["border"]}; background: {colors["background"]};">
            <div style="font-size: 1.5rem; margin-top: 2px;">{badge["icon"]}</div>
            <div>
                <div style="font-size: 0.85rem; font-weight: 600; color: {colors["text_primary"]};">{badge["title"]}</div>
                <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; line-height: 1.2; margin-top: 2px;">{badge["desc"]}</div>
            </div>
        </div>
        """
        
    badges_html = f"""
    <div class="ps-card anim-slide-up">
        <h3 style="margin-top: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]}; margin-bottom: 16px;">🏆 Unlocked Achievements</h3>
        <div style="display: grid; grid-template-columns: 1fr; gap: 12px;">
            {badges_items_html}
        </div>
    </div>
    """
    st.markdown(badges_html, unsafe_allow_html=True)


def render_notifications_center(notifications=None):
    """Render notifications feed with a beautiful glassmorphic outline."""
    if not notifications:
        notifications = [
            {"type": "mark", "title": "Attendance Recorded", "desc": "Machine Learning was verified at 09:02 AM today", "time": "2 hours ago"},
            {"type": "achievement", "title": "Achievement Unlocked: Perfect Week", "desc": "You completed a full week with 100% attendance!", "time": "Yesterday"},
            {"type": "upcoming", "title": "Upcoming Class: Computer Vision", "desc": "Starts at 11:00 AM in Room 402", "time": "In 30 mins"}
        ]
        
    colors = get_theme_colors()
    
    notify_items_html = ""
    for note in notifications:
        icon = "🟢" if note["type"] == "mark" else ("🏆" if note["type"] == "achievement" else "⏰")
        notify_items_html += f"""
        <div style="display: flex; justify-content: space-between; align-items: flex-start; padding: 12px 0; border-bottom: 1px solid {colors["border"]}80;">
            <div style="display: flex; gap: 12px;">
                <span style="font-size: 1.1rem;">{icon}</span>
                <div>
                    <div style="font-weight: 600; font-size: 0.85rem; color: {colors["text_primary"]};">{note["title"]}</div>
                    <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; margin-top: 2px;">{note["desc"]}</div>
                </div>
            </div>
            <div style="font-size: 0.7rem; color: {colors["text_secondary"]}; font-weight: 500; min-width: 70px; text-align: right;">{note["time"]}</div>
        </div>
        """
        
    notify_html = f"""
    <div class="ps-card ps-glass anim-slide-up">
        <h3 style="margin-top: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]}; margin-bottom: 12px; display: flex; align-items: center; gap: 8px;">
            <span>🔔</span> Recent Notifications
        </h3>
        <div style="display: flex; flex-direction: column;">
            {notify_items_html}
        </div>
    </div>
    """
    st.markdown(notify_html, unsafe_allow_html=True)
