"""
screens/about.py — About Creator / Developer Info.
=================================================
Mandatory screen per project brief — prominently credits
the developer Eng. Dhia Sadek Abbas.

Author : Eng. Dhia Sadek Abbas (Telecommunications & Networks Engineer)
"""

from __future__ import annotations

from kivy.metrics import dp
from kivy.uix.scrollview import ScrollView

from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.screen import MDScreen
from kivymd.uix.toolbar import MDTopAppBar

from ui.theme import AppTheme
from widgets.glass_card import GlassCard


class AboutScreen(MDScreen):
    """Standard about / credits screen."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._build()

    # --------------------------------------------------- layout
    def _build(self):
        root = MDBoxLayout(orientation="vertical", md_bg_color=AppTheme.BG_DEEP)
        self.add_widget(root)

        root.add_widget(MDTopAppBar(
            title="About",
            md_bg_color=AppTheme.BG_DEEP,
            specific_text_color=AppTheme.TEXT_HI,
            elevation=0,
        ))

        scroll = ScrollView(do_scroll_x=False, bar_width=0)
        body   = MDBoxLayout(orientation="vertical",
                              padding=[dp(20), dp(16), dp(20), dp(80)],
                              spacing=dp(14),
                              adaptive_height=True)
        scroll.add_widget(body)
        root.add_widget(scroll)

        # ------------------- App hero identity -------------------
        hero = MDBoxLayout(orientation="vertical", spacing=dp(12),
                            adaptive_height=True)
        hero.add_widget(MDLabel(text="AI Network Doctor",
                                  theme_text_color="Custom",
                                  text_color=AppTheme.PRIMARY,
                                  font_style="Headline4", bold=True,
                                  halign="center", adaptive_height=True))
        hero.add_widget(MDLabel(text="v1.0.0 · Built with KivyMD · M3",
                                  theme_text_color="Custom",
                                  text_color=AppTheme.TEXT_MED,
                                  font_style="Caption", halign="center",
                                  adaptive_height=True))
        body.add_widget(GlassCard(content_widget=hero))

        # ------------------- Developer credits (REQUIRED) ---------
        dev = MDBoxLayout(orientation="vertical", spacing=dp(6),
                          adaptive_height=True)
        dev.add_widget(_section("THE CREATOR"))
        dev.add_widget(MDLabel(text="Eng. Dhia Sadek Abbas",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_HI,
                                font_style="Headline6", bold=True,
                                adaptive_height=True))
        dev.add_widget(MDLabel(text="Telecommunications & Networks Engineer",
                                theme_text_color="Custom",
                                text_color=AppTheme.ACCENT,
                                font_style="Subtitle2",
                                adaptive_height=True))
        dev.add_widget(MDLabel(
            text="A network-engineering professional with deep expertise in "
                 "telecommunications infrastructure, RF planning, and "
                 "end-user diagnostics. AI Network Doctor distills that "
                 "knowledge into a fast on-device assistant.",
            theme_text_color="Custom",
            text_color=AppTheme.TEXT_MED,
            font_style="Body2",
            adaptive_height=True))
        body.add_widget(GlassCard(content_widget=dev))

        # ------------------- App description -------------------
        desc = MDBoxLayout(orientation="vertical", spacing=dp(6),
                            adaptive_height=True)
        desc.add_widget(_section("WHAT IT DOES"))
        desc.add_widget(MDLabel(
            text="• One-tap scan of latency, speed, signal & stability\n"
                 "• AI diagnosis in plain English\n"
                 "• Actionable, prioritized troubleshooting steps\n"
                 "• Persistent history of every scan",
            theme_text_color="Custom",
            text_color=AppTheme.TEXT_MED,
            font_style="Body2",
            adaptive_height=True))
        body.add_widget(GlassCard(content_widget=desc))

        # ------------------- Tech stack -------------------
        tech = MDBoxLayout(orientation="vertical", spacing=dp(4),
                            adaptive_height=True)
        tech.add_widget(_section("TECH STACK"))
        tech.add_widget(MDLabel(text="• Python 3.11\n• Kivy 2.3 + KivyMD 1.1 (Material 3)\n"
                                    "• Pyjnius (Android JNI bridge)\n"
                                    "• python-for-android / Buildozer",
                                theme_text_color="Custom",
                                text_color=AppTheme.TEXT_MED,
                                font_style="Body2",
                                adaptive_height=True))
        body.add_widget(GlassCard(content_widget=tech))

        # ------------------- Acknowledgement / License -------------------
        ack = MDBoxLayout(orientation="vertical", spacing=dp(4),
                          adaptive_height=True)
        ack.add_widget(_section("CREDITS & LICENSE"))
        ack.add_widget(MDLabel(
            text="Concept, design, knowledge base and code: "
                 "Eng. Dhia Sadek Abbas.\nReleased under the MIT License.",
            theme_text_color="Custom",
            text_color=AppTheme.TEXT_MED,
            font_style="Body2",
            adaptive_height=True))
        body.add_widget(GlassCard(content_widget=ack))


def _section(title: str) -> MDLabel:
    return MDLabel(text=title,
                   theme_text_color="Custom",
                   text_color=AppTheme.TEXT_LOW,
                   font_style="Caption",
                   adaptive_height=True,
                   size_hint_y=None, height=dp(22))
