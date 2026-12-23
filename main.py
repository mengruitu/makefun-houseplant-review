import os
from pathlib import Path


ENTRY = (
    "Needs improvement. Left me in a dark corner without water for three weeks. "
    "Six leaves raised concerns by turning yellow. All six were let go."
)


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
