"""Replaces all inline CSS, the old styles.css, and all page-level style blocks."""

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
   CUSTOM SCROLLBAR
   ═══════════════════════════════════════════════════════════════ */
::-webkit-scrollbar {{
    width: 6px;
    height: 6px;
}}

::-webkit-scrollbar-track {{
    background: transparent;
}}

::-webkit-scrollbar-thumb {{
    background: rgba(0, 0, 0, 0.12);
    border-radius: var(--radius-full);
}}

::-webkit-scrollbar-thumb:hover {{
    background: rgba(0, 0, 0, 0.2);
}}

/* Firefox scrollbar */
* {{
    scrollbar-width: thin;
    scrollbar-color: rgba(0, 0, 0, 0.12) transparent;
}}

/* ═══════════════════════════════════════════════════════════════
   STREAMLIT OVERRIDES
   ═══════════════════════════════════════════════════════════════ */

/* App Background — subtle gradient blobs + faint dot grid */
.stApp {{
    background-color: var(--bg-color) !important;
    background-image:
        radial-gradient(ellipse at 15% 20%, rgba(37, 99, 235, 0.03) 0%, transparent 50%),
        radial-gradient(ellipse at 85% 80%, rgba(79, 70, 229, 0.02) 0%, transparent 50%),
        radial-gradient(circle at 50% 50%, rgba(0, 0, 0, 0.008) 1px, transparent 1px) !important;
    background-size: 100% 100%, 100% 100%, 24px 24px !important;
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

/* ═══════════════════════════════════════════════════════════════
   SIDEBAR — Glass
   ═══════════════════════════════════════════════════════════════ */
[data-testid="stSidebar"] {{
    background: rgba(255, 255, 255, 0.6) !important;
    backdrop-filter: blur({Colors.GLASS_BLUR}) !important;
    -webkit-backdrop-filter: blur({Colors.GLASS_BLUR}) !important;
    border-right: 1px solid rgba(0, 0, 0, 0.05) !important;
}}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
    color: var(--text-secondary);
    font-size: var(--text-caption);
}}

/* Sidebar Profile */
.pai-sidebar-profile {{
    padding: var(--space-4);
    margin-bottom: var(--space-4);
    border-bottom: 1px solid var(--border);
}}

.pai-sidebar-profile-name {{
    font-weight: var(--weight-semibold);
    font-size: var(--text-body-sm);
    color: var(--text-primary);
}}

.pai-sidebar-profile-role {{
    font-size: var(--text-tiny);
    color: var(--text-tertiary);
}}

/* Sidebar Labels */
.pai-sidebar-label {{
    font-size: var(--text-micro);
    font-weight: var(--weight-semibold);
    color: var(--text-tertiary);
    text-transform: uppercase;
    letter-spacing: var(--tracking-wider);
    padding: var(--space-4) var(--space-4) var(--space-2);
}}

/* Sidebar Status Indicators */
.pai-sidebar-status {{
    display: flex;
    align-items: center;
    gap: var(--space-2);
    padding: var(--space-1) var(--space-4);
    font-size: var(--text-small);
    color: var(--text-secondary);
}}

