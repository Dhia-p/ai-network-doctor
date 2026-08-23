"""
AI Network Doctor - Main Application class.
============================================
Boots the MDApp, configures Material Design 3 dark theme,
and provides cross-screen services (log manager, scan controller).

Author : Eng. Dhia Sadek Abbas (Telecommunications & Networks Engineer)
"""

from __future__ import annotations

import os
from typing import Optional

from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.utils import platform

from core.log_manager import LogManager
from core.scan_controller import ScanController
from ui.theme import AppTheme

# Screen modules import the SM exposed by this module.
from kivy.uix.screenmanager import ScreenManager


class AINetworkDoctorApp(MDApp):
    """Top-level MDApp subclassing Kivy's lifecycle."""

    log_manager: LogManager
    scan_controller: ScanController

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.log_manager = LogManager()
        self.scan_controller = ScanController(log_manager=self.log_manager)
        self.title = "AI Network Doctor"

    # ------------------------------------------------------------------ build
    def build(self):
        # --- Window-level sizing (mobile friendly) ---
        Window.size = (dp(390), dp(844))  # mock iPhone-13 portrait on desktop
        if platform != "android":
            Window.softinput_mode = "below_target"

        # --- Material Design 3 Dark theme palette ---
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = AppTheme.PRIMARY_PALETTE
        self.theme_cls.accent_palette = AppTheme.ACCENT_PALETTE
        self.theme_cls.material_style = "M3"
        self.theme_cls.dynamic_color = False  # we ship our own brand palette

        # Load global KV (fonts, colors, helpers)
        Builder.load_file(os.path.join("ui", "style.kv"))

        # --- Root widget (deck-style bottom navigation) ---
        from screens.shell import AppShell
        self.root = AppShell(scan_controller=self.scan_controller,
                             log_manager=self.log_manager)
        return self.root

    # -------------------------------------------------------------- lifecycle
    def on_start(self) -> None:
        """Load previously stored network logs (if any) and kick off a hint."""
        self.log_manager.load()

    def on_pause(self) -> bool:
        """Persist in-memory logs when Android suspends the app."""
        self.log_manager.flush()
        return True

    def on_stop(self) -> None:
        self.log_manager.flush()


# Singleton accessor — convenient for screens that need to push dialogs.
def get_app() -> AINetworkDoctorApp:
    return MDApp.get_running_app()  # type: ignore[return-value]
