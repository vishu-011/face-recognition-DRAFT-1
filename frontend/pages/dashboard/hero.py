"""Hero banner for the dashboard."""
from frontend.ui.layout import ui_hero_banner

def render_dashboard_hero(username: str):
    """Renders the dashboard hero section."""
    ui_hero_banner(
        title=f"Welcome back, {username}.",
        subtitle="Presence AI is running normally. All systems are operational.",
        badges=[
            "Database Connected",
            "YOLO Loaded",
            "TensorFlow Loaded"
        ]
    )
