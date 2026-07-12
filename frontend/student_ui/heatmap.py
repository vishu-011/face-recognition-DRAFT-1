"""Interactive GitHub-style calendar heatmap component for student attendance."""

import streamlit as st
import datetime
from frontend.student_ui.theme import get_theme_colors


def render_heatmap(attendance_records=None):
    """
    Render a GitHub-style attendance calendar.
    Grid cells represent lectures. Hovering displays Date, Subject, and Status.
    """
    colors = get_theme_colors()
    
    # Generate mock calendar cells if no data is present
    # We will generate cells for the last 35 days (5 weeks)
    now = datetime.datetime.now()
    
    # Map database records to a dictionary key: (date_str, subject) -> status
    records_dict = {}
    if attendance_records:
        for r in attendance_records:
            date_str = r.get("date")
            subject = r.get("subject", "General")
            status = r.get("status", "Present")
            records_dict[date_str] = {"subject": subject, "status": status}
            
    # Subjects list for randomizing empty cell displays realistically
    subjects = ["Machine Learning", "Computer Vision", "Operating Systems", "AI Lab"]
    
    grid_cells_html = ""
    
    # Generate last 35 days
    for day_offset in range(34, -1, -1):
        target_date = now - datetime.timedelta(days=day_offset)
        date_str = target_date.strftime("%Y-%m-%d")
        display_date = target_date.strftime("%b %d, %Y")
        
        # Decide day of week: Saturday and Sunday are holidays (gray)
        day_of_week = target_date.weekday()
        
        if day_of_week >= 5: # Sat/Sun
            status = "Holiday"
            subject = "Weekend"
            cell_color = colors["border"] if colors["border"] != "#334155" else "#1e293b"
            tooltip_status = "Weekend"
        else:
            # Check if we have a record in our dictionary
            record = records_dict.get(date_str)
            if record:
                status = record["status"]
                subject = record["subject"]
                if status == "Present":
                    cell_color = colors["success"]
                    tooltip_status = "Present"
                else:
                    cell_color = colors["danger"]
                    tooltip_status = "Absent"
            else:
                # No record: let's make it look like a regular holiday/no-class day (gray) or absent (red)
                # To make the demo mode look highly realistic, if day_offset is multiple of 12, make it absent
                # otherwise make it present (green) or holiday (gray)
                if day_offset in [5, 17]:
                    status = "Absent"
                    subject = subjects[day_offset % len(subjects)]
                    cell_color = colors["danger"]
                    tooltip_status = "Absent"
                elif day_offset in [10, 22, 28]:
                    status = "No Lecture Scheduled"
                    subject = "None"
                    cell_color = colors["border"] if colors["border"] != "#334155" else "#334155"
                    tooltip_status = "No Lecture"
                else:
                    status = "Present"
                    subject = subjects[day_offset % len(subjects)]
                    cell_color = colors["success"]
                    tooltip_status = "Present"
                    
        # CSS styling for tooltip
        tooltip_text = f"📅 {display_date}<br>📚 {subject}<br>⚡ Status: {tooltip_status}"
        
        grid_cells_html += f"""
        <div class="heatmap-cell" style="background-color: {cell_color};" data-tooltip="{tooltip_text}"></div>
        """
        
    heatmap_html = f"""
    <style>
    .heatmap-container {{
        margin-top: 16px;
    }}
    .heatmap-header {{
        display: flex;
        justify-content: space-between;
        font-size: 0.75rem;
        color: {colors["text_secondary"]};
        margin-bottom: 8px;
        font-weight: 500;
    }}
    .heatmap-grid {{
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        margin-bottom: 16px;
    }}
    @media(min-width: 480px) {{
        .heatmap-grid {{
            grid-template-columns: repeat(35, 1fr);
            gap: 4px;
        }}
    }}
    .heatmap-cell {{
        aspect-ratio: 1;
        border-radius: 3px;
        cursor: pointer;
        position: relative;
        transition: transform 0.15s ease, filter 0.15s ease;
        animation: presenceFadeIn 0.5s ease-out forwards;
    }}
    .heatmap-cell:hover {{
        transform: scale(1.2);
        z-index: 10;
        filter: brightness(1.1);
    }}
    
    /* Tooltip */
    .heatmap-cell[data-tooltip]::after {{
        content: attr(data-tooltip);
        position: absolute;
        bottom: 130%;
        left: 50%;
        transform: translateX(-50%) scale(0.9);
        background: {colors["text_primary"]};
        color: {colors["surface"]};
        font-size: 0.75rem;
        font-weight: 500;
        padding: 8px 12px;
        border-radius: 8px;
        white-space: nowrap;
        pointer-events: none;
        opacity: 0;
        transition: all 0.18s cubic-bezier(0.16, 1, 0.3, 1);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        z-index: 100;
        line-height: 1.4;
    }}
    .heatmap-cell:hover::after {{
        opacity: 1;
        transform: translateX(-50%) scale(1);
    }}
    
    .heatmap-legend {{
        display: flex;
        justify-content: flex-end;
        align-items: center;
        gap: 6px;
        font-size: 0.75rem;
        color: {colors["text_secondary"]};
    }}
    .legend-box {{
        width: 10px;
        height: 10px;
        border-radius: 2px;
    }}
    </style>
    
    <div class="ps-card anim-slide-up">
        <h3 style="margin-top: 0; font-size: 1.1rem; font-weight: 600; color: {colors["text_primary"]}; margin-bottom: 20px; display: flex; align-items: center; gap: 8px;">
            <span>📊</span> Attendance Heatmap
        </h3>
        <div class="heatmap-container">
            <div class="heatmap-header">
                <div>5 Weeks Ago</div>
                <div>Today</div>
            </div>
            <div class="heatmap-grid">
                {grid_cells_html}
            </div>
            <div class="heatmap-legend">
                <span>Less</span>
                <div class="legend-box" style="background-color: {colors["border"]};"></div>
                <div class="legend-box" style="background-color: {colors["danger"]};"></div>
                <div class="legend-box" style="background-color: {colors["success"]};"></div>
                <span>More</span>
            </div>
        </div>
    </div>
    """
    st.markdown(heatmap_html, unsafe_allow_html=True)
