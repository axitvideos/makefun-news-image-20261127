#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news summary image (1024x1024 PNG).

Flat vector-style news poster: a header naming the date, and six panels,
one per story, each with a short label and a small drawn illustration.
Deterministic: fixed colours, fonts, geometry and PNG encoding, so the
same script always writes byte-identical output.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center_text(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (W, H), (18, 24, 38))  # dark navy newsprint
    d = ImageDraw.Draw(img)

    # ---------- header ----------
    d.rectangle([0, 0, W, 118], fill=(198, 40, 40))  # red masthead
    center_text(d, W // 2, 14, "WORLD NEWS IN ONE IMAGE", font(BOLD, 34), (255, 255, 255))
    center_text(d, W // 2, 62, "FRIDAY  \u2022  27 NOVEMBER 2026", font(BOLD, 40), (255, 235, 120))

    # ---------- six panels: 2 columns x 3 rows ----------
    margin, gap = 24, 20
    pw = (W - 2 * margin - gap) // 2
    ph = 252
    top0 = 140
    panels = [
        {
            "tag": "GULF OF OMAN",
            "title": "US JET STOPS SHIP",
            "sub": "RUNNING IRAN BLOCKADE",
            "accent": (41, 128, 185),
            "draw": "ship",
        },
        {
            "tag": "UKRAINE",
            "title": "ZELENSKYY: 'STRANGE'",
            "sub": "TRUMP CALLS PUTIN 'FRIEND'",
            "accent": (39, 174, 96),
            "draw": "flags",
        },
        {
            "tag": "BRUSSELS",
            "title": "EU SUMMIT: NO DEAL",
            "sub": "BUDGET & UKRAINE LOAN STALL",
            "accent": (142, 68, 173),
            "draw": "eu",
        },
        {
            "tag": "MEXICO",
            "title": "MEXICO PROTESTS",
            "sub": "FORMAL COMPLAINT OVER DEA TIP LINE",
            "accent": (211, 84, 0),
            "draw": "phone",
        },
        {
            "tag": "US ECONOMY",
            "title": "TRADE GAP: $149.5BN",
            "sub": "RECORD IMPORTS IN OCTOBER",
            "accent": (22, 160, 133),
            "draw": "chart",
        },
        {
            "tag": "US WEATHER",
            "title": "600,000 STILL DARK",
            "sub": "THANKSGIVING STORM AFTERMATH",
            "accent": (44, 62, 80),
            "draw": "storm",
        },
    ]

    for i, p in enumerate(panels):
        col, row = i % 2, i // 2
        x0 = margin + col * (pw + gap)
        y0 = top0 + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(255, 255, 255))
        d.rounded_rectangle([x0, y0, x1, y0 + 8], radius=4, fill=p["accent"])
        # tag chip
        chip = p["tag"]
        f_tag = font(BOLD, 22)
        tw = d.textlength(chip, font=f_tag)
        d.rounded_rectangle([x0 + 18, y0 + 22, x0 + 30 + tw, y0 + 52], radius=8, fill=p["accent"])
        d.text((x0 + 24, y0 + 24), chip, font=f_tag, fill=(255, 255, 255))
        # title + subtitle
        f_title = font(BOLD, 33)
        title_lines = wrap(d, p["title"], f_title, pw - 36)
        ty = y0 + 62
        for line in title_lines:
            d.text((x0 + 18, ty), line, font=f_title, fill=(18, 24, 38))
            ty += 40
        f_sub = font(REG, 21)
        sub_lines = wrap(d, p["sub"], f_sub, pw - 36)
        for line in sub_lines:
            d.text((x0 + 18, ty), line, font=f_sub, fill=(90, 100, 115))
            ty += 27
        # illustration strip at the bottom of the panel
        iy0 = y1 - 92
        draw_illustration(d, p["draw"], x0 + 18, iy0, pw - 36, 74, p["accent"])

    # ---------- footer ----------
    center_text(d, W // 2, 988, "Six stories  \u2022  one day  \u2022  27 November 2026",
                font(REG, 22), (160, 170, 190))

    img.save(OUT, format="PNG", optimize=True)


def draw_illustration(d, kind, x, y, w, h, accent):
    """Small flat illustration inside the given box."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "ship":
        # sea + cargo ship + jet above
        d.rectangle([x, y + 52, x + w, y + h], fill=(174, 214, 241))
        d.polygon([(x + 90, y + 52), (x + 190, y + 52), (x + 210, y + 30),
                   (x + 350, y + 30), (x + 370, y + 52)], fill=(52, 73, 94))
        d.rectangle([x + 220, y + 8, x + 250, y + 30], fill=(192, 57, 43))
        d.rectangle([x + 270, y + 14, x + 300, y + 30], fill=(230, 126, 34))
        d.polygon([(x + 372, y + 4), (x + 424, y + 14), (x + 372, y + 24),
                   (x + 388, y + 14)], fill=(44, 62, 80))
        d.line([x + 372, y + 14, x + 344, y + 14], fill=(120, 130, 145), width=4)
        d.polygon([(x + 392, y + 2), (x + 404, y + 14), (x + 392, y + 24)],
                  fill=(44, 62, 80))
    elif kind == "flags":
        # two speech bubbles facing off
        d.rounded_rectangle([x + 20, y + 6, x + 200, y + 52], radius=12, fill=(41, 128, 185))
        d.text((x + 34, y + 14), '"STRANGE"', font=font(BOLD, 26), fill=(255, 255, 255))
        d.rounded_rectangle([x + 240, y + 22, x + 420, y + 68], radius=12, fill=(39, 174, 96))
        d.text((x + 254, y + 30), '"FRIEND"', font=font(BOLD, 26), fill=(255, 255, 255))
        d.polygon([(x + 60, y + 52), (x + 80, y + 52), (x + 60, y + 68)], fill=(41, 128, 185))
        d.polygon([(x + 380, y + 68), (x + 400, y + 68), (x + 400, y + 52)], fill=(39, 174, 96))
    elif kind == "eu":
        # circle of gold stars on blue, one gap (no deal)
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(31, 58, 147))
        for k in range(12):
            import math
            a = math.radians(k * 30 - 90)
            sx, sy = cx + 24 * math.cos(a), cy + 24 * math.sin(a)
            d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 215, 0))
        d.line([cx - 34, cy - 34, cx + 34, cy + 34], fill=(198, 40, 40), width=6)
        d.line([cx + 34, cy - 34, cx - 34, cy + 34], fill=(198, 40, 40), width=6)
    elif kind == "phone":
        # phone handset with a red complaint stamp
        d.rounded_rectangle([x + 150, y + 2, x + 290, y + 70], radius=14, fill=(52, 73, 94))
        d.rectangle([x + 168, y + 12, x + 272, y + 46], fill=(174, 214, 241))
        d.ellipse([cx - 6, cy + 22, cx + 6, cy + 34], fill=(255, 255, 255))
        d.rounded_rectangle([x + 300, y + 30, x + 430, y + 62], radius=8, fill=(198, 40, 40))
        d.text((x + 310, y + 36), "PROTEST", font=font(BOLD, 20), fill=(255, 255, 255))
    elif kind == "chart":
        # rising bar chart with a down arrow for the deficit
        base = y + h - 8
        bars = [18, 30, 26, 44, 58]
        bx = x + 60
        for v in bars:
            d.rectangle([bx, base - v, bx + 34, base], fill=accent)
            bx += 56
        d.line([x + 40, base - 66, x + 400, base - 66], fill=(198, 40, 40), width=4)
        d.polygon([(x + 400, base - 66), (x + 384, base - 74), (x + 384, base - 58)],
                  fill=(198, 40, 40))
    elif kind == "storm":
        # dark cloud, rain, lightning, dark house
        d.ellipse([x + 60, y + 2, x + 180, y + 46], fill=(52, 73, 94))
        d.ellipse([x + 130, y - 6, x + 250, y + 42], fill=(93, 109, 126))
        d.polygon([(x + 300, y + 10), (x + 280, y + 44), (x + 298, y + 44),
                   (x + 284, y + 70), (x + 316, y + 34), (x + 296, y + 34)],
                  fill=(255, 215, 0))
        for rx in (90, 150, 210):
            d.line([x + rx, y + 52, x + rx - 6, y + 68], fill=(41, 128, 185), width=4)
        d.rectangle([x + 350, y + 40, x + 420, y + 70], fill=(44, 62, 80))
        d.polygon([(x + 344, y + 40), (x + 385, y + 18), (x + 426, y + 40)], fill=(34, 49, 63))


if __name__ == "__main__":
    main()
    print("wrote", OUT)
