"""8-point spacing scale, border radii, layered shadows, transitions."""


class Spacing:
    """Design token spacing and layout system."""

    # ── Spacing Scale (8px base, with 4px half-steps) ──
    SPACE_0 = "0"
    SPACE_1 = "4px"
    SPACE_2 = "8px"
    SPACE_3 = "12px"
    SPACE_4 = "16px"
    SPACE_5 = "20px"
    SPACE_6 = "24px"
    SPACE_7 = "28px"
    SPACE_8 = "32px"
    SPACE_9 = "36px"
    SPACE_10 = "40px"
    SPACE_12 = "48px"
    SPACE_16 = "64px"

    # ── Border Radius ──
    RADIUS_NONE = "0"
    RADIUS_SM = "8px"
    RADIUS_MD = "12px"
    RADIUS_LG = "16px"
    RADIUS_XL = "24px"
    RADIUS_FULL = "9999px"

    # ── Shadows (layered for depth, not darkness) ──
    SHADOW_NONE = "none"
    SHADOW_SM = "0 1px 2px 0 rgba(0, 0, 0, 0.04)"
    SHADOW_MD = "0 2px 4px -1px rgba(0, 0, 0, 0.06), 0 4px 6px -1px rgba(0, 0, 0, 0.04)"
    SHADOW_LG = "0 4px 6px -2px rgba(0, 0, 0, 0.05), 0 10px 15px -3px rgba(0, 0, 0, 0.06)"
    SHADOW_XL = "0 8px 10px -4px rgba(0, 0, 0, 0.04), 0 20px 25px -5px rgba(0, 0, 0, 0.07)"
    SHADOW_CARD = "0 0 0 1px rgba(0, 0, 0, 0.03), 0 1px 3px 0 rgba(0, 0, 0, 0.04)"
    SHADOW_CARD_HOVER = "0 0 0 1px rgba(0, 0, 0, 0.03), 0 4px 12px -4px rgba(0, 0, 0, 0.08)"
    SHADOW_BUTTON = "0 1px 2px 0 rgba(0, 0, 0, 0.04)"
    SHADOW_PRIMARY_BUTTON = "0 1px 2px rgba(37, 99, 235, 0.12), 0 4px 12px rgba(37, 99, 235, 0.16)"
    SHADOW_PRIMARY_BUTTON_HOVER = "0 2px 4px rgba(37, 99, 235, 0.15), 0 8px 20px rgba(37, 99, 235, 0.2)"

    # ── Transitions (180ms ease-in-out per spec, no bounce) ──
    TRANSITION_FAST = "all 0.18s ease-in-out"
    TRANSITION_BASE = "all 0.2s ease-in-out"
    TRANSITION_SLOW = "all 0.3s ease-in-out"

    # ── Z-Index Scale ──
    Z_BASE = "1"
    Z_DROPDOWN = "100"
    Z_STICKY = "1000"
    Z_OVERLAY = "10000"
    Z_MODAL = "100000"
    Z_TOAST = "1000000"
    Z_TOP = "9999999"

    @classmethod
    def css_variables(cls) -> str:
        """Generate CSS custom properties for spacing tokens."""
        return f"""
    --space-0: {cls.SPACE_0};
    --space-1: {cls.SPACE_1};
    --space-2: {cls.SPACE_2};
    --space-3: {cls.SPACE_3};
    --space-4: {cls.SPACE_4};
    --space-5: {cls.SPACE_5};
    --space-6: {cls.SPACE_6};
    --space-7: {cls.SPACE_7};
    --space-8: {cls.SPACE_8};
    --space-10: {cls.SPACE_10};
    --space-12: {cls.SPACE_12};
    --space-16: {cls.SPACE_16};
    --radius-sm: {cls.RADIUS_SM};
    --radius-md: {cls.RADIUS_MD};
    --radius-lg: {cls.RADIUS_LG};
    --radius-xl: {cls.RADIUS_XL};
    --radius-full: {cls.RADIUS_FULL};
    --shadow-sm: {cls.SHADOW_SM};
    --shadow-md: {cls.SHADOW_MD};
    --shadow-lg: {cls.SHADOW_LG};
    --shadow-xl: {cls.SHADOW_XL};
    --shadow-card: {cls.SHADOW_CARD};
    --shadow-card-hover: {cls.SHADOW_CARD_HOVER};
    --z-base: {cls.Z_BASE};
    --z-dropdown: {cls.Z_DROPDOWN};
    --z-sticky: {cls.Z_STICKY};
    --z-overlay: {cls.Z_OVERLAY};
    --z-modal: {cls.Z_MODAL};
    --z-toast: {cls.Z_TOAST};
    --z-top: {cls.Z_TOP};
"""
