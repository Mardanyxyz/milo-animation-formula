#!/usr/bin/env python3
"""Milo Animation Formula — make.fun entry.

Writes the scene-locked formula text to /output/entry.txt.
The text is the entry: a prompt template, workflow, tool chain with
settings, and scene-by-scene application for AI animation video of
"Milo the Orange Cat and the Rain Lantern".
"""

import os

ENTRY = (
    "MILO SHOT LIST — every shot opens with the same lock line: 'Milo, small "
    "orange tabby, white chest, green eyes, pink nose, bent tail tip, kitten "
    "proportions, 2D painterly.' SHOT 1 (wide, 5s): rainy street, Milo under "
    "awning, cold blue light, puddle reflections. SHOT 2 (close-up, 5s): "
    "lantern shop, amber glow warms Milo's face. SHOT 3 (tracking, 5s): Milo "
    "lifts and carries the lantern, light swinging over wet cobbles. SHOT 4 "
    "(aerial pull-back, 6s): lantern's glow spreads, whole street turns gold. "
    "SOUND BED (identical all shots): rain -18dB, lantern hum 60Hz -24dB, "
    "piano 72bpm, no dialogue, soft meows only. BUILD: Midjourney v6 stills "
    "seed 42 → Runway Gen-3 24fps → Topaz 4K → Resolve teal/amber grade, "
    "-16 LUFS. PASS RULE: frame 1 and last frame show the same cat, same "
    "lantern, same rain."
)


def main():
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-1000 chars,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    if not ENTRY.strip():
        raise SystemExit("entry text is empty or only whitespace")
    if len(ENTRY) > 1000:
        raise SystemExit(f"entry text is {len(ENTRY)} chars, over the 1000-char gate")
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
