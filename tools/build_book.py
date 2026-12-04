"""Build the whole book as single files: Markdown, plain text, EPUB and PDF.

    python tools/build_book.py [--version v1.0] [--out dist]
    python tools/build_book.py --only companion [--version v1.0]   # the primer on its own

Reads the reading order from PARTS in build_site.py, strips hidden notes and any
"Source passages" section, and writes:

    dist/bot-procurement-<version>.md     one Markdown file, figures linked
    dist/bot-procurement-<version>.txt    plain text, figures given by their descriptions
    dist/bot-procurement-<version>.epub   via pandoc (if installed)
    dist/bot-procurement-<version>.pdf    via pandoc to HTML, printed by Chromium (if Playwright is installed)

The plain-text and Markdown copies are for readers who hand the book to their own
AI assistant, and for screen readers.
"""
import argparse, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build_site  # noqa: E402  (PARTS, strip_notes)

TITLE = "Bot Procurement"
SUBTITLE = "AI that prices construction bids, a public test of how far it misses, and margin insurance for construction bids"
AUTHOR = "Andre Comeau"
PRIMER_TITLE = "AI insurance: a primer"
PRIMER_SUBTITLE = "What it takes for an AI product's mistakes to be insurable, with an AI estimator as the worked example"


def chapters(include_companion=False, only=None):
    for part, items in build_site.PARTS:
        if only and part != only:
            continue
        if part == "Companion" and not include_companion and not only:
            continue
        for name, label in items:
            yield part, name, label


def clean(text):
    text = build_site.strip_notes(text)
    text = re.split(r"^## Source passages", text, maxsplit=1, flags=re.M)[0]
    return text.strip() + "\n"


def relink(text):
    # Figures: point at the images folder from the repo root; chapter links: drop the .md target.
    text = re.sub(r"\]\(\.\./images/", "](images/", text)
    text = re.sub(r"\]\(([\w\-]+\.md)(#[\w\-]+)?\)", lambda m: "](" + (m.group(2) or "#") + ")", text)
    return text


def spoken_tables(md):
    """Markdown tables as one line per row, "Column: value; column: value", for screen readers."""
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            i += 2
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                out.append("- " + "; ".join(f"{h}: {c}" if h else c for h, c in zip(head, cells) if c))
                i += 1
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out)


A11Y = ["schema:accessMode", "textual"], ["schema:accessMode", "visual"], \
    ["schema:accessModeSufficient", "textual"], ["schema:accessibilityFeature", "alternativeText"], \
    ["schema:accessibilityFeature", "tableOfContents"], ["schema:accessibilityFeature", "readingOrder"], \
    ["schema:accessibilityFeature", "structuralNavigation"], ["schema:accessibilityHazard", "none"], \
    ["schema:accessibilitySummary", "Every figure has a full text description. Headings, contents and reading order are marked up."]


def add_a11y(epub):
    """EPUB accessibility metadata (schema.org), which library and store checkers read.
    pandoc 3.1 does not write it, so it is added to the package file after the build."""
    import zipfile
    tmp = epub.with_suffix(".tmp")
    with zipfile.ZipFile(epub) as zin, zipfile.ZipFile(tmp, "w") as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith(".opf"):
                metas = "".join(f'    <meta property="{k}">{v}</meta>\n' for k, v in A11Y)
                data = data.decode("utf-8").replace("  </metadata>", metas + "  </metadata>", 1).encode("utf-8")
            zout.writestr(item, data)
    tmp.replace(epub)


