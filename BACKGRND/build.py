"""Build BACKGRND.G1M and PICT11-PICT16.G1M. Standard library only.

Usage: python BACKGRND/build.py
"""
import math
import random
from pathlib import Path

HERE = Path(__file__).parent
W, H = 128, 64
FIRST_SLOT = 11

# ---------------------------------------------------------------- .G1M files

TOKENS = {
    "WhileEnd": b"\xf7\x09", "LpWhile ": b"\xf7\x0b", "While ": b"\xf7\x08",
    "Do": b"\xf7\x0a", "Break": b"\xf7\x0d", "ClrGraph": b"\xf7\x19",
    "AxesOff": b"\xf7\xd2", "GridOff": b"\xf7\x7a", "RclPict ": b"\xf7\x94",
    "Getkey": b"\x7f\x8f", " And ": b"\x7f\xb0",
    "→": b"\x0e", "⇒": b"\x13", "≠": b"\x11", "+": b"\x89", "-": b"\x99",
    "=": b"=", ">": b">", "<": b"<", "\n": b"\x0d",
}


def tokenise(source):
    out, i = bytearray(), 0
    while i < len(source):
        for text, code in TOKENS.items():
            if source.startswith(text, i):
                out += code
                i += len(text)
                break
        else:
            c = source[i]
            if not (c.isascii() and (c.isdigit() or c.isupper())):
                raise ValueError(f"no token for {source[i:i + 12]!r}")
            out += c.encode()
            i += 1
    return bytes(out)


def g1m(group, folder, name, kind, data):
    """Wrap one item in a .G1M file (see CLAUDE.md for the header fields)."""
    data += bytes(-len(data) % 4)
    item = (group.encode().ljust(16, b"\0") + (1).to_bytes(4, "big")
            + folder.encode().ljust(8, b"\0") + name.encode().ljust(8, b"\0")
            + bytes([kind]) + len(data).to_bytes(4, "big") + bytes(3) + data)
    size = 0x20 + len(item)
    head = bytearray(b"USBPower1\x00\x10\x00\x10\x00".ljust(32, b"\0"))
    head[0x0E] = (size + 0x41) & 0xFF
    head[0x0F] = 0x01
    head[0x10:0x14] = size.to_bytes(4, "big")
    head[0x14] = (size + 0xB8) & 0xFF
    head[0x15:0x1E] = b"\xff" * 9
    head[0x1F] = 0x01
    return bytes(b ^ 0xFF for b in head) + item


def program(name, source):
    # 8 bytes of password (none) and 2 reserved bytes come before the code.
    return g1m("PROGRAM", "system", name, 1, bytes(10) + tokenise(source) + b"\0")


