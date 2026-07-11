"""
Presence AI — Badge Components
================================
Status badges and status dots for consistent visual indicators.
"""

from frontend.theme.colors import Colors


def status_badge(text: str, variant: str = "neutral") -> str:
    """Return HTML for a status badge.

    Args:
        text: Badge label text.
        variant: One of 'success', 'warning', 'danger', 'info', 'neutral'.

    Returns:
        HTML string (must be rendered with unsafe_allow_html=True).
    """
    return f"""
    <span class="pai-badge pai-badge-{variant}">
        <span class="pai-status-dot" style="background-color: var(--{variant});"></span>
        {text}
    </span>
    """


def status_dot(color: str = "") -> str:
    """Return HTML for a small colored dot.

    Args:
        color: CSS color value. Defaults to success green.
    """
    c = color or Colors.SUCCESS
    return f'<span class="pai-status-dot" style="background-color: {c};"></span>'
