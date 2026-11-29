#!/usr/bin/env python3
"""Draw the front page of Sunday 29 November 2026 (1024x1024 PNG).

Pure Python standard library: a hand-built 5x7 bitmap font, a small
canvas of drawing primitives, and a hand-written PNG encoder.
Running this twice writes byte-identical output.
"""

import math
import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (247, 243, 232)
INK = (22, 22, 22)
RED = (163, 31, 31)
BLUE = (31, 68, 130)
GREEN = (34, 120, 60)
LIGHT = (233, 227, 211)
GRAY = (120, 117, 108)
WHITE = (255, 255, 255)

# ---------------------------------------------------------------- font: 5x7
# Each glyph is 7 rows of 5 cells; '#' is ink, '.' is empty.
FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": (".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "##..#", "#...#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    "a": (".....", ".....", ".###.", "....#", ".####", "#...#", ".####"),
    "b": ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    "c": (".....", ".....", ".####", "#....", "#....", "#....", ".####"),
    "d": ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".####"),
    "e": (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    "f": ("..##.", ".#...", ".#...", "####.", ".#...", ".#...", ".#..."),
    "g": (".....", ".####", "#...#", "#...#", ".####", "....#", ".###."),
    "h": ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    "i": (".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."),
    "j": ("...#.", ".....", "..##.", "...#.", "...#.", "...#.", ".##.."),
    "k": ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    "l": (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "m": (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    "n": (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    "o": (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    "p": (".....", "####.", "#...#", "#...#", "#...#", "####.", "#...."),
    "q": (".....", ".####", "#...#", "#...#", "#...#", ".####", "....#"),
    "r": (".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."),
    "s": (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    "t": (".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    "u": (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"),
    "v": (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "w": (".....", ".....", "#...#", "#...#", "#.#.#", "#.#.#", ".#.#."),
    "x": (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    "y": (".....", ".....", "#...#", "#...#", "#...#", ".####", "....#"),
    "z": (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    "-": (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    "(": ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ")": (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    "&": (".###.", "#...#", "#...#", ".#.#.", "#..#.", "#.#..", ".##.#"),
    "+": (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
    "=": (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    "$": ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    '"': (".#.#.", ".#.#.", ".....", ".....", ".....", ".....", "....."),
    "*": (".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."),
    "<": ("...#.", "..#..", ".#...", "#....", ".#...", "..#..", "...#."),
    ">": (".#...", "..#..", "...#.", "....#", "...#.", "..#..", ".#..."),
    "@": (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."),
}


def text_width(s, scale):
    """Pixel width of a string at a font scale (one blank column per char)."""
    if not s:
        return 0
    return len(s) * 6 * scale - scale


def wrap_text(text, scale, max_w):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines = []
    cur = ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if text_width(trial, scale) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self):
        self.buf = bytearray(bytes(PAPER) * (W * H))

    def px(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.buf[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        if w <= 0 or h <= 0:
            return
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(W, x + w)
        y1 = min(H, y + h)
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * W + x0) * 3
            self.buf[i:i + len(row)] = row

    def rect(self, x, y, w, h, color, t=1):
        self.fill_rect(x, y, w, t, color)
        self.fill_rect(x, y + h - t, w, t, color)
        self.fill_rect(x, y, t, h, color)
        self.fill_rect(x + w - t, y, t, h, color)

    def hline(self, x1, x2, y, color, t=1):
        self.fill_rect(x1, y, x2 - x1 + 1, t, color)

    def vline(self, x, y1, y2, color, t=1):
        self.fill_rect(x, y1, t, y2 - y1 + 1, color)

    def line(self, x1, y1, x2, y2, color, t=1):
        dx = abs(x2 - x1)
        dy = -abs(y2 - y1)
        sx = 1 if x1 < x2 else -1
        sy = 1 if y1 < y2 else -1
        err = dx + dy
        x, y = x1, y1
        while True:
            self.fill_rect(x - t // 2, y - t // 2, t, t, color)
            if x == x2 and y == y2:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x += sx
            if e2 <= dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int(math.sqrt(r * r - dy * dy))
            self.fill_rect(cx - dx, cy + dy, dx * 2 + 1, 1, color)

    def text(self, x, y, s, scale, color):
        cx = x
        for ch in s:
            glyph = FONT.get(ch, FONT[" "])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "#":
                        self.fill_rect(cx + col * scale, y + row * scale,
                                       scale, scale, color)
            cx += 6 * scale

    def center_text(self, cx, y, s, scale, color):
        self.text(cx - text_width(s, scale) // 2, y, s, scale, color)


# ---------------------------------------------------------------- pictograms
def picto_taiwan(c, x, y, w, h):
    """Bar chart: KMT 11, DPP 10, others 1."""
    base = y + h - 4
    bars = [(x + 50, 22, BLUE, "11"), (x + 180, 20, GREEN, "10"),
            (x + 310, 5, GRAY, "1")]
    for bx, bh, col, lab in bars:
        c.fill_rect(bx, base - bh, 70, bh, col)
        c.center_text(bx + 35, base - bh - 16, lab, 2, INK)
    c.hline(x + 20, x + w - 20, base, INK, 2)


def picto_gulf(c, x, y, w, h):
    """Blast star, two incoming arcs, a building at the right."""
    cx, cy = x + 55, y + h // 2
    for k in range(8):
        ang = k * math.pi / 4
        c.line(cx, cy, int(cx + 20 * math.cos(ang)),
               int(cy + 20 * math.sin(ang)), RED, 3)
    c.circle(cx, cy, 6, RED)
    # two dashed arcs heading right
    for j, yy in enumerate((y + 10, y + h - 12)):
        for k in range(0, 9):
            px = x + 120 + k * 22
            py = yy + (4 if j == 0 else -4) * (k % 2)
            c.fill_rect(px, py, 8, 3, INK)
    c.fill_rect(x + w - 70, y + 6, 50, h - 12, LIGHT)
    c.rect(x + w - 70, y + 6, 50, h - 12, INK, 2)
    for wy in (y + 12, y + 22):
        c.fill_rect(x + w - 62, wy, 10, 6, INK)
        c.fill_rect(x + w - 40, wy, 10, 6, INK)


def picto_quake(c, x, y, w, h):
    """Seismic zigzag between two buildings."""
    c.fill_rect(x + 16, y + 14, 34, h - 18, LIGHT)
    c.rect(x + 16, y + 14, 34, h - 18, INK, 2)
    c.fill_rect(x + w - 50, y + 20, 34, h - 24, LIGHT)
    c.rect(x + w - 50, y + 20, 34, h - 24, INK, 2)
    pts = []
    n = 9
    for k in range(n + 1):
        px = x + 60 + k * (w - 130) // n
        py = y + 8 if k % 2 == 0 else y + h - 8
        pts.append((px, py))
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        c.line(ax, ay, bx, by, RED, 3)


def picto_kunar(c, x, y, w, h):
    """A cracked wall and a burst."""
    c.fill_rect(x + 30, y + 6, 130, h - 12, LIGHT)
    c.rect(x + 30, y + 6, 130, h - 12, INK, 2)
    pts = [(x + 60, y + 6), (x + 78, y + 14), (x + 66, y + 22),
           (x + 88, y + 30), (x + 74, y + h - 6)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        c.line(ax, ay, bx, by, INK, 2)
    cx, cy = x + w - 70, y + h // 2
    for k in range(8):
        ang = k * math.pi / 4
        c.line(cx, cy, int(cx + 18 * math.cos(ang)),
               int(cy + 18 * math.sin(ang)), RED, 3)
    c.circle(cx, cy, 5, RED)


def picto_cloud(c, x, y, w, h):
    """Server racks, a cloud, a warning mark."""
    for k in range(3):
        sx = x + 24 + k * 52
        c.fill_rect(sx, y + 8, 42, h - 16, LIGHT)
        c.rect(sx, y + 8, 42, h - 16, INK, 2)
        for ly in (y + 14, y + 22, y + 30):
            c.fill_rect(sx + 6, ly, 8, 4, GREEN)
    cx, cy = x + w - 110, y + h // 2
    c.circle(cx - 22, cy + 4, 12, BLUE)
    c.circle(cx, cy - 4, 14, BLUE)
    c.circle(cx + 22, cy + 4, 12, BLUE)
    c.fill_rect(cx - 34, cy, 68, 10, BLUE)
    tx = x + w - 34
    c.line(tx, y + 8, tx + 12, y + h - 10, RED, 3)
    c.line(tx + 24, y + 8, tx + 12, y + h - 10, RED, 3)
    c.hline(tx, tx + 24, y + h - 10, RED, 3)
    c.text(tx + 8, y + 12, "!", 2, RED)


def picto_sport(c, x, y, w, h):
    """A trophy and a parade balloon."""
    tx = x + 40
    c.fill_rect(tx, y + 6, 44, 22, BLUE)
    c.rect(tx, y + 6, 44, 22, BLUE, 2)
    c.fill_rect(tx - 10, y + 8, 10, 12, BLUE)
    c.fill_rect(tx + 44, y + 8, 10, 12, BLUE)
    c.fill_rect(tx + 18, y + 28, 8, 8, BLUE)
    c.fill_rect(tx + 6, y + 36, 32, 5, BLUE)
    bx, by = x + w - 120, y + 4
    c.circle(bx, by + 14, 15, RED)
    c.line(bx - 8, by + 28, bx - 14, by + 38, INK, 2)
    c.line(bx + 8, by + 28, bx + 14, by + 38, INK, 2)
    c.fill_rect(bx - 14, by + 38, 28, 5, INK)


PICTOS = {
    "taiwan": picto_taiwan,
    "gulf": picto_gulf,
    "quake": picto_quake,
    "kunar": picto_kunar,
    "cloud": picto_cloud,
    "sport": picto_sport,
}


# ---------------------------------------------------------------- layout
def draw_panel(c, x, y, w, h, kicker, kcolor, headline, body, picto):
    c.rect(x, y, w, h, GRAY, 1)
    c.fill_rect(x + 1, y + 1, w - 2, 26, kcolor)
    c.text(x + 14, y + 7, kicker, 2, PAPER)
    PICTOS[picto](c, x + 10, y + 32, w - 20, 42)
    c.text(x + 16, y + 82, headline, 3, INK)
    lines = wrap_text(body, 2, w - 32)
    ly = y + 108
    for ln in lines[:3]:
        c.text(x + 16, ly, ln, 2, INK)
        ly += 17


def draw():
    c = Canvas()
    # masthead
    c.center_text(512, 28, "THE WORLD TODAY", 9, INK)
    c.hline(40, 984, 104, INK, 3)
    c.hline(40, 984, 110, INK, 1)
    c.center_text(512, 120, "SUNDAY, 29 NOVEMBER 2026", 3, INK)
    c.hline(40, 984, 150, INK, 2)

    # ---- lead story: Spain votes
    c.text(40, 168, "SPAIN VOTES", 3, RED)
    c.text(40, 196, "Spain goes to the polls", 4, INK)
    c.text(40, 230, "in a snap election", 4, INK)
    body = ("38.7 million voters choose the 350 seats of Congress as "
            "final polls put the PP ahead on 31%, the PSOE on 29% "
            "and Vox on 18%.")
    ly = 272
    for ln in wrap_text(body, 2, 620):
        c.text(40, ly, ln, 2, INK)
        ly += 18
    polls = [("PP", 31, BLUE), ("PSOE", 29, RED), ("VOX", 18, GREEN)]
    by = 344
    for name, val, col in polls:
        c.text(40, by + 1, name, 2, INK)
        bw = 470 * val // 31
        c.fill_rect(120, by, bw, 16, col)
        c.text(120 + bw + 10, by + 1, str(val) + "%", 2, INK)
        by += 28

    # divider + ballot box illustration
    c.vline(668, 170, 420, GRAY, 2)
    c.fill_rect(805, 185, 64, 70, WHITE)
    c.rect(805, 185, 64, 70, INK, 2)
    c.line(817, 222, 829, 234, BLUE, 4)
    c.line(829, 234, 857, 202, BLUE, 4)
    c.fill_rect(740, 250, 190, 112, LIGHT)
    c.rect(740, 250, 190, 112, INK, 3)
    c.fill_rect(795, 250, 80, 10, INK)
    c.center_text(835, 378, "Voters cast ballots", 2, INK)
    c.center_text(835, 396, "across Spain", 2, INK)

    c.hline(40, 984, 436, INK, 2)

    # ---- six story panels, two per row
    panels = [
        ("TAIWAN", BLUE, "KMT holds 11 of 22 posts",
         "DPP takes 10. Nuclear vote passes with 62% yes - 7.43m votes.",
         "taiwan"),
        ("THE GULF", RED, "Houthis hit Riyadh",
         "Houthis say they struck the airport and a refinery; the Saudi "
         "coalition says it shot the missiles down.",
         "gulf"),
        ("CALIFORNIA", BLUE, "Quake off Los Angeles",
         "Magnitude 5.0, the biggest Los Angeles quake since 2014, "
         "centred off Manhattan Beach.",
         "quake"),
        ("AFGHANISTAN", RED, "Kunar blast kills 7",
         "About 100 wounded in a blast beside a school in Kunar province.",
         "kunar"),
        ("UNITED STATES", BLUE, "Hackers breach Cloud One",
         "Intruders broke into the US Air Force's Cloud One platform.",
         "cloud"),
        ("SPORT", RED, "Spain in Davis Cup final",
         "Spain reach the Davis Cup final. The 100th Macy's parade steps "
         "off a day late.",
         "sport"),
    ]
    xs = (40, 520)
    ys = (448, 620, 792)
    for i, (kick, kcol, head, text, pic) in enumerate(panels):
        draw_panel(c, xs[i % 2], ys[i // 2], 464, 164,
                   kick, kcol, head, text, pic)

    # ---- footer
    c.hline(40, 984, 964, INK, 2)
    c.text(40, 974, "Sources: Reuters, AP, Focus Taiwan / CNA, CNN, Geo.tv",
           2, GRAY)
    c.text(40, 994, "Drawn by a Python program. All stories from "
                    "29 November 2026.", 2, GRAY)
    return c


# ---------------------------------------------------------------- PNG encode
def png_bytes(c):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)  # filter: none
        raw += c.buf[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    data = png_bytes(draw())
    out = os.path.join(here, "entry.png")
    with open(out, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (out, len(data)))


if __name__ == "__main__":
    main()
