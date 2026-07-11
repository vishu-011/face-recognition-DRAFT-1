"""
Presence AI — Color System
===========================
Centralized color palette. Every color used in the application
must be referenced from this module. No hardcoded hex values elsewhere.
"""


class Colors:
    """Design token color palette."""

    # ── Brand ──
    PRIMARY = "#2563EB"
    PRIMARY_HOVER = "#1D4ED8"
    PRIMARY_LIGHT = "#DBEAFE"
    PRIMARY_SUBTLE = "rgba(37, 99, 235, 0.08)"

    SECONDARY = "#4F46E5"
    SECONDARY_HOVER = "#4338CA"
    SECONDARY_LIGHT = "#E0E7FF"

    ACCENT = "#06B6D4"
    ACCENT_HOVER = "#0891B2"
    ACCENT_LIGHT = "#CFFAFE"

    # ── Surfaces ──
    BG = "#F8FAFC"
    SURFACE = "#FFFFFF"
    SURFACE_HOVER = "#F1F5F9"
    SURFACE_ELEVATED = "#FFFFFF"
    SURFACE_DARK = "#0F172A"

    # ── Borders ──
    BORDER = "#E2E8F0"
    BORDER_HOVER = "#CBD5E1"
    BORDER_FOCUS = "#2563EB"

    # ── Text ──
    TEXT_PRIMARY = "#0F172A"
    TEXT_SECONDARY = "#64748B"
    TEXT_TERTIARY = "#94A3B8"
    TEXT_INVERSE = "#FFFFFF"
    TEXT_LINK = "#2563EB"

    # ── Status ──
    SUCCESS = "#22C55E"
    SUCCESS_BG = "#DCFCE7"
    SUCCESS_TEXT = "#166534"

    WARNING = "#F59E0B"
    WARNING_BG = "#FEF3C7"
    WARNING_TEXT = "#92400E"

    DANGER = "#EF4444"
    DANGER_BG = "#FEE2E2"
    DANGER_TEXT = "#991B1B"

    INFO = "#3B82F6"
    INFO_BG = "#DBEAFE"
    INFO_TEXT = "#1E40AF"

    NEUTRAL = "#64748B"
    NEUTRAL_BG = "#F1F5F9"
    NEUTRAL_TEXT = "#475569"

    # ── Gradients ──
    GRADIENT_BRAND = "linear-gradient(135deg, #2563EB 0%, #4F46E5 50%, #06B6D4 100%)"
    GRADIENT_PRIMARY = "linear-gradient(135deg, #2563EB 0%, #4F46E5 100%)"
    GRADIENT_BUTTON = "linear-gradient(90deg, #2563EB, #4F46E5)"

    # ── Overlays ──
    OVERLAY_LIGHT = "rgba(255, 255, 255, 0.1)"
    OVERLAY_MEDIUM = "rgba(255, 255, 255, 0.2)"
    OVERLAY_DARK = "rgba(0, 0, 0, 0.05)"

    @classmethod
    def css_variables(cls) -> str:
        """Generate CSS custom properties from all color tokens."""
        return f"""
    --primary: {cls.PRIMARY};
    --primary-hover: {cls.PRIMARY_HOVER};
    --primary-light: {cls.PRIMARY_LIGHT};
    --primary-subtle: {cls.PRIMARY_SUBTLE};
    --secondary: {cls.SECONDARY};
    --secondary-hover: {cls.SECONDARY_HOVER};
    --secondary-light: {cls.SECONDARY_LIGHT};
    --accent: {cls.ACCENT};
    --accent-hover: {cls.ACCENT_HOVER};
    --accent-light: {cls.ACCENT_LIGHT};
    --bg-color: {cls.BG};
    --surface: {cls.SURFACE};
    --surface-hover: {cls.SURFACE_HOVER};
    --surface-dark: {cls.SURFACE_DARK};
    --border: {cls.BORDER};
    --border-hover: {cls.BORDER_HOVER};
    --border-focus: {cls.BORDER_FOCUS};
    --text-primary: {cls.TEXT_PRIMARY};
    --text-secondary: {cls.TEXT_SECONDARY};
    --text-tertiary: {cls.TEXT_TERTIARY};
    --text-inverse: {cls.TEXT_INVERSE};
    --success: {cls.SUCCESS};
    --success-bg: {cls.SUCCESS_BG};
    --success-text: {cls.SUCCESS_TEXT};
    --warning: {cls.WARNING};
    --warning-bg: {cls.WARNING_BG};
    --warning-text: {cls.WARNING_TEXT};
    --danger: {cls.DANGER};
    --danger-bg: {cls.DANGER_BG};
    --danger-text: {cls.DANGER_TEXT};
    --info: {cls.INFO};
    --info-bg: {cls.INFO_BG};
    --info-text: {cls.INFO_TEXT};
    --neutral: {cls.NEUTRAL};
    --neutral-bg: {cls.NEUTRAL_BG};
    --neutral-text: {cls.NEUTRAL_TEXT};
"""
