"""
screens/insights.py — Latest AI diagnosis (issues + recommendations).
=====================================================================
Subscribes to log updates and re-renders when a new scan finishes.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

from typing import Optional

from kivy.clock import Clock
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar

from core.log_manager import LogManager
from core.scan_controller import ScanController
from ui.theme import AppTheme
from widgets.glass_card import GlassCard
from widgets.status_pill import StatusPill


class InsightsScreen(MDScreen):
    def __init__(self, scan_controller: ScanController,
                 log_manager: LogManager, **kwargs):
        super().__init__(**kwargs)
        self.scan_controller = scan_controller
        self.log_manager = log_manager
        self._latest_idx = 0
        self._build()
        Clock.schedule_once(self._refresh_from_log, 0)

    # --------------------------------------------------- layout
    def _build(self):
        root = MDBoxLayout(orientation="vertical", md_bg_color=AppTheme.BG_DEEP)
        self.add_widget(root)

        root.add_widget(MDTopAppBar(
            title="AI Insights",
            md_bg_color=AppTheme.BG_DEEP,
            specific_text_color=AppTheme.TEXT_HI,
            elevation=0,
        ))

        scroll = ScrollView(do_scroll_x=False, bar_width=0)
        self.body = MDBoxLayout(orientation="vertical",
                                padding=[dp(16), dp(8), dp(16), dp(80)],
                                spacing=dp(14),
                                adaptive_height=True)
        scroll.add_widget(self.body)
        root.add_widget(scroll)

    # --------------------------------------------------- refresh
    def on_enter(self, *args):
        self._refresh_from_log()

    def on_leave(self, *args):
        self._latest_idx = len(self.log_manager.all()) - 1

    def _refresh_from_log(self, *_):
        self.body.clear_widgets()
        latest = self.log_manager.latest()
        if not latest:
            self._show_empty_state()
            return
        diag = latest["diagnosis"]
        metrics = latest["metrics"]

        # ---- verdict hero ----
        self.body.add_widget(_section_caption("OVERALL VERDICT"))
        hero_inner = MDBoxLayout(orientation="vertical", spacing=dp(8))
        pill = StatusPill(diag["verdict"], diag["score"])
        hero_inner.add_widget(pill)
        hero_inner.add_widget(MDLabel(text=diag["head_summary"],
                                       theme_text_color="Custom",
                                       text_color=AppTheme.TEXT_HI,
                                       font_style="Body1",
                                       adaptive_height=True))
        self.body.add_widget(GlassCard(content_widget=hero_inner))

        # ---- positives ----
        if diag.get("positives"):
            self.body.add_widget(_section_caption("WHAT'S WORKING"))
            pos_inner = MDBoxLayout(orientation="vertical", spacing=dp(6))
            for p in diag["positives"]:
                pos_inner.add_widget(_bullet(p, "check-circle", AppTheme.GOOD))
            self.body.add_widget(GlassCard(content_widget=pos_inner))

        # ---- issues ----
        if diag.get("issues"):
            self.body.add_widget(_section_caption("ISSUES DETECTED"))
            for issue in diag["issues"]:
                self.body.add_widget(self._render_issue(issue))

        # ---- recommendations ----
        if diag.get("recommendations"):
            self.body.add_widget(_section_caption("WHAT TO DO"))
            for rec in diag["recommendations"]:
                self.body.add_widget(self._render_recommendation(rec))

    # --------------------------------------------------- helpers
    def _render_issue(self, issue: dict) -> GlassCard:
        inner = MDBoxLayout(orientation="vertical", spacing=dp(6))
        row = MDBoxLayout(orientation="horizontal", spacing=dp(8),
                           adaptive_height=True)
        row.add_widget(MDLabel(text=issue["title"],
                              theme_text_color="Custom",
                              text_color=AppTheme.TEXT_HI,
                              font_style="Subtitle1", bold=True,
                              adaptive_height=True))
        row.add_widget(MDLabel(text=issue["value"],
                              theme_text_color="Custom",
                              text_color=_sev_color(issue["severity"]),
                              font_style="Body2",
                              adaptive_height=True))
        inner.add_widget(row)
        inner.add_widget(MDLabel(text=issue["ai_explanation"],
                                  theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_MED,
                                  font_style="Body2",
                                  adaptive_height=True))
        return GlassCard(content_widget=inner)

    def _render_recommendation(self, rec: dict) -> GlassCard:
        inner = MDBoxLayout(orientation="horizontal", spacing=dp(12),
                             adaptive_height=True)
        from kivymd.uix.label import MDIcon
        icon_w = MDIcon(icon=rec["icon"], theme_text_color="Custom",
                         text_color=AppTheme.PRIMARY, font_size=dp(26))
        col = MDBoxLayout(orientation="vertical", spacing=dp(2),
                           adaptive_height=True)
        col.add_widget(MDLabel(text=rec["title"],
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_HI,
                                font_style="Subtitle2", bold=True,
                                adaptive_height=True))
        col.add_widget(MDLabel(text=rec["detail"],
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED,
                                font_style="Body2",
                                adaptive_height=True))
        inner.add_widget(icon_w)
        inner.add_widget(col)
        return GlassCard(content_widget=inner)

    def _show_empty_state(self):
        inner = MDBoxLayout(orientation="vertical", spacing=dp(8),
                             adaptive_height=True)
        inner.add_widget(MDLabel(text="No Scan Yet",
                                  theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_HI,
                                  font_style="Headline6", halign="center",
                                  adaptive_height=True))
        inner.add_widget(MDLabel(text="Run a scan from the Home tab to see\nAI insights and recommendations here.",
                                  theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_MED,
                                  font_style="Body2", halign="center",
                                  adaptive_height=True))
        self.body.add_widget(GlassCard(content_widget=inner))


# ---------------------------------------------------------------- helpers
def _section_caption(text: str) -> MDLabel:
    return MDLabel(text=text,
                   theme_text_color="Custom",
                   text_color=AppTheme.TEXT_LOW,
                   font_style="Caption",
                   adaptive_height=True,
                   size_hint_y=None, height=dp(22))


def _bullet(text: str, icon: str, color) -> BoxLayout:
    row = MDBoxLayout(orientation="horizontal", spacing=dp(8),
                       adaptive_height=True)
    from kivymd.uix.label import MDIcon
    row.add_widget(MDIcon(icon=icon, theme_text_color="Custom",
                          text_color=color, font_size=dp(20)))
    row.add_widget(MDLabel(text=text,
                           theme_text_color="Custom",
                           text_color=AppTheme.TEXT_HI,
                           theme_font_style="Custom",
                           font_style="Body2",
                           adaptive_height=True))
    return row


def _sev_color(severity: str):
    s = (severity or "").lower()
    if s == "moderate":
        return AppTheme.MODERATE
    if s == "poor":
        return AppTheme.POOR
    return AppTheme.GOOD
