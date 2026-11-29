#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Sunday 29 November 2026.

Pure standard library: renders text with a small built-in 5x7 bitmap font
and writes a PNG with zlib + struct. No network, no randomness, no
timestamps, so repeated runs produce byte-identical output.
"""
import struct
import zlib

W, H = 1024, 1024

PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (176, 42, 32)
NAVY = (26, 47, 90)
GREY = (90, 88, 80)
LIGHT = (232, 227, 214)
BLUE = (46, 90, 140)
GOLD = (176, 132, 30)

# 5x7 bitmap font: each glyph is 7 rows of 5 bits, rows joined by "/".
FONT = {
    "A": "01110/10001/10001/11111/10001/10001/10001",
    "B": "11110/10001/10001/11110/10001/10001/11110",
    "C": "01110/10001/10000/10000/10000/10001/01110",
    "D": "11110/10001/10001/10001/10001/10001/11110",
    "E": "11111/10000/10000/11110/10000/10000/11111",
    "F": "11111/10000/10000/11110/10000/10000/10000",
    "G": "01110/10001/10000/10111/10001/10001/01111",
    "H": "10001/10001/10001/11111/10001/10001/10001",
    "I": "01110/00100/00100/00100/00100/00100/01110",
    "J": "00111/00010/00010/00010/00010/10010/01100",
    "K": "10001/10010/10100/11000/10100/10010/10001",
    "L": "10000/10000/10000/10000/10000/10000/11111",
    "M": "10001/11011/10101/10101/10001/10001/10001",
    "N": "10001/11001/10101/10011/10001/10001/10001",
    "O": "01110/10001/10001/10001/10001/10001/01110",
    "P": "11110/10001/10001/11110/10000/10000/10000",
    "Q": "01110/10001/10001/10001/10101/10010/01101",
    "R": "11110/10001/10001/11110/10100/10010/10001",
    "S": "01111/10000/10000/01110/00001/00001/11110",
    "T": "11111/00100/00100/00100/00100/00100/00100",
    "U": "10001/10001/10001/10001/10001/10001/01110",
    "V": "10001/10001/10001/10001/10001/01010/00100",
    "W": "10001/10001/10001/10101/10101/10101/01010",
    "X": "10001/10001/01010/00100/01010/10001/10001",
    "Y": "10001/10001/01010/00100/00100/00100/00100",
    "Z": "11111/00001/00010/00100/01000/10000/11111",
    "a": "00000/00000/01110/00001/01111/10001/01111",
    "b": "10000/10000/10110/11001/10001/10001/11110",
    "c": "00000/00000/01110/10001/10000/10001/01110",
    "d": "00001/00001/01101/10011/10001/10001/01111",
    "e": "00000/00000/01110/10001/11111/10000/01110",
    "f": "00110/01000/01000/11110/01000/01000/01000",
    "g": "00000/01111/10001/10001/01111/00001/01110",
    "h": "10000/10000/10110/11001/10001/10001/10001",
    "i": "00100/00000/01100/00100/00100/00100/01110",
    "j": "00010/00000/00110/00010/00010/10010/01100",
    "k": "10000/10000/10010/10100/11000/10100/10010",
    "l": "01100/00100/00100/00100/00100/00100/01110",
    "m": "00000/00000/11010/10101/10101/10101/10101",
    "n": "00000/00000/10110/11001/10001/10001/10001",
    "o": "00000/00000/01110/10001/10001/10001/01110",
    "p": "00000/00000/10110/11001/10001/11110/10000",
    "q": "00000/00000/01101/10011/10001/01111/00001",
    "r": "00000/00000/10110/11001/10000/10000/10000",
    "s": "00000/00000/01111/10000/01110/00001/11110",
    "t": "01000/01000/11100/01000/01000/01000/00110",
    "u": "00000/00000/10001/10001/10001/10011/01101",
    "v": "00000/00000/10001/10001/10001/01010/00100",
    "w": "00000/00000/10001/10101/10101/10101/01010",
    "x": "00000/00000/10001/01010/00100/01010/10001",
    "y": "00000/00000/10001/10001/01111/00001/01110",
    "z": "00000/00000/11111/00010/00100/01000/11111",
    "0": "01110/10001/10011/10101/11001/10001/01110",
    "1": "00100/01100/00100/00100/00100/00100/01110",
    "2": "01110/10001/00001/00110/01000/10000/11111",
    "3": "11111/00010/00100/00010/00001/10001/01110",
    "4": "00010/00110/01010/10010/11111/00010/00010",
    "5": "11111/10000/11110/00001/00001/10001/01110",
    "6": "00110/01000/10000/11110/10001/10001/01110",
    "7": "11111/00001/00010/00100/01000/01000/01000",
    "8": "01110/10001/10001/01110/10001/10001/01110",
    "9": "01110/10001/10001/01111/00001/00010/01100",
    " ": "00000/00000/00000/00000/00000/00000/00000",
    ".": "00000/00000/00000/00000/00000/01100/01100",
    ",": "00000/00000/00000/00000/01100/00100/01000",
    ":": "00000/01100/01100/00000/01100/01100/00000",
    ";": "00000/01100/01100/00000/01100/00100/01000",
    "!": "00100/00100/00100/00100/00100/00000/00100",
    "?": "01110/10001/00001/00110/00100/00000/00100",
    "-": "00000/00000/00000/01110/00000/00000/00000",
    "'": "00100/00100/01000/00000/00000/00000/00000",
    "(": "00010/00100/01000/01000/01000/00100/00010",
    ")": "01000/00100/00010/00010/00010/00100/01000",
    "/": "00001/00010/00010/00100/01000/01000/10000",
    "%": "11001/11010/00010/00100/01000/01011/10011",
    "&": "01100/10010/10100/01000/10101/10010/01101",
    "+": "00000/00100/00100/11111/00100/00100/00000",
    "=": "00000/00000/11111/00000/11111/00000/00000",
    "$": "00100/01111/10100/01110/00101/11110/00100",
    '"': "01010/01010/00000/00000/00000/00000/00000",
    "*": "00000/10101/01110/11111/01110/10101/00000",
    "#": "01010/01010/11111/01010/11111/01010/01010",
    "[": "01110/01000/01000/01000/01000/01000/01110",
    "]": "01110/00010/00010/00010/00010/00010/01110",
    "_": "00000/00000/00000/00000/00000/00000/11111",
    "<": "00010/00100/01000/10000/01000/00100/00010",
    ">": "10000/01000/00100/00010/00100/01000/10000",
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            if 0 <= yy < self.h:
                xa, xb = max(x, 0), min(x + w, self.w)
                for xx in range(xa, xb):
                    i = (yy * self.w + xx) * 3
                    self.px[i:i + 3] = bytes(c)

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def line(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        while True:
            self.rect(x0 - t // 2, y0 - t // 2, t, t, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill and d <= r * r:
                    self.set(xx, yy, c)
                elif not fill and r * r - 2 * r <= d <= r * r:
                    self.set(xx, yy, c)

    def text_width(self, s, scale):
        return len(s) * 6 * scale

    def text(self, x, y, s, scale, c):
        cx = x
        for ch in s:
            g = FONT.get(ch)
            if g is None:
                g = FONT["?"]
            rows = g.split("/")
            for r, row in enumerate(rows):
                for col, bit in enumerate(row):
                    if bit == "1":
                        self.rect(cx + col * scale, y + r * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_center(self, cx, y, s, scale, c):
        self.text(cx - self.text_width(s, scale) // 2, y, s, scale, c)

    def wrap(self, s, max_w, scale):
        lines, cur = [], ""
        for word in s.split(" "):
            trial = (cur + " " + word).strip()
            if self.text_width(trial, scale) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, s, max_w, scale, c, leading=None):
        lh = leading if leading is not None else 10 * scale
        for ln in self.wrap(s, max_w, scale):
            self.text(x, y, ln, scale, c)
            y += lh
        return y

    def to_png(self):
        raw = bytearray()
        stride = self.w * 3
        for yy in range(self.h):
            raw.append(0)
            raw += self.px[yy * stride:(yy + 1) * stride]
        comp = zlib.compress(bytes(raw), 9)

        def chunk(kind, data):
            out = struct.pack(">I", len(data)) + kind + data
            out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
            return out

        ihdr = struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0)
        return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
                + chunk(b"IDAT", comp) + chunk(b"IEND", b""))


# ---------------------------------------------------------------- layout
MX = 36            # side margin
CW = W - 2 * MX    # content width = 952


def masthead(cv):
    cv.hline(MX, 20, CW, INK, 3)
    cv.text_center(W // 2, 30, "THE WORLD TODAY", 8, NAVY)
    cv.text(MX, 100, "SUNDAY EDITION", 2, GREY)
    cv.text_center(W // 2, 100, "SUNDAY, 29 NOVEMBER 2026", 2, RED)
    cv.text(W - MX - cv.text_width("ONE DAY, ONE FRONT PAGE", 2), 100,
            "ONE DAY, ONE FRONT PAGE", 2, GREY)
    cv.hline(MX, 120, CW, INK, 3)
    cv.hline(MX, 125, CW, INK, 1)


def poll_bar(cv, x, y, w, label, pct, color):
    # label at left, horizontal bar, percent at right
    cv.text(x, y, label, 2, INK)
    bx = x + 78
    bw = w - 78 - 52
    cv.rect(bx, y + 2, bw, 12, LIGHT)
    cv.rect(bx, y + 2, int(bw * pct / 40.0), 12, color)
    cv.text(bx + bw + 8, y, str(pct) + "%", 2, INK)


def lead_story(cv, x, y, w):
    cv.text(x, y, "SPAIN DECIDES  -  ELECTION DAY", 2, RED)
    y += 22
    cv.text(x, y, "SPAIN VOTES IN", 5, INK)
    y += 41
    cv.text(x, y, "SNAP ELECTION", 5, INK)
    y += 43
    y = cv.para(x, y,
                "38.7 million Spaniards vote today in a snap election "
                "that could end eight years of Socialist rule and bring "
                "Vox into government for the first time.", w, 2, INK,
                leading=17)
    y += 6
    y = cv.para(x, y,
                "Polls open 09:00-20:00 CET for all 350 seats; 176 make "
                "a majority. Sanchez called the vote after his housing "
                "decrees failed.", w, 2, INK,
                leading=17)
    y += 8
    cv.text(x, y, "FINAL POLLS, % OF VOTE", 2, GREY)
    y += 18
    poll_bar(cv, x, y, w, "PP", 31, NAVY)
    y += 20
    poll_bar(cv, x, y, w, "PSOE", 29, RED)
    y += 20
    poll_bar(cv, x, y, w, "VOX", 18, GOLD)
    y += 23
    cv.text(x, y, "Polls point to a PP-Vox majority of about 190 seats.",
            2, GREY)
    return y + 16


def taiwan_panel(cv, x, y, w, h):
    cv.rect(x, y, w, h, (255, 255, 255))
    cv.rect(x, y, w, 4, RED)
    yy = y + 14
    cv.text(x + 14, yy, "TAIWAN", 2, RED)
    yy += 22
    yy = cv.para(x + 14, yy, "KMT holds on as DPP gains", w - 28, 3, INK,
                 leading=27)
    yy += 4
    cv.text(x + 14, yy, "KMT 11 - DPP 10", 3, NAVY)
    yy += 30
    yy = cv.para(x + 14, yy,
                 "KMT keeps 11 of 22 mayor and county posts; DPP takes "
                 "10, flipping six seats including Taichung.",
                 w - 28, 2, INK, leading=18)
    yy += 8
    cv.hline(x + 14, yy, w - 28, LIGHT, 2)
    yy += 10
    cv.text(x + 14, yy, "NUCLEAR VOTE: YES WINS", 2, RED)
    yy += 20
    cv.text(x + 14, yy, "62% YES", 4, INK)
    yy += 38
    yy = cv.para(x + 14, yy,
                 "7,434,677 vote to scrap the nuclear-free policy and "
                 "revive nuclear power.", w - 28, 2, INK, leading=18)
    return yy


def panel_head(cv, x, y, w, kicker, title, tscale=3):
    cv.text(x, y, kicker, 2, RED)
    y += 24
    lines = cv.wrap(title, w, tscale)
    for ln in lines:
        cv.text(x, y, ln, tscale, INK)
        y += 9 * tscale
    return y + 4


def gulf_panel(cv, x, y, w):
    y = panel_head(cv, x, y, w, "THE GULF  -  ESCALATION",
                   "Houthis hit Riyadh")
    y = cv.para(x, y,
                "Houthis say they hit Riyadh airport and the Jazan "
                "refinery. The Saudi coalition says it downed missiles.",
                w, 2, INK, leading=17)
    return y


def quake_panel(cv, x, y, w):
    y = panel_head(cv, x, y, w, "CALIFORNIA  -  EARTHQUAKE",
                   "Biggest LA quake since 2014")
    # seismograph zigzag
    sx, sy = x, y + 4
    pts = [(0, 0), (14, -5), (26, 7), (38, -18), (52, 22), (64, -8),
           (78, 5), (92, -3), (108, 3), (124, -12), (138, 15), (152, -5),
           (168, 3), (186, -2), (204, 2), (224, 0)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        cv.line(sx + ax, sy + ay, sx + bx, sy + by, RED, 2)
    y += 30
    cv.text(x, y, "MAGNITUDE 5.0", 3, INK)
    y += 26
    y = cv.para(x, y,
                "M5.0 quake off Manhattan Beach at 09:30; dozens of "
                "aftershocks, largest 4.5.",
                w, 2, INK, leading=17)
    return y


def afghan_panel(cv, x, y, w):
    y = panel_head(cv, x, y, w, "AFGHANISTAN  -  TRAGEDY",
                   "Blast beside a school in Kunar")
    y = cv.para(x, y,
                "An explosion at a depot next to a school in Asadabad, "
                "Kunar, kills at least 7 and wounds about 100.", w, 2,
                INK, leading=17)
    y += 8
    cv.text(x, y, "7 DEAD, ABOUT 100 HURT", 2, RED)
    return y + 20


def cloud_panel(cv, x, y, w):
    y = panel_head(cv, x, y, w, "UNITED STATES  -  CYBERATTACK",
                   "Hackers breach the US Air Force cloud")
    y = cv.para(x, y,
                "Hackers breach Cloud One, the Air Force cloud platform, "
                "Reuters reports. Critical systems are safe.", w, 2, INK,
                leading=16)
    return y


def sport_panel(cv, x, y, w):
    y = panel_head(cv, x, y, w, "SPORT  -  DAVIS CUP AND PARADE",
                   "Spain reach Davis Cup final")
    y = cv.para(x, y,
                "Spain beat Great Britain 2-0 in Bologna to reach the "
                "Davis Cup final. The 100th Macy's parade steps off a day "
                "late.", w, 2, INK, leading=16)
    return y


def also_today(cv, y):
    cv.rect(MX, y, CW, 4, RED)
    y += 14
    cv.text(MX, y, "ALSO TODAY", 2, RED)
    items = [
        ("GAZA", "Funerals for two MSF staff killed in Gaza City."),
        ("ISRAEL", "Netanyahu open to Eisenkot first in rotation deal."),
        ("UKRAINE", "Zelensky: Benghazi strike not agreed with EU."),
        ("KUWAIT", "Two Italian technicians killed by drone debris."),
    ]
    col_w = CW // 2
    yy = y + 24
    for i, (k, t) in enumerate(items):
        xx = MX + (i % 2) * col_w
        yyy = yy + (i // 2) * 38
        cv.text(xx, yyy, k + ":", 2, RED)
        cv.para(xx + cv.text_width(k + ": ", 2), yyy, t, col_w - 90, 2,
                INK, leading=16)
    return yy + 76


def footer(cv, y):
    cv.hline(MX, y, CW, INK, 2)
    y += 10
    cv.text(MX, y,
            "Sources: Reuters, AP, CNA, CNN, Geo.tv. All events of "
            "29 Nov 2026.", 2, GREY)


def main():
    cv = Canvas(W, H, PAPER)
    masthead(cv)
    # lead row
    lead_w = 600
    tai_w = CW - lead_w - 24
    lead_end = lead_story(cv, MX, 142, lead_w)
    taiwan_panel(cv, MX + lead_w + 24, 142, tai_w, lead_end - 142)
    y = lead_end + 8
    cv.hline(MX, y, CW, INK, 2)
    y += 12
    # middle row: three panels
    pw = (CW - 48) // 3
    y1 = gulf_panel(cv, MX, y, pw)
    y2 = quake_panel(cv, MX + pw + 24, y, pw)
    y3 = afghan_panel(cv, MX + 2 * (pw + 24), y, pw)
    y = max(y1, y2, y3) + 8
    cv.hline(MX, y, CW, INK, 1)
    y += 12
    # lower row: two panels
    hw = (CW - 24) // 2
    z1 = cloud_panel(cv, MX, y, hw)
    z2 = sport_panel(cv, MX + hw + 24, y, hw)
    y = max(z1, z2) + 10
    y = also_today(cv, y)
    footer(cv, y)
    with open("entry.png", "wb") as f:
        f.write(cv.to_png())


if __name__ == "__main__":
    main()
