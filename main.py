"""Cold brew concentrate formula: one precise recipe line to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "60g coarse-ground coffee + 500g cold water in a jar; stir, steep 14h "
    "at room temp, filter twice. Dilute 1:2 with water or milk. Secret: "
    "a pinch of salt kills bitterness."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 180, len(LINE)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
