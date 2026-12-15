#!/usr/bin/env python3
"""One Formula, Same Face — make.fun entry.

Writes one reusable AI image formula (face lock, style+light lock,
prompt template, three scenes, quality checklist) to /output/entry.txt.
Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
"""
import os
import sys

ENTRY = (
    "FACE LOCK \u2014 Mira, 34: oval face, wide-set eyes (one eye-width apart), "
    "straight dark brows, straight nose, narrow bridge, full lower lip, mole "
    "left cheek, centre-part black hair to collarbone, matte skin, pores. "
    "STYLE+LIGHT LOCK: photoreal 35mm grain; warm amber skin, teal shadows; "
    "key 3200K window-left 45\u00b0, rim right, low contrast, no flash/filter. "
    'TEMPLATE: "[FACE LOCK verbatim], [POSE: standing], [WARDROBE: rust coat], '
    "[SCENE: rain cafe], [CAMERA: 85mm eye-level], 35mm grain, amber-teal, "
    '3200K key left 45\u00b0, rim right, same reference face, seed 4217." '
    "SCENES (same face+light): 1 rain cafe, rust coat, cup in hand; 2 market, "
    "denim jacket, laughing profile; 3 rooftop dusk, black dress, hair in wind. "
    "CHECK: PASS if mole+eye spacing match, hairline same, light from left, "
    "amber-teal holds, 5 fingers/hand, skin texture. FAIL/re-roll if face "
    "slimmer/younger, eyes closer, palette grey, flash look, extra fingers, "
    "plastic skin. Change only the 4 slots; swap FACE LOCK for any character."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit("entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text)))
    text.encode("utf-8")
    if not text.strip():
        sys.exit("entry must not be only whitespace")
    for marker in ("FACE LOCK", "STYLE+LIGHT LOCK", "TEMPLATE:", "[POSE:", "[WARDROBE:", "[SCENE:", "[CAMERA:", "SCENES", "CHECK:"):
        if marker not in text:
            sys.exit("entry is missing required marker %s" % marker)


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            sys.exit("read-back mismatch: entry.txt does not hold the entry")


if __name__ == "__main__":
    main()
