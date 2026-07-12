"""Central application constants."""

APP_NAME = "Presence AI"
APP_VERSION = "3.5.0"
APP_DESCRIPTION = "Enterprise-Grade Smart Attendance System"

# Navigation
PAGES = {
    "dashboard": {"icon": ":material/dashboard:", "label": "Dashboard"},
    "students": {"icon": ":material/group:", "label": "Students"},
    "dataset": {"icon": ":material/folder:", "label": "Dataset"},
    "camera": {"icon": ":material/videocam:", "label": "Camera"},
    "training": {"icon": ":material/memory:", "label": "Training"},
    "attendance": {"icon": ":material/check_circle:", "label": "Attendance"},
    "reports": {"icon": ":material/description:", "label": "Reports"},
    "analytics": {"icon": ":material/analytics:", "label": "Analytics"},
    "monitor": {"icon": ":material/desktop_windows:", "label": "System Monitor"},
    "settings": {"icon": ":material/settings:", "label": "Settings"},
}

# UI Labels
DEPARTMENTS = ["Computer Science", "Electronics", "Mechanical", "Civil"]
SECTIONS = ["A", "B", "C"]
SEMESTERS = list(range(1, 9))

# Status Labels
STATUS_OPERATIONAL = "operational"
STATUS_OFFLINE = "offline"
STATUS_WARNING = "warning"
STATUS_ERROR = "error"

# Messages
MSG_NO_DATA = "No data available."
MSG_DB_CONNECTED = "Database connection established."
MSG_MODEL_LOADED = "Recognition models initialized."
