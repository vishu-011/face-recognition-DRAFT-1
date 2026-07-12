"""must be referenced from this module. No hardcoded hex values elsewhere."""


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
    BG = "#FAFBFC"
    SURFACE = "#FFFFFF"
    SURFACE_HOVER = "#F4F5F7"
    SURFACE_ELEVATED = "#FFFFFF"
    SURFACE_SECONDARY = "#F9FAFB"
    SURFACE_TERTIARY = "#F3F4F6"
    SURFACE_DARK = "#0F172A"

    # ── Glass ──
    GLASS_BG = "rgba(255, 255, 255, 0.55)"
    GLASS_BORDER = "rgba(255, 255, 255, 0.20)"
    GLASS_BLUR = "18px"

    # ── Borders ──
    BORDER = "#EAEDF0"
    BORDER_HOVER = "#D0D5DD"
    BORDER_FOCUS = "#2563EB"

    # ── Text ──
    TEXT_PRIMARY = "#111827"
    TEXT_SECONDARY = "#6B7280"
    TEXT_TERTIARY = "#9CA3AF"
    TEXT_INVERSE = "#FFFFFF"
    TEXT_LINK = "#2563EB"

    # ── Status ──
    SUCCESS = "#16A34A"
    SUCCESS_BG = "#F0FDF4"
    SUCCESS_TEXT = "#166534"

    WARNING = "#D97706"
    WARNING_BG = "#FFFBEB"
    WARNING_TEXT = "#92400E"

    DANGER = "#DC2626"
    DANGER_BG = "#FEF2F2"
    DANGER_TEXT = "#991B1B"

    INFO = "#3B82F6"
    INFO_BG = "#EFF6FF"
    INFO_TEXT = "#1E40AF"

    NEUTRAL = "#6B7280"
    NEUTRAL_BG = "#F3F4F6"
    NEUTRAL_TEXT = "#4B5563"

    # ── Gradients ──
    GRADIENT_BRAND = "linear-gradient(135deg, #2563EB 0%, #3B82F6 50%, #06B6D4 100%)"
    GRADIENT_PRIMARY = "linear-gradient(135deg, #2563EB 0%, #3B82F6 100%)"
    GRADIENT_BUTTON = "linear-gradient(135deg, #2563EB, #1D4ED8)"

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
    --surface-secondary: {cls.SURFACE_SECONDARY};
    --surface-tertiary: {cls.SURFACE_TERTIARY};
    --surface-dark: {cls.SURFACE_DARK};
    --glass-bg: {cls.GLASS_BG};
    --glass-border: {cls.GLASS_BORDER};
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
