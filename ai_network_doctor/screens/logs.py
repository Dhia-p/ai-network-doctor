"""
screens/logs.py — Network scan history.
======================================
ListView of past scans (verdict, date, key metrics).
Tapping an entry opens a detail dialog.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

import time

from kivy.metrics import dp
from kivy.uix.scrollview import ScrollView

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.label import MDLabel
from kivymd.uix.list import MDList, OneLineListItem, TwoLineListItem
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar

from core.log_manager import LogManager
from ui.theme import AppTheme
from widgets.glass_card import GlassCard


class LogsScreen(MDScreen):
    def __init__(self, log_manager: LogManager, **kwargs):
        super().__init__(**kwargs)
        self.log_manager = log_manager
        self._build()

    def _build(self):
        root = MDBoxLayout(orientation="vertical", md_bg_color=AppTheme.BG_DEEP)
        self.add_widget(root)

        root.add_widget(MDTopAppBar(
            title="Network Logs",
            md_bg_color=AppTheme.BG_DEEP,
            specific_text_color=AppTheme.TEXT_HI,
            elevation=0,
            right_action_items=[["trash-can-outline", lambda *_: self._clear_logs()]],
        ))

        scroll = ScrollView(do_scroll_x=False, bar_width=0)
        self.list_holder = MDList(padding=[dp(16), dp(8), dp(16), dp(80)],
                                   adaptive_height=True)
        scroll.add_widget(self.list_holder)
        root.add_widget(scroll)

    # --------------------------------------------------- refresh
    def on_enter(self, *args):
        self._refresh()

    def _refresh(self):
        self.list_holder.clear_widgets()
        entries = list(reversed(self.log_manager.all()))
        if not entries:
            self.list_holder.add_widget(_empty_placeholder())
            return
        for idx, entry in enumerate(entries, start=0):
            diag = entry["diagnosis"]
            mt   = entry["metrics"]
            ts   = entry.get("stored_at", entry["metrics"]["timestamp"])
            when = time.strftime("%b %d · %H:%M", time.localtime(ts))

            row = TwoLineListItem(
                text=f"[{diag['verdict']}] {mt['download_mbps']:.0f} Mbps · "
                     f"{mt['latency_ms']:.0f} ms",
                secondary_text=f"{when} · {mt['connection_type']} · RSSI {mt['rssi_dbm']} dBm",
                bg_color=AppTheme.BG_SURFACE_2[:3] + [0.55],
                theme_text_color="Custom",
                text_color=AppTheme.TEXT_HI,
                secondary_theme_text_color="Custom",
                secondary_text_color=AppTheme.TEXT_MED,
                on_release=lambda *_, i=idx, e=entry: self._show_details(e),
            )
            self.list_holder.add_widget(row)

    # --------------------------------------------------- helpers
    def _clear_logs(self):
        self.log_manager.clear()
        self._refresh()

    def _show_details(self, entry: dict):
        diag = entry["diagnosis"]
        mt   = entry["metrics"]
        body = MDBoxLayout(orientation="vertical", spacing=dp(8),
                            adaptive_height=True, padding=dp(8))
        body.add_widget(MDLabel(text=f"Verdict:   {diag['verdict']} · {diag['score']}/100",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_HI,
                                font_style="Subtitle1", adaptive_height=True))
        body.add_widget(MDLabel(text=f"Download:  {mt['download_mbps']:.1f} Mbps",
                                font_style="Body2",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED, adaptive_height=True))
        body.add_widget(MDLabel(text=f"Upload:    {mt['upload_mbps']:.1f} Mbps",
                                font_style="Body2",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED, adaptive_height=True))
        body.add_widget(MDLabel(text=f"Latency:   {mt['latency_ms']:.0f} ms (jitter {mt['jitter_ms']:.1f})",
                                font_style="Body2",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED, adaptive_height=True))
        body.add_widget(MDLabel(text=f"Loss:      {mt['packet_loss_pct']:.1f} %",
                                font_style="Body2",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED, adaptive_height=True))
        body.add_widget(MDLabel(text=f"Signal:    RSSI {mt['rssi_dbm']} dBm · RSRP {mt['rsrp_dbm']} dBm",
                                font_style="Body2",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED, adaptive_height=True))
        body.add_widget(MDLabel(text=f"AI:        {diag['head_summary']}",
                                font_style="Body2",
                                theme_text_color="Custom",
                                text_color=AppTheme.ACCENT, adaptive_height=True))

        self._dialog = MDDialog(
            title="Scan Detail",
            type="custom",
            content_cls=body,
            buttons=[MDRaisedButton(text="CLOSE",
                                     md_bg_color=AppTheme.PRIMARY,
                                     text_color=(1, 1, 1, 1),
                                     on_release=lambda *_: self._dialog.dismiss())],
            radius=[AppTheme.RADIUS_LG, AppTheme.RADIUS_LG, 0, 0],
        )
        self._dialog.open()


def _empty_placeholder() -> MDLabel:
    lbl = MDLabel(text="No scans yet.\nRun a scan to start logging.",
                  halign="center",
                  theme_text_color="Custom",
                  text_color=AppTheme.TEXT_MED,
                  font_style="Body1",
                  adaptive_height=True)
    return lbl