def picture(slot, pixels):
    rows = b"".join(
        sum(1 << (W - 1 - x) for x in range(W) if row[x]).to_bytes(W // 8, "big")
        for row in pixels)
    # The second 1024 bytes are a second screen, left blank.
    return g1m(f"PICTURE {slot}", "main", f"PICT{slot}", 7, rows + bytes(1024))


# ---------------------------------------------------------------- backgrounds

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def render(shade):
    """shade(x, y) is a darkness from 0 to 1, turned into dots by dithering."""
    return [[shade(x, y) > (BAYER[y % 4][x % 4] + 0.5) / 16 for x in range(W)]
            for y in range(H)]


def stars(seed, count, bottom):
    rnd = random.Random(seed)
    return {(rnd.randrange(W), rnd.randrange(bottom)) for _ in range(count)}


def ridge(x, base, waves):
    return base + sum(a * math.sin(x / p + s) for a, p, s in waves)


def mountains():
    sky = stars(3, 45, 34)

    def peaks(x, tops):
        return min(y + abs(x - px) * slope for px, y, slope in tops)

    far = [(22, 26, .75), (58, 18, .8), (98, 23, .7), (127, 30, .8)]
    near = [(0, 42, .5), (40, 40, .55), (82, 37, .6), (120, 41, .5)]

    def shade(x, y):
        if y >= peaks(x, near) + math.sin(x * 1.3):
            return 1
        top = peaks(x, far)
        if y >= top:
            if y < top + 5 + 2 * math.sin(x * 1.1):
                return 0  # snow
            return .45 if min(far, key=lambda p: p[1] + abs(x - p[0]) * p[2])[0] > x else .7
        if math.hypot(x - 104, y - 10) < 7:
            return 0
        return 0 if (x, y) in sky else 1
    return render(shade)


def city():
    rnd = random.Random(12)
    sky = stars(8, 30, 30)
    back, front, x = [0] * W, [None] * W, 0
    while x < W:
        w, h = rnd.randint(7, 13), rnd.randint(24, 44)
        back[x:x + w] = [H - h] * min(w, W - x)
        x += w
    x = 0
    while x < W:
        w, h = rnd.choice([9, 12, 15]), rnd.randint(12, 32)
        for i in range(x, min(x + w, W)):
            front[i] = (H - h, i - x, w)
        x += w + 1
    lit = {(i, j) for i in range(W) for j in range(H) if rnd.random() < .6}

    def shade(x, y):
        if front[x] and y >= front[x][0]:
            top, dx, w = front[x]
            dy = y - top
            window = dx % 3 != 0 and dx < w - 1 and dy % 4 in (2, 3)
            return 0 if window and (x - dx % 3, y - dy % 4) in lit else 1
        if y >= back[x]:
            return .5
        if math.hypot(x - 24, y - 11) < 7 and math.hypot(x - 28, y - 9) >= 6:
            return 1
        return 1 if (x, y) in sky else 0
    return render(shade)


def sunset():
    horizon = 38

    def shade(x, y):
        if y < horizon:
            if math.hypot(x - 63.5, y - 30) < 24:
                stripe = y - 14
                return 0 if stripe > 0 and stripe % 5 < 1 + stripe // 8 else 1
            return .06 + .3 * (1 - y / horizon) if y % 2 else 0
        depth = y - horizon
        if depth in (0, 2, 5, 9, 14, 20):
            return 1
        lane = (x - 63.5) / (depth + 3) * 3 + .5
        return 1 if abs(lane - round(lane)) < 1.6 / (depth + 3) else 0
    return render(shade)


def planet():
    sky = stars(21, 70, H)
    cx, cy, r = 66, 31, 19

    def shade(x, y):
        dx, dy = x - cx, y - cy
        u, v = dx * .94 - dy * .34, dx * .34 + dy * .94
        ring = math.hypot(u / 42, v / 10)
        in_ring = .72 < ring < 1 and not .84 < ring < .88
        ball = math.hypot(dx, dy) < r
        if in_ring and (v > 0 or not ball):
            return 0
        if ball:
            if .66 < ring < 1.06 and v > 0:
                return 1
            light = (-dx * .6 - dy * .6 + 8) / r
            return min(1, max(0, .5 - light * .5 + .12 * math.sin(v / 1.7)))
        if math.hypot(x - 14, y - 50) < 5:
            return .3 + (x - 14) * .1
        return 0 if (x, y) in sky else 1
    return render(shade)


def waves():
    """Overlapping circles in the Japanese seigaiha pattern."""
    def shade(x, y):
        # Lower rows are drawn over the ones above them.
        for row in range(H // 6 + 4, -1, -1):
            cy = row * 6 + 4
            offset = 12 if row % 2 else 0
            cx = round((x - offset) / 24) * 24 + offset
            d = math.hypot(x - cx, (y - cy) * 1.0)
            if d <= 12.5 and y <= cy:
                return 1 if int(d + .5) in (12, 11, 8, 4, 3) else 0
        return 0
    return render(shade)


def cubes():
    """Isometric cubes: white top, grey left side, black right side."""
    def shade(x, y):
        half, rise, side = 8, 4, 9
        step = rise + side
        for row in range(-1, H // step + 2):
            top = row * step
            offset = half if row % 2 else 0
            cx = math.floor((x - offset) / (2 * half) + .5) * 2 * half + offset
            dx = x + .5 - cx
            edge = abs(dx) * rise / half
            if top - rise + edge <= y < top + rise - edge:
                return 0
            if top + rise - edge <= y < top + rise - edge + side:
                return .5 if dx < 0 else 1
        return 0
    return render(shade)


BACKGROUNDS = [mountains, city, sunset, planet, waves, cubes]


def main():
    source = (HERE / "BACKGRND.txt").read_text(encoding="utf-8").rstrip("\n")
    (HERE / "BACKGRND.G1M").write_bytes(program("BACKGRND", source))
    for slot, draw in enumerate(BACKGROUNDS, FIRST_SLOT):
        (HERE / f"PICT{slot}.G1M").write_bytes(picture(slot, draw()))


if __name__ == "__main__":
    main()
