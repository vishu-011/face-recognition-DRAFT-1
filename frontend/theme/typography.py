"""
Presence AI — Typography System
================================
Inter font family with a consistent type scale.
"""


class Typography:
    """Design token typography system."""

    FONT_FAMILY = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
    FONT_IMPORT = "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap"
    FONT_MONO = "'SF Mono', 'Cascadia Code', 'Fira Code', 'Consolas', monospace"

    # ── Size Scale ──
    SIZE_DISPLAY = "2.5rem"      # 40px — Hero titles
    SIZE_H1 = "2rem"             # 32px — Page titles
    SIZE_H2 = "1.5rem"           # 24px — Section headers
    SIZE_H3 = "1.25rem"          # 20px — Card headers
    SIZE_H4 = "1.125rem"         # 18px — Subheadings
    SIZE_BODY = "1rem"           # 16px — Body text
    SIZE_BODY_SM = "0.9375rem"   # 15px — Compact body
    SIZE_CAPTION = "0.875rem"    # 14px — Secondary text, labels
    SIZE_SMALL = "0.8125rem"     # 13px — Timestamps, hints
    SIZE_TINY = "0.75rem"        # 12px — Badges, status text
    SIZE_MICRO = "0.6875rem"     # 11px — Overline labels

    # ── Weight Scale ──
    WEIGHT_LIGHT = "300"
    WEIGHT_REGULAR = "400"
    WEIGHT_MEDIUM = "500"
    WEIGHT_SEMIBOLD = "600"
    WEIGHT_BOLD = "700"
    WEIGHT_EXTRABOLD = "800"

    # ── Line Height ──
    LINE_HEIGHT_TIGHT = "1.2"
    LINE_HEIGHT_NORMAL = "1.5"
    LINE_HEIGHT_RELAXED = "1.625"

    # ── Letter Spacing ──
    TRACKING_TIGHT = "-0.02em"
    TRACKING_NORMAL = "0"
    TRACKING_WIDE = "0.05em"
    TRACKING_WIDER = "0.1em"

    @classmethod
    def css_variables(cls) -> str:
        """Generate CSS custom properties for typography."""
        return f"""
    --font-family: {cls.FONT_FAMILY};
    --font-mono: {cls.FONT_MONO};
    --text-display: {cls.SIZE_DISPLAY};
    --text-h1: {cls.SIZE_H1};
    --text-h2: {cls.SIZE_H2};
    --text-h3: {cls.SIZE_H3};
    --text-h4: {cls.SIZE_H4};
    --text-body: {cls.SIZE_BODY};
    --text-body-sm: {cls.SIZE_BODY_SM};
    --text-caption: {cls.SIZE_CAPTION};
    --text-small: {cls.SIZE_SMALL};
    --text-tiny: {cls.SIZE_TINY};
    --text-micro: {cls.SIZE_MICRO};
    --weight-light: {cls.WEIGHT_LIGHT};
    --weight-regular: {cls.WEIGHT_REGULAR};
    --weight-medium: {cls.WEIGHT_MEDIUM};
    --weight-semibold: {cls.WEIGHT_SEMIBOLD};
    --weight-bold: {cls.WEIGHT_BOLD};
    --line-tight: {cls.LINE_HEIGHT_TIGHT};
    --line-normal: {cls.LINE_HEIGHT_NORMAL};
    --line-relaxed: {cls.LINE_HEIGHT_RELAXED};
    --tracking-tight: {cls.TRACKING_TIGHT};
    --tracking-normal: {cls.TRACKING_NORMAL};
    --tracking-wide: {cls.TRACKING_WIDE};
"""
