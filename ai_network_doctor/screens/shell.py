"""
screens/shell.py — Bottom navigation shell.
==========================================
The top-level widget that hosts the four screens (Home, Logs, Insights, About)
and exposes the Material 3 NavigationBar at the bottom.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations
from typing import Optional

from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout

from kivymd.uix.bottomnavigation import MDBottomNavigation, MDBottomNavigationItem
from kivymd.uix.screenmanager import MDScreenManager

from core.log_manager import LogManager
from core.scan_controller import ScanController
from screens.home import HomeScreen
from screens.insights import InsightsScreen
from screens.logs import LogsScreen
from screens.about import AboutScreen
from ui.theme import AppTheme


class AppShell(BoxLayout):
    """Top-level shell — horizontal/vertical layouts with bottom bar."""

    def __init__(self, scan_controller: ScanController,
                 log_manager: LogManager, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.scan_controller = scan_controller
        self.log_manager = log_manager

        # ----- The shared ScreenManager -----
        self.sm = MDScreenManager()
        self.home_screen     = HomeScreen(name="home", scan_controller=scan_controller)
        self.insights_screen = InsightsScreen(name="insights", scan_controller=scan_controller,
                                               log_manager=log_manager)
        self.logs_screen     = LogsScreen(name="logs", log_manager=log_manager)
        self.about_screen    = AboutScreen(name="about")

        for s in (self.home_screen, self.insights_screen,
                  self.logs_screen, self.about_screen):
            self.sm.add_widget(s)

        # ----- Bottom Navigation -----
        nav = MDBottomNavigation(
            panel_color=AppTheme.BG_SURFACE,
            text_color_active=AppTheme.PRIMARY,
            text_color_normal=AppTheme.TEXT_MED,
            selected_color_background=AppTheme.GLASS_TINT,
            radius=AppTheme.RADIUS_LG,
            elevation=8,
        )

        nav.add_widget(MDBottomNavigationItem(
            name="nav_home",
            text="Home",
            icon="radar",
            on_tab_press=lambda *_: self.sm.current == "home" or self.sm.switch_to(self.home_screen, "slide"),
        ))
        nav.add_widget(MDBottomNavigationItem(
            name="nav_insights",
            text="AI Insights",
            icon="brain",
            on_tab_press=lambda *_: self.sm.switch_to(self.insights_screen, "fade"),
        ))
        nav.add_widget(MDBottomNavigationItem(
            name="nav_logs",
            text="Logs",
            icon="history",
            on_tab_press=lambda *_: self.sm.switch_to(self.logs_screen, "slide"),
        ))
        nav.add_widget(MDBottomNavigationItem(
            name="nav_about",
            text="About",
            icon="information-outline",
            on_tab_press=lambda *_: self.sm.switch_to(self.about_screen, "fade"),
        ))

        self.add_widget(self.sm)
        self.add_widget(nav)
