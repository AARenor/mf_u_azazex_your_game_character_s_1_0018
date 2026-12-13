"""Write the make.fun entry text to the chosen output directory."""

import os
import sys
from pathlib import Path

TEXT = "★☆☆☆☆ Left me standing in the tavern door with my hand up for forty minutes while you made tea. The tea was fine. My hand is still up."

assert 1 <= len(TEXT) <= 280

destination = os.environ.get("MAKEFUN_OUTPUT_DIR")
if destination is None:
    destination = os.environ.get("OUTPUT_DIR")
if destination is None:
    destination = "/output"
output_dir = Path(destination)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
print(len(TEXT), file=sys.stderr)
