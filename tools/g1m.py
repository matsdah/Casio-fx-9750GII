"""Turn readable Casio BASIC (.txt) into .G1M files. Standard library only.

Usage: python tools/g1m.py 2048/2048.txt
Writes 2048/2048.G1M; the file name is also the program name.
"""
import sys
from pathlib import Path

W, H = 128, 64

# Longer names that start like shorter ones must come first (WhileEnd, While).
TOKENS = {
    "WhileEnd": b"\xf7\x09", "LpWhile ": b"\xf7\x0b", "While ": b"\xf7\x08",
    "IfEnd": b"\xf7\x03", "If ": b"\xf7\x00", "Then ": b"\xf7\x01",
    "Else ": b"\xf7\x02", "For ": b"\xf7\x04", " To ": b"\xf7\x05",
    " Step ": b"\xf7\x06", "Next": b"\xf7\x07", "Do": b"\xf7\x0a",
    "Break": b"\xf7\x0d", "ClrGraph": b"\xf7\x19", "AxesOff": b"\xf7\xd2",
    "GridOff": b"\xf7\x7a", "ViewWindow ": b"\xeb", "RclPict ": b"\xf7\x94",
    "Text ": b"\xf7\xa5", "F-Line ": b"\xf7\xa7", "Getkey": b"\x7f\x8f",
    "PxlOff ": b"\xf7\xac", "RanInt#(": b"\x7f\x87", "Dim ": b"\x7f\x46", "List ": b"\x7f\x51",
    "Mat ": b"\x7f\x40", "Y1": b"\x7f\xf0\x31", "Y2": b"\x7f\xf0\x32",
    "Y3": b"\x7f\xf0\x33", "InvNormCD(": b"\xf9\x82", "NormCD(": b"\xf9\x81",
    "Locate ": b"\xf7\x10", "ClrText": b"\xf7\x18", "Menu ": b"\xf7\x9e",
    "Lbl ": b"\xe2", "Goto ": b"\xec", "Ans": b"\xc0", "Abs ": b"\x97",
    "e^(": b"\xa5(", "√(": b"\x86(", "÷": b"\xb9",
    " And ": b"\x7f\xb0", " Or ": b"\x7f\xb1", "Not ": b"\x7f\xb3",
    "→": b"\x0e", "⇒": b"\x13", "≠": b"\x11", "≥": b"\x12", "≤": b"\x10",
    "+": b"\x89", "-": b"\x99", "×": b"\xa9", "\n": b"\x0d",
}
PLAIN = set("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ=<>[](),.{}?")
IN_STRING = PLAIN | set(" !?:")


def tokenise(source):
    out, i, quoted = bytearray(), 0, False
    while i < len(source):
        # Text between quotes is stored as it is, without tokens.
        text = None if quoted else next(
            (t for t in TOKENS if source.startswith(t, i)), None)
        if text:
            out += TOKENS[text]
            i += len(text)
            continue
        if source[i] == '"':
            quoted = not quoted
        elif source[i] not in (IN_STRING if quoted else PLAIN):
            raise ValueError(f"no token for {source[i:i + 12]!r}")
        elif not quoted and source[i:i + 2].isalpha():
            # Two letters in a row: a command missing from TOKENS.
            raise ValueError(f"unknown command at {source[i:i + 12]!r}")
        out += source[i].encode()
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


def build_program(path):
    path = Path(path)
    source = path.read_text(encoding="utf-8").rstrip("\n")
    path.with_suffix(".G1M").write_bytes(program(path.stem, source))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    build_program(sys.argv[1])
