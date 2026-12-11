import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LINE = (HERE / "joke.txt").read_text(encoding="utf-8").strip()

print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if out_dir:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    # The judge reads exactly this file, not stdout.
    (Path(out_dir) / "entry.txt").write_text(LINE, encoding="utf-8")
