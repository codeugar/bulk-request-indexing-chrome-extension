#!/usr/bin/env python3
"""
Build INDEX RELAY logo at multiple sizes.
Aesthetic: refined CRT/telemetry — phosphor green chevrons with amber accent,
on near-black background with subtle scanlines and corner brackets.
"""
from PIL import Image, ImageDraw, ImageFilter
import os

OUT_DIR = os.path.dirname(os.path.abspath(__file__))

BG = (10, 13, 12, 255)            # #0a0d0c
PHOSPHOR = (136, 224, 156, 255)   # #88e09c
AMBER = (240, 168, 48, 255)       # #f0a830
FRAME = (58, 62, 56, 255)         # #3a3e38


def hex_color(c, alpha=255):
    return c[:3] + (alpha,)


def lerp_alpha(c, a):
    return c[0], c[1], c[2], a


def rounded_mask(size, radius):
    m = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    return m


def draw_chevron(draw, cx, cy, length, half_height, width, color, glow_layer=None):
    """Draw '>' chevron centered at (cx, cy). Tip on the right."""
    tip = (cx + length / 2, cy)
    top = (cx - length / 2, cy - half_height)
    bot = (cx - length / 2, cy + half_height)
    draw.line([top, tip], fill=color, width=width, joint='curve')
    draw.line([tip, bot], fill=color, width=width, joint='curve')


def add_scanlines(img, opacity=10):
    """Overlay 1px scanlines at every 3px row."""
    w, h = img.size
    overlay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for y in range(0, h, 3):
        d.line([(0, y), (w, y)], fill=(255, 255, 255, opacity))
    return Image.alpha_composite(img, overlay)


def render(size, with_chrome=True, with_scanlines=True):
    """Render the logo at the given square size."""
    # Work on a 4x scaled canvas then downscale for crisp edges
    scale = 4 if size < 256 else 2
    s = size * scale

    base = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(base)

    radius = int(s * 0.18)
    draw.rounded_rectangle((0, 0, s - 1, s - 1), radius=radius, fill=BG)

    cx, cy = s // 2, s // 2

    # Chevron geometry: three nested, decreasing brightness right-to-left
    base_length = int(s * 0.22)
    base_height = int(s * 0.20)
    stroke = max(2, int(s * 0.055))
    spacing = int(s * 0.13)

    chevrons = [
        # (cx_offset, color_alpha, width)
        (spacing, 255, stroke),
        (0, 150, stroke - max(1, int(stroke * 0.12))),
        (-spacing, 75, stroke - max(2, int(stroke * 0.22))),
    ]

    # GLOW: draw chevrons onto a separate layer with blur, paint under sharp ones
    glow = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for off, _, w in chevrons[:1]:  # glow only on the brightest one
        draw_chevron(glow_draw, cx + off, cy, base_length, base_height, w + int(stroke * 0.4),
                     lerp_alpha(PHOSPHOR, 180))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=int(s * 0.018)))
    base = Image.alpha_composite(base, glow)

    # Secondary softer glow
    glow2 = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    g2d = ImageDraw.Draw(glow2)
    for off, _, w in chevrons[:1]:
        draw_chevron(g2d, cx + off, cy, base_length, base_height, w + int(stroke * 0.8),
                     lerp_alpha(PHOSPHOR, 90))
    glow2 = glow2.filter(ImageFilter.GaussianBlur(radius=int(s * 0.04)))
    base = Image.alpha_composite(base, glow2)

    # Sharp chevrons
    draw = ImageDraw.Draw(base)
    for off, alpha, w in chevrons:
        draw_chevron(draw, cx + off, cy, base_length, base_height, w,
                     lerp_alpha(PHOSPHOR, alpha))

    # Amber dot below (status indicator)
    dot_r = max(2, int(s * 0.022))
    dot_cy = cy + int(s * 0.24)
    # glow under dot
    dot_glow = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    dg = ImageDraw.Draw(dot_glow)
    dg.ellipse((cx - dot_r * 3, dot_cy - dot_r * 3, cx + dot_r * 3, dot_cy + dot_r * 3),
               fill=lerp_alpha(AMBER, 90))
    dot_glow = dot_glow.filter(ImageFilter.GaussianBlur(radius=int(s * 0.012)))
    base = Image.alpha_composite(base, dot_glow)
    draw = ImageDraw.Draw(base)
    draw.ellipse((cx - dot_r, dot_cy - dot_r, cx + dot_r, dot_cy + dot_r), fill=AMBER)

    if with_chrome:
        # Corner brackets
        m = int(s * 0.08)            # margin from edge
        seg = int(s * 0.07)          # bracket arm length
        lw = max(1, int(s * 0.005))  # line width
        # top-left
        draw.line([(m, m + seg), (m, m)], fill=FRAME, width=lw)
        draw.line([(m, m), (m + seg, m)], fill=FRAME, width=lw)
        # top-right
        draw.line([(s - m, m + seg), (s - m, m)], fill=FRAME, width=lw)
        draw.line([(s - m, m), (s - m - seg, m)], fill=FRAME, width=lw)
        # bottom-left
        draw.line([(m, s - m - seg), (m, s - m)], fill=FRAME, width=lw)
        draw.line([(m, s - m), (m + seg, s - m)], fill=FRAME, width=lw)
        # bottom-right
        draw.line([(s - m, s - m - seg), (s - m, s - m)], fill=FRAME, width=lw)
        draw.line([(s - m, s - m), (s - m - seg, s - m)], fill=FRAME, width=lw)

    if with_scanlines:
        # Subtle scanlines
        base = add_scanlines(base, opacity=8)

    # Apply rounded-square mask
    out = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    out.paste(base, (0, 0), rounded_mask(s, radius))

    # Downscale with high-quality resampling
    return out.resize((size, size), Image.LANCZOS)


