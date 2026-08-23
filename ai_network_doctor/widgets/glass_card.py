"""
widgets/glass_card.py — Frosted-glass card container.
=====================================================
Wraps an MDCard with subtle gradient + thin border,
giving the modern "glassmorphism" look.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout

from kivymd.uix.card import MDCard

from ui.theme import AppTheme


_KV = """
<GlassCard>:
    md_bg_color: 0, 0, 0, 0
    padding: dp(16)
    radius: [AppTheme.RADIUS_LG]
    elevation: 0
    canvas.before:
        Color:
            rgba: AppTheme.BG_SURFACE_2[:3] + [0.78]
        RoundedRectangle:
            pos: self.x + dp(1), self.y + dp(1)
            size: self.width - dp(2), self.height - dp(2)
            radius: [AppTheme.RADIUS_LG]
        Color:
            rgba: AppTheme.PRIMARY[:3] + [0.18]
        Line:
            rounded_rectangle: [self.x + dp(1), self.y + dp(1),
                                  self.width - dp(2), self.height - dp(2),
                                  AppTheme.RADIUS_LG, AppTheme.RADIUS_LG]
            width: 1
"""

Builder.load_string(_KV)


class GlassCard(MDCard):
    """Use exactly like an MDCard; just pre-applies the glass aesthetic."""

    def __init__(self, content_widget=None, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.size_hint_y = None
        if content_widget is not None:
            self.add_widget(content_widget)
