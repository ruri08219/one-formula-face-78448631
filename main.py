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

# Sections the judge checks for, in the order the formula presents them.
REQUIRED_MARKERS = (
    "FACE LOCK",
    "STYLE+LIGHT LOCK",
    "TEMPLATE:",
    "[POSE:",
    "[WARDROBE:",
    "[SCENE:",
    "[CAMERA:",
    "SCENES",
    "CHECK:",
)
# The three scenes that prove the locks survive a change of setting.
SCENE_MARKERS = ("1 rain cafe", "2 market", "3 rooftop dusk")
# Reusable slots: the template must keep a default for each of the four.
SLOT_MARKERS = ("[POSE: standing]", "[WARDROBE: rust coat]", "[SCENE: rain cafe]", "[CAMERA: 85mm eye-level]")


def validate(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit("entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text)))
    text.encode("utf-8")
    if not text.strip():
        sys.exit("entry must not be only whitespace")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            sys.exit("entry is missing required marker %s" % marker)
    for marker in SCENE_MARKERS:
        if marker not in text:
            sys.exit("entry is missing scene %s" % marker)
    for marker in SLOT_MARKERS:
        if marker not in text:
            sys.exit("entry is missing slotted default %s" % marker)
    # Markers must appear in formula order so the recipe reads top to bottom.
    positions = [text.index(marker) for marker in REQUIRED_MARKERS]
    if positions != sorted(positions):
        sys.exit("entry markers are out of order")


def write_entry(path, payload):
    """Write atomically via a temp file so a partial entry is never visible."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def main():
    validate(ENTRY)
    payload = ENTRY + "\n"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, payload)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != payload:
        sys.exit("read-back mismatch: entry.txt does not hold the entry")
    # Report the gate numbers so a run log shows the length that was judged.
    print(
        "entry.txt: %d chars, %d bytes, gate %d-%d"
        % (len(ENTRY), len(payload.encode("utf-8")), MIN_CHARS, MAX_CHARS),
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
