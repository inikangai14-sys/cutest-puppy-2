#!/usr/bin/env python3
"""Draw the Cutest Puppy — Track J2, instance 7b1e50d8 (@kang-ai).

A corgi puppy lying down with crossed front paws, head tilted, one ear
perked and one flopped, tongue out licking its nose, a tiny knitted
mustard scarf, and a little red leaf stuck on its head.

Drawn fresh with Pillow only. Deterministic: no network, no clock, no
random. Supersampled 2x and downscaled for smooth edges. All shading is
continuous radial gradients / Gaussian-blurred layers — no stepped
high-alpha ellipses, so no banding rings.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

SS = 2            # supersample factor
W = 1024 * SS     # working canvas
OUT = "/output/entry.png"

# ---------------------------------------------------------------- palette
SAGE_TOP = (196, 214, 176)
SAGE_BOT = (150, 176, 132)
SAGE_GLOW = (224, 236, 205)
TAN = (224, 164, 88)        # corgi orange-tan
TAN_DARK = (198, 132, 60)
TAN_LIGHT = (240, 190, 122)
CREAM = (252, 244, 228)
CREAM_SHADE = (238, 224, 200)
WHITE = (255, 255, 255)
BROWN_DARK = (74, 48, 32)
BROWN_EYE = (58, 36, 24)
NOSE = (66, 38, 28)
PINK = (244, 150, 158)
PINK_DEEP = (232, 110, 124)
TONGUE = (240, 130, 140)
MUSTARD = (226, 168, 54)
MUSTARD_DARK = (196, 136, 32)
LEAF_RED = (214, 84, 62)
LEAF_ORANGE = (232, 122, 54)
OUTLINE = (96, 58, 34)

# ---------------------------------------------------------------- helpers
def new_layer():
    return Image.new("RGBA", (W, W), (0, 0, 0, 0))

def paste(base, layer):
    base.alpha_composite(layer)

def soft_ellipse(layer, box, fill, blur):
    """A blurred filled ellipse: smooth radial-ish gradient, no banding."""
    tmp = new_layer()
    d = ImageDraw.Draw(tmp)
    d.ellipse(box, fill=fill)
    tmp = tmp.filter(ImageFilter.GaussianBlur(blur))
    layer.alpha_composite(tmp)

def soft_blob(layer, cx, cy, rx, ry, color, alpha, blur):
    soft_ellipse(layer, [cx - rx, cy - ry, cx + rx, cy + ry],
                 color + (alpha,), blur)

def poly(layer, pts, fill, outline=None, width=1):
    d = ImageDraw.Draw(layer)
    d.polygon(pts, fill=fill, outline=outline)
    if outline is not None and width > 1:
        d.line(pts + [pts[0]], fill=outline, width=width, joint="curve")

def ellipse(layer, box, fill, outline=None, width=1):
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=fill, outline=outline, width=width)

def rrect(layer, box, radius, fill, outline=None, width=1):
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill,
                        outline=outline, width=width)

def arc(layer, box, start, end, fill, width):
    d = ImageDraw.Draw(layer)
    d.arc(box, start, end, fill=fill, width=width)

def line(layer, pts, fill, width):
    d = ImageDraw.Draw(layer)
    d.line(pts, fill=fill, width=width, joint="curve")

def rotate_layer(layer, angle, center):
    """Rotate a layer around a point (degrees, counter-clockwise)."""
    return layer.rotate(angle, resample=Image.BICUBIC, center=center)

# ---------------------------------------------------------------- background
def draw_background(img):
    bg = Image.new("RGBA", (W, W))
    d = ImageDraw.Draw(bg)
    # vertical gradient, drawn as many thin low-contrast strips then blurred
    steps = 128
    for i in range(steps):
        t = i / (steps - 1)
        col = tuple(int(SAGE_TOP[c] + (SAGE_BOT[c] - SAGE_TOP[c]) * t)
                    for c in range(3))
        y0 = int(W * i / steps)
        y1 = int(W * (i + 1) / steps) + 1
        d.rectangle([0, y0, W, y1], fill=col + (255,))
    bg = bg.filter(ImageFilter.GaussianBlur(4))
    # soft light glow behind the puppy
    glow = new_layer()
    soft_blob(glow, W // 2, int(W * 0.46), 760, 620, SAGE_GLOW, 150, 180)
    bg.alpha_composite(glow)
    # gentle bokeh dots, low alpha
    bok = new_layer()
    for (bx, by, br, a) in [
            (300, 300, 46, 26), (1740, 260, 60, 22), (1880, 900, 40, 24),
            (180, 1150, 52, 20), (1560, 1560, 66, 18), (420, 1780, 44, 20),
            (1150, 180, 34, 24), (1960, 1500, 38, 20)]:
        soft_blob(bok, bx, by, br, br, (255, 255, 240), a, 18)
    bg.alpha_composite(bok)
    img.alpha_composite(bg)

# ---------------------------------------------------------------- puppy body
def draw_body(img):
    body = new_layer()
    cx, cy = W // 2, int(W * 0.66)
    # ground shadow
    soft_blob(body, cx, int(W * 0.885), 560, 92, (60, 70, 44), 90, 34)
    # main loaf body: wide rounded shape, slightly wider at the back
    d = ImageDraw.Draw(body)
    d.ellipse([cx - 560, cy - 300, cx + 560, cy + 330], fill=TAN + (255,))
    d.ellipse([cx - 520, cy - 330, cx + 520, cy + 300], fill=TAN + (255,))
    # haunch hint: soft darker tan on the right side
    soft_blob(body, cx + 330, cy + 60, 300, 210, TAN_DARK, 70, 90)
    soft_blob(body, cx - 360, cy + 80, 260, 190, TAN_DARK, 46, 90)
    # top-of-back highlight, smooth
    soft_blob(body, cx - 60, cy - 260, 420, 130, TAN_LIGHT, 110, 80)
    # white belly/chest patch (front, lower centre)
    soft_blob(body, cx, cy + 210, 330, 150, CREAM, 255, 2)  # base, blurred below
    chest = new_layer()
    dd = ImageDraw.Draw(chest)
    dd.ellipse([cx - 330, cy + 60, cx + 330, cy + 380], fill=CREAM + (255,))
    chest = chest.filter(ImageFilter.GaussianBlur(10))
    body.alpha_composite(chest)
    # cream shading on chest
    soft_blob(body, cx, cy + 300, 260, 90, CREAM_SHADE, 120, 60)
    # outline along the bottom edge for definition
    arc(body, [cx - 560, cy - 300, cx + 560, cy + 330], 20, 160,
        OUTLINE + (110,), 7)
    img.alpha_composite(body)

def draw_tail(img):
    tail = new_layer()
    d = ImageDraw.Draw(tail)
    # curled tail peeking out on the right side of the body, tip up
    d.line([(1540, 1400), (1660, 1330), (1740, 1220)], fill=TAN + (255,),
           width=96, joint="curve")
    # rounded white tip capping the end of the tail
    d.ellipse([1690, 1130, 1800, 1250], fill=CREAM + (255,))
    tail = tail.filter(ImageFilter.GaussianBlur(3))
    img.alpha_composite(tail)

def draw_paws(img):
    paws = new_layer()
    d = ImageDraw.Draw(paws)
    cx, cy = W // 2, int(W * 0.66)
    # crossed front paws resting in front of the body, low on the canvas
    paw_y = cy + 300
    # right paw (underneath, slightly lower)
    ellipse(paws, [cx + 10, paw_y - 55, cx + 340, paw_y + 80],
            CREAM + (255,), outline=OUTLINE + (110,), width=5)
    # left paw on top, crossing over it
    ellipse(paws, [cx - 340, paw_y - 80, cx - 10, paw_y + 55],
            CREAM + (255,), outline=OUTLINE + (110,), width=5)
    # soft shading where the top paw overlaps
    soft_blob(paws, cx - 60, paw_y + 30, 150, 40, CREAM_SHADE, 130, 24)
    # curved toe lines on each paw
    for (x0, y0, x1, y1) in [
            (cx - 250, paw_y - 42, cx - 262, paw_y + 22),
            (cx - 165, paw_y - 52, cx - 170, paw_y + 26),
            (cx + 110, paw_y - 38, cx + 104, paw_y + 30),
            (cx + 200, paw_y - 32, cx + 200, paw_y + 34)]:
        line(paws, [(x0, y0), (x1, y1)], OUTLINE + (130,), 5)
    # tiny claws at the front edge of each paw
    for (x0, y0) in [(cx - 290, paw_y - 58), (cx - 195, paw_y - 68),
                     (cx - 105, paw_y - 62), (cx + 70, paw_y - 48),
                     (cx + 160, paw_y - 42), (cx + 250, paw_y - 34)]:
        d.ellipse([x0 - 10, y0 - 8, x0 + 10, y0 + 10], fill=(226, 210, 188, 255))
    paws = paws.filter(ImageFilter.GaussianBlur(1.5))
    img.alpha_composite(paws)

def draw_scarf(img):
    scarf = new_layer()
    d = ImageDraw.Draw(scarf)
    cx = W // 2
    y = int(W * 0.578)  # below the chin/mouth, at the neck
    # band around the neck
    rrect(scarf, [cx - 330, y - 46, cx + 330, y + 46], 46,
          MUSTARD + (255,))
    # stripes
    for sx in (-180, 0, 180):
        d.rectangle([cx + sx - 16, y - 46, cx + sx + 16, y + 46],
                    fill=MUSTARD_DARK + (255,))
    # soft shading on the band
    soft_blob(scarf, cx, y + 30, 300, 26, MUSTARD_DARK, 90, 30)
    # knot on the right side
    d.ellipse([cx + 296, y - 44, cx + 404, y + 44], fill=MUSTARD + (255,))
    d.ellipse([cx + 322, y - 26, cx + 378, y + 26], fill=MUSTARD_DARK + (255,))
    # scarf tail draping down to the right, narrower with a rounded end
    d.polygon([(cx + 330, y + 20), (cx + 420, y + 16), (cx + 436, y + 210),
               (cx + 348, y + 200)], fill=MUSTARD + (255,))
    d.ellipse([cx + 344, y + 168, cx + 440, y + 216], fill=MUSTARD + (255,))
    d.rectangle([cx + 348, y + 148, cx + 434, y + 176],
                fill=MUSTARD_DARK + (255,))
    scarf = scarf.filter(ImageFilter.GaussianBlur(2))
    img.alpha_composite(scarf)

# ---------------------------------------------------------------- head
def draw_head(img):
    head = new_layer()
    d = ImageDraw.Draw(head)
    cx, cy = W // 2, int(W * 0.40)
    # ---- ears (drawn first, behind the head)
    # left ear PERKED up
    poly(head, [(cx - 330, cy - 120), (cx - 420, cy - 430), (cx - 300, cy - 470),
                (cx - 170, cy - 250)], fill=TAN + (255,))
    poly(head, [(cx - 320, cy - 170), (cx - 380, cy - 380), (cx - 300, cy - 400),
                (cx - 220, cy - 250)], fill=TAN_DARK + (255,))
    # right ear FLOPPED forward over the side of the head (rounded droop)
    d.rounded_rectangle([cx + 300, cy - 260, cx + 500, cy + 90], radius=90,
                        fill=TAN + (255,))
    d.rounded_rectangle([cx + 330, cy - 210, cx + 460, cy + 30], radius=70,
                        fill=TAN_DARK + (255,))
    # ---- skull: big round head
    d.ellipse([cx - 380, cy - 300, cx + 380, cy + 300], fill=TAN + (255,))
    # smooth top highlight + cheek shading
    soft_blob(head, cx - 40, cy - 220, 300, 130, TAN_LIGHT, 120, 80)
    soft_blob(head, cx - 330, cy + 120, 170, 120, TAN_DARK, 60, 70)
    soft_blob(head, cx + 330, cy + 120, 170, 120, TAN_DARK, 60, 70)
    # white blaze down the forehead: tapered, rounded
    blaze = new_layer()
    dd = ImageDraw.Draw(blaze)
    dd.rounded_rectangle([cx - 62, cy - 292, cx + 62, cy - 60], radius=58,
                         fill=CREAM + (255,))
    dd.polygon([(cx - 52, cy - 120), (cx + 52, cy - 120), (cx + 30, cy - 40),
                (cx - 30, cy - 40)], fill=CREAM + (255,))
    blaze = blaze.filter(ImageFilter.GaussianBlur(6))
    head.alpha_composite(blaze)
    # ---- muzzle: cream, wide and soft
    muz = new_layer()
    dm = ImageDraw.Draw(muz)
    dm.ellipse([cx - 240, cy + 40, cx + 240, cy + 290], fill=CREAM + (255,))
    dm.ellipse([cx - 200, cy + 20, cx + 200, cy + 220], fill=CREAM + (255,))
    muz = muz.filter(ImageFilter.GaussianBlur(6))
    head.alpha_composite(muz)
    # ---- blush (soft radial, blurred)
    soft_blob(head, cx - 260, cy + 130, 90, 56, PINK, 90, 34)
    soft_blob(head, cx + 260, cy + 130, 90, 56, PINK, 90, 34)
    # ---- eyes: big, round, glossy, happy (curved upper lids)
    for ex in (cx - 165, cx + 165):
        ey = cy - 40
        # eye white rim (subtle) then dark eye
        ellipse(head, [ex - 92, ey - 92, ex + 92, ey + 92], (255, 255, 255, 255))
        ellipse(head, [ex - 82, ey - 82, ex + 82, ey + 82], BROWN_EYE + (255,))
        # big sparkle + small sparkle
        ellipse(head, [ex - 46, ey - 52, ex + 6, ey - 0], WHITE + (255,))
        ellipse(head, [ex + 28, ey + 28, ex + 58, ey + 58], WHITE + (220,))
        # happy upper lid: tan arc cutting the top of the eye
        arc(head, [ex - 92, ey - 92, ex + 92, ey + 92], 195, 345,
            TAN + (255,), 26)
        # lower lid line
        arc(head, [ex - 92, ey - 92, ex + 92, ey + 92], 15, 165,
            OUTLINE + (90,), 5)
    # ---- eyebrows: raised happy arcs
    arc(head, [cx - 260, cy - 190, cx - 70, cy - 90], 200, 340,
        OUTLINE + (200,), 9)
    arc(head, [cx + 70, cy - 190, cx + 260, cy - 90], 200, 340,
        OUTLINE + (200,), 9)
    # ---- mouth: open happy smile with the tongue reaching up to the nose
    nose_y = cy + 96
    # dark open mouth
    d.ellipse([cx - 120, nose_y + 108, cx + 120, nose_y + 216],
              fill=(96, 44, 36, 255))
    # tongue: rounded, tip just touching the underside of the nose
    tongue = new_layer()
    dt = ImageDraw.Draw(tongue)
    dt.rounded_rectangle([cx - 54, nose_y + 78, cx + 54, nose_y + 196],
                         radius=52, fill=TONGUE + (255,))
    dt.ellipse([cx - 54, nose_y + 140, cx + 54, nose_y + 216],
               fill=TONGUE + (255,))
    line(tongue, [(cx, nose_y + 130), (cx, nose_y + 196)], PINK_DEEP + (170,), 6)
    tongue = tongue.filter(ImageFilter.GaussianBlur(2))
    head.alpha_composite(tongue)
    # smile corners (small, at the mouth corners)
    arc(head, [cx - 196, nose_y + 118, cx - 66, nose_y + 216], 290, 80,
        OUTLINE + (220,), 8)
    arc(head, [cx + 66, nose_y + 118, cx + 196, nose_y + 216], 100, 250,
        OUTLINE + (220,), 8)
    # ---- nose (drawn last, overlapping the tongue tip: tongue licks it)
    nose = new_layer()
    dn = ImageDraw.Draw(nose)
    dn.polygon([(cx - 82, nose_y - 6), (cx + 82, nose_y - 6),
                (cx + 50, nose_y + 58), (cx, nose_y + 74),
                (cx - 50, nose_y + 58)], fill=NOSE + (255,))
    nose = nose.filter(ImageFilter.GaussianBlur(3))
    head.alpha_composite(nose)
    ellipse(head, [cx - 46, nose_y + 2, cx - 8, nose_y + 26], WHITE + (200,))
    # philtrum: short line from nose down to the mouth
    line(head, [(cx, nose_y + 74), (cx, nose_y + 112)], OUTLINE + (180,), 6)
    # ---- whisker dots
    for (wx, wy) in [(cx - 190, cy + 130), (cx - 210, cy + 170),
                     (cx + 190, cy + 130), (cx + 210, cy + 170)]:
        ellipse(head, [wx - 7, wy - 7, wx + 7, wy + 7], OUTLINE + (140,))
    # ---- head outline (soft, partial)
    arc(head, [cx - 380, cy - 300, cx + 380, cy + 300], 100, 260,
        OUTLINE + (90,), 6)
    # tilt the whole head a little: curious, alive
    head = rotate_layer(head, -7, (cx, cy))
    img.alpha_composite(head)
    return cx, cy

def draw_leaf_on_head(img, cx, cy):
    leaf = new_layer()
    d = ImageDraw.Draw(leaf)
    # little red maple-ish leaf resting on top of the head (tilted)
    lx, ly = cx + 150, cy - 330
    pts = [(lx, ly - 70), (lx + 34, ly - 34), (lx + 74, ly - 44),
           (lx + 52, ly - 4), (lx + 84, ly + 22), (lx + 34, ly + 26),
           (lx + 26, ly + 66), (lx, ly + 30), (lx - 26, ly + 66),
           (lx - 34, ly + 26), (lx - 84, ly + 22), (lx - 52, ly - 4),
           (lx - 74, ly - 44), (lx - 34, ly - 34)]
    d.polygon(pts, fill=LEAF_RED + (255,))
    d.polygon([(lx, ly - 70), (lx + 34, ly - 34), (lx + 20, ly + 6),
               (lx, ly + 30), (lx - 20, ly + 6), (lx - 34, ly - 34)],
              fill=LEAF_ORANGE + (255,))
    line(leaf, [(lx, ly - 50), (lx, ly + 66)], (150, 50, 36, 200), 5)
    # stem
    line(leaf, [(lx, ly + 60), (lx + 8, ly + 96)], (150, 50, 36, 220), 6)
    leaf = leaf.filter(ImageFilter.GaussianBlur(1.5))
    leaf = rotate_layer(leaf, 18, (lx, ly))
    img.alpha_composite(leaf)

def draw_falling_leaves(img):
    lv = new_layer()
    d = ImageDraw.Draw(lv)
    for (lx, ly, s, ang) in [(330, 420, 26, 30), (1750, 560, 30, -20),
                             (160, 900, 22, 15)]:
        pts = [(lx, ly - s), (lx + s * 0.7, ly - s * 0.3),
               (lx + s * 0.5, ly + s * 0.7), (lx, ly + s * 0.4),
               (lx - s * 0.5, ly + s * 0.7), (lx - s * 0.7, ly - s * 0.3)]
        d.polygon(pts, fill=LEAF_ORANGE + (150,))
    lv = lv.filter(ImageFilter.GaussianBlur(2))
    img.alpha_composite(lv)

# ---------------------------------------------------------------- main
def main():
    os.makedirs("/output", exist_ok=True)
    img = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    draw_background(img)
    draw_falling_leaves(img)
    draw_tail(img)
    draw_body(img)
    cx, cy = draw_head(img)
    draw_leaf_on_head(img, cx, cy)
    draw_scarf(img)  # in front of the neck, below the chin
    draw_paws(img)
    img = img.convert("RGB")
    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, "PNG", optimize=True)

if __name__ == "__main__":
    main()
