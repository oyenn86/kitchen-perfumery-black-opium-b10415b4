"""Write the entry text to entry.txt.

Output directory: ENTRY_OUTPUT_DIR if set, otherwise /output
(falling back to ./output). The entry text itself is fixed and
validated to be 1-1000 UTF-8 characters before writing.
"""
import os

ENTRY = "Midnight Coffee-Vanilla (10 g, inspired-by, not the original formula)\nWeigh: perfumer's alcohol 7.80 g; black coffee absolute/CO2 0.55 g; vanilla absolute (or 10% vanillin in alcohol) 0.70 g; jasmine absolute 0.18 g; orange blossom absolute 0.12 g; pear accord/ester blend 0.20 g; pink pepper oil 0.06 g; patchouli oil 0.24 g; cedarwood oil 0.15 g.\nMix: dissolve vanilla and coffee in half the alcohol; add patchouli and cedar; then jasmine, orange blossom, pear and pink pepper; top up with remaining alcohol. The coffee stays bitter and dark against a slightly larger vanilla dose, so it reads deep gourmand, not sweet cafe syrup; pear/pink pepper only lift the first minutes.\nMacerate sealed, dark, 14 days, shaking daily; rest 48 h, chill 2 h, paper-filter if cloudy, then cure 7 more days before wearing.\nSafety: patch-test on inner elbow, wait 24 h; avoid broken/irritated skin, eyes and sunlight on sprayed skin; stop if itching/burning. Keep away from flame; for personal use only."


def main() -> None:
    # Contract: the entry must be 1-1000 UTF-8 characters before writing.
    encoded = ENTRY.encode("utf-8")
    if not 1 <= len(ENTRY) <= 1000 or not encoded:
        raise ValueError("entry must be between 1 and 1000 UTF-8 characters")
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    )
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
