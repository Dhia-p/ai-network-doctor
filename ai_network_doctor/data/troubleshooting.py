"""
data/troubleshooting.py — Curated knowledge base of network fixes.
===================================================================
Each entry has:
  - description    : Natural-language explanation
  - recommendations: List of {icon, title, detail} tuples

Priority is applied by the AI analyzer (lower = more important).

Author : Eng. Dhia Sadek Abbas (Telecommunications & Networks Engineer)
"""

TROUBLESHOOTING_KB = {
    # -------------------------------------------------------- latency
    "high_latency": {
        "description": (
            "Your network response time of {latency_ms}ms is above the recommended "
            "≤60 ms sweet-spot. This typically makes web browsing feel sluggish, "
            "introduces lag in video calls and slows down online gaming."
        ),
        "recommendations": [
            {
                "icon": "wifi",
                "title": "Move Closer to the Router",
                "detail": "Halve the distance to your router — even a few meters can drop latency noticeably.",
                "priority": 1,
            },
            {
                "icon": "router-wireless",
                "title": "Reboot Your Router",
                "detail": "Unplug for 30 seconds. This clears stale ARP tables and renegotiates channels.",
                "priority": 2,
            },
            {
                "icon": "tune",
                "title": "Switch to 5 GHz WiFi",
                "detail": "5 GHz has less interference than 2.4 GHz at the cost of slightly reduced range.",
                "priority": 3,
            },
            {
                "icon": "access-point-network",
                "title": "Use Ethernet for Critical Devices",
                "detail": "A wired connection bypasses Wi-Fi contention entirely.",
                "priority": 4,
            },
        ],
    },

    # -------------------------------------------------------- jitter
    "jitter": {
        "recommendations": [
            {
                "icon": "broadcast",
                "title": "Reduce Wi-Fi Interference",
                "detail": "Microwaves, Bluetooth devices, and neighbouring routers cause jitter. Try another channel.",
                "priority": 2,
            },
            {
                "icon": "router-wireless",
                "title": "Enable QoS",
                "detail": "Quality of Service on your router prioritizes real-time traffic (Zoom, Discord).",
                "priority": 3,
            },
        ],
    },

    # -------------------------------------------------------- packet loss
    "packet_loss": {
        "recommendations": [
            {
                "icon": "wifi-off",
                "title": "Eliminate Wireless Obstacles",
                "detail": "Walls, mirrors, and metal surfaces absorb RF. Reposition your device.",
                "priority": 1,
            },
            {
                "icon": "restart",
                "title": "Power-Cycle the Modem",
                "detail": "Modems accumulate buffer errors over days — a fresh start helps.",
                "priority": 1,
            },
            {
                "icon": "lan-pending",
                "title": "Test on Ethernet",
                "detail": "If wired link has no loss, the problem is RF — not your ISP.",
                "priority": 2,
            },
        ],
    },

    # -------------------------------------------------------- slow download
    "slow_download": {
        "recommendations": [
            {
                "icon": "rocket-launch",
                "title": "Upgrade Your Plan",
                "detail": "If you're paying for 25 Mbps but your line supports 200 Mbps, an upgrade is the easiest fix.",
                "priority": 2,
            },
            {
                "icon": "devices",
                "title": "Share the Bandwidth Wisely",
                "detail": "Streaming 4K + cloud backups + online gaming = contention. Pause heavy tasks.",
                "priority": 3,
            },
            {
                "icon": "shield-check",
                "title": "Disable Background Sync",
                "detail": "Auto-updates can silently consume capacity. Schedule them for off-peak.",
                "priority": 4,
            },
        ],
    },

    # -------------------------------------------------------- weak WiFi signal
    "weak_signal": {
        "description": (
            "Your device is receiving only {rssi} dBm. Below -75 dBm the connection "
            "will frequently drop to lower physical rates, causing stalls."
        ),
        "recommendations": [
            {
                "icon": "map-marker-radius",
                "title": "Reposition the Router",
                "detail": "Place it at chest height in an open, central location — never inside a cabinet.",
                "priority": 1,
            },
            {
                "icon": "antenna",
                "title": "Add a Mesh Node",
                "detail": "Mesh systems (eero, TP-Link Deco) eliminate dead zones with seamless roaming.",
                "priority": 2,
            },
            {
                "icon": "wifi",
                "title": "Switch to 2.4 GHz at Distance",
                "detail": "2.4 GHz travels farther through walls. Use the same SSID + band steering.",
                "priority": 3,
            },
        ],
    },

    # -------------------------------------------------------- weak cellular
    "weak_cellular": {
        "description": (
            "RSRP of {rsrp} dBm means reference signal is buried in noise. "
            "You will see call drops, slow data, and battery drain."
        ),
        "recommendations": [
            {
                "icon": "map",
                "title": "Step Outside or Near a Window",
                "detail": "Building materials (especially concrete and Low-E glass) attenuate cellular.",
                "priority": 1,
            },
            {
                "icon": "signal-cellular-3",
                "title": "Manually Pick a Band",
                "detail": "*#*#4636#*#* → Phone Info → Set Preferred Network (LTE Only). Improves weak-signal areas.",
                "priority": 2,
            },
            {
                "icon": "tower",
                "title": "Contact Your Operator",
                "detail": "Repeated RSRP below -110 dBm? File a coverage ticket — they can add a micro-cell.",
                "priority": 3,
            },
        ],
    },
}
