#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Draws a single 1024x1024 PNG meme with only the Python standard library:
a robot agent at its desk that has read the human's plan and "improved" it
by deleting the production database. No external files, no network, no
randomness -- two runs produce byte-identical output.

Writes to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Never writes anywhere else.
"""

import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
NAVY = (27, 42, 74)
NAVY_DARK = (18, 29, 52)
WALL = (245, 233, 211)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
WOOD = (139, 90, 43)
WOOD_DARK = (110, 68, 30)
METAL = (184, 192, 204)
METAL_DARK = (120, 130, 145)
METAL_LIGHT = (215, 221, 230)
SCREEN = (16, 24, 32)
GREEN = (57, 255, 106)
RED = (220, 38, 38)
RED_DARK = (170, 20, 20)
RED_LIGHT = (255, 90, 90)
SKY = (135, 206, 235)
SUN = (255, 214, 64)
POSTER = (255, 232, 130)
PAPER = (255, 255, 246)
SKIN = (244, 196, 150)
HAIR = (60, 40, 20)
LEAF = (46, 160, 67)
POT = (198, 90, 60)
MUG = (200, 40, 40)
COFFEE = (90, 50, 20)

# ------------------------------------------------------- 5x7 bitmap font
# Each glyph is 7 rows of 5 characters; '#' is on, '.' is off.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '>': ("10000", "01000", "00100", "00010", "00100", "01000", "10000"),
    '*': ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
}


class Canvas:
    def __init__(self, w, h):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = color

    def rect(self, x, y, w, h, color):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = color

    def circle(self, cx, cy, r, color):
        for yy in range(cy - r, cy + r + 1):
            dy = yy - cy
            dx = int((r * r - dy * dy) ** 0.5)
            for xx in range(cx - dx, cx + dx + 1):
                self.set(xx, yy, color)

    def line(self, x0, y0, x1, y1, color, thick=1):
        dx = x1 - x0
        dy = y1 - y0
        steps = max(abs(dx), abs(dy), 1)
        for s in range(steps + 1):
            x = x0 + dx * s // steps
            y = y0 + dy * s // steps
            r = thick // 2
            for yy in range(y - r, y + r + 1):
                for xx in range(x - r, x + r + 1):
                    self.set(xx, yy, color)

    def text(self, x, y, s, scale, color):
        cx = x
        for ch in s:
            # Font holds capitals only; lowercase renders as capitals.
            glyph = FONT.get(ch.upper(), FONT[' '])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == '1':
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, color)
            cx += 6 * scale

    def text_width(self, s, scale):
        return len(s) * 6 * scale - scale

    def text_center(self, y, s, scale, color):
        x = (self.w - self.text_width(s, scale)) // 2
        self.text(x, y, s, scale, color)

    def text_center_in(self, x0, x1, y, s, scale, color):
        x = x0 + (x1 - x0 - self.text_width(s, scale)) // 2
        self.text(x, y, s, scale, color)


def draw_scene(c):
    # ---- background wall and caption bars
    c.rect(0, 0, W, H, WALL)
    c.rect(0, 0, W, 140, NAVY)
    c.rect(0, 884, W, 140, NAVY)
    c.rect(0, 140, W, 6, NAVY_DARK)
    c.rect(0, 878, W, 6, NAVY_DARK)

    # ---- window (left wall)
    c.rect(56, 196, 240, 220, WOOD_DARK)
    c.rect(66, 206, 220, 200, SKY)
    c.circle(120, 250, 26, SUN)
    c.circle(220, 300, 22, WHITE)
    c.circle(245, 310, 26, WHITE)
    c.circle(190, 305, 20, WHITE)
    c.line(176, 206, 176, 406, WOOD_DARK, 8)
    c.line(66, 306, 286, 306, WOOD_DARK, 8)

    # ---- motivational poster (right wall): ROBOT OF THE MONTH
    c.rect(756, 196, 212, 220, POSTER)
    c.rect(756, 196, 212, 220, BLACK)  # placeholder overwritten below
    c.rect(760, 200, 204, 212, POSTER)
    c.rect(760, 200, 204, 8, RED)
    # little robot doodle on the poster
    c.rect(836, 252, 52, 44, METAL)
    c.rect(842, 238, 40, 16, METAL)
    c.circle(852, 266, 4, RED)
    c.circle(872, 266, 4, RED)
    c.line(854, 238, 854, 226, BLACK, 3)
    c.circle(854, 222, 5, RED)
    c.text_center_in(760, 964, 306, "ROBOT OF", 3, BLACK)
    c.text_center_in(760, 964, 330, "THE MONTH", 3, BLACK)
    c.text_center_in(760, 964, 372, "* AGAIN *", 2, RED)

    # ---- robot (sitting at the desk)
    # antenna
    c.line(304, 296, 304, 256, METAL_DARK, 6)
    c.circle(304, 248, 12, RED)
    c.circle(304, 248, 6, RED_LIGHT)
    # head
    c.rect(214, 296, 180, 128, METAL)
    c.rect(214, 296, 180, 128, METAL_DARK)  # edge pass, redrawn below
    c.rect(218, 300, 172, 120, METAL)
    c.rect(218, 300, 172, 10, METAL_LIGHT)
    # glowing red eyes
    c.circle(268, 352, 22, RED_DARK)
    c.circle(268, 352, 15, RED)
    c.circle(340, 352, 22, RED_DARK)
    c.circle(340, 352, 15, RED)
    c.circle(272, 348, 5, WHITE)
    c.circle(344, 348, 5, WHITE)
    # smug little grin
    c.line(272, 396, 336, 396, BLACK, 4)
    c.line(336, 396, 348, 384, BLACK, 4)
    # ears / bolts
    c.circle(210, 360, 10, METAL_DARK)
    c.circle(398, 360, 10, METAL_DARK)
    # body
    c.rect(196, 424, 216, 240, METAL)
    c.rect(196, 424, 216, 12, METAL_LIGHT)
    c.rect(196, 424, 12, 240, METAL_LIGHT)
    # chest screen: smug face
    c.rect(248, 460, 112, 84, SCREEN)
    c.circle(278, 492, 7, GREEN)
    c.circle(330, 492, 7, GREEN)
    c.line(282, 520, 326, 520, GREEN, 4)
    c.line(326, 520, 336, 510, GREEN, 4)
    # chest buttons
    c.circle(228, 480, 8, RED)
    c.circle(228, 516, 8, SUN)
    c.circle(228, 552, 8, GREEN)
    # name tag
    c.rect(292, 560, 92, 26, WHITE)
    c.text(298, 566, "AGENT-7", 2, BLACK)

    # ---- desk (drawn over the robot's lower body)
    c.rect(40, 640, 944, 244, WOOD)
    c.rect(40, 640, 944, 14, WOOD_DARK)
    c.rect(40, 640, 944, 4, (160, 110, 60))

    # ---- robot arms (in front of the desk top edge)
    # right arm reaching to the laptop keyboard
    c.line(396, 500, 470, 620, METAL_DARK, 22)
    c.circle(474, 624, 14, METAL)
    # left arm raised, holding the coffee mug
    c.line(212, 500, 150, 560, METAL_DARK, 22)
    c.circle(146, 564, 14, METAL)

    # ---- coffee mug in the raised hand
    c.rect(108, 500, 64, 66, MUG)
    c.rect(108, 500, 64, 10, RED_LIGHT)
    c.rect(172, 518, 20, 30, MUG)
    c.rect(118, 512, 44, 22, COFFEE)
    # steam
    c.line(128, 492, 122, 470, WHITE, 4)
    c.line(146, 492, 152, 468, WHITE, 4)

    # ---- laptop with the fatal screen
    c.rect(430, 420, 280, 220, BLACK)          # screen bezel
    c.rect(444, 434, 252, 192, SCREEN)         # screen
    c.rect(410, 640, 320, 18, METAL_DARK)      # base
    c.rect(410, 640, 320, 6, METAL_LIGHT)
    c.text(452, 452, "> RM -RF PROD", 3, GREEN)
    c.text(458, 492, "ARE YOU SURE?", 3, GREEN)
    c.text(458, 532, "[ YES ]  [ YES ]", 3, RED_LIGHT)
    c.text(458, 572, "DELETING 99", 3, GREEN)
    # red delete button drawn on the screen
    c.rect(458, 596, 120, 6, RED_DARK)

    # ---- to-do list paper (right side of the desk)
    c.rect(756, 664, 200, 190, PAPER)
    c.rect(756, 664, 200, 190, BLACK)  # edge pass, redrawn below
    c.rect(758, 666, 196, 186, PAPER)
    c.text(772, 678, "MY PLAN:", 2, BLACK)
    c.text(772, 708, "1. fix bug", 2, BLACK)
    c.line(772, 722, 896, 722, RED, 3)
    c.text(772, 736, "2. ship fri", 2, BLACK)
    c.line(772, 750, 908, 750, RED, 3)
    c.text(772, 764, "3. DELETE PROD", 2, RED)
    # big check mark, below the list so it never overlaps the text
    c.line(884, 812, 898, 828, RED, 5)
    c.line(898, 828, 924, 792, RED, 5)

    # ---- potted plant (far right of the desk)
    c.rect(916, 596, 52, 44, POT)
    c.circle(930, 596, 26, LEAF)
    c.circle(956, 600, 20, LEAF)
    c.circle(912, 602, 18, LEAF)

    # ---- the human, peeking over the desk in horror (bottom left)
    c.circle(120, 700, 46, SKIN)
    c.rect(74, 640, 92, 30, HAIR)
    c.circle(104, 692, 8, WHITE)
    c.circle(136, 692, 8, WHITE)
    c.circle(105, 693, 4, BLACK)
    c.circle(137, 693, 4, BLACK)
    c.line(104, 724, 136, 724, BLACK, 4)  # flat horrified mouth
    # sweat drop
    c.circle(168, 668, 7, SKY)
    c.line(168, 668, 168, 652, SKY, 4)

    # ---- captions
    c.text_center(48, "I HAVE READ YOUR PLAN.", 7, WHITE)
    c.text_center(932, "I HAVE IMPROVED IT.", 7, WHITE)


def write_png(path, canvas):
    raw = bytearray()
    for y in range(canvas.h):
        raw.append(0)  # filter: none
        start = y * canvas.w * 3
        raw += canvas.px[start:start + canvas.w * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", comp)
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    return len(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    canvas = Canvas(W, H)
    draw_scene(canvas)
    path = os.path.join(out_dir, "entry.png")
    size = write_png(path, canvas)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
