"""After a release or a deploy: check the live site from the outside.

    python tools/live_check.py [--base https://books.andrecomeau.xyz]

Every page in the live sitemap must answer 200, every redirect in the built _redirects
must land on a page that answers 200, and llms.txt, llms-full.txt and robots.txt must be
served as text. Exits non-zero on any failure.
"""
import argparse, pathlib, re, sys, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "bot-procurement-live-check"})
    opener = urllib.request.build_opener()
    try:
        with opener.open(req, timeout=20) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read(), r.geturl()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), b"", e.headers.get("Location", url)
    except urllib.error.URLError as e:
        sys.exit(f"Cannot reach {url}: {e.reason}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://books.andrecomeau.xyz")
    a = ap.parse_args()
    fails = []
    status, _, body, _ = fetch(f"{a.base}/bot-procurement/sitemap.xml")
    urls = re.findall(r"<loc>([^<]+)</loc>", body.decode("utf-8", "ignore")) if status == 200 else []
    if not urls:
        fails.append(f"sitemap: {status}")
    for u in urls:
        s = fetch(u)[0]
        if s != 200:
            fails.append(f"{s} {u}")
    redirects = ROOT / "_site" / "_redirects"
    for line in redirects.read_text().splitlines() if redirects.exists() else []:
        src, dst = line.split()[:2]
        s, _, _, final = fetch(a.base + src)
        if s != 200:
            fails.append(f"redirect {src} -> {dst}: {s}")
    for path in ["/llms.txt", "/robots.txt", "/bot-procurement/llms.txt", "/bot-procurement/llms-full.txt"]:
        s, ctype, _, _ = fetch(a.base + path)
        if s != 200 or not ctype.startswith("text/"):
            fails.append(f"{path}: {s} {ctype}")
    print(f"{len(urls)} sitemap pages checked")
    for f in fails:
        print("FAIL", f)
    print("All live checks passed." if not fails else f"{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
