"""
core/log_manager.py — Persistent network scan history.
======================================================
Stores recent scan results in app-private JSON so the user can browse
their telemetry timeline on the 'Network Logs' tab.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

import json
import os
import time
from typing import List, Dict, Optional


class LogManager:
    """Lightweight JSON-backed log store. Thread-safe enough for our probes."""

    MAX_ENTRIES = 25

    def __init__(self, store_path: Optional[str] = None) -> None:
        self._path = store_path or self._default_path()
        self._entries: List[Dict] = []

    # ----------------------------------------------------------- path
    def _default_path(self) -> str:
        from kivy.utils import platform
        from kivy.app import App
        if platform == "android":
            from jnius import autoclass                                  # type: ignore
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            ctx = PythonActivity.mActivity.getApplicationContext()
            # /data/data/<pkg>/files
            files_dir = ctx.getFilesDir().getAbsolutePath()
            return os.path.join(files_dir, "network_history.json")
        # Desktop / dev fallback
        base = App.get_running_app().user_data_dir if App.get_running_app() else os.getcwd()
        return os.path.join(base, "network_history.json")

    # ----------------------------------------------------------- io
    def load(self) -> None:
        if not os.path.exists(self._path):
            self._entries = []
            return
        try:
            with open(self._path, "r", encoding="utf-8") as fh:
                self._entries = json.load(fh)
        except (OSError, json.JSONDecodeError):
            self._entries = []

    def flush(self) -> None:
        try:
            os.makedirs(os.path.dirname(self._path), exist_ok=True)
            tmp = self._path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(self._entries[-self.MAX_ENTRIES:], fh, indent=2)
            os.replace(tmp, self._path)
        except OSError:
            pass

    # ----------------------------------------------------------- ops
    def add(self, entry: Dict) -> None:
        entry["stored_at"] = time.time()
        self._entries.append(entry)
        if len(self._entries) > self.MAX_ENTRIES:
            self._entries = self._entries[-self.MAX_ENTRIES :]
        self.flush()

    def all(self) -> List[Dict]:
        return list(self._entries)

    def clear(self) -> None:
        self._entries.clear()
        self.flush()

    def latest(self) -> Optional[Dict]:
        return self._entries[-1] if self._entries else None
