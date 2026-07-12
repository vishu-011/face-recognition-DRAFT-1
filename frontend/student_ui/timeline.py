"""Timeline components for schedule and activity feeds."""

import streamlit as st
import datetime
from frontend.student_ui.theme import get_theme_colors


def render_today_timeline(classes=None):
    """
    Render a Linear-style timeline of today's classes.
    Each class card shows Subject, Faculty, Room, Time, and Status.
    """
    if not classes:
        classes = [
            {"subject": "Machine Learning", "faculty": "Dr. Aradhya", "room": "Lab 3 (3rd Floor)", "time": "09:00 AM", "status": "Completed"},
            {"subject": "Computer Vision", "faculty": "Prof. Singhal", "room": "Room 402", "time": "11:00 AM", "status": "Current"},
            {"subject": "Operating Systems", "faculty": "Dr. Verma", "room": "Room 201", "time": "02:00 PM", "status": "Upcoming"},
            {"subject": "Artificial Intelligence Lab", "faculty": "Dr. Aradhya", "room": "Lab 1 (Ground Floor)", "time": "04:00 PM", "status": "Upcoming"}
        ]
        
    colors = get_theme_colors()
    
    # Generate items html
    timeline_items_html = ""
    for idx, cls in enumerate(classes):
        # Choose status styling
        status = cls["status"]
        if status == "Completed":
            badge_style = f'background: {colors["success"]}15; color: {colors["success"]}; border: 1px solid {colors["success"]}30;'
            indicator_color = colors["success"]
        elif status == "Current":
            badge_style = f'background: {colors["primary"]}15; color: {colors["primary"]}; border: 1px solid {colors["primary"]}30;'
            indicator_color = colors["primary"]
        else: # Upcoming
            badge_style = f'background: {colors["border"]}; color: {colors["text_secondary"]}; border: 1px solid {colors["border"]};'
            indicator_color = colors["text_secondary"]
            
        line_html = ""
        if idx < len(classes) - 1:
            line_html = f'<div style="position: absolute; left: 15px; top: 32px; bottom: -32px; width: 2px; background: {colors["border"]};"></div>'
            
        # Pulsing effect for current class
        pulse_ring_html = ""
        if status == "Current":
            pulse_ring_html = f'<div style="position: absolute; left: 7px; top: 12px; width: 18px; height: 18px; border-radius: 50%; background: {colors["primary"]}30; animation: pulseRing 1.5s infinite ease-in-out;"></div>'
            
        timeline_items_html += f"""
        <div style="position: relative; padding-left: 48px; margin-bottom: 24px;">
            {line_html}
            {pulse_ring_html}
            <!-- Timeline Node Indicator -->
            <div style="position: absolute; left: 11px; top: 16px; width: 10px; height: 10px; border-radius: 50%; background: {indicator_color}; border: 2px solid {colors["surface"]}; z-index: 2;"></div>
            
            <!-- Class Card -->
            <div style="background: {colors["background"]}; border: 1px solid {colors["border"]}; border-radius: 12px; padding: 16px; display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; font-weight: 600;">{cls["time"]}</div>
                    <div style="font-size: 1rem; font-weight: 700; color: {colors["text_primary"]}; margin: 2px 0 6px 0;">{cls["subject"]}</div>
                    <div style="font-size: 0.8rem; color: {colors["text_secondary"]}; display: flex; gap: 12px;">
                        <span>👨‍🏫 {cls["faculty"]}</span>
                        <span>📍 {cls["room"]}</span>
                    </div>
                </div>
                <div>
                    <span style="font-size: 0.75rem; font-weight: 600; padding: 4px 10px; border-radius: 12px; {badge_style}">
                        {status.upper()}
                    </span>
                </div>
            </div>
        </div>
        """
        
    timeline_html = f"""
    <div class="ps-card anim-slide-up">
        <h3 style="margin-top: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]}; margin-bottom: 20px; display: flex; align-items: center; gap: 8px;">
            <span>🗓️</span> Today's Lectures
        </h3>
        <div style="position: relative; display: flex; flex-direction: column;">
            {timeline_items_html}
        </div>
    </div>
    """
    st.markdown(timeline_html, unsafe_allow_html=True)


def render_recent_activity(activities=None):
    """
    Render a timeline of recent logs and occurrences.
    Includes attendance, achievements, scan completed, passport generation.
    """
    if not activities:
        activities = [
            {"title": "Presence Scan™ Completed", "desc": "Verified Machine Learning class successfully", "time": "Today, 09:02 AM", "icon": "🌌"},
            {"title": "Achievement Unlocked: Perfect Week", "desc": "Congratulations on completing 5 perfect days", "time": "Yesterday, 04:30 PM", "icon": "🏆"},
            {"title": "Attendance Passport™ Generated", "desc": "Downloaded semester report as PDF", "time": "July 11, 02:15 PM", "icon": "🎫"},
            {"title": "Upcoming Class Alert", "desc": "Reminder: Operating Systems starting in 15 mins", "time": "July 10, 01:45 PM", "icon": "⏰"},
        ]
        
    colors = get_theme_colors()
    
    activity_items_html = ""
    for idx, act in enumerate(activities):
        line_html = ""
        if idx < len(activities) - 1:
            line_html = f'<div style="position: absolute; left: 16px; top: 32px; bottom: -32px; width: 2px; background: {colors["border"]};"></div>'
            
        activity_items_html += f"""
        <div style="position: relative; padding-left: 48px; margin-bottom: 24px; min-height: 48px;">
            {line_html}
            <!-- Activity Circle -->
            <div style="position: absolute; left: 0px; top: 0px; width: 34px; height: 34px; border-radius: 50%; background: {colors["background"]}; border: 1px solid {colors["border"]}; display: flex; align-items: center; justify-content: center; font-size: 1.1rem; z-index: 2;">
                {act["icon"]}
            </div>
            <div>
                <div style="font-size: 0.85rem; font-weight: 600; color: {colors["text_primary"]};">{act["title"]}</div>
                <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; margin-top: 2px;">{act["desc"]}</div>
                <div style="font-size: 0.7rem; color: {colors["text_secondary"]}; font-weight: 500; margin-top: 4px; display: inline-block;">⏰ {act["time"]}</div>
            </div>
        </div>
        """
        
    activities_html = f"""
    <div class="ps-card anim-slide-up">
        <h3 style="margin-top: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]}; margin-bottom: 20px; display: flex; align-items: center; gap: 8px;">
            <span>⏱️</span> Recent Activity Timeline
        </h3>
        <div style="position: relative; display: flex; flex-direction: column;">
            {activity_items_html}
        </div>
    </div>
    """
    st.markdown(activities_html, unsafe_allow_html=True)
