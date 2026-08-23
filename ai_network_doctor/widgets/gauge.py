"""
widgets/gauge.py — Beautiful animated radial gauge.
==================================================
A custom Kivy widget that draws:
  • Conic background arc
  • Animated progress arc
  • Center value (label + unit)
  • Color shifts based on value thresholds

Used for: Latency, Speed, Signal Strength.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

import math
from typing import Optional

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.graphics import (
    Canvas, Color, Ellipse, Line, Rectangle, RoundedRectangle,
)
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import (
    BooleanProperty, ListProperty, NumericProperty, StringProperty,
)
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget

from ui.theme import AppTheme


_KV = """
<AnimatedGauge>:
    orientation: "vertical"
    padding: [0, 8, 0, 12]
    spacing: dp(4)
    size_hint: (None, None)
    size: dp(160), dp(180)
    canvas.before:
        Color:
            rgba: AppTheme.BG_SURFACE_2[:3] + [0.85]
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [AppTheme.RADIUS_MD]
        Color:
            rgba: AppTheme.PRIMARY[:3] + [0.05]
        Line:
            rounded_rectangle: [self.x, self.y, self.width, self.height, AppTheme.RADIUS_MD]
            width: 1
"""

Builder.load_string(_KV)


class AnimatedGauge(BoxLayout):
    """A radial gauge that renders programmatically on the canvas."""

    value            = NumericProperty(0)        # numeric value
    max_value        = NumericProperty(100)      # maximum scale
    unit             = StringProperty("")
    label            = StringProperty("Gauge")
    sub_label        = StringProperty("")        # tiny line under value
    accent_color     = ListProperty(AppTheme.PRIMARY)
    track_color      = ListProperty([0.12, 0.16, 0.32, 1])
    sweep_duration   = NumericProperty(1.2)
    big_text         = StringProperty("0")
    inverse          = BooleanProperty(False)    # if True, low=green, high=red (latency)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._animated_value = 0.0
        self._dash_offset    = 0

        # Inside the box we stack a Widget (that paints the gauge) + labels.
        from kivy.uix.anchorlayout import AnchorLayout
        wrap = AnchorLayout(anchor_x="center", anchor_y="center")
        self.canvas_widget = Widget(size_hint=(1, None), height=dp(120))
        wrap.add_widget(self.canvas_widget)
        self.add_widget(wrap)

        self.big_label   = Label(text="0", font_size=dp(28),
                                bold=True, color=AppTheme.TEXT_HI,
                                size_hint_y=None, height=dp(36),
                                halign="center", valign="middle")
        self.label_top   = Label(text=self.label, font_size=dp(12),
                                 color=AppTheme.TEXT_MED, halign="center")
        self.sub_label_w = Label(text=self.sub_label, font_size=dp(10),
                                 color=AppTheme.TEXT_LOW, halign="center")

        # Stack below the canvas
        wrap.add_widget(self.label_top)
        wrap.add_widget(self.big_label)
        wrap.add_widget(self.sub_label_w)

        self.bind(value=self._on_value_change,
                  label=self._on_label_change,
                  sub_label=self._on_sub_change)
        self._canvas_bind_event = Clock.create_trigger(self._redraw, 0)
        self.canvas_widget.bind(pos=self._canvas_bind_event,
                                  size=self._canvas_bind_event)
        Clock.schedule_once(self._redraw, 0)

    # --------------------------------------------------- public helpers
    def set_value(self, value: float, animate: bool = True) -> None:
        """Efficiently animates between old and new values."""
        if animate:
            anim = Animation(_animated_value=float(value), duration=self.sweep_duration,
                             t="out_cubic")
            anim.bind(on_progress=lambda *_: self._repaint_text())
            anim.start(self)
        else:
            self._animated_value = float(value)
            self._repaint_text()
            self._redraw()

    # --------------------------------------------------- internal
    def _on_value_change(self, *_):
        self.set_value(self.value)

    def _on_label_change(self, *_):
        self.label_top.text = self.label

    def _on_sub_change(self, *_):
        self.sub_label_w.text = self.sub_label

    def _repaint_text(self):
        txt = f"{self._animated_value:.{1 if self._animated_value < 10 else 0}f}"
        self.big_label.text = f"{txt} {self.unit}".strip()
        self.big_text = txt

    def _redraw(self, *_):
        cw = self.canvas_widget
        cw.canvas.clear()

        with cw.canvas:
            cx = cw.x + cw.width / 2
            cy = cw.y + cw.height / 2
            radius = min(cw.width, cw.height) / 2 - dp(8)
            stroke = dp(10)

            # ---- track ----
            Color(*self.track_color)
            Line(circle=(cx, cy, radius), width=stroke)

            # ---- progress arc ----
            pct = max(0.0,
                      min(1.0,
                          self._animated_value / self.max_value
                          if self.max_value > 0 else 0))
            if self.inverse:
                pct = 1.0 - pct

            start_angle = 135
            sweep       = 270
            end_angle   = start_angle + sweep * pct

            Color(*self._current_color())
            Line(circle=(cx, cy, radius, start_angle, end_angle), width=stroke)

            # ---- glow dot at tip ----
            tip_x = cx + radius * math.cos(math.radians(end_angle - 90))
            tip_y = cy + radius * math.sin(math.radians(end_angle - 90))
            Color(*self._current_color())
            Ellipse(pos=(tip_x - dp(5), tip_y - dp(5)),
                    size=(dp(10), dp(10)))

            # inner soft halo
            Color(*self.accent_color[:3] + [0.10])
            Ellipse(pos=(cx - radius / 2, cy - radius / 2),
                    size=(radius, radius))

    def _current_color(self):
        # Threshold-driven color: green/amber/red
        ratio = self._animated_value / self.max_value if self.max_value else 0
        if self.inverse:
            ratio = 1 - ratio
        if ratio < 0.5:
            return AppTheme.GOOD
        if ratio < 0.8:
            return AppTheme.MODERATE
        return AppTheme.POOR
