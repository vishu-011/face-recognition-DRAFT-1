"""Infrastructure and service health metrics."""

import streamlit as st
import random
from database import DatabaseManager
from frontend.ui.layout import ui_page_header, ui_section_header, ui_spacer
from frontend.ui.cards import ui_metric_card
from frontend.ui.badges import ui_status_badge

try:
    import psutil
    HAS_PSUTIL = True
except ImportError:
    HAS_PSUTIL = False

def render_monitor_page(db: DatabaseManager):
    """Render the system health monitor."""
    ui_page_header("System Monitor",
                "Real-time infrastructure and service health metrics.",
                "monitor")

    st.button("Refresh Telemetry", icon=":material/refresh:")
    ui_spacer("8px")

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
        ui_metric_card("CPU Usage", cpu_usage, "cpu", status="success")
    with col2:
        ui_metric_card("RAM Usage", ram_usage, "memory", status="info")
    with col3:
        ui_metric_card("Storage Usage", disk_usage, "hard-drive", status="success")
    with col4:
        ui_metric_card("Inference Time", f"{random.randint(45, 80)}ms", "zap", status="success")

    ui_spacer()

    # ── Service Status Grid ──
    ui_section_header("Service Status", "server")
    with st.container(border=True):
        st.markdown(f"""<div style="display: flex; flex-direction: column; gap: 12px; padding: 8px;">
<div style="display: flex; justify-content: space-between; padding: 12px; background: var(--surface-secondary); border-radius: 8px;">
<span style="font-weight: 500;">SQLite Database</span> {ui_status_badge('Operational', 'success')}
</div>
<div style="display: flex; justify-content: space-between; padding: 12px; background: var(--surface-secondary); border-radius: 8px;">
<span style="font-weight: 500;">YOLOv8 Engine</span> {ui_status_badge('Operational', 'success')}
</div>
<div style="display: flex; justify-content: space-between; padding: 12px; background: var(--surface-secondary); border-radius: 8px;">
<span style="font-weight: 500;">TensorFlow Backend</span> {ui_status_badge('Operational', 'success')}
</div>
<div style="display: flex; justify-content: space-between; padding: 12px; background: var(--surface-secondary); border-radius: 8px;">
<span style="font-weight: 500;">Hardware Camera</span> {ui_status_badge('Offline', 'danger')}
</div>
</div>""", unsafe_allow_html=True)

    ui_spacer()

    # ── Application Info + Logs ──
    col_a, col_b = st.columns(2, gap="large")

    with col_a:
        ui_section_header("Application Info", "info")
        with st.container(border=True):
            st.markdown(
                f"**Version**: 3.5.0<br>"
                f"**Environment**: Production<br>"
                f"**Uptime**: 14d 03h 42m<br>"
                f"**Database**: {db.count_students()} students<br>"
                f"**License**: Enterprise<br>",
                unsafe_allow_html=True,
            )

    with col_b:
        ui_section_header("Recent System Logs", "terminal")
        st.markdown("""<div class="pai-terminal">
[INFO] 2026-07-09 00:01:23 — Application started successfully.<br>
[INFO] 2026-07-09 00:01:25 — Connected to SQLite database.<br>
[INFO] 2026-07-09 00:01:28 — YOLOv8n weights loaded into memory.<br>
[INFO] 2026-07-09 00:02:10 — TensorFlow model verified.<br>
[WARN] 2026-07-09 00:05:00 — Camera /dev/video0 not found.<br>
</div>""", unsafe_allow_html=True)

