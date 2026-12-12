"""Which AI edition modules need a second look after the book has changed?

Each module names the chapters it draws on (`book:` in its front matter). This script
remembers every paragraph of every chapter as it stood when the modules were last
brought in line with the book, and reports what has changed since:

    python tools/ai_sync.py                 what changed, chapter by chapter, and the modules to check
    python tools/ai_sync.py --module bp-margin-insurance
                                            only the chapters that one module draws on
    python tools/ai_sync.py --mark          the modules are in line with the book again: remember today's text
    python tools/ai_sync.py --mark insuring-the-bidders-margin.md
                                            the same, for the chapters named

The memory is ai/sync-state.json: for each chapter, a short hash and the opening words
of each paragraph. Run the report after a batch of book edits has merged, revise the
modules it names, run `python tools/build_ai.py ai --strict`, then `--mark`.
"""
import datetime, hashlib, json, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE = ROOT / "ai" / "sync-state.json"
sys.path.insert(0, str(ROOT))
import build_site  # noqa: E402  (the reading order and chapter titles)


def paragraphs(name):
    text = build_site.strip_notes((ROOT / "manuscript" / name).read_text(encoding="utf-8"))
    out = {}
    for para in re.split(r"\n\s*\n", text):
        para = " ".join(para.split())
        if para:
            out[hashlib.sha1(para.encode("utf-8")).hexdigest()[:10]] = para[:90]
    return out


def modules_by_chapter():
    by = {}
    for p in sorted((ROOT / "ai").glob("bp-*.md")):
        meta = yaml.safe_load(p.read_text(encoding="utf-8").split("---", 2)[1]) or {}
        for chapter in meta.get("book") or []:
            by.setdefault(chapter, []).append(p.stem)
    return by


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    titles = {n: t for _, chapters in build_site.PARTS for n, t in chapters}
    by = modules_by_chapter()
    if "--mark" in sys.argv:
        for name in args or list(titles):
            state[name] = {"marked": datetime.date.today().isoformat(), "paragraphs": paragraphs(name)}
        STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
        print(f"marked {len(args or titles)} chapters as in line with the modules")
        return
    only = None
    if "--module" in sys.argv:
        only = {c for c, mods in by.items() if args and args[0] in mods}
    changed = 0
    for name, title in titles.items():
        if only is not None and name not in only:
            continue
        now, mods = paragraphs(name), by.get(name, [])
        if name not in state:
            print(f"\n{title} ({name}): never marked. Modules: {', '.join(mods) or 'none'}")
            changed += 1
            continue
        then = state[name]["paragraphs"]
        added = [t for h, t in now.items() if h not in then]
        removed = [t for h, t in then.items() if h not in now]
        if not added and not removed:
            continue
        changed += 1
        print(f"\n{title} ({name}): {len(added)} new or changed, {len(removed)} removed or changed, "
              f"since {state[name]['marked']}")
        print("  Modules to check: " + (", ".join(mods) or "none draws on this chapter"))
        for t in added:
            print(f"  + {t}")
        for t in removed:
            print(f"  - {t}")
    for name in sorted(set(by) - set(titles)):
        print(f"\n{name}: named by {', '.join(by[name])} but not in the book's reading order")
        changed += 1
    # The front matter, the reading list and the bibliography need no module of their own.
    no_module = {"front-matter.md", "reading-list.md", "bibliography.md"}
    unread = [t for n, t in titles.items() if n not in by and n not in no_module]
    if unread and only is None:
        print("\nChapters no module draws on: " + "; ".join(unread))
    print(f"\n{changed} chapters to look at." if changed else "\nThe modules are in line with the book as last marked.")


if __name__ == "__main__":
    main()
