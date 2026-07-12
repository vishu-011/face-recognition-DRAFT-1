"""AI Assistant insights, predictions, and goal tracking components."""

import streamlit as st
import math
from frontend.student_ui.theme import get_theme_colors


def render_circular_attendance_ring(attendance_pct=92.0, min_required=75.0, goal_pct=95.0, classes_needed=4):
    """
    Render a circular progress indicators and threshold bounds
    including goal tracking status.
    """
    colors = get_theme_colors()
    
    # SVG circle mathematical specifications
    radius = 50
    circumference = 2 * math.pi * radius
    stroke_offset = circumference - (attendance_pct / 100) * circumference
    goal_offset = circumference - (goal_pct / 100) * circumference
    min_offset = circumference - (min_required / 100) * circumference
    
    # Ring color determination
    if attendance_pct >= min_required:
        ring_color = colors["success"]
        status_zone = "Safe Zone"
        zone_color = colors["success"]
    else:
        ring_color = colors["danger"]
        status_zone = "Danger Zone"
        zone_color = colors["danger"]
        
    ring_html = f"""
    <div class="ps-card anim-slide-up" style="display: flex; gap: 24px; align-items: center; justify-content: center; flex-wrap: wrap;">
        <!-- Circular Ring SVG -->
        <div style="position: relative; width: 140px; height: 140px; display: flex; align-items: center; justify-content: center;">
            <svg style="transform: rotate(-90deg); width: 130px; height: 130px;">
                <!-- Gray background track -->
                <circle cx="65" cy="65" r="{radius}" stroke="{colors["border"]}" stroke-width="8" fill="transparent" />
                <!-- Threshold min required marker dot -->
                <circle cx="65" cy="65" r="{radius}" stroke="{colors["warning"]}40" stroke-width="8" fill="transparent" 
                        stroke-dasharray="{circumference}" stroke-dashoffset="{min_offset}" style="stroke-dasharray: 2, 20;" />
                <!-- Attendance rate progress fill -->
                <circle cx="65" cy="65" r="{radius}" stroke="{ring_color}" stroke-width="10" fill="transparent" 
                        stroke-dasharray="{circumference}" stroke-dashoffset="{stroke_offset}" stroke-linecap="round" style="transition: stroke-dashoffset 0.4s ease;" />
            </svg>
            <div style="position: absolute; display: flex; flex-direction: column; align-items: center; justify-content: center;">
                <span style="font-size: 1.6rem; font-weight: 800; color: {colors["text_primary"]};">{attendance_pct}%</span>
                <span style="font-size: 0.7rem; color: {colors["text_secondary"]}; font-weight: 500; text-transform: uppercase;">Attendance</span>
            </div>
        </div>
        
        <!-- Stats details -->
        <div style="flex: 1; min-width: 200px; display: flex; flex-direction: column; gap: 8px;">
            <h4 style="margin: 0; font-size: 1rem; font-weight: 700; color: {colors["text_primary"]};">Semester Progress</h4>
            
            <div style="display: flex; justify-content: space-between; font-size: 0.8rem; border-bottom: 1px solid {colors["border"]}50; padding-bottom: 6px;">
                <span style="color: {colors["text_secondary"]}; font-weight: 500;">Minimum Required</span>
                <span style="font-weight: 700; color: {colors["text_primary"]};">{min_required}%</span>
            </div>
            
            <div style="display: flex; justify-content: space-between; font-size: 0.8rem; border-bottom: 1px solid {colors["border"]}50; padding-bottom: 6px;">
                <span style="color: {colors["text_secondary"]}; font-weight: 500;">Status Zone</span>
                <span style="font-weight: 700; color: {zone_color};">{status_zone}</span>
            </div>
            
            <div style="display: flex; justify-content: space-between; font-size: 0.8rem; padding-bottom: 6px;">
                <span style="color: {colors["text_secondary"]}; font-weight: 500;">Goal Tracker</span>
                <span style="font-weight: 700; color: {colors["primary"]};">Target {goal_pct}%</span>
            </div>
            
            <div style="background: {colors["primary"]}10; border-radius: 6px; padding: 8px; border-left: 3px solid {colors["primary"]}; font-size: 0.75rem; font-weight: 600; color: {colors["primary"]};">
                🎯 Goal Tracker: Need {classes_needed} more classes to reach {goal_pct}%.
            </div>
        </div>
    </div>
    """
    st.markdown(ring_html, unsafe_allow_html=True)


