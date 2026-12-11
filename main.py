#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. (make.fun bounty)

Writes ONE PNG image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png):
the inside of a fridge at 3 a.m., where the food is living its secret night
life.

The joke, readable in two seconds at thumbnail size: the leftovers are
holding a secret meeting around a tiny table on the middle shelf — one
takeout box standing on a chair, presenting — while up top the milk carton
stands guard with a flashlight, catching the cake with a bite taken out of
it, trying to look innocent. Down below, a carrot sleeps under a blanket
and the pickles play poker. No words carry the joke; the clock reads 3:00.

Pure Pillow, no network, no external assets. Deterministic output.
"""

import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# ---------------------------------------------------------------- palette
NAVY_TOP = (10, 20, 36)
NAVY_BOT = (24, 52, 76)
WALL = (31, 58, 82)
WALL_DARK = (20, 40, 60)
SHELF_TOP = (214, 226, 233)
SHELF_EDGE = (168, 186, 198)
SHELF_SIDE = (120, 140, 154)
WARM = (255, 214, 138)
WARM_CORE = (255, 236, 176)
INK = (24, 28, 34)
WHITE = (255, 255, 255)
CREAM = (250, 244, 228)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def rr(d, box, r, **kw):
    d.rounded_rectangle(box, radius=r, **kw)


def ell(d, box, **kw):
    d.ellipse(box, **kw)


def face(d, cx, cy, dx=0, dy=0, r=7, look=(0, 0), mouth="smile", closed=False):
    """A tiny cartoon face. look=(lx, ly) shifts the pupils."""
    lx, ly = look
    if closed:
        for sx in (-1, 1):
            ex = cx + sx * dx
            d.arc([ex - r, cy - r // 2, ex + r, cy + r // 2],
                  start=20, end=160, fill=INK, width=4)
        return
    for sx in (-1, 1):
        ex = cx + sx * dx
        ell(d, [ex - r, cy - r, ex + r, cy + r], fill=WHITE)
        ell(d, [ex - r // 2 + lx, cy - r // 2 + ly,
                ex + r // 2 + lx, cy + r // 2 + ly], fill=INK)
    if mouth == "smile":
        d.arc([cx - 12, cy + 8, cx + 12, cy + 26], start=15, end=165,
              fill=INK, width=4)
    elif mouth == "o":
        ell(d, [cx - 6, cy + 12, cx + 6, cy + 24], fill=INK)
    elif mouth == "flat":
        d.line([cx - 10, cy + 18, cx + 10, cy + 18], fill=INK, width=4)
    elif mouth == "guilty":
        d.arc([cx - 10, cy + 22, cx + 10, cy + 32], start=195, end=345,
              fill=INK, width=4)


def arm(d, x0, y0, x1, y1, color=INK, width=7):
    d.line([x0, y0, x1, y1], fill=color, width=width)
    ell(d, [x1 - 5, y1 - 5, x1 + 5, y1 + 5], fill=color)


def glow_layer(size, cx, cy, radius, color, peak=170):
    """Soft radial glow on its own RGBA layer."""
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(layer)
    steps = 24
    for i in range(steps, 0, -1):
        a = int(peak * (1 - i / steps) ** 2)
        r = radius * i / steps
        gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (a,))
    return layer.filter(ImageFilter.GaussianBlur(18))


def main():
    img = Image.new("RGB", (W, H), NAVY_TOP)
    d = ImageDraw.Draw(img)

    # --- vertical night gradient -------------------------------------
    for y in range(H):
        t = y / H
        c = tuple(int(NAVY_TOP[i] + (NAVY_BOT[i] - NAVY_TOP[i]) * t)
                  for i in range(3))
        d.line([0, y, W, y], fill=c)

    # --- back wall panels --------------------------------------------
    d.rectangle([64, 40, 960, 1010], fill=WALL)
    d.rectangle([64, 40, 960, 1010], outline=WALL_DARK, width=4)
    d.line([512, 40, 512, 1010], fill=WALL_DARK, width=3)
    d.line([64, 330, 960, 330], fill=WALL_DARK, width=2)
    d.line([64, 600, 960, 600], fill=WALL_DARK, width=2)
    d.line([64, 860, 960, 860], fill=WALL_DARK, width=2)

    # --- warm bulb glow (behind everything, above the wall) ----------
    img.paste(glow_layer((W, H), 512, 92, 430, WARM, peak=150),
              (0, 0), glow_layer((W, H), 512, 92, 430, WARM, peak=150))

    # --- wall clock, 3:00 --------------------------------------------
    ccx, ccy, cr = 150, 140, 54
    ell(d, [ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(30, 46, 66),
        outline=CREAM, width=5)
    ell(d, [ccx - cr + 8, ccy - cr + 8, ccx + cr - 8, ccy + cr - 8], fill=CREAM)
    for ang, ln in ((0, 12), (90, 12), (180, 12), (270, 12)):
        import math
        a = math.radians(ang - 90)
        x0 = ccx + (cr - 20) * math.cos(a)
        y0 = ccy + (cr - 20) * math.sin(a)
        x1 = ccx + (cr - 12) * math.cos(a)
        y1 = ccy + (cr - 12) * math.sin(a)
        d.line([x0, y0, x1, y1], fill=INK, width=4)
    # hour hand -> 3, minute hand -> 12
    d.line([ccx, ccy, ccx + 26, ccy], fill=INK, width=6)
    d.line([ccx, ccy, ccx, ccy - 34], fill=INK, width=5)
    ell(d, [ccx - 5, ccy - 5, ccx + 5, ccy + 5], fill=(198, 52, 52))

    # --- bulb fixture --------------------------------------------------
    d.rectangle([492, 40, 532, 62], fill=(90, 96, 104))
    ell(d, [488, 56, 536, 104], fill=WARM_CORE, outline=(255, 190, 90), width=3)
    d.line([512, 62, 512, 76], fill=INK, width=3)

    # --- shelves ---------------------------------------------------------
    for top in (300, 570, 870):
        d.rectangle([70, top, 954, top + 18], fill=SHELF_EDGE)
        d.rectangle([70, top, 954, top + 6], fill=SHELF_TOP)
        d.rectangle([70, top + 18, 954, top + 22], fill=SHELF_SIDE)

    # ================= TOP SHELF: milk guard + guilty cake ============
    # --- egg carton (far left): the eggs slept through the whole thing ---
    rr(d, [96, 252, 236, 300], 10, fill=(196, 190, 170))
    for ex in (124, 166, 208):
        ell(d, [ex - 16, 228, ex + 16, 258], fill=(250, 246, 232),
            outline=(200, 192, 170), width=2)
    # sleepy closed eyes on the middle egg
    d.arc([158, 238, 168, 248], start=20, end=160, fill=INK, width=3)
    d.arc([170, 238, 180, 248], start=20, end=160, fill=INK, width=3)

    # --- milk carton standing guard ------------------------------------
    mx0, mx1, my0, my1 = 300, 408, 150, 300
    # carton body: white with blue band, folded top
    d.polygon([(mx0, my1), (mx0, my0 + 34), (mx0 + 24, my0),
               (mx1 - 24, my0), (mx1, my0 + 34), (mx1, my1)],
              fill=(246, 248, 250), outline=INK, width=3)
    d.polygon([(mx0, my0 + 34), (mx1, my0 + 34), (mx1, my0 + 62),
               (mx0, my0 + 62)], fill=(52, 110, 190))
    d.rectangle([mx0 + 30, my0 + 40, mx1 - 30, my0 + 56], fill=WHITE)
    # cap
    rr(d, [mx0 + 40, my0 - 12, mx1 - 40, my0 + 6], 4, fill=(198, 52, 52))
    # face, eyes glancing right toward the cake
    face(d, 354, 228, dx=22, r=8, look=(4, 0), mouth="flat")
    # little legs
    d.rectangle([322, my1 - 2, 336, my1 + 8], fill=INK)
    d.rectangle([372, my1 - 2, 386, my1 + 8], fill=INK)
    # arm holding a flashlight, pointing right
    arm(d, 404, 240, 438, 228)
    rr(d, [434, 216, 470, 240], 6, fill=(52, 52, 58))
    ell(d, [466, 219, 476, 237], fill=WARM_CORE)

    # --- flashlight beam -------------------------------------------------
    # soft blurred cone + a brighter crisp core, so the beam reads as light
    soft_beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sbd = ImageDraw.Draw(soft_beam)
    sbd.polygon([(472, 220), (472, 238), (706, 272), (706, 192)],
                fill=(255, 230, 150, 70))
    soft_beam = soft_beam.filter(ImageFilter.GaussianBlur(7))
    img.paste(soft_beam, (0, 0), soft_beam)
    beam = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beam)
    bd.polygon([(472, 222), (472, 236), (700, 268), (700, 196)],
               fill=(255, 230, 150, 60))
    bd.polygon([(472, 224), (472, 234), (700, 252), (700, 212)],
               fill=(255, 240, 180, 55))
    img.paste(beam, (0, 0), beam)
    d = ImageDraw.Draw(img)
    # light spot on the cake
    img.paste(glow_layer((W, H), 700, 232, 90, WARM, peak=110),
              (0, 0), glow_layer((W, H), 700, 232, 90, WARM, peak=110))
    d = ImageDraw.Draw(img)

    # --- cake with a bite taken out, pretending innocence ---------------
    cx0, cx1, cy0, cy1 = 640, 872, 208, 300
    # plate
    ell(d, [cx0 - 18, 292, cx1 + 18, 312], fill=(232, 236, 240),
        outline=(180, 188, 196), width=2)
    # cake body: cream sides, pink frosting top
    rr(d, [cx0, cy0 + 26, cx1, cy1], 14, fill=(250, 236, 200),
       outline=INK, width=3)
    rr(d, [cx0, cy0, cx1, cy0 + 44], 14, fill=(244, 130, 170),
       outline=INK, width=3)
    # frosting drips
    for dx0 in range(cx0 + 8, cx1 - 8, 34):
        ell(d, [dx0, cy0 + 30, dx0 + 22, cy0 + 46], fill=(244, 130, 170))
    # cherry on top
    ell(d, [744, 186, 776, 214], fill=(198, 32, 48), outline=INK, width=2)
    d.line([762, 188, 776, 172], fill=(46, 120, 60), width=4)
    # THE BITE: scalloped chunk missing from the right edge, sponge inside
    bite = [(cx1, 226), (cx1 - 26, 232), (cx1 - 40, 248), (cx1 - 30, 264),
            (cx1 - 44, 278), (cx1 - 24, 290), (cx1, 296)]
    d.polygon(bite, fill=(176, 120, 66))
    d.polygon(bite, outline=(120, 76, 36))
    # guilty face: eyes slid sideways toward the milk, small wobbly mouth
    face(d, 748, 266, dx=24, r=8, look=(-5, 0), mouth="guilty")
    # sweat drop
    d.polygon([(700, 224), (694, 238), (706, 238)], fill=(150, 200, 240))
    ell(d, [694, 232, 706, 244], fill=(150, 200, 240))
    # crumbs on the plate: someone definitely took a bite
    for (crx, cry, cr) in ((846, 300, 4), (858, 296, 3), (836, 304, 3)):
        ell(d, [crx - cr, cry - cr, crx + cr, cry + cr], fill=(176, 120, 66))

    # ================= MIDDLE SHELF: the leftovers' meeting ============
    # --- presenter's stool (behind the table, so the table hides its legs)
    d.rectangle([478, 450, 546, 458], fill=(150, 104, 60))
    d.rectangle([484, 458, 490, 506], fill=(120, 78, 44))
    d.rectangle([534, 458, 540, 506], fill=(120, 78, 44))
    # --- meeting table ----------------------------------------------------
    # table top + pedestal
    ell(d, [312, 486, 712, 522], fill=(138, 90, 51), outline=INK, width=3)
    ell(d, [322, 488, 702, 512], fill=(172, 118, 66))
    d.rectangle([500, 514, 524, 570], fill=(120, 78, 44))
    ell(d, [470, 560, 554, 576], fill=(138, 90, 51))
    # tiny notepad on the table: "the plan"
    d.polygon([(486, 492), (540, 488), (546, 506), (492, 510)],
              fill=WHITE, outline=INK)
    d.line([494, 496, 532, 494], fill=(198, 52, 52), width=2)
    d.line([496, 502, 528, 500], fill=(120, 120, 130), width=2)
    # tiny cups
    ell(d, [596, 492, 620, 506], fill=(250, 246, 232), outline=INK, width=2)

    # --- head of the table: takeout box standing on the chair, presenting --
    # box body
    rr(d, [462, 352, 562, 450], 10, fill=(248, 248, 244), outline=INK, width=3)
    d.rectangle([462, 382, 562, 404], fill=(198, 52, 52))
    # chopsticks sticking out of the top
    d.line([486, 360, 472, 328], fill=(160, 110, 60), width=5)
    d.line([500, 360, 494, 324], fill=(160, 110, 60), width=5)
    # face + raised presenting arm
    face(d, 512, 420, dx=20, r=8, mouth="o")
    arm(d, 556, 400, 592, 364)

    # --- left member: pickle jar, seated on a stool, hand raised ----------
    d.rectangle([312, 566, 376, 574], fill=(150, 104, 60))
    rr(d, [296, 448, 392, 570], 16, fill=(214, 232, 214), outline=INK, width=3)
    rr(d, [306, 462, 382, 556], 12, fill=(168, 208, 150))
    for px in (322, 344, 366):
        rr(d, [px - 9, 470, px + 9, 548], 8, fill=(86, 150, 74))
    rr(d, [306, 448, 382, 468], 8, fill=(198, 160, 60), outline=INK, width=2)
    face(d, 344, 512, dx=18, r=7, mouth="smile")
    arm(d, 388, 470, 414, 440)

    # --- right member: noodle bowl, seated on a stool ---------------------
    d.rectangle([652, 566, 720, 574], fill=(150, 104, 60))
    # noodles piled in the bowl + chopsticks
    for i, ny in enumerate((488, 494, 500)):
        d.arc([652, ny - 8, 720, ny + 8], start=200, end=340,
              fill=(232, 190, 90), width=4)
    d.line([700, 494, 726, 446], fill=(160, 110, 60), width=5)
    d.line([712, 494, 740, 450], fill=(160, 110, 60), width=5)
    # bowl
    d.pieslice([636, 496, 736, 570], start=0, end=180, fill=(240, 240, 244),
               outline=INK, width=3)
    d.rectangle([636, 496, 736, 512], fill=(240, 240, 244), outline=INK, width=3)
    d.rectangle([636, 496, 736, 506], fill=(52, 110, 190))
    face(d, 686, 536, dx=18, r=7, mouth="smile")

    # --- front-left member: soda can --------------------------------------
    rr(d, [396, 512, 452, 570], 10, fill=(198, 52, 52), outline=INK, width=3)
    rr(d, [396, 530, 452, 548], 4, fill=(240, 240, 240))
    ell(d, [414, 504, 434, 514], fill=(200, 200, 206), outline=INK, width=2)
    face(d, 424, 548, dx=14, r=6, mouth="smile")

    # --- front-right member: sauce bottle ----------------------------------
    rr(d, [576, 508, 632, 570], 12, fill=(74, 140, 74), outline=INK, width=3)
    rr(d, [590, 492, 618, 512], 6, fill=(240, 240, 240), outline=INK, width=2)
    face(d, 604, 544, dx=14, r=6, mouth="smile")

    # ================= BOTTOM SHELF: poker pickles + sleeping carrot =====
    # --- pickle jar playing poker ------------------------------------------
    rr(d, [150, 740, 262, 870], 18, fill=(214, 232, 214), outline=INK, width=3)
    rr(d, [162, 756, 250, 856], 14, fill=(168, 208, 150))
    for px in (182, 206, 230):
        rr(d, [px - 10, 766, px + 10, 846], 9, fill=(86, 150, 74))
    rr(d, [162, 740, 250, 762], 9, fill=(198, 160, 60), outline=INK, width=2)
    face(d, 206, 812, dx=20, r=8, mouth="smile")
    # cards in its hand + on the shelf
    d.polygon([(252, 820), (286, 808), (296, 840), (262, 852)],
              fill=WHITE, outline=INK)
    d.polygon([(150, 858), (182, 852), (188, 870), (156, 870)],
              fill=WHITE, outline=INK)
    # red heart pip on the held card
    ell(d, [264, 820, 274, 830], fill=(198, 52, 52))
    ell(d, [272, 820, 282, 830], fill=(198, 52, 52))
    d.polygon([(262, 826), (282, 826), (272, 838)], fill=(198, 52, 52))

    # --- carrot asleep under a blanket --------------------------------------
    # body lying horizontally, plump so it reads at thumbnail size
    d.polygon([(400, 828), (620, 818), (642, 838), (620, 858), (400, 858)],
              fill=(232, 120, 40), outline=INK, width=3)
    for lx in (440, 500, 560):
        d.line([lx, 826, lx + 8, 850], fill=(180, 80, 20), width=3)
    # green top
    d.polygon([(400, 828), (386, 798), (402, 800), (408, 828)],
              fill=(74, 140, 74))
    d.polygon([(404, 828), (398, 792), (416, 796), (414, 828)],
              fill=(96, 170, 90))
    # closed sleeping eye near the left end
    d.arc([414, 830, 440, 848], start=20, end=160, fill=INK, width=4)
    # blanket over the middle
    rr(d, [500, 826, 566, 862], 12, fill=(92, 130, 200), outline=INK, width=3)
    ell(d, [526, 836, 540, 850], fill=(255, 230, 120))

    # --- apple asleep on the right -------------------------------------------
    ell(d, [716, 782, 812, 870], fill=(198, 52, 52), outline=INK, width=3)
    d.line([764, 784, 764, 760], fill=(90, 60, 30), width=5)
    ell(d, [766, 756, 792, 772], fill=(74, 140, 74))
    face(d, 764, 826, dx=18, r=7, closed=True)

    # --- crisper drawer below, two veggies asleep inside ----------------------
    d.rectangle([120, 918, 904, 1000], fill=(38, 62, 88), outline=WALL_DARK,
                width=3)
    d.rectangle([420, 946, 604, 962], fill=(120, 140, 154))
    # cucumber + tomato peeking over the drawer edge, eyes closed
    ell(d, [300, 886, 372, 930], fill=(86, 150, 74), outline=INK, width=3)
    d.arc([316, 902, 332, 916], start=20, end=160, fill=INK, width=4)
    d.arc([340, 902, 356, 916], start=20, end=160, fill=INK, width=4)
    ell(d, [660, 888, 726, 930], fill=(198, 52, 52), outline=INK, width=3)
    d.arc([676, 902, 692, 916], start=20, end=160, fill=INK, width=4)
    d.arc([698, 902, 714, 916], start=20, end=160, fill=INK, width=4)

    # --- cold mist + vignette -------------------------------------------------
    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    for (mx, my, mr) in ((300, 960, 260), (700, 980, 300), (512, 120, 200)):
        md.ellipse([mx - mr, my - mr // 3, mx + mr, my + mr // 3],
                   fill=(200, 220, 240, 16))
    mist = mist.filter(ImageFilter.GaussianBlur(30))
    img.paste(mist, (0, 0), mist)

    # vignette: darken the corners
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-260, -260, W + 260, H + 260], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new("RGB", (W, H), (4, 8, 16))
    img = Image.composite(img, dark, vig)

    # --- save ------------------------------------------------------------------
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote", path, img.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
