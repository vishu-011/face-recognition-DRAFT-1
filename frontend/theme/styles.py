"""
Presence AI — CSS Style Generator
====================================
Generates a single, complete CSS stylesheet from theme tokens.
Replaces all inline CSS, the old styles.css, and all page-level style blocks.
"""

from frontend.theme.colors import Colors
from frontend.theme.typography import Typography
from frontend.theme.spacing import Spacing


def generate_css() -> str:
    """Generate the complete application CSS from design tokens."""
    return f"""
@import url('{Typography.FONT_IMPORT}');

/* ═══════════════════════════════════════════════════════════════
   DESIGN TOKENS
   ═══════════════════════════════════════════════════════════════ */
:root {{
{Colors.css_variables()}
{Typography.css_variables()}
{Spacing.css_variables()}
}}

/* ═══════════════════════════════════════════════════════════════
   BASE RESET & TYPOGRAPHY
   ═══════════════════════════════════════════════════════════════ */
html, body, [class*="css"] {{
    font-family: var(--font-family) !important;
    color: var(--text-primary);
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}}

h1 {{
    font-size: var(--text-h1) !important;
    font-weight: var(--weight-bold) !important;
    color: var(--text-primary) !important;
    letter-spacing: var(--tracking-tight);
    line-height: var(--line-tight);
    margin-bottom: var(--space-2) !important;
}}

h2 {{
    font-size: var(--text-h2) !important;
    font-weight: var(--weight-semibold) !important;
    color: var(--text-primary) !important;
    letter-spacing: -0.01em;
    line-height: var(--line-tight);
    margin-bottom: var(--space-2) !important;
}}

h3 {{
    font-size: var(--text-h3) !important;
    font-weight: var(--weight-semibold) !important;
    color: var(--text-primary) !important;
    line-height: var(--line-tight);
    margin-bottom: var(--space-2) !important;
}}

h4 {{
    font-size: var(--text-h4) !important;
    font-weight: var(--weight-semibold) !important;
    color: var(--text-primary) !important;
}}

p {{
    color: var(--text-primary);
    line-height: var(--line-normal);
}}

a {{
    color: var(--primary);
    text-decoration: none;
    font-weight: var(--weight-medium);
}}

a:hover {{
    color: var(--primary-hover);
    text-decoration: underline;
}}

/* ═══════════════════════════════════════════════════════════════
   STREAMLIT OVERRIDES
   ═══════════════════════════════════════════════════════════════ */

/* App Background */
.stApp {{
    background-color: var(--bg-color) !important;
}}

/* Hide Streamlit Header & Footer */
header[data-testid="stHeader"] {{
    display: none !important;
}}

footer {{
    display: none !important;
}}

/* Main content padding (accounts for top navbar) */
.main .block-container {{
    padding-top: 5rem !important;
    padding-bottom: 3rem !important;
    max-width: 1400px !important;
    animation: presenceFadeIn 0.35s ease-out forwards;
}}

/* Sidebar */
[data-testid="stSidebar"] {{
    background-color: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
    color: var(--text-secondary);
    font-size: var(--text-caption);
}}

/* ═══════════════════════════════════════════════════════════════
   TOP NAVBAR
   ═══════════════════════════════════════════════════════════════ */
.pai-navbar {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 56px;
    background-color: var(--surface);
    border-bottom: 1px solid var(--border);
    z-index: var(--z-top);
    display: flex;
    align-items: center;
    padding: 0 var(--space-6);
    box-shadow: var(--shadow-sm);
    justify-content: space-between;
    animation: presenceSlideDown 0.4s ease-out forwards;
}}

.pai-navbar-brand {{
    font-weight: var(--weight-bold);
    font-size: var(--text-h4);
    color: var(--text-primary);
    display: flex;
    align-items: center;
    gap: var(--space-3);
}}

.pai-navbar-actions {{
    display: flex;
    align-items: center;
    gap: var(--space-4);
}}

.pai-navbar-action {{
    cursor: pointer;
    padding: var(--space-2);
    border-radius: var(--radius-sm);
    transition: {Spacing.TRANSITION_FAST};
    display: flex;
    align-items: center;
    justify-content: center;
}}

.pai-navbar-action:hover {{
    background-color: var(--surface-hover);
}}

.pai-navbar-avatar {{
    height: 32px;
    width: 32px;
    border-radius: var(--radius-full);
    background: var(--primary);
    color: var(--text-inverse);
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: var(--weight-semibold);
    font-size: var(--text-caption);
    margin-left: var(--space-2);
}}

.pai-navbar-time {{
    font-size: var(--text-caption);
    color: var(--text-secondary);
    font-weight: var(--weight-medium);
    font-variant-numeric: tabular-nums;
}}

/* ═══════════════════════════════════════════════════════════════
   PAGE HEADER
   ═══════════════════════════════════════════════════════════════ */
.pai-page-header {{
    margin-bottom: var(--space-8);
}}

.pai-page-title {{
    font-size: var(--text-h1);
    font-weight: var(--weight-bold);
    color: var(--text-primary);
    letter-spacing: var(--tracking-tight);
    display: flex;
    align-items: center;
    gap: var(--space-3);
    margin-bottom: var(--space-1);
}}

.pai-page-subtitle {{
    color: var(--text-secondary);
    font-size: var(--text-body);
    font-weight: var(--weight-regular);
    margin-top: var(--space-1);
}}

/* ═══════════════════════════════════════════════════════════════
   SECTION HEADER
   ═══════════════════════════════════════════════════════════════ */
.pai-section-header {{
    display: flex;
    align-items: center;
    gap: var(--space-2);
    font-size: var(--text-h3);
    font-weight: var(--weight-semibold);
    color: var(--text-primary);
    margin-bottom: var(--space-4);
    padding-bottom: var(--space-3);
    border-bottom: 1px solid var(--border);
}}

/* ═══════════════════════════════════════════════════════════════
   CARDS
   ═══════════════════════════════════════════════════════════════ */
.pai-card,
div[data-testid="stVerticalBlock"]:has(> div.element-container > div.stHtml > span.pai-card-marker) {{
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: var(--space-6);
    box-shadow: var(--shadow-card);
    transition: {Spacing.TRANSITION_BASE};
    animation: presenceFadeIn 0.4s ease-out forwards, presenceSlideUp 0.4s ease-out forwards;
}}

.pai-card:hover,
div[data-testid="stVerticalBlock"]:has(> div.element-container > div.stHtml > span.pai-card-marker):hover {{
    box-shadow: var(--shadow-card-hover);
}}

.pai-card-header {{
    font-size: var(--text-h4);
    font-weight: var(--weight-semibold);
    color: var(--text-primary);
    margin-bottom: var(--space-4);
    display: flex;
    align-items: center;
    gap: var(--space-2);
    padding-bottom: var(--space-3);
    border-bottom: 1px solid var(--border);
}}

.pai-card-compact {{
    padding: var(--space-5);
}}

/* ═══════════════════════════════════════════════════════════════
   METRIC CARDS
   ═══════════════════════════════════════════════════════════════ */
.pai-metric {{
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: var(--space-5);
    box-shadow: var(--shadow-card);
    transition: {Spacing.TRANSITION_BASE};
    animation: presenceFadeIn 0.4s ease-out forwards, presenceSlideUp 0.4s ease-out forwards;
}}

.pai-metric:hover {{
    box-shadow: var(--shadow-card-hover);
    transform: translateY(-2px);
}}

.pai-metric-label {{
    font-size: var(--text-tiny);
    font-weight: var(--weight-medium);
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: var(--tracking-wide);
    display: flex;
    align-items: center;
    gap: var(--space-2);
    margin-bottom: var(--space-3);
}}

.pai-metric-value {{
    font-size: var(--text-h1);
    font-weight: var(--weight-bold);
    color: var(--text-primary);
    line-height: 1;
    display: flex;
    align-items: baseline;
    gap: var(--space-2);
}}

.pai-metric-trend {{
    font-size: var(--text-caption);
    font-weight: var(--weight-medium);
}}

.pai-metric-trend.up {{ color: var(--success); }}
.pai-metric-trend.down {{ color: var(--danger); }}

/* Streamlit native metric overrides */
[data-testid="metric-container"] {{
    background-color: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    padding: var(--space-5) !important;
    box-shadow: var(--shadow-card) !important;
    transition: {Spacing.TRANSITION_BASE};
}}

[data-testid="metric-container"]:hover {{
    box-shadow: var(--shadow-card-hover) !important;
    transform: translateY(-2px);
}}

[data-testid="stMetricValue"] {{
    font-size: var(--text-h1) !important;
    font-weight: var(--weight-bold) !important;
    color: var(--text-primary) !important;
}}

[data-testid="stMetricLabel"] {{
    font-size: var(--text-tiny) !important;
    font-weight: var(--weight-medium) !important;
    color: var(--text-secondary) !important;
    text-transform: uppercase;
    letter-spacing: var(--tracking-wide);
}}

/* ═══════════════════════════════════════════════════════════════
   BADGES
   ═══════════════════════════════════════════════════════════════ */
.pai-badge {{
    display: inline-flex;
    align-items: center;
    gap: var(--space-1);
    padding: 2px var(--space-3);
    border-radius: var(--radius-full);
    font-size: var(--text-tiny);
    font-weight: var(--weight-medium);
    line-height: 1.6;
    white-space: nowrap;
}}

.pai-badge-success {{ background-color: var(--success-bg); color: var(--success-text); }}
.pai-badge-warning {{ background-color: var(--warning-bg); color: var(--warning-text); }}
.pai-badge-danger {{ background-color: var(--danger-bg); color: var(--danger-text); }}
.pai-badge-info {{ background-color: var(--info-bg); color: var(--info-text); }}
.pai-badge-neutral {{ background-color: var(--neutral-bg); color: var(--neutral-text); }}

.pai-status-dot {{
    height: 8px;
    width: 8px;
    border-radius: var(--radius-full);
    display: inline-block;
    flex-shrink: 0;
}}

/* ═══════════════════════════════════════════════════════════════
   HERO BANNER
   ═══════════════════════════════════════════════════════════════ */
.pai-hero {{
    background: {Colors.GRADIENT_PRIMARY};
    border-radius: var(--radius-lg);
    padding: var(--space-8) var(--space-8);
    color: var(--text-inverse);
    margin-bottom: var(--space-8);
    box-shadow: var(--shadow-lg);
    position: relative;
    overflow: hidden;
    animation: presenceFadeIn 0.5s ease-out forwards;
}}

.pai-hero::before {{
    content: '';
    position: absolute;
    top: -40%;
    right: -15%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(255,255,255,0.08) 0%, transparent 70%);
    border-radius: 50%;
}}

.pai-hero::after {{
    content: '';
    position: absolute;
    bottom: -30%;
    left: -10%;
    width: 300px;
    height: 300px;
    background: radial-gradient(circle, rgba(255,255,255,0.04) 0%, transparent 70%);
    border-radius: 50%;
}}

.pai-hero-title {{
    font-size: var(--text-display);
    font-weight: var(--weight-bold);
    color: var(--text-inverse);
    letter-spacing: var(--tracking-tight);
    margin-bottom: var(--space-2);
    position: relative;
    z-index: 1;
}}

.pai-hero-subtitle {{
    font-size: var(--text-h4);
    font-weight: var(--weight-regular);
    color: rgba(255, 255, 255, 0.8);
    margin-bottom: var(--space-6);
    position: relative;
    z-index: 1;
}}

.pai-hero-badges {{
    display: flex;
    gap: var(--space-3);
    flex-wrap: wrap;
    position: relative;
    z-index: 1;
}}

.pai-hero-badge {{
    background: rgba(255, 255, 255, 0.15);
    padding: var(--space-2) var(--space-3);
    border-radius: var(--radius-full);
    font-size: var(--text-caption);
    backdrop-filter: blur(4px);
    display: flex;
    align-items: center;
    gap: var(--space-2);
    border: 1px solid rgba(255, 255, 255, 0.1);
}}

/* ═══════════════════════════════════════════════════════════════
   BUTTONS (Streamlit overrides)
   ═══════════════════════════════════════════════════════════════ */
.stButton > button {{
    border-radius: var(--radius-sm) !important;
    font-weight: var(--weight-medium) !important;
    font-family: var(--font-family) !important;
    border: 1px solid var(--border) !important;
    background-color: var(--surface) !important;
    color: var(--text-primary) !important;
    transition: {Spacing.TRANSITION_FAST} !important;
    box-shadow: var(--shadow-sm) !important;
    font-size: var(--text-caption) !important;
}}

.stButton > button:hover {{
    border-color: var(--border-hover) !important;
    background-color: var(--surface-hover) !important;
    transform: translateY(-1px);
    box-shadow: var(--shadow-md) !important;
}}

.stButton > button:active {{
    transform: translateY(0);
}}

.stButton > button[kind="primary"] {{
    background: {Colors.GRADIENT_BUTTON} !important;
    color: var(--text-inverse) !important;
    border: none !important;
    box-shadow: {Spacing.SHADOW_PRIMARY_BUTTON} !important;
}}

.stButton > button[kind="primary"]:hover {{
    box-shadow: {Spacing.SHADOW_PRIMARY_BUTTON_HOVER} !important;
    transform: translateY(-1px);
}}

.stButton > button[kind="primary"] p {{
    color: var(--text-inverse) !important;
    font-weight: var(--weight-semibold) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   FORM INPUTS (Streamlit overrides)
   ═══════════════════════════════════════════════════════════════ */
.stTextInput > div > div > input,
.stNumberInput > div > div > input {{
    border-radius: var(--radius-sm) !important;
    border: 1px solid var(--border) !important;
    background-color: var(--bg-color) !important;
    font-family: var(--font-family) !important;
    font-size: var(--text-body) !important;
    transition: {Spacing.TRANSITION_FAST} !important;
}}

.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {{
    border-color: var(--border-focus) !important;
    box-shadow: 0 0 0 2px var(--primary-subtle) !important;
}}

.stSelectbox > div > div > div {{
    border-radius: var(--radius-sm) !important;
    border: 1px solid var(--border) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   DATA TABLES
   ═══════════════════════════════════════════════════════════════ */
.stDataFrame {{
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    overflow: hidden;
    background-color: var(--surface);
    box-shadow: var(--shadow-card) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   ALERTS (Streamlit overrides)
   ═══════════════════════════════════════════════════════════════ */
[data-testid="stAlert"] {{
    border-radius: var(--radius-sm) !important;
    border: 1px solid var(--border) !important;
    font-family: var(--font-family) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   TOAST NOTIFICATIONS
   ═══════════════════════════════════════════════════════════════ */
.pai-toast {{
    position: fixed;
    top: var(--space-6);
    right: var(--space-6);
    z-index: var(--z-toast);
    display: flex;
    align-items: center;
    gap: var(--space-3);
    padding: var(--space-4) var(--space-5);
    border-radius: var(--radius-md);
    background: var(--surface);
    border: 1px solid var(--border);
    box-shadow: var(--shadow-xl);
    font-size: var(--text-caption);
    font-weight: var(--weight-medium);
    animation: presenceSlideIn 0.3s ease-out;
    max-width: 400px;
}}

/* ═══════════════════════════════════════════════════════════════
   EMPTY STATE
   ═══════════════════════════════════════════════════════════════ */
.pai-empty-state {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: var(--space-12) var(--space-6);
    text-align: center;
    color: var(--text-tertiary);
    border: 2px dashed var(--border);
    border-radius: var(--radius-md);
    background: var(--bg-color);
}}

.pai-empty-state-icon {{
    margin-bottom: var(--space-4);
    opacity: 0.4;
}}

.pai-empty-state-title {{
    font-size: var(--text-body);
    font-weight: var(--weight-semibold);
    color: var(--text-secondary);
    margin-bottom: var(--space-2);
}}

.pai-empty-state-text {{
    font-size: var(--text-caption);
    color: var(--text-tertiary);
    max-width: 320px;
}}
"""
