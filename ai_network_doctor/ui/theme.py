"""
Centralized Material Design 3 color tokens used across the app.
Keeping tokens in one place makes it trivial to swap brand colors later
(scientific blue → purple, etc.) without touching UI code.
"""

from kivy.utils import get_color_from_hex


class AppTheme:
    # ----- M3 Tonal Palette (dark) -----
    BG_DEEP        = get_color_from_hex("#070A18")  # deepest background
    BG_SURFACE     = get_color_from_hex("#0F1530")  # app background
    BG_SURFACE_2   = get_color_from_hex("#161D3F")  # raised surface
    GLASS_TINT     = get_color_from_hex("#1B2451")  # frosted glass overlay
    DIVIDER        = get_color_from_hex("#222C58")

    # ----- Brand -----
    PRIMARY        = get_color_from_hex("#00B4FF")  # electric blue
    PRIMARY_DEEP   = get_color_from_hex("#0078FF")
    ACCENT         = get_color_from_hex("#00E5FF")  # cyan
    SECONDARY      = get_color_from_hex("#7C4DFF")  # ambient purple
    HIGHLIGHT      = get_color_from_hex("#1DE9B6")  # mint highlight

    # ----- Status / semantic -----
    GOOD           = get_color_from_hex("#00E676")  # green
    GOOD_BG        = get_color_from_hex("#0A2E1F")
    MODERATE       = get_color_from_hex("#FFC107")  # amber
    MODERATE_BG    = get_color_from_hex("#3A2C0A")
    POOR           = get_color_from_hex("#FF5252")  # red
    POOR_BG        = get_color_from_hex("#3E1616")
    CYAN           = get_color_from_hex("#80DEEA")

    # ----- Text -----
    TEXT_HI        = get_color_from_hex("#F5F8FF")
    TEXT_MED       = get_color_from_hex("#A4B0D6")
    TEXT_LOW       = get_color_from_hex("#6E7AAB")

    # ----- Material palette name mappings (KivyMD) -----
    PRIMARY_PALETTE = "LightBlue"
    ACCENT_PALETTE  = "Cyan"

    # ----- Spacing tokens -----
    RADIUS_LG = 28
    RADIUS_MD = 18
    RADIUS_SM = 10
    ELEV_LO   = 2
    ELEV_HI   = 12

    # ----- Typography helpers -----
    @staticmethod
    def rgba(hex_str: str, alpha: float = 1.0):
        c = get_color_from_hex(hex_str)
        return (*c[:3], alpha)
