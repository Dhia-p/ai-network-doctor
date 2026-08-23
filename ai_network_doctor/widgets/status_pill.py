"""
widgets/status_pill.py — Compact "verdict" pill with status color.
===============================================================
Used on the home dashboard and insights tab header.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

from kivymd.uix.label import MDIcon

from ui.theme import AppTheme


_KV = """
<StatusPill>:
    size_hint: (None, None)
    height: dp(34)
    padding: [dp(14), dp(6)]
    spacing: dp(8)
    radius: [17]
"""

Builder.load_string(_KV)


class StatusPill(BoxLayout):
    """Render a rounded status pill: [icon] VERDICT."""

    def __init__(self, verdict: str = "Unknown", score: int = 0, **kwargs):
        super().__init__(**kwargs)
        self._configure(verdict, score)

    def update(self, verdict: str, score: int) -> None:
        # Remove and re-add children for simplicity.
        self.clear_widgets()
        self._configure(verdict, score)

    def _configure(self, verdict: str, score: int):
        self.bg_color = self._pick_bg(verdict)
        fg_color      = self._pick_fg(verdict)
        icon_name     = self._pick_icon(verdict)

        with self.canvas.before:
            from kivy.graphics import Color, RoundedRectangle
            Color(*self.bg_color)
            self._rrect = RoundedRectangle(pos=self.pos, size=self.size,
                                           radius=[17])
        self.bind(pos=self._update_rect, size=self._update_rect)

        self.add_widget(MDIcon(icon=icon_name, theme_text_color="Custom",
                               text_color=fg_color,
                               font_size=dp(18)))
        txt = f"{verdict.upper()} · {score}/100"
        self.add_widget(Label(text=txt, color=fg_color, bold=True,
                              font_size=dp(13)))

    def _update_rect(self, *_):
        self._rrect.pos = self.pos
        self._rrect.size = self.size

    # ---------------- helpers
    def _pick_bg(self, verdict):
        verdict = (verdict or "").lower()
        if verdict in ("excellent", "good"):
            return AppTheme.GOOD_BG[:3] + [0.85]
        if verdict == "moderate":
            return AppTheme.MODERATE_BG[:3] + [0.85]
        if verdict == "poor":
            return AppTheme.POOR_BG[:3] + [0.85]
        return AppTheme.GLASS_TINT[:3] + [0.85]

    def _pick_fg(self, verdict):
        verdict = (verdict or "").lower()
        if verdict in ("excellent", "good"):
            return AppTheme.GOOD
        if verdict == "moderate":
            return AppTheme.MODERATE
        if verdict == "poor":
            return AppTheme.POOR
        return AppTheme.TEXT_HI

    def _pick_icon(self, verdict):
        verdict = (verdict or "").lower()
        if verdict in ("excellent", "good"):
            return "check-decagram"
        if verdict == "moderate":
            return "alert"
        if verdict == "poor":
            return "close-octagon"
        return "help-circle"
