#!/usr/bin/env python3
"""
Generate branded app assets (icon + presplash) for AI Network Doctor.
Run:  python3 make_assets.py
Outputs into assets/
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os

SIZE_ICON = 512
SIZE_PRESPLASH = (720, 1280)

NAVY = (7, 10, 24)
NAVY2 = (15, 21, 48)
BLUE = (0, 180, 255)
CYAN = (0, 229, 255)
WHITE = (245, 248, 255)

os.makedirs("assets", exist_ok=True)


def find_font(size):
    for path in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
    ]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def vertical_gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    dr = ImageDraw.Draw(img)
    for y in range(h):
        t = y / max(h - 1, 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        dr.line([(0, y), (w, y)], fill=c)
    return img


def glow(img, draw, cx, cy, r, color, layers=6):
    """Draw a soft radial glow by stacking circles with fading alpha."""
    for i in range(layers, 0, -1):
        rr = int(r * (1 + (layers - i) * 0.35))
        alpha = int(60 / layers) * i
        draw.ellipse((cx - rr, cy - rr, cx + rr, cy + rr),
                     fill=color[:3] + (alpha,))


def draw_wifi(dr, cx, cy, color, scale=1.0, width=10, alpha=255):
    """Three wifi arcs + dot, centered at (cx, cy)."""
    arcs = [
        (14, 190),   # (radius, start-angle)
        (40, 190),
        (66, 190),
    ]
    for i, (radius, sweep) in enumerate(arcs):
        r = radius * scale
        bbox = (cx - r, cy - r + 6 * scale, cx + r, cy + r + 6 * scale)
        dr.arc(bbox, start=-sweep / 2, end=sweep / 2,
               fill=color + (alpha,), width=int(width * scale))
    # central dot
    dr.ellipse((cx - 6 * scale, cy - 4 * scale,
                cx + 6 * scale, cy + 8 * scale), fill=color + (alpha,))


def make_icon():
    # base
    img = vertical_gradient(SIZE_ICON, SIZE_ICON, NAVY, NAVY2).convert("RGBA")
    dr = ImageDraw.Draw(img)

    # soft glow behind wifi
    glow(img, dr, SIZE_ICON / 2, SIZE_ICON / 2, 130, BLUE + (0,))

    # circle ring
    r = 150
    dr.ellipse((SIZE_ICON / 2 - r, SIZE_ICON / 2 - r,
                SIZE_ICON / 2 + r, SIZE_ICON / 2 + r),
               outline=BLUE + (160,), width=6)

    # wifi icon
    draw_wifi(dr, SIZE_ICON / 2, SIZE_ICON / 2 - 30, CYAN,
              scale=1.9, width=12, alpha=255)

    # pulse line
    px = SIZE_ICON / 2 - 150
    dr.line([(px, 300), (px + 60, 300), (px + 95, 268),
             (px + 130, 332), (px + 165, 300), (px + 240, 300)],
            fill=CYAN + (200,), width=8, joint="curve")

    img.save("assets/icon.png")
    print("  ✓ assets/icon.png (512x512)")


def make_presplash():
    w, h = SIZE_PRESPLASH
    img = vertical_gradient(w, h, NAVY, NAVY2).convert("RGBA")
    dr = ImageDraw.Draw(img)

    # center glow
    glow(img, dr, w / 2, h / 2 - 60, 220, BLUE + (0,))

    # ring
    r = 120
    dr.ellipse((w / 2 - r, h / 2 - 60 - r, w / 2 + r, h / 2 - 60 + r),
               outline=BLUE + (150,), width=5)
    draw_wifi(dr, w / 2, h / 2 - 100, CYAN, scale=1.5, width=12, alpha=255)

    # text
    f_title = find_font(46)
    f_sub = find_font(22)
    title = "AI NETWORK DOCTOR"
    sub = "Intelligent Network Diagnostics"
    tw = dr.textbbox((0, 0), title, font=f_title)
    sw = dr.textbbox((0, 0), sub, font=f_sub)
    dr.text(((w - (tw[2] - tw[0])) / 2, h / 2 + 90), title,
            font=f_title, fill=WHITE + (255,))
    dr.text(((w - (sw[2] - sw[0])) / 2, h / 2 + 165), sub,
            font=f_sub, fill=CYAN + (220,))

    img.save("assets/presplash.png")
    print("  ✓ assets/presplash.png (720x1280)")


if __name__ == "__main__":
    make_icon()
    make_presplash()
    print("Assets generated in ./assets/")
