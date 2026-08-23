"""
screens/home.py — Dashboard with live gauges and Start Scan.
=============================================================
The hero screen: real-time metric gauges, connection info and a
prominent CTA. Built entirely with code for full control over layout.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

from kivy.animation import Animation
from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFloatingActionButton, MDRaisedButton
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.progressindicator import MDLinearProgressIndicator
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar

from core.ai_analyzer import Diagnosis
from core.diagnostics import NetworkMetrics
from core.scan_controller import ScanController
from ui.theme import AppTheme
from widgets.gauge import AnimatedGauge
from widgets.status_pill import StatusPill
from widgets.glass_card import GlassCard


class HomeScreen(MDScreen):
    """Dashboard — gauges + Start Scan + live status."""

    def __init__(self, scan_controller: ScanController, **kwargs):
        super().__init__(**kwargs)
        self.scan_controller = scan_controller
        self._build()

    # --------------------------------------------------- layout
    def _build(self) -> None:
        root = MDBoxLayout(orientation="vertical", md_bg_color=AppTheme.BG_DEEP)
        self.add_widget(root)

        # ---------- Top App Bar ----------
        bar = MDTopAppBar(
            title="AI Network Doctor",
            md_bg_color=AppTheme.BG_DEEP,
            specific_text_color=AppTheme.TEXT_HI,
            elevation=0,
            right_action_items=[["brain", lambda *_: root.parent.parent.sm.switch_to(
                root.parent.parent.insights_screen, "fade")]],
        )
        root.add_widget(bar)

        # ---------- Scrollable body ----------
        scroll = ScrollView(do_scroll_x=False, bar_width=0)
        body   = MDBoxLayout(orientation="vertical",
                              padding=[dp(16), dp(8), dp(16), dp(120)],
                              spacing=dp(18),
                              adaptive_height=True)
        scroll.add_widget(body)
        root.add_widget(scroll)

        # --------------------------------------------------- hero
        body.add_widget(_section_label("LIVE TELEMETRY"))

        gauges_grid = GridLayout(cols=2, spacing=dp(14), adaptive_height=True,
                                  size_hint_y=None, row_force_default=True, row_default_height=dp(220))

        self.gauge_latency = AnimatedGauge(label="Latency",  unit="ms",
                                            max_value=250, inverse=True)
        self.gauge_speed   = AnimatedGauge(label="Download", unit="Mbps",
                                            max_value=200)
        self.gauge_signal  = AnimatedGauge(label="WiFi RSSI", unit="dBm",
                                            max_value=-30, inverse=True)
        self.gauge_loss    = AnimatedGauge(label="Packet Loss", unit="%",
                                            max_value=10, inverse=True)

        gauges_grid.add_widget(self.gauge_latency)
        gauges_grid.add_widget(self.gauge_speed)
        gauges_grid.add_widget(self.gauge_signal)
        gauges_grid.add_widget(self.gauge_loss)
        body.add_widget(gauges_grid)

        # --------------------------------------------------- connection card
        body.add_widget(_section_label("CONNECTION"))
        self.connection_card = self._build_connection_card()
        body.add_widget(self.connection_card)

        # --------------------------------------------------- verdict & progress
        body.add_widget(_section_label("HEALTH STATUS"))
        self.verdict_row = MDBoxLayout(orientation="horizontal",
                                       adaptive_height=True, spacing=dp(12))
        self.status_pill = StatusPill("Idle", 0)
        self.verdict_row.add_widget(self.status_pill)

        self.progress_bar = MDLinearProgressIndicator(
            value=0, color=AppTheme.PRIMARY,
            track_color=AppTheme.DIVIDER, size_hint_y=None, height=dp(6),
        )
        self.progress_label = MDLabel(text="Tap Start Scan to begin diagnostics",
                                     theme_text_color="Custom",
                                     text_color=AppTheme.TEXT_MED,
                                     font_style="Body2",
                                     adaptive_height=True, halign="left")

        status_card = GlassCard(content_widget=self._status_inner())
        body.add_widget(status_card)

        # ---------- Floating Start Scan button (CTA) ----------
        self.start_button = MDRaisedButton(
            text="START SCAN",
            icon="radar",
            md_bg_color=AppTheme.PRIMARY,
            text_color=(1, 1, 1, 1),
            font_size=dp(16),
            size_hint=(0.86, None),
            height=dp(58),
            pos_hint={"center_x": 0.5, "y": 0.03},
            radius=[29],
            elevation=12,
            on_release=self._handle_start,
        )
        # Use FloatLayout overlay so the button floats above everything.
        float_overlay = FloatLayout(size_hint_y=None, height=dp(86))
        float_overlay.add_widget(self.start_button)
        root.add_widget(float_overlay)

        # Defaults
        Clock.schedule_once(lambda *_: self._set_idle_state(), 0)

    def _status_inner(self):
        box = MDBoxLayout(orientation="vertical", spacing=dp(8))
        box.add_widget(self.verdict_row)
        box.add_widget(self.progress_label)
        box.add_widget(self.progress_bar)
        return box

    def _build_connection_card(self):
        inner = MDBoxLayout(orientation="vertical", spacing=dp(6))
        self.lbl_type  = MDLabel(text="Type:         —", theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_HI, font_style="Body2",
                                  adaptive_height=True)
        self.lbl_ssid  = MDLabel(text="SSID:         —", theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_HI, font_style="Body2",
                                  adaptive_height=True)
        self.lbl_rssi  = MDLabel(text="RSSI:         —", theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_HI, font_style="Body2",
                                  adaptive_height=True)
        self.lbl_rsrp  = MDLabel(text="RSRP:         —", theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_HI, font_style="Body2",
                                  adaptive_height=True)
        for w in (self.lbl_type, self.lbl_ssid, self.lbl_rssi, self.lbl_rsrp):
            inner.add_widget(w)
        return GlassCard(content_widget=inner)

    # --------------------------------------------------- scan lifecycle
    def _handle_start(self, *_):
        if self.scan_controller.is_running():
            return
        self._animate_button(True)

        self.progress_bar.value = 0
        self.progress_label.text = "Initializing…"

        self.scan_controller.start_scan(
            progress_cb=self._on_progress,
            result_cb=self._on_result,
            complete_cb=self._on_complete,
        )

    def _on_progress(self, label: str, pct: float) -> None:
        self.progress_label.text = label
        Animation(value=pct / 100.0, duration=0.3, t="out_quad").start(self.progress_bar)

    def _on_result(self, metrics: NetworkMetrics, diagnosis: Diagnosis) -> None:
        # Gauges
        self.gauge_latency.set_value(metrics.latency_ms, animate=True)
        self.gauge_speed.set_value(metrics.download_mbps, animate=True)
        self.gauge_signal.set_value(-metrics.rssi_dbm, animate=True)
        self.gauge_loss.set_value(metrics.packet_loss_pct, animate=True)

        # Subs
        self.gauge_latency.sub_label = f"Jitter {metrics.jitter_ms:.1f} ms"
        self.gauge_speed.sub_label   = f"Up {metrics.upload_mbps:.1f} Mbps"
        self.gauge_signal.sub_label  = f"{metrics.connection_type}"
        self.gauge_loss.sub_label    = f"Loss {metrics.packet_loss_pct:.1f}%"

        # Connection card
        self.lbl_type.text = f"Type:         {metrics.connection_type}"
        self.lbl_ssid.text = f"SSID:         {metrics.ssid}"
        self.lbl_rssi.text = f"RSSI:         {metrics.rssi_dbm} dBm"
        self.lbl_rsrp.text = f"RSRP:         {metrics.rsrp_dbm} dBm"

        # Verdict pill
        self.status_pill.update(diagnosis.verdict, diagnosis.score)
        self.progress_label.text = f"{diagnosis.verdict} · {diagnosis.head_summary}"

    def _on_complete(self, ok: bool, message: str) -> None:
        self._animate_button(False)
        if not ok and message:
            self.progress_label.text = f"⚠ {message}"

    # --------------------------------------------------- visuals
    def _set_idle_state(self):
        self.gauge_latency.set_value(0, animate=False)
        self.gauge_speed.set_value(0, animate=False)
        self.gauge_signal.set_value(0, animate=False)
        self.gauge_loss.set_value(0, animate=False)
        self.gauge_latency.big_label.text = "— ms"  # type: ignore
        self.gauge_speed.big_label.text   = "— Mbps"  # type: ignore
        self.gauge_signal.big_label.text  = "— dBm"  # type: ignore
        self.gauge_loss.big_label.text    = "— %"  # type: ignore

    def _animate_button(self, scanning: bool):
        if scanning:
            Animation.cancel_all(self.start_button)
            self.start_button.text = "SCANNING…"
            self.start_button.icon = "loading"
            self.start_button.disabled = True
            # Pulsing glow
            anim = _Pulsing(self.start_button,
                            from_a=1.0, to_a=0.5, dur=0.6)
            anim.repeat = True
            anim.start(self.start_button)
        else:
            self.start_button.text = "START SCAN"
            self.start_button.icon = "radar"
            self.start_button.disabled = False
            Animation(opacity=1, duration=0.2).start(self.start_button)


# Helper classes ------------------------------------------------------

class _Pulsing(Animation):
    """Tiny helper to make pulsing animations explicit."""

    def __init__(self, widget, **_kwargs):
        defaults = dict(duration=0.7, t="in_out_quad")
        defaults.update(_kwargs)
        super().__init__(**defaults)


def _section_label(text: str) -> MDLabel:
    lbl = MDLabel(text=text,
                  theme_text_color="Custom",
                  text_color=AppTheme.TEXT_LOW,
                  font_style="Caption",
                  adaptive_height=True,
                  size_hint_y=None, height=dp(22))
    return lbl