def render_tiny(size):
    """16-32px version — strip away decorations, focus on the single brightest chevron."""
    scale = 8
    s = size * scale

    base = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(base)
    radius = int(s * 0.18)
    draw.rounded_rectangle((0, 0, s - 1, s - 1), radius=radius, fill=BG)

    cx, cy = s // 2, s // 2
    length = int(s * 0.42)
    height = int(s * 0.40)
    stroke = max(4, int(s * 0.13))

    # subtle glow
    glow = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    draw_chevron(g, cx, cy, length, height, stroke + int(stroke * 0.5),
                 lerp_alpha(PHOSPHOR, 150))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=int(s * 0.04)))
    base = Image.alpha_composite(base, glow)

    draw = ImageDraw.Draw(base)
    draw_chevron(draw, cx, cy, length, height, stroke, PHOSPHOR)

    # amber pinpoint at corner
    dr = max(2, int(s * 0.05))
    dx, dy = s - int(s * 0.22), s - int(s * 0.22)
    draw.ellipse((dx - dr, dy - dr, dx + dr, dy + dr), fill=AMBER)

    out = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    out.paste(base, (0, 0), rounded_mask(s, radius))
    return out.resize((size, size), Image.LANCZOS)


def main():
    # Master high-res
    render(1024, with_chrome=True, with_scanlines=True).save(
        os.path.join(OUT_DIR, 'logo-1024.png'))
    render(512, with_chrome=True, with_scanlines=True).save(
        os.path.join(OUT_DIR, 'logo-512.png'))
    render(128, with_chrome=True, with_scanlines=True).save(
        os.path.join(OUT_DIR, 'icon-128.png'))
    render(48, with_chrome=False, with_scanlines=True).save(
        os.path.join(OUT_DIR, 'icon-48.png'))
    render_tiny(32).save(os.path.join(OUT_DIR, 'icon-32.png'))
    render_tiny(16).save(os.path.join(OUT_DIR, 'icon-16.png'))

    print('Built:')
    for f in ['logo-1024.png', 'logo-512.png', 'icon-128.png',
              'icon-48.png', 'icon-32.png', 'icon-16.png']:
        p = os.path.join(OUT_DIR, f)
        print(f'  {p}  ({os.path.getsize(p)} bytes)')


if __name__ == '__main__':
    main()
