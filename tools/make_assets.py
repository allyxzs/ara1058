#!/usr/bin/env python3
"""Generate logo.svg, print.png, demo.gif (PIL). grafico.svg comes from the CLI."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A = os.path.join(ROOT, "assets")
os.makedirs(A, exist_ok=True)
BG, CARD, ORANGE, TEXT, MUTED = (16, 16, 20), (30, 30, 38), (255, 138, 61), (245, 242, 236), (168, 162, 158)
COLORS = {"low": (61, 220, 151), "moderate": (255, 209, 102), "high": ORANGE, "critical": (255, 77, 109)}
ROWS = [("E-waste E5", "electronics", 52.9, "moderate"), ("Food organics O4", "organic", 30.7, "moderate"),
        ("Glass cullet G2", "glass", 22.8, "low"), ("Cardboard P3", "paper", 21.6, "low"),
        ("Scrap metal M6", "metal", 17.8, "low"), ("PET bales A1", "plastic", 5.4, "low")]


def font(size, bold=False):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def frame(highlight=-1, reveal=6):
    im = Image.new("RGB", (1080, 640), BG)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([28, 28, 1052, 612], 28, fill=CARD, outline=(70, 52, 40), width=2)
    d.text((56, 48), "ARA 1058 · Recycling Guardian", font=font(34, True), fill=TEXT)
    d.text((56, 94), "Contamination / risk matrix — corrective actions per batch", font=font(19), fill=MUTED)
    for i, x in enumerate((880, 930, 980)):
        d.rounded_rectangle([x, 50, x + 42, 82], 16, fill=ORANGE if i == 0 else (45, 45, 55))
        d.text((x + 8, 57), ("EN", "PT", "ES")[i], font=font(15, True),
               fill=(20, 14, 5) if i == 0 else TEXT)
    for i, (name, mat, score, level) in enumerate(ROWS[:reveal]):
        y = 150 + i * 68
        if i == highlight:
            d.rounded_rectangle([44, y - 8, 1036, y + 52], 16, outline=ORANGE, width=3)
        d.text((60, y), name, font=font(20, True), fill=TEXT)
        d.text((60, y + 27), mat, font=font(15), fill=MUTED)
        d.rounded_rectangle([330, y + 6, 800, y + 30], 12, fill=(38, 38, 46))
        d.rounded_rectangle([330, y + 6, 330 + int(score * 4.7), y + 30], 12, fill=COLORS[level])
        d.text((820, y + 2), f"{score}  {level}", font=font(20, True), fill=COLORS[level])
    d.text((56, 575), "Hazardous waste → specialized channel · local only 127.0.0.1:10580",
           font=font(16), fill=ORANGE)
    return im


frame().save(os.path.join(A, "print.png"))
frames = [frame(highlight=i % 6, reveal=min(6, i + 2)) for i in range(10)]
frames[0].save(os.path.join(A, "demo.gif"), save_all=True, append_images=frames[1:],
               duration=420, loop=0)
logo = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">
<rect width="120" height="120" rx="26" fill="#101014"/>
<path d="M60 14 L96 28 V58 C96 82 80 98 60 106 C40 98 24 82 24 58 V28 Z" fill="none" stroke="#ff8a3d" stroke-width="6"/>
<path d="M44 72 A20 20 0 0 1 76 50" fill="none" stroke="#3ddc97" stroke-width="7" stroke-linecap="round"/>
<path d="M76 38 L77 52 L63 50 Z" fill="#3ddc97"/>
<path d="M76 66 A20 20 0 0 1 44 88" fill="none" stroke="#ff8a3d" stroke-width="7" stroke-linecap="round"/>
<path d="M44 100 L43 86 L57 88 Z" fill="#ff8a3d"/>
</svg>
"""
with open(os.path.join(A, "logo.svg"), "w", encoding="utf-8") as f:
    f.write(logo)
print("assets ok")