def plain(md):
    md = spoken_tables(md)
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)", lambda m: "[Figure. " + m.group(1) + "]", md)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"^#+\s*", "", t, flags=re.M)
    t = re.sub(r"(\*\*|__|`)", "", t)
    t = re.sub(r"(?<!\w)\*(?!\s)([^*\n]+)(?<!\s)\*(?!\w)", r"\1", t)
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", default="working")
    ap.add_argument("--out", default="dist")
    ap.add_argument("--companion", action="store_true", help="append the companion primer")
    ap.add_argument("--only", choices=["companion"], help="build the companion primer on its own")
    ap.add_argument("--large-print", action="store_true", help="a 14-point PDF for large print")
    a = ap.parse_args()
    out = ROOT / a.out
    out.mkdir(exist_ok=True)
    stem = f"bot-procurement-{a.version}" if not a.only else f"ai-insurance-primer-{a.version}"
    if a.large_print:
        stem += "-large-print"
    title, subtitle = (TITLE, SUBTITLE) if not a.only else (PRIMER_TITLE, PRIMER_SUBTITLE)

    parts, last = [], None
    for part, name, label in chapters(a.companion, "Companion" if a.only else None):
        if part != last:
            parts.append(f"\n# {part}\n" if part not in ("Front matter",) and not a.only else "")
            last = part
        body = clean((ROOT / "manuscript" / name).read_text(encoding="utf-8"))
        body = re.sub(r"^# .*\n", f"## {label}\n", body, count=1)  # chapter title one level under the part
        if a.only:
            # A book of one chapter: the title page carries its title, and its sections are the top level.
            parts.append(body.split("\n", 1)[1])
            continue
        body = re.sub(r"^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", body.split("\n", 1)[1], flags=re.M)
        parts.append(f"## {label}\n\n{body}")
    md = (f"---\ntitle: \"{title}\"\nsubtitle: \"{subtitle}\"\nauthor: \"{AUTHOR}\"\n"
          f"rights: \"Text CC BY 4.0. Version {a.version}.\"\nlang: en-CA\n"
"---\n\n"
          + "\n".join(parts))
    md = relink(md)
    (out / f"{stem}.md").write_text(md, encoding="utf-8")
    (out / f"{stem}.txt").write_text(f"{title}\n{subtitle}\n{AUTHOR}\nVersion {a.version}\n\n"
                                     + plain(md.split("---\n", 2)[2]), encoding="utf-8")
    print("wrote", out / f"{stem}.md", "and .txt")

    if not shutil.which("pandoc"):
        print("pandoc not found: skipping EPUB and PDF")
        return
    subprocess.run(["pandoc", str(out / f"{stem}.md"), "-o", str(out / f"{stem}.epub"), "--toc", "--toc-depth=2", "--metadata", "toc-title=Contents",
                    "--resource-path", str(ROOT), "--metadata", f"identifier={stem}"], check=True)
    add_a11y(out / f"{stem}.epub")
    print("wrote", out / f"{stem}.epub")
    html = out / f"{stem}.html"
    size = "14pt/1.6" if a.large_print else "11pt/1.5"
    css = ("body{font:" + size + " Georgia,serif;max-width:none;margin:0}h1{page-break-before:always;font-size:22pt}"
           "h2{page-break-before:always;font-size:17pt}h3{font-size:13pt;page-break-after:avoid}"
           "img{max-width:100%;max-height:19cm;width:auto;height:auto;page-break-inside:avoid}figure+p{page-break-before:avoid;break-before:avoid}table{border-collapse:collapse;font-size:9pt;page-break-inside:avoid}"
           "td,th{border:1px solid #999;padding:3px 5px}figure{page-break-inside:avoid;break-inside:avoid;margin:1em 0;text-align:center}"
           "figcaption{display:none}#title-block-header{page-break-after:always;padding-top:30%}"
           "#title-block-header .title{font-size:30pt;page-break-before:avoid}.subtitle{font-size:14pt}"
           ".colophon{page-break-after:always;padding-top:60%;font-size:9pt}")
    colophon = (f'<div class="colophon"><p>{title}, version {a.version}.</p><p>Text by {AUTHOR}, licensed under '
                'Creative Commons Attribution 4.0 International (CC BY 4.0). Passages quoted from other people\'s work '
                'belong to their owners and are not covered by this licence.</p><p>Markets, products, prices and laws are '
                'described as they stood in November 2026. Nothing in this book is legal, insurance or financial advice.</p>'
                '<p>Read online and report errors: https://books.andrecomeau.xyz/bot-procurement/</p></div>')
    subprocess.run(["pandoc", str(out / f"{stem}.md"), "-s", "-o", str(html), "--toc", "--toc-depth=2", "--metadata", "toc-title=Contents",
                    "--resource-path", str(ROOT), "--embed-resources", "--metadata", f"pagetitle={title}",
                    "-V", f"header-includes=<style>{css}</style>"], check=True)
    # The colophon goes on the page after the title page.
    page = html.read_text(encoding="utf-8")
    html.write_text(page.replace("</header>", "</header>\n" + colophon, 1), encoding="utf-8")
    pdf = out / f"{stem}.pdf"
    footer = (f'<div style="font-size:8px;width:100%;text-align:center">{title}, {a.version} · '
              '<span class="pageNumber"></span></div>')
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage();await p.goto(process.argv[1]);"
          "await p.pdf({path:process.argv[2],format:'Letter',printBackground:true,"
          "margin:{top:'2cm',bottom:'2cm',left:'2.2cm',right:'2.2cm'},displayHeaderFooter:true,"
          "headerTemplate:'<span></span>',footerTemplate:process.argv[3]});await b.close();})();")
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(html.as_uri())
            pg.pdf(path=str(pdf), format="Letter", print_background=True,
                   margin={"top": "2cm", "bottom": "2cm", "left": "2.2cm", "right": "2.2cm"},
                   display_header_footer=True, header_template="<span></span>", footer_template=footer)
            b.close()
    except ImportError:
        # Node's Playwright, as the figure scripts use (images/render_html.js).
        npm_root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip() if shutil.which("npm") else ""
        env = dict(__import__("os").environ, NODE_PATH=npm_root)
        r = subprocess.run(["node", "-e", js, html.as_uri(), str(pdf), footer], env=env) if shutil.which("node") else None
        if not r or r.returncode:
            print("No Playwright found: PDF skipped; the HTML is at", html)
            return
    html.unlink()
    print("wrote", out / f"{stem}.pdf")


if __name__ == "__main__":
    main()
