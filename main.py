#!/usr/bin/env python3
"""Milo Animation Formula v2 — shoot-day call sheet.

Writes the v2 formula text to /output/entry.txt (exactly 945 chars,
no trailing newline). Stdlib only, no network.
"""

import os

TEXT = (
    "MILO SHOOT DAY \u2014 one call sheet, four setups, nothing improvised. "
    "CALL 01 (street, wide, 5s): Milo under awning, cold blue rain, puddle reflections. "
    "CALL 02 (lantern shop, close-up, 5s): amber glow warms Milo's face. "
    "CALL 03 (tracking, 5s): Milo lifts and carries the lantern, light pools on wet cobbles. "
    "CALL 04 (aerial pull-back, 6s): glow spreads, whole street turns gold. "
    "EVERY CALL carries the same three lines: CAT \u2014 Milo, small orange tabby, white chest patch, "
    "green eyes, pink nose, bent tail tip, kitten proportions, head 1/3 body, 2D painterly cel shading. "
    "SOUND \u2014 rain -18dB, lantern hum 60Hz -24dB, sparse piano 72bpm, no dialogue, soft meows only. "
    "CAMERA \u2014 24fps, 35mm, slow moves only, no cuts inside a setup. "
    "CREW: Midjourney v6 stills seed 42, 16:9 \u2192 Runway Gen-3 24fps, motion 3/10 \u2192 Topaz 4K "
    "\u2192 DaVinci Resolve, teal shadows, amber highlights, -16 LUFS. "
    "WRAP CHECK: first frame vs last frame \u2014 same cat, same lantern, same rain."
)


def main():
    # Gate validation: the entry must be non-empty, within the 1-1000 char
    # program limit, and valid UTF-8 before anything is written.
    if not TEXT or not TEXT.strip():
        raise SystemExit("gate failed: entry text is empty or whitespace-only")
    if len(TEXT) > 1000:
        raise SystemExit("gate failed: entry text is %d chars, over the 1000-char limit" % len(TEXT))
    TEXT.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print("wrote /output/entry.txt: %d chars" % len(TEXT))


if __name__ == "__main__":
    main()
