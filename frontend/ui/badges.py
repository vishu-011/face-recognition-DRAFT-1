"""Status badges."""

def ui_status_badge(text: str, status: str = "neutral") -> str:
    """Returns HTML for a status badge pill.
    
    Status can be 'success', 'warning', 'danger', 'info', or 'neutral'.
    """
    return (
        f"<span class='pai-badge pai-badge-{status}'>"
        f"<span class='pai-status-dot' style='background-color: var(--{status});'></span>"
        f"{text}</span>"
    )

def ui_status_dot(status: str) -> str:
    """Returns just a status dot."""
    return f"<span class='pai-status-dot' style='background-color: var(--{status});'></span>"