/* Sidebar Radio Nav — Clean active state */
[data-testid="stSidebar"] [role="radiogroup"] label {{
    padding: var(--space-2) var(--space-4) !important;
    border-radius: var(--radius-sm) !important;
    margin-bottom: 2px !important;
    transition: {Spacing.TRANSITION_FAST};
    font-size: var(--text-caption) !important;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {{
    background-color: var(--surface-hover) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   TOP NAVBAR — Glass
   ═══════════════════════════════════════════════════════════════ */
.pai-navbar {{
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    height: 56px;
    background: {Colors.GLASS_BG};
    backdrop-filter: blur({Colors.GLASS_BLUR});
    -webkit-backdrop-filter: blur({Colors.GLASS_BLUR});
    border-bottom: 1px solid {Colors.GLASS_BORDER};
    z-index: var(--z-top);
    display: flex;
    align-items: center;
    padding: 0 var(--space-6);
    box-shadow: {Spacing.SHADOW_SM};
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
   CARDS — Clean white surfaces, NO glass
   ═══════════════════════════════════════════════════════════════ */
.pai-card,
div[data-testid="stVerticalBlock"]:has(> div.element-container > div.stHtml > span.pai-card-marker) {{
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: var(--space-6);
    box-shadow: var(--shadow-card);
    transition: {Spacing.TRANSITION_FAST};
    animation: presenceFadeIn 0.4s ease-out forwards, presenceSlideUp 0.4s ease-out forwards;
}}

.pai-card:hover,
div[data-testid="stVerticalBlock"]:has(> div.element-container > div.stHtml > span.pai-card-marker):hover {{
    box-shadow: var(--shadow-card-hover);
    transform: translateY(-2px);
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
   METRIC CARDS — Accent strip for visual rhythm
   ═══════════════════════════════════════════════════════════════ */
.pai-metric {{
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-left: 3px solid var(--primary);
    border-radius: var(--radius-md);
    padding: var(--space-5);
    box-shadow: var(--shadow-card);
    transition: {Spacing.TRANSITION_FAST};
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
    border-left: 3px solid var(--primary) !important;
    border-radius: var(--radius-md) !important;
    padding: var(--space-5) !important;
    box-shadow: var(--shadow-card) !important;
    transition: {Spacing.TRANSITION_FAST};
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
   BADGES — Rounded pills, soft backgrounds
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
    box-shadow: {Spacing.SHADOW_SM} !important;
    font-size: var(--text-caption) !important;
}}

.stButton > button:hover {{
    border-color: var(--border-hover) !important;
    background-color: var(--surface-hover) !important;
    transform: translateY(-1px);
    box-shadow: {Spacing.SHADOW_MD} !important;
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
    transform: translateY(-2px);
}}

.stButton > button[kind="primary"] p {{
    color: var(--text-inverse) !important;
    font-weight: var(--weight-semibold) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   FORM INPUTS (Streamlit overrides) — Focus glow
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

.stTextInput > div > div > input:hover,
.stNumberInput > div > div > input:hover {{
    border-color: var(--border-hover) !important;
}}

.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {{
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1) !important;
    outline: none !important;
}}

.stSelectbox > div > div > div {{
    border-radius: var(--radius-sm) !important;
    border: 1px solid var(--border) !important;
    transition: {Spacing.TRANSITION_FAST} !important;
}}

.stSelectbox > div > div > div:hover {{
    border-color: var(--border-hover) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   DATA TABLES — Professional data grid
   ═══════════════════════════════════════════════════════════════ */
.stDataFrame {{
    border: 1px solid var(--border) !important;
    border-radius: var(--radius-md) !important;
    overflow: hidden;
    background-color: var(--surface);
    box-shadow: var(--shadow-card) !important;
}}

/* ═══════════════════════════════════════════════════════════════
   PLOTLY CHARTS — Rounded containers
   ═══════════════════════════════════════════════════════════════ */
[data-testid="stPlotlyChart"] {{
    border-radius: var(--radius-md);
    overflow: hidden;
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
   TERMINAL LOG BLOCK
   ═══════════════════════════════════════════════════════════════ */
.pai-terminal {{
    font-family: var(--font-mono);
    font-size: var(--text-small);
    line-height: 1.7;
    background: #0F172A;
    color: #94A3B8;
    padding: var(--space-5);
    border-radius: var(--radius-md);
    overflow-x: auto;
    border: 1px solid rgba(255, 255, 255, 0.06);
}}

/* ═══════════════════════════════════════════════════════════════
   PROGRESS BAR
   ═══════════════════════════════════════════════════════════════ */
.pai-progress-bar-bg {{
    width: 100%;
    height: 6px;
    background: var(--neutral-bg);
    border-radius: var(--radius-full);
    overflow: hidden;
}}

.pai-progress-bar-fill {{
    height: 100%;
    background: {Colors.GRADIENT_BUTTON};
    border-radius: var(--radius-full);
    transition: width 0.3s ease-in-out;
}}

/* ═══════════════════════════════════════════════════════════════
   EMPTY STATE — Subtle, not jarring
   ═══════════════════════════════════════════════════════════════ */
.pai-empty-state {{
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: var(--space-12) var(--space-6);
    text-align: center;
    color: var(--text-tertiary);
    border: 1px dashed var(--border);
    border-radius: var(--radius-md);
    background: var(--surface-secondary);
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

/* ═══════════════════════════════════════════════════════════════
   KEYFRAME ANIMATIONS
   ═══════════════════════════════════════════════════════════════ */
@keyframes presenceFadeIn {{
    from {{ opacity: 0; }}
    to {{ opacity: 1; }}
}}

@keyframes presenceSlideUp {{
    from {{ transform: translateY(8px); }}
    to {{ transform: translateY(0); }}
}}

@keyframes presenceSlideDown {{
    from {{ transform: translateY(-8px); }}
    to {{ transform: translateY(0); }}
}}

@keyframes presenceSlideIn {{
    from {{ opacity: 0; transform: translateX(20px); }}
    to {{ opacity: 1; transform: translateX(0); }}
}}

@keyframes presencePulse {{
    0%, 100% {{ opacity: 1; }}
    50% {{ opacity: 0.5; }}
}}

.pai-animate-pulse {{
    animation: presencePulse 2s ease-in-out infinite;
}}

/* ═══════════════════════════════════════════════════════════════
   RESPONSIVE BREAKPOINTS
   ═══════════════════════════════════════════════════════════════ */
@media (max-width: 768px) {{
    .main .block-container {{
        padding-top: 4rem !important;
        padding-left: var(--space-4) !important;
        padding-right: var(--space-4) !important;
    }}
    .pai-navbar {{
        padding: 0 var(--space-4);
    }}
    .pai-hero {{
        padding: var(--space-6);
    }}
    .pai-hero-title {{
        font-size: var(--text-h2);
    }}
}}
"""
