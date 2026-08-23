"""
core/scan_controller.py — Orchestrates a full diagnostic scan.
============================================================
Runs the heavy work off-thread and dispatches updates to the UI
through a Kivy-friendly callback queue.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

import threading
from typing import Callable, Dict, List, Optional

from kivy.clock import Clock

from core.ai_analyzer import AIAnalyzer, Diagnosis
from core.diagnostics import NetworkDiagnostics, NetworkMetrics
from core.log_manager import LogManager


# Callback type alias
ProgressCb  = Callable[[str, float], None]   # (label, 0..100)
ResultCb    = Callable[[NetworkMetrics, Diagnosis], None]
CompleteCb  = Callable[[bool, str], None]    # (ok, message)


class ScanController:
    """Owns the scanning lifecycle. One instance per app."""

    def __init__(self, log_manager: LogManager) -> None:
        self._diagnostics = NetworkDiagnostics()
        self._analyzer    = AIAnalyzer()
        self._log_manager = log_manager

        self._thread: Optional[threading.Thread] = None
        self._cancel_flag = threading.Event()
        self._is_running  = False

    # ----------------------------------------------------------------- API
    def is_running(self) -> bool:
        return self._is_running

    def cancel(self) -> None:
        if self._is_running:
            self._cancel_flag.set()

    def start_scan(
        self,
        progress_cb: ProgressCb,
        result_cb: ResultCb,
        complete_cb: CompleteCb,
    ) -> bool:
        if self._is_running:
            complete_cb(False, "Scan already in progress.")
            return False
        self._cancel_flag.clear()
        self._is_running = True

        def worker():
            try:
                Clock.schedule_once(lambda _: progress_cb("Initializing telemetry…", 5.0), 0)
                Clock.schedule_once(lambda _: progress_cb("Reading signal metrics…", 20.0), 0)

                # --- signal ---
                metrics = NetworkMetrics()
                if self._cancel_flag.is_set(): return
                self._diagnostics._measure_signal(metrics)
                Clock.schedule_once(lambda _: progress_cb("Measuring latency & jitter…", 40.0), 0)

                # --- latency ---
                if self._cancel_flag.is_set(): return
                try:
                    self._diagnostics._measure_latency(metrics)
                except Exception:
                    self._diagnostics._fallback_latency(metrics)
                Clock.schedule_once(lambda _: progress_cb("Probing download/upload…", 65.0), 0)

                # --- speed ---
                if self._cancel_flag.is_set(): return
                try:
                    self._diagnostics._measure_speed(metrics)
                except Exception:
                    self._diagnostics._fallback_speed(metrics)
                Clock.schedule_once(lambda _: progress_cb("Compiling AI diagnosis…", 88.0), 0)

                # --- AI ---
                if self._cancel_flag.is_set(): return
                diagnosis = self._analyzer.analyze(metrics)

                # --- persist ---
                self._log_manager.add({
                    "metrics": metrics.to_dict(),
                    "diagnosis": diagnosis.to_dict(),
                })

                # --- UI push ---
                Clock.schedule_once(lambda _: result_cb(metrics, diagnosis), 0)
                Clock.schedule_once(lambda _: progress_cb("Done.", 100.0), 0)
                Clock.schedule_once(lambda _: complete_cb(True, "Scan complete."), 0)

            except Exception as exc:
                Clock.schedule_once(lambda _: complete_cb(False, str(exc)), 0)
            finally:
                self._is_running = False

        self._thread = threading.Thread(target=worker, daemon=True, name="AIScanThread")
        self._thread.start()
        return True
