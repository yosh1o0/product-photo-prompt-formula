import os
from pathlib import Path

TEXT = (
    "FORMULA: Studio photo of [PRODUCT: material + colour], centred on "
    "[BACKGROUND: seamless matte colour], [LIGHTING: softbox key left 45°, "
    "fill right, rim behind], [ANGLE: 3/4, eye-level], shot on [LENS: 85mm f/8], "
    "[STYLE: clean e-commerce, true colour], [SCALE: fills 85% of frame], "
    "sharp label, no reflection glare, soft shadow, no hands/props/text, "
    "square crop.\n"
    "EXAMPLE: Studio photo of a matte sage ceramic mug, centred on seamless "
    "warm-white, softbox key left 45°, fill right, rim behind, 3/4 eye-level, "
    "85mm f/8, clean e-commerce, true colour, sharp glaze, soft shadow, "
    "no hands/props/text, square crop."
)


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