def render_predictions(current_pct=92.0, total_lectures_remaining=24):
    """
    Render attendance predictions dynamically under different hypothetical scenarios:
    1. Perfect attendance of remaining classes.
    2. Misses 5 classes.
    """
    colors = get_theme_colors()
    
    # Calculate projected values dynamically
    # Assuming student has attended 46 classes out of 50 total so far
    # Present = 46, Total = 50. Rate = 92%
    # Perfect scenario: (46 + remaining) / (50 + remaining)
    projected_perfect = round(((46 + total_lectures_remaining) / (50 + total_lectures_remaining)) * 100, 1)
    # Miss 5 scenario: (46 + remaining - 5) / (50 + remaining)
    projected_miss = round(((46 + total_lectures_remaining - 5) / (50 + total_lectures_remaining)) * 100, 1)
    
    pred_html = f"""
    <div class="ps-card anim-slide-up">
        <h3 style="margin-top: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]}; margin-bottom: 16px; display: flex; align-items: center; gap: 8px;">
            <span>🔮</span> Attendance Predictions
        </h3>
        
        <p style="font-size: 0.85rem; color: {colors["text_secondary"]}; line-height: 1.4; margin-bottom: 20px;">
            Predictive modeling of your attendance trajectory for the remaining {total_lectures_remaining} lectures of the semester.
        </p>
        
        <div style="display: flex; flex-direction: column; gap: 16px;">
            <!-- Current Rate -->
            <div>
                <div style="display: flex; justify-content: space-between; font-size: 0.8rem; font-weight: 500; color: {colors["text_secondary"]}; margin-bottom: 6px;">
                    <span>Current Rate</span>
                    <span style="font-weight: 700; color: {colors["text_primary"]};">{current_pct}%</span>
                </div>
                <div style="width: 100%; height: 6px; background: {colors["border"]}; border-radius: 3px;">
                    <div style="width: {current_pct}%; height: 6px; background: {colors["primary"]}; border-radius: 3px;"></div>
                </div>
            </div>
            
            <!-- Best Case Projected -->
            <div>
                <div style="display: flex; justify-content: space-between; font-size: 0.8rem; font-weight: 500; color: {colors["text_secondary"]}; margin-bottom: 6px;">
                    <span>🚀 Attend every remaining lecture</span>
                    <span style="font-weight: 700; color: {colors["success"]};">Projected {projected_perfect}%</span>
                </div>
                <div style="width: 100%; height: 6px; background: {colors["border"]}; border-radius: 3px;">
                    <div style="width: {projected_perfect}%; height: 6px; background: {colors["success"]}; border-radius: 3px;"></div>
                </div>
            </div>
            
            <!-- Worst Case Projected -->
            <div>
                <div style="display: flex; justify-content: space-between; font-size: 0.8rem; font-weight: 500; color: {colors["text_secondary"]}; margin-bottom: 6px;">
                    <span>⚠️ Miss next five lectures</span>
                    <span style="font-weight: 700; color: {colors["danger"]};">Projected {projected_miss}%</span>
                </div>
                <div style="width: 100%; height: 6px; background: {colors["border"]}; border-radius: 3px;">
                    <div style="width: {projected_miss}%; height: 6px; background: {colors["danger"]}; border-radius: 3px;"></div>
                </div>
            </div>
        </div>
    </div>
    """
    st.markdown(pred_html, unsafe_allow_html=True)


def render_ai_insights(insights=None):
    """
    Render Notion-style smart dynamic attendance metrics suggestions
    produced by the Presence AI assistant.
    """
    if not insights:
        insights = [
            {"icon": "📈", "title": "Consistency Boost", "desc": "Your attendance consistency has improved by 6% this month."},
            {"icon": "⚡", "title": "Strongest Attendance Day", "desc": "Tuesday remains your strongest attendance day this semester."},
            {"icon": "🎯", "title": "Goal Completion Track", "desc": "Only three more lectures are required to safely lock in above 95%."},
            {"icon": "🎓", "title": "Subject Spotlight", "desc": "You have maintained a flawless 100% record in Machine Learning so far!"}
        ]
        
    colors = get_theme_colors()
    
    insights_list_html = ""
    for ins in insights:
        insights_list_html += f"""
        <div style="display: flex; gap: 12px; align-items: flex-start; padding: 12px 0; border-bottom: 1px solid {colors["border"]}60;">
            <div style="font-size: 1.25rem; margin-top: 1px;">{ins["icon"]}</div>
            <div>
                <div style="font-weight: 600; font-size: 0.85rem; color: {colors["text_primary"]};">{ins["title"]}</div>
                <div style="font-size: 0.75rem; color: {colors["text_secondary"]}; line-height: 1.3; margin-top: 2px;">{ins["desc"]}</div>
            </div>
        </div>
        """
        
    insights_html = f"""
    <div class="ps-card anim-slide-up" style="background: {colors["surface"]};">
        <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 16px;">
            <div style="width: 32px; height: 32px; border-radius: 8px; background: {colors["primary"]}15; display: flex; align-items: center; justify-content: center; font-size: 1.1rem;">🧠</div>
            <h3 style="margin: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]};">Presence AI Assistant</h3>
        </div>
        <div style="display: flex; flex-direction: column;">
            {insights_list_html}
        </div>
    </div>
    """
    st.markdown(insights_html, unsafe_allow_html=True)
