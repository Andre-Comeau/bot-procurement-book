"""Build the whole book as single files: Markdown, plain text, EPUB and PDF.

    python tools/build_book.py [--version v1.0] [--out dist]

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


def chapters(include_companion=False):
    for part, items in build_site.PARTS:
        if part == "Companion" and not include_companion:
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


def plain(md):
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
    a = ap.parse_args()
    out = ROOT / a.out
    out.mkdir(exist_ok=True)
    stem = f"bot-procurement-{a.version}"

    parts, last = [], None
    for part, name, label in chapters(a.companion):
        if part != last:
            parts.append(f"\n# {part}\n" if part not in ("Front matter",) else "")
            last = part
        body = clean((ROOT / "manuscript" / name).read_text(encoding="utf-8"))
        body = re.sub(r"^# .*\n", f"## {label}\n", body, count=1)  # chapter title one level under the part
        body = re.sub(r"^(#{2,5}) ", lambda m: "#" + m.group(1) + " ", body.split("\n", 1)[1], flags=re.M)
        parts.append(f"## {label}\n\n{body}")
    md = (f"---\ntitle: \"{TITLE}\"\nsubtitle: \"{SUBTITLE}\"\nauthor: \"{AUTHOR}\"\n"
          f"rights: \"Text CC BY 4.0. Version {a.version}.\"\nlang: en-CA\n---\n\n"
          + "\n".join(parts))
    md = relink(md)
    (out / f"{stem}.md").write_text(md, encoding="utf-8")
    (out / f"{stem}.txt").write_text(f"{TITLE}\n{SUBTITLE}\n{AUTHOR}\nVersion {a.version}\n\n"
                                     + plain(md.split("---\n", 2)[2]), encoding="utf-8")
    print("wrote", out / f"{stem}.md", "and .txt")

    if not shutil.which("pandoc"):
        print("pandoc not found: skipping EPUB and PDF")
        return
    subprocess.run(["pandoc", str(out / f"{stem}.md"), "-o", str(out / f"{stem}.epub"), "--toc", "--toc-depth=2",
                    "--resource-path", str(ROOT), "--metadata", f"identifier={stem}"], check=True)
    print("wrote", out / f"{stem}.epub")
    html = out / f"{stem}.html"
    css = ("body{font:11pt/1.5 Georgia,serif;max-width:none;margin:0}h1{page-break-before:always;font-size:22pt}"
           "h2{page-break-before:always;font-size:17pt}h3{font-size:13pt;page-break-after:avoid}"
           "img{max-width:100%;page-break-inside:avoid}table{border-collapse:collapse;font-size:9pt;page-break-inside:avoid}"
           "td,th{border:1px solid #999;padding:3px 5px}figure{page-break-inside:avoid;margin:1em 0}"
           "figcaption{display:none}")
    subprocess.run(["pandoc", str(out / f"{stem}.md"), "-s", "-o", str(html), "--toc", "--toc-depth=2",
                    "--resource-path", str(ROOT), "--embed-resources", "--metadata", f"pagetitle={TITLE}",
                    "-V", f"header-includes=<style>{css}</style>"], check=True)
    pdf = out / f"{stem}.pdf"
    footer = (f'<div style="font-size:8px;width:100%;text-align:center">{TITLE}, {a.version} · '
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
