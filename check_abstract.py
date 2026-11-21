"""Abstract word count vs the journal limit (default 250: IEEE, Springer).
Usage: python paper/check_abstract.py [--limit N] [path/main.tex ...]; exit 1 if any is over."""
import re
import sys
from pathlib import Path

args = sys.argv[1:]
limit = 250
if "--limit" in args:
    i = args.index("--limit")
    limit = int(args[i + 1])
    del args[i:i + 2]
paths = args or sorted(Path(__file__).parent.glob("*/main.tex"))
bad = False
for p in paths:
    tex = Path(p).read_text(encoding="utf-8")
    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if not m:
        print(f"{p}: no abstract"); continue
    body = re.sub(r"(?m)(?<!\\)%.*$", "", m.group(1))              # comments (not \%)
    body = re.sub(r"\$[^$]*\$", "X", body)                    # math = one word
    body = re.sub(r"\\[a-zA-Z]+\*?(\[[^]]*\])?", " ", body)   # commands
    n = len(re.findall(r"[A-Za-z0-9][\w.,:;()'+\-–/]*", body.replace("~", " ")))
    bad |= n > limit
    print(f"{p}: {n} words (limit {limit}){'  OVER' if n > limit else ''}")
sys.exit(bad)
