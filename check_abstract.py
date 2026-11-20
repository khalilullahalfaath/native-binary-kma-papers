"""Abstract word count vs limit (IEEE and Springer EI / Memetic Computing: 250).
Usage: python paper/check_abstract.py [paper1/main.tex ...]; exit 1 if over."""
import re
import sys
from pathlib import Path

LIMIT = 250
paths = sys.argv[1:] or [Path(__file__).parent / "paper1" / "main.tex"]
bad = False
for p in paths:
    tex = Path(p).read_text(encoding="utf-8")
    body = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S).group(1)
    body = re.sub(r"(?m)%.*$", "", body)                   # comments
    body = re.sub(r"\$[^$]*\$", "X", body)                  # math = one word
    body = re.sub(r"\\[a-zA-Z]+\*?(\[[^]]*\])?", " ", body)  # commands
    n = len(re.findall(r"[A-Za-z0-9][\w.,:;()'+\-–/]*", body.replace("~", " ")))
    bad |= n > LIMIT
    print(f"{p}: {n} words (limit {LIMIT}){'  OVER' if n > LIMIT else ''}")
sys.exit(bad)
