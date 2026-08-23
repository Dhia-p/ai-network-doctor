"""
core/ai_analyzer.py — Rule-based AI diagnosis engine
=====================================================
Translates raw `NetworkMetrics` into a human-readable verdict,
root-cause breakdown and actionable recommendations.

This is *not* LLM-based on-device (kept lightweight), but uses a curated
expert-rules-knowledge-base to feel "intelligent" and trustworthy.

Author : Eng. Dhia Sadek Abbas
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Optional

from core.diagnostics import NetworkMetrics
from data.troubleshooting import TROUBLESHOOTING_KB


# ----------------------------------------------------------------- models
@dataclass
class Recommendation:
    icon: str          # kivymd icon name
    title: str
    detail: str
    priority: int      # 1=highest


@dataclass
class Diagnosis:
    verdict: str                # "Excellent" | "Good" | "Moderate" | "Poor"
    score: int                  # 0-100 network health score
    head_summary: str           # one-liner in plain English
    issues: List[Dict] = field(default_factory=list)
    recommendations: List[Recommendation] = field(default_factory=list)
    positives: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict:
        return {
            "verdict": self.verdict,
            "score": self.score,
            "head_summary": self.head_summary,
            "issues": self.issues,
            "recommendations": [r.__dict__ for r in self.recommendations],
            "positives": self.positives,
        }


# ----------------------------------------------------------------- main API
class AIAnalyzer:
    """Stateless analyzer. Pass metrics in, get rich Diagnosis out."""

    # ------- severity thresholds -------
    T_LAT_MS    = {"good": 60, "mod": 150, "poor": 250}
    T_JITTER    = {"good": 10, "mod": 30,  "poor": 60}
    T_LOSS      = {"good": 1,  "mod": 3,   "poor": 8}
    T_DOWN      = {"good": 50, "mod": 15,  "poor": 5}    # Mbps
    T_RSSI      = {"good": -60, "mod": -75, "poor": -85}
    T_RSRP      = {"good": -100, "mod": -110, "poor": -120}

    # --------------------------------------------------------------------- main
    def analyze(self, metrics: NetworkMetrics) -> Diagnosis:
        issues: List[Dict] = []
        recs: List[Recommendation] = []
        positives: List[str] = []
        score = 100

        # ---------------- latency / jitter / loss ----------------
        sev, msg = self._sev_latency(metrics.latency_ms)
        if sev != "good":
            delta = (metrics.latency_ms - self.T_LAT_MS["good"]) / self.T_LAT_MS["good"]
            score -= max(5, int(delta * 20))
            issues.append({"key": "high_latency",
                            "severity": sev,
                            "title": "High Latency",
                            "value": f"{metrics.latency_ms:.0f} ms",
                            "ai_explanation":
                                TROUBLESHOOTING_KB["high_latency"]["description"]
                                .format(latency_ms=f"{metrics.latency_ms:.0f}")})
            for r in TROUBLESHOOTING_KB["high_latency"]["recommendations"]:
                recs.append(Recommendation(**r, priority=2))
        else:
            positives.append(f"Latency is excellent ({metrics.latency_ms:.0f} ms).")

        sev, msg = self._sev_jitter(metrics.jitter_ms)
        if sev != "good":
            issues.append({"key": "jitter",
                           "severity": sev,
                           "title": "Connection Jitter",
                           "value": f"{metrics.jitter_ms:.1f} ms",
                           "ai_explanation": msg})
            for r in TROUBLESHOOTING_KB["jitter"]["recommendations"]:
                recs.append(Recommendation(**r, priority=3))
            score -= 8

        sev, msg = self._sev_loss(metrics.packet_loss_pct)
        if sev != "good":
            issues.append({"key": "packet_loss",
                           "severity": sev,
                           "title": "Packet Loss",
                           "value": f"{metrics.packet_loss_pct:.1f} %",
                           "ai_explanation": msg})
            for r in TROUBLESHOOTING_KB["packet_loss"]["recommendations"]:
                recs.append(Recommendation(**r, priority=1))
            score -= 15
        else:
            positives.append("No noticeable packet loss on your link.")

        # ---------------- speed ----------------
        sev, msg = self._sev_speed(metrics.download_mbps)
        if sev != "good":
            issues.append({"key": "slow_download",
                           "severity": sev,
                           "title": "Slow Download Throughput",
                           "value": f"{metrics.download_mbps:.1f} Mbps",
                           "ai_explanation": msg})
            for r in TROUBLESHOOTING_KB["slow_download"]["recommendations"]:
                recs.append(Recommendation(**r, priority=2))
            score -= 18
        elif metrics.download_mbps > 100:
            positives.append(f"Blazing-fast download throughput ({metrics.download_mbps:.0f} Mbps).")

        # ---------------- signal ----------------
        if metrics.connection_type.lower().startswith("wifi"):
            sev, msg = self._sev_rssi(metrics.rssi_dbm)
            if sev != "good":
                issues.append({"key": "weak_signal",
                               "severity": sev,
                               "title": "Weak WiFi Signal",
                               "value": f"{metrics.rssi_dbm} dBm",
                               "ai_explanation":
                                   TROUBLESHOOTING_KB["weak_signal"]["description"]
                                   .format(rssi=metrics.rssi_dbm)})
                for r in TROUBLESHOOTING_KB["weak_signal"]["recommendations"]:
                    recs.append(Recommendation(**r, priority=1))
                score -= 12
            else:
                positives.append(f"WiFi signal is healthy ({metrics.rssi_dbm} dBm).")

        elif metrics.connection_type.lower().startswith(("cell", "mobile")):
            sev, msg = self._sev_rsrp(metrics.rsrp_dbm)
            if sev != "good":
                issues.append({"key": "weak_cellular",
                               "severity": sev,
                               "title": "Weak Cellular Signal",
                               "value": f"{metrics.rsrp_dbm} dBm RSRP",
                               "ai_explanation":
                                   TROUBLESHOOTING_KB["weak_cellular"]["description"]
                                   .format(rsrp=metrics.rsrp_dbm)})
                for r in TROUBLESHOOTING_KB["weak_cellular"]["recommendations"]:
                    recs.append(Recommendation(**r, priority=1))
                score -= 14

        # -------------------------------------------------- summary
        score = max(0, min(100, score))

        if score >= 85:
            verdict, summary = "Excellent", "Everything looks healthy — your network is dialed in."
        elif score >= 65:
            verdict, summary = "Good", "Your network is functional with minor room for improvement."
        elif score >= 45:
            verdict, summary = "Moderate", "Noticeable issues detected. Check the recommendations below."
        else:
            verdict, summary = "Poor", "Your network is significantly degraded. Run the suggested fixes."

        # Keep only top-5 recommendations, prioritized
        recs.sort(key=lambda r: r.priority)
        recs = recs[:5]

        return Diagnosis(
            verdict=verdict,
            score=score,
            head_summary=summary,
            issues=issues,
            recommendations=recs,
            positives=positives,
        )

    # ----------------------------------------------------------------- severity helpers
    def _sev(self, value, table) -> str:
        if value <= table["good"]:
            return "good"
        if value <= table["mod"]:
            return "moderate"
        return "poor"

    def _sev_latency(self, val):
        s = self._sev(val, self.T_LAT_MS)
        if s == "good":
            return s, ""
        return s, f"Ping of {val:.0f}ms is above the recommended ≤60 ms."

    def _sev_jitter(self, val):
        if val <= self.T_JITTER["good"]:
            return "good", ""
        if val <= self.T_JITTER["mod"]:
            return "moderate", f"Jitter of {val:.1f}ms can cause unstable audio/video."
        return "poor", f"Severe jitter ({val:.1f}ms) will disrupt real-time apps."

    def _sev_loss(self, val):
        if val <= self.T_LOSS["good"]:
            return "good", ""
        if val <= self.T_LOSS["mod"]:
            return "moderate", f"{val:.1f}% packet loss — borderline for video calls."
        return "poor", f"{val:.1f}% packet loss — connection is unstable."

    def _sev_speed(self, val):
        if val >= self.T_DOWN["good"]:
            return "good", ""
        if val >= self.T_DOWN["mod"]:
            return "moderate", f"Download speed of {val:.1f} Mbps is below modern expectations."
        return "poor", f"Severely slow download ({val:.1f} Mbps)."

    def _sev_rssi(self, val):
        # Higher is better for RSSI
        if val >= self.T_RSSI["good"]:
            return "good", ""
        if val >= self.T_RSSI["mod"]:
            return "moderate", f"Signal of {val} dBm is marginal."
        return "poor", f"Weak signal of {val} dBm — expect disconnects."

    def _sev_rsrp(self, val):
        if val >= self.T_RSRP["good"]:
            return "good", ""
        if val >= self.T_RSRP["mod"]:
            return "moderate", f"RSRP {val} dBm is borderline."
        return "poor", f"RSRP {val} dBm — you'll see slowdowns."
