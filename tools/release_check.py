"""One command before a release, or on every pull request.

    python tools/release_check.py            # build + all checks below
    python tools/release_check.py --no-build # checks only, on an existing _site/

Checks, each printed as OK or FAIL:
  1. build      build_site.py and mkdocs build run without a warning
  2. links      every relative link and image in the manuscript resolves
  3. keep-out   no private material in any file git would publish: hidden notes,
                local paths, an email address, dated working remarks, or names
                kept out of the public repo
  4. built      the same scan over the site's text files and any whole-book files in dist/
  5. sitemap    the sitemap lists the home page and every chapter page
  6. numbers    the AI edition and the site carry the book's one set of insurance
                numbers, and none of the retired ones
  7. one copy   Appendix H is a shortened copy of Part 4 of the companion primer; every
                paragraph it keeps still reads the same there
Exits non-zero if any check fails.
"""
import os, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
SITE = ROOT / "_site" / "bot-procurement"
fails = []


def report(name, problems):
    if problems:
        fails.append(name)
        print(f"FAIL {name}")
        for p in problems[:40]:
            print("     -", p)
        if len(problems) > 40:
            print(f"     ... and {len(problems) - 40} more")
    else:
        print(f"OK   {name}")


def check_build():
    env = dict(os.environ, NO_MKDOCS_2_WARNING="1")
    a = subprocess.run([sys.executable, "build_site.py"], cwd=ROOT, capture_output=True, text=True, env=env)
    problems = [] if a.returncode == 0 else [a.stderr.strip()[-500:]]
    problems += [l for l in a.stdout.splitlines() if "warning" in l.lower() and " 0 warnings" not in l]
    b = subprocess.run(["mkdocs", "build", "-f", "_site_src/mkdocs.yml"], cwd=ROOT, capture_output=True, text=True, env=env)
    if b.returncode:
        problems.append(b.stderr.strip()[-500:])
    problems += [l for l in b.stderr.splitlines() if l.startswith("WARNING")]
    report("build", problems)


def check_links():
    problems = []
    for f in sorted(MS.glob("*.md")):
        for m in re.finditer(r"\]\(([^)\s]+?)(?:#[^)]*)?\)", f.read_text(encoding="utf-8")):
            target = m.group(1)
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            if not (f.parent / target).resolve().exists():
                problems.append(f"{f.name}: {target}")
    report("links", problems)


KEEP_OUT = [
    (r"<!--", "hidden note"),
    (r"(?<![\w\\])[A-Za-z]:\\\\?[A-Za-z]", "Windows path"),
    (r"(?<![\w/.])(/mnt/|/home/\w|/Users/\w|/tmp/\w)", "local path"),
    (r"[\w.+-]+@(?!anthropic\.com)[\w-]+\.(com|ca|org|net|xyz)\b", "email address"),
    (r"(?i)\bchat log\b|\bproject thread\b", "working notes"),
    (r"(?i)\bAndre (said|asked|wrote|wants|told|thinks)\b", "dated or personal remark"),
    (r"(?i)^## Source passages", "source passages"),
]
# Names that must stay private are not written here, since this file is public. They are
# read, one regular expression per line, from tools/keep-out.local.md (ignored by git) and
# from the KEEP_OUT_EXTRA environment variable (a repository secret in GitHub Actions).
_extra = os.environ.get("KEEP_OUT_EXTRA", "")
_local = ROOT / "tools" / "keep-out.local.md"
if _local.exists():
    _extra += "\n" + _local.read_text(encoding="utf-8")
KEEP_OUT += [(l.strip(), "private name") for l in _extra.splitlines() if l.strip() and not l.startswith("#")]
SKIP = {"release_check.py"}


def public_files():
    """Every file git would publish: tracked or new, not ignored."""
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / l for l in out.splitlines() if (ROOT / l).is_file()]


def check_keep_out():
    problems = []
    if True:
        for f in public_files():
            if f.name in SKIP or f.suffix.lower() not in {".md", ".py", ".js", ".json", ".jsonl", ".txt", ".yaml", ".yml", ".html", ".css", ".svg"}:
                continue
            text = f.read_text(encoding="utf-8", errors="ignore")
            for pat, what in KEEP_OUT:
                if f.suffix == ".py" and what == "hidden note":
                    continue  # build_site.py strips hidden notes and names the pattern
                for m in re.finditer(pat, text, flags=re.M):
                    line = text.count("\n", 0, m.start()) + 1
                    problems.append(f"{f.relative_to(ROOT)}:{line} {what}: {text[m.start():m.start()+50]!r}")
    report("keep-out", problems)


def check_built():
    """The same keep-out list over what the build produces: the site's text files and,
    if present, the whole-book files in dist/. Hidden-note markers are skipped here,
    since the generated llms-full.txt uses them as section separators."""
    problems = []
    files = [f for f in (ROOT / "_site").rglob("*") if f.suffix in {".txt", ".md", ".xml", ".json"}]
    files += [f for f in (ROOT / "dist").glob("*") if f.suffix in {".txt", ".md"}]
    for f in files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        for pat, what in KEEP_OUT:
            if what == "hidden note":
                continue
            for m in re.finditer(pat, text, flags=re.M):
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{f.relative_to(ROOT)}:{line} {what}: {text[m.start():m.start()+50]!r}")
    report("built files", problems)


