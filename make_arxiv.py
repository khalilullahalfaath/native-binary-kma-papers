"""Build a self-contained arXiv source bundle for one paper.

Usage (from the paper repo root):  python make_arxiv.py paper1 [--allow-notes]

Writes arxiv/<paper>/ (main.tex, main.bbl, IEEEtran.cls, tables/, figures/) and arxiv/<paper>.zip:
- ../tables/ and ../figures/ paths become local; only the figures and tables the paper uses are copied;
- draft marks are removed (\\markboth{Draft}, "Manuscript draft" \\thanks) and all % comments are stripped;
- stops if a \\note{} is left, unless --allow-notes (then notes render as nothing);
- main.bbl is built with BibTeX, then the bundle is compiled again without the .bib, as arXiv does.
The source paper folder is not changed.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")
    if r.returncode != 0 and cmd[0] == "pdflatex":
        tail = "\n".join(r.stdout.splitlines()[-25:])
        sys.exit(f"{' '.join(cmd)} failed in {cwd}:\n{tail}")
    return r


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    name, allow_notes = args[0], "--allow-notes" in sys.argv
    src = ROOT / name
    out = ROOT / "arxiv" / name
    tex = (src / "main.tex").read_text(encoding="utf-8")

    # strip comments (keep a bare % so line ends behave the same), then empty comment-only lines
    tex = "\n".join(re.sub(r"(?<!\\)%.*", "%", line) for line in tex.splitlines())
    tex = re.sub(r"^%\n", "", tex, flags=re.M)

    notes = [m.group(0)[:80] for m in re.finditer(r"\\note\{[^}]*", tex) if "newcommand" not in
             tex[tex.rfind("\n", 0, m.start()) + 1:m.start()]]
    if notes and not allow_notes:
        sys.exit("unresolved notes (use --allow-notes for a test build):\n  " + "\n  ".join(notes))
    tex = re.sub(r"\\newcommand\{\\note\}\[1\]\{.*\}", r"\\newcommand{\\note}[1]{}", tex)

    tex = tex.replace(r"\markboth{Draft}{", r"\markboth{}{")
    tex = re.sub(r"\\thanks\{Manuscript draft, \\today\.\}", "", tex)
    tex = tex.replace("{../figures/}", "{figures/}").replace(r"\input{../tables/", r"\input{tables/")
    tex = tex.replace(r"\bibliography{../references}", r"\bibliography{references}")
    if "../" in tex:
        sys.exit("a ../ path is left in main.tex: " + re.search(r".{30}\.\./.{30}", tex).group(0))

    if out.exists():
        shutil.rmtree(out)
    (out / "tables").mkdir(parents=True)
    (out / "figures").mkdir()
    for t in re.findall(r"\\input\{tables/([^}]+)\}", tex):
        shutil.copy(ROOT / "tables" / (t if t.endswith(".tex") else t + ".tex"), out / "tables")
    for g in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tex):
        hits = [p for p in (ROOT / "figures").glob(g + "*") if p.stem == Path(g).stem
                and p.suffix in (".pdf", ".png", ".jpg")]  # figures/ also holds .html diagram sources
        if not hits:
            sys.exit(f"figure not found: {g}")
        shutil.copy(hits[0], out / "figures")
    shutil.copy(src / "IEEEtran.cls", out)
    (out / "main.tex").write_text(tex, encoding="utf-8", newline="\n")

    # build main.bbl with the .bib, then drop everything arXiv should not get
    shutil.copy(ROOT / "references.bib", out)
    shutil.copy(src / "IEEEtran.bst", out)
    run(["pdflatex", "-interaction=nonstopmode", "main"], out)
    run(["bibtex", "main"], out)
    for f in ["references.bib", "IEEEtran.bst"] + [f"main.{e}" for e in ("aux", "blg", "log", "out", "pdf")]:
        (out / f).unlink(missing_ok=True)

    # compile as arXiv does (no BibTeX) and check the result
    for _ in range(2):
        run(["pdflatex", "-interaction=nonstopmode", "main"], out)
    log = (out / "main.log").read_text(encoding="utf-8", errors="replace")
    bad = re.findall(r"(?:Citation|Reference) `[^']+' on page \d+ undefined", log)
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    shutil.copy(out / "main.pdf", ROOT / "arxiv" / f"{name}_preview.pdf")
    for e in ("aux", "log", "out", "pdf"):
        (out / f"main.{e}").unlink(missing_ok=True)
    if bad:
        sys.exit("undefined after the arXiv-style build:\n  " + "\n  ".join(sorted(set(bad))))

    zip_path = shutil.make_archive(str(ROOT / "arxiv" / name), "zip", out)
    files = sorted(str(p.relative_to(out)) for p in out.rglob("*") if p.is_file())
    print(f"ok: {pages.group(1) if pages else '?'} pages, {len(files)} files -> {zip_path}")
    print(f"preview: {ROOT / 'arxiv' / (name + '_preview.pdf')}")
    print("  " + "\n  ".join(files))


if __name__ == "__main__":
    main()
