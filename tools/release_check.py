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
  6. addresses  every old address redirects to a page the site serves, no redirect hides
                a page, and every link to the book's own site lands on a built page
  7. numbers    the AI edition and the site carry the book's one set of insurance
                numbers, and none of the retired ones
  8. one copy   Appendix H sums up Part 4 of the companion primer; every figure in it,
                and every row of its table, is also in the companion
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
            # The whole address, since a short name such as "glossary" is also part of others.
            if f"/{build_site.SLUG}/{stem}/</loc>" not in xml:
                problems.append(f"{stem} not in sitemap")
    report("sitemap", problems)


OWN = "https://books.andrecomeau.xyz"


def served(path):
    """The file the built site serves at this path: the file itself, or a page's index.html."""
    f = ROOT / "_site" / path.lstrip("/")
    return f if f.is_file() else f / "index.html" if (f / "index.html").is_file() else None


def lands(path, anchor=""):
    """What is wrong with a link to this path (and heading) of the built site, or nothing."""
    page = served(path)
    if not page:
        return f"{path} is not a page of the built site"
    if anchor and f'id="{anchor}"' not in page.read_text(encoding="utf-8", errors="ignore"):
        return f"{path} has no heading #{anchor}"
    return ""


def check_addresses():
    """A chapter's web address is its file name, so renaming a file moves its page. Every old
    address (MOVED in build_site.py) must redirect to a page the site serves, and to a heading
    that page has where it names one; no redirect may sit on top of a page; and no link in the
    manuscript, the AI edition or the README may point at an address the site no longer serves."""
    problems = []
    sys.path.insert(0, str(ROOT))
    import build_site
    redirects = ROOT / "_site" / "_redirects"
    if not redirects.exists():
        report("addresses", ["no _redirects file in _site"])
        return
    sources = set()
    for line in redirects.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) != 3 or parts[2] not in {"301", "302"}:
            problems.append(f"redirect line not understood: {line!r}")
            continue
        src, dst = parts[:2]
        if src in sources:
            problems.append(f"{src} is redirected twice")
        sources.add(src)
        if served(src):
            problems.append(f"the redirect from {src} hides a page the site serves")
        path, _, anchor = dst.partition("#")
        wrong = lands(path, anchor)
        if wrong:
            problems.append(f"redirect from {src}: {wrong}")
    for old in build_site.MOVED:
        if (MS / f"{old}.md").exists():
            problems.append(f"{old} is listed as an old address in MOVED but is a chapter file")
        for source in (f"/{build_site.SLUG}/{old}/", f"/{build_site.SLUG}/working/{old}/"):
            if source not in sources:
                problems.append(f"old address {source} has no redirect")
    files = sorted(MS.glob("*.md")) + sorted((ROOT / "ai").glob("bp-*.md")) + [ROOT / "ai" / "README.md", ROOT / "README.md"]
    for f in files:
        for m in re.finditer(re.escape(OWN) + r"(/[^\s)\"'`>\]]*)", f.read_text(encoding="utf-8")):
            path, _, anchor = m.group(1).rstrip(".,;:").partition("#")
            wrong = lands(path, anchor)
            if wrong:
                problems.append(f"{f.relative_to(ROOT)}: {wrong}")
    report("addresses", problems)


# The companion primer: the numbers check leaves it out, and the one-copy check below
# compares Appendix H with it.
COMPANION = MS / "ai-insurance-primer.md"
CURRENT = ["0.037%", "4.5%"]
RETIRED = [r"0\.15%", r"\$12,000", r"\$8,800", r"0\.11%", r"\$12\.80", r"\$11\.24"]


def check_numbers():
    problems = []
    texts = {}
    for d in [ROOT / "ai", MS]:
        for f in d.glob("*.md"):
            if f == COMPANION:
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


# Appendix H sums up Part 4 of the companion primer, the worked example. The two keep one set of
# numbers: every dollar or percent figure in the appendix, and every count of three digits or
# more, must also be in the companion. The appendix's table is the companion's own, so each of its
# rows must read the same there.
ONE_COPY = (MS / "insuring-an-ai-estimator.md", COMPANION)
FIGURE = r"\$\d[\d,.]*\d(?: million| billion)?|\$\d|\d[\d,.]*%|\b\d{1,3}(?:,\d{3})+\b|\b\d{3,}\b"


def check_one_copy():
    problems = []
    app_file, comp_file = ONE_COPY
    app = app_file.read_text(encoding="utf-8")
    comp = comp_file.read_text(encoding="utf-8")
    for fig in sorted(set(re.findall(FIGURE, app))):
        # the figure itself, not the tail of a longer one (8% inside 18%, $3,000 inside $3,000,000)
        if not re.search(r"(?<![\d.,$])" + re.escape(fig) + r"(?!,?\d)", comp):
            problems.append(f"{app_file.name}: {fig} is not in the companion primer")
    for row in [l for l in app.split("\n") if l.startswith("| ")]:
        if row not in comp:
            problems.append(f"{app_file.name}: a table row differs from the companion's: {row[:70]!r}")
    report("one copy", problems)


if __name__ == "__main__":
    if "--no-build" not in sys.argv:
        check_build()
    check_links()
    check_keep_out()
    check_built()
    check_sitemap()
    check_addresses()
    check_numbers()
    check_one_copy()
    print("\nAll checks passed." if not fails else f"\n{len(fails)} check(s) failed: {', '.join(fails)}")
    sys.exit(1 if fails else 0)
