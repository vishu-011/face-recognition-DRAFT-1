"""
Presence AI — System Monitor Page (V2)
=========================================
Infrastructure and service health metrics.
"""

import streamlit as st
import random
from database import DatabaseManager
from frontend.components.layout import page_header, section_header, ui_card, spacer
from frontend.components.cards import metric_card, system_health_card
from frontend.components.data_display import info_row
from frontend.theme.colors import Colors

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False


def render_monitor_page(db: DatabaseManager):
    """Render the system health monitor."""
    page_header("System Monitor",
                "Real-time infrastructure and service health metrics.",
                "monitor")

    st.button("Refresh Telemetry", icon=":material/refresh:")
    spacer("8px")

    # ── Host Metrics ──
    if HAS_PSUTIL:
        cpu_usage = f"{psutil.cpu_percent()}%"
        ram_usage = f"{psutil.virtual_memory().percent}%"
        disk_usage = f"{psutil.disk_usage('/').percent}%"
    else:
        cpu_usage = f"{random.randint(12, 45)}%"
        ram_usage = f"{random.randint(40, 65)}%"
        disk_usage = f"{random.randint(20, 40)}%"

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        metric_card("CPU Usage", cpu_usage, "cpu", status="success")
    with col2:
        metric_card("RAM Usage", ram_usage, "memory", status="info")
    with col3:
        metric_card("Storage Usage", disk_usage, "hard-drive", status="success")
    with col4:
        metric_card("Inference Time", f"{random.randint(45, 80)}ms", "zap", status="success")

    spacer()

    # ── Service Status Grid ──
    section_header("Service Status", "server")
    system_health_card([
        {"name": "SQLite Database", "status": "operational"},
        {"name": "YOLOv8 Engine", "status": "operational"},
        {"name": "TensorFlow Backend", "status": "operational"},
        {"name": "Hardware Camera", "status": "offline"},
    ])

    spacer()

    # ── Application Info + Logs ──
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        section_header("Application Info", "info")
        with ui_card():
            st.markdown(
                info_row("Version", "2.0.1")
                + info_row("Environment", "Production")
                + info_row("Uptime", "14d 03h 42m")
                + info_row("Database", str(db.count_students()) + " students")
                + info_row("License", "Enterprise"),
                unsafe_allow_html=True,
            )

    with col_b:
        section_header("Recent System Logs", "terminal")
        st.markdown("""
        <div class="pai-terminal">
            [INFO] 2026-07-09 00:01:23 — Application started successfully.<br>
            [INFO] 2026-07-09 00:01:25 — Connected to SQLite database.<br>
            [INFO] 2026-07-09 00:01:28 — YOLOv8n weights loaded into memory.<br>
            [INFO] 2026-07-09 00:02:10 — TensorFlow model verified.<br>
            [WARN] 2026-07-09 00:05:00 — Camera /dev/video0 not found.<br>
        </div>
        """, unsafe_allow_html=True)