def check_sitemap():
    problems = []
    sm = SITE / "sitemap.xml"
    if not sm.exists():
        report("sitemap", ["no sitemap.xml in _site/bot-procurement"])
        return
    xml = sm.read_text(encoding="utf-8")
    sys.path.insert(0, str(ROOT))
    import build_site
    for part, items in build_site.PARTS:
        for name, _ in items:
            stem = name[:-3]
            if stem not in xml:
                problems.append(f"{stem} not in sitemap")
    report("sitemap", problems)


CURRENT = ["0.037%", "4.5%"]
RETIRED = [r"0\.15%", r"\$12,000", r"\$8,800", r"0\.11%", r"\$12\.80", r"\$11\.24"]


def check_numbers():
    problems = []
    texts = {}
    for d in [ROOT / "ai", MS]:
        for f in d.glob("*.md"):
            if f.name.startswith("companion"):
                continue
            texts[f] = f.read_text(encoding="utf-8")
    joined = "\n".join(texts.values())
    for c in CURRENT:
        if c not in joined:
            problems.append(f"current figure {c} appears nowhere")
    for f, t in texts.items():
        for r in RETIRED:
            for m in re.finditer(r, t):
                problems.append(f"{f.relative_to(ROOT)}: retired figure {m.group(0)}")
    report("numbers", problems)


# Appendix H is a shortened copy of Part 4 of the companion primer, printed in the book. Every
# paragraph it keeps must read the same in the companion, in the same order. What it leaves
# out (the simulation steps, the repeated runs, the tables that change one assumption at a
# time) stays in the companion and is not compared. Each difference that is meant is written
# down here; any other difference is a drift, and the check names the paragraph.
ONE_COPY = (MS / "app-h-ai-insurance-primer.md", MS / "companion-ai-insurance-primer.md")
ONE_COPY_BOTH = [  # the appendix's wording, then the companion's
    ("This is the question that opens the full primer.", "This is the question that opened Part 1."),
    ("Chapter 3 sets it beside the industry's in a figure.", "Compare the industry bar above it."),
    ("The dashed line is the same policy with a reinsurer carrying the worst years.",
     "The dashed line is the reinsurer's row of the table above."),
]
# Paragraphs written only for the appendix, to stand in for what it leaves out: the first
# words of each. Every dollar or percent figure in them must also be in the companion's Part 4.
ONE_COPY_APPENDIX_ONLY_PARAGRAPHS = [
    "The companion primer sets out the simulation behind this price",
    "Twelve runs of the analysis, each with fresh random numbers,",
    "The dashed line is the same policy when a reinsurer carries the worst years at twice",
]
FIGURE = r"\$\d[\d,.]*\d(?: million| billion)?|\$\d|\d[\d,.]*%"


def _between(text, start, end):
    """The lines from the heading `start` up to the heading `end`, or None."""
    lines = text.split("\n")
    try:
        a = lines.index(start)
        b = lines.index(end, a)
    except ValueError:
        return None
    return lines[a:b]


def _paragraphs(lines):
    return [p.strip() for p in "\n".join(lines).split("\n\n") if p.strip()]


def check_one_copy():
    problems = []
    app_file, comp_file = ONE_COPY
    app = _between(app_file.read_text(encoding="utf-8"), "### The risk", "## Sources")
    comp = _between(comp_file.read_text(encoding="utf-8"), "### The risk", "## Glossary")
    if app is None or comp is None:
        report("one copy", ["the worked example was not found between its headings in "
                            + (app_file.name if app is None else comp_file.name)])
        return

    def same_words(p, in_appendix):
        p = re.sub(r"[Tt]he full primer's (Part \d)", r"\1", p)
        for a, c in ONE_COPY_BOTH:
            p = p.replace(a if in_appendix else c, "<the same sentence>")
        return p

    comp_text = "\n".join(comp)
    c_norm = [same_words(p, False) for p in _paragraphs(comp)]
    at = 0  # the appendix keeps the companion's order
    for p in _paragraphs(app):
        if any(p.startswith(x) for x in ONE_COPY_APPENDIX_ONLY_PARAGRAPHS):
            for fig in re.findall(FIGURE, p):
                if fig not in comp_text:
                    problems.append(f"{app_file.name}: {fig} is in a paragraph written for the appendix "
                                    f"but not in the companion's Part 4: {p[:50]!r}")
            continue
        q = same_words(p, True)
        if q in c_norm[at:]:
            at = c_norm.index(q, at) + 1
        elif q in c_norm:
            problems.append(f"{app_file.name} is out of the companion's order at: {p[:70]!r}")
        else:
            problems.append(f"{app_file.name} differs from the companion at: {p[:70]!r}")
    report("one copy", problems)


if __name__ == "__main__":
    if "--no-build" not in sys.argv:
        check_build()
    check_links()
    check_keep_out()
    check_built()
    check_sitemap()
    check_numbers()
    check_one_copy()
    print("\nAll checks passed." if not fails else f"\n{len(fails)} check(s) failed: {', '.join(fails)}")
    sys.exit(1 if fails else 0)
