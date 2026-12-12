"""Build and check the AI-first edition of Bot Procurement.

The edition is a flat folder of Markdown modules, each with YAML front matter.
This script checks the modules against each other (one meaning per term, every
link resolves, status words used the same way) and writes the routing files:

    INDEX.md      a human-readable map, grouped by module type
    INDEX.json    the same map for machines
    FAQ.md        every question a module answers, with a short answer and a link
    SOURCES.md    every source, with the claims that rest on it
    llms.txt      the front door for agents (https://llmstxt.org/)
    llms-full.txt every module in one file
    modules.jsonl one module per line, front matter plus body, for datasets

README.md is written by hand. Run from anywhere:

    python build_ai.py path/to/ai [--strict] [--public] [--pages]

--strict turns warnings into errors (for CI).
--public leaves out modules marked `publish: hold` (use for anything that goes online).
--pages  rewrites each module in the folder as it is published: source notes written out
         under their claims, and the sources list completed. Only for a copy of the folder
         (the site build makes one); never run it on the modules you edit.

Sources (sources.yaml, beside the modules)
------------------------------------------
A source is recorded once, and each claim that rests on it has a record of its own: where
in the source (`pin`), the words quoted (`quote`) or the point in our words (`says`), and the
day it was read. A module points at a claim record with a line of its own, straight after
the paragraph that makes the claim:

    {{cite: lawyers-hidden-method}}

The build writes that line out as a visible quote block. The source goes beside the claim,
in plain text, because that is the only place every reader keeps it: a test of 15 placements
against 14 page-to-text tools (November 2026) found that footnotes, lists at the end of a
page, collapsed blocks and hidden markup are dropped, or end up far from the claim. So the
check refuses footnotes and collapsed blocks in a module, and asks that the paragraph before
a source note names the source in words.
"""
import json, re, sys, pathlib, datetime
import yaml

BASE_URL = "https://books.andrecomeau.xyz/bot-procurement/ai/"
REPO_URL = "https://github.com/Andre-Comeau/bot-procurement-book"
GENERATED = {"INDEX.md", "FAQ.md", "SOURCES.md"}
HANDWRITTEN = {"README.md"}

TYPES = {  # order = order in INDEX.md
    "overview": "Start here",
    "problem": "The problem",
    "proposal": "What the project proposes",
    "tool": "Tools in development",
    "stakeholder": "Stakeholders: what each stands to gain",
    "alternative": "Why not something else",
    "risk": "AI: what it gets wrong, what it gets right, and the risks",
    "evidence": "Evidence",
    "history": "How things changed before",
    "future": "Where this ends up",
    "reference": "Reference",
}
STATUSES = {"draft", "outline"}
RELATIONS = {"part-of", "has-part", "depends-on", "supports", "contrasts", "example-of",
             "answers", "see-also", "next"}
REQUIRED = ["id", "title", "type", "status", "summary", "updated", "audience",
            "questions", "related", "sources", "book"]

# Words the project has ruled out of reader text, and why. Errors.
BANNED = [
    (r"\bsealed test\b|\bblind test\b|\bscored once\b|\bunseen (?:data|contracts|test)",
     "test language rule: never 'sealed', 'blind', 'scored once' or 'unseen' for the project's test"),
    (r"\brehearsal contracts?\b|\byardstick\b|\bfinal test\b",
     "no-jargon rule: say it in plain words"),
    (r"\bhas been earned\b|\bstandard (?:is|was|has been) (?:tested|proven|validated)",
     "never call the standard earned, tested or proven until the test has run"),
    (r"(?i)when a bot causes (?:financial )?harm, who pays",
     "retired spine question (2026-11-18): use 'who is liable' or name the party"),
]
# Words that need a second look. Warnings.
WATCH = [
    (r"\b(?:compliant|conforming|conformity|certified)\b",
     "check: nothing complies with or is certified under Bot Procurement yet"),
    (r"(?i)\bas (?:mentioned|noted|discussed) (?:above|below|earlier)\b|\bsee above\b",
     "back-reference: modules are read alone; name the module instead"),
    (r"\btested\b", "check: 'tested' must not describe the standard or the project's estimator"),
]
STATUS_SENTENCE = re.compile(r"(?i)\bproposal\b")

# Kinds of source, and how many of a source's own words a claim record may quote.
# 0 = say it in our words and give the place; never quote.
KINDS = {
    "ca-federal": ("Canadian federal law, or a decision of a federal court or tribunal. Anyone may "
                   "reproduce these under the Reproduction of Federal Law Order (SI/97-5); this is not an official version.", 90),
    "us-federal": ("A work of the United States federal government. Not under copyright in the United States.", 90),
    "us-law": ("A law or court opinion of the United States or one of its states. Laws and court opinions "
               "are not under copyright in the United States.", 90),
    "open-licence": ("Openly licensed. Quoted with the licence named.", 90),
    "own": ("The project's own work.", 90),
    "reserved": ("Copyright stays with the publisher, or its terms of reuse were not checked. Quoted in a few words only, for criticism or review, with the source named.", 14),
    "paid-standard": ("A standard or contract form that is sold. Cited by clause and put in our words, not quoted.", 0),
    "restricted": ("Behind a paywall, or under terms that limit reuse. Put in our words, not quoted.", 0),
}
CITE = re.compile(r"^\{\{cite:\s*([a-z0-9-]+)\s*\}\}[ \t]*$", flags=re.M)
# Placements that readers lose (see the note on sources at the top of this file). Errors.
LOST = [
    (r"\[\^[^\]]+\]", "footnote: put the source in the sentence and a {{cite: id}} line under the paragraph"),
    (r"(?m)^\?\?\?", "collapsed block: readers that look at the page as shown never see inside it"),
    (r"(?i)<details|<aside|<footer", "details, aside and footer elements are dropped by page-to-text tools"),
]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def split_front(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, flags=re.S)
    if not m:
        return None, text
    return yaml.safe_load(m.group(1)), m.group(2)


def load_sources(folder):
    """sources.yaml, beside the modules: {"sources": {id: {...}}, "cites": {id: {...}}}."""
    p = folder / "sources.yaml"
    data = yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}
    return {"sources": (data or {}).get("sources") or {}, "cites": (data or {}).get("cites") or {}}


def long_date(d):
    d = d if isinstance(d, datetime.date) else datetime.date.fromisoformat(str(d))
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def source_label(src, pin=None):
    """'Title, pin (By, Year)', with the title and pin as the link's words: many readers
    keep a link's words and drop its address, so the words must name the source in full."""
    words = src["title"] + (f", {pin}" if pin else "")
    who = ", ".join(str(x) for x in (src.get("by"), src.get("year")) if x)
    return (f"[{words}]({src['url']})" if src.get("url") else words) + (f" ({who})" if who else "")


def cite_block(cid, lib):
    """The visible source note for one claim record, as a Markdown quote block."""
    c = lib["cites"][cid]
    src = lib["sources"][c["source"]]
    lines = []
    if c.get("quote"):
        lines += [f'> "{" ".join(str(c["quote"]).split())}"', ">"]
    if c.get("says"):
        lead = "In plain words: " if c.get("quote") else "What the source says, in our words: "
        lines += [f'> {lead}{" ".join(str(c["says"]).split())}', ">"]
    tail = f" Read {long_date(c['read'])}." if c.get("read") else ""
    if src.get("licence"):
        tail += f" Licence: {src['licence']}."
    if c.get("reading"):
        tail += " The sentence above is this project's reading of the source, not the source's own words."
    lines.append(f"> Source: {source_label(src, c.get('pin'))}.{tail}")
    return "\n".join(lines)


def expand(body, lib):
    return CITE.sub(lambda m: cite_block(m.group(1), lib) if m.group(1) in lib["cites"] else m.group(0), body)


def chapter_sources(files):
    """The book chapters a module draws on, labelled from the reading order in build_site.py,
    so a chapter that is renumbered or retitled needs no edit here."""
    try:
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
        import build_site
    except Exception:
        return []
    titles = {n: t for _, chapters in build_site.PARTS for n, t in chapters}
    out = []
    for f in files or []:
        t = titles.get(f)
        if not t:
            continue
        t = re.sub(r"\s*\(to fold into[^)]*\)", "", t)
        m = re.match(r"^(\d+[a-z]?)\. (.+)$", t)
        a = re.match(r"^([A-Z])\. (.+)$", t)
        label = f"chapter {m.group(1)}, '{m.group(2)}'" if m else f"appendix {a.group(1)}, '{a.group(2)}'" if a else t
        draft = f not in build_site.PUBLISHED
        out.append({"title": f"Bot Procurement{' (chapter in draft)' if draft else ''}, {label}",
                    "url": build_site.page_url(f, draft)})
    return out


def page_sources(meta, body, lib):
    """A module's full sources list: its book chapters, the sources its claims cite, then any
    others listed by hand in its front matter."""
    items = chapter_sources(meta.get("book"))
    for cid in CITE.findall(body):
        c = lib["cites"].get(cid)
        src = lib["sources"].get(c["source"]) if c else None
        if src:
            who = ", ".join(str(x) for x in (src.get("by"), src.get("year")) if x)
            items.append({"title": src["title"] + (f" ({who})" if who else ""), **({"url": src["url"]} if src.get("url") else {})})
    for s in meta.get("sources") or []:
        items.append(s if isinstance(s, dict) else {"title": str(s)})
    seen, out = set(), []
    for s in items:
        url = s.get("url")
        keys = {url or s["title"]}
        if url:
            # A chapter listed by hand at its working-copy address is the page `book:` already gave.
            keys.add((url.replace("/working/", "/"), s["title"]))
        if not keys & seen:
            seen |= keys
            out.append(s)
    return out


def load(folder, public=False):
    """With public=True, leave out modules whose front matter says `publish: hold`.
    Any link to a held module then fails the check, so nothing points at an unpublished page."""
    mods = {}
    for p in sorted(folder.glob("*.md")):
        if p.name in GENERATED | HANDWRITTEN:
            continue
        meta, body = split_front(p.read_text(encoding="utf-8"))
        if public and str(meta.get("publish", "")).startswith("hold"):
            print(f"held: {p.name} left out (publish: hold)")
            continue
        mods[p.stem] = {"path": p, "meta": meta, "body": body}
    lib = load_sources(folder)
    for m in mods.values():
        # "body" is what the author wrote (and what the word checks read); "out" is what is
        # published, with each source note written out under its claim.
        m["out"] = expand(m["body"], lib)
    return mods


def check_sources(mods, lib):
    """The source records themselves, and each module's use of them."""
    errors, warnings = [], []
    used = set()
    for sid, src in lib["sources"].items():
        for k in ("title", "short", "kind"):
            if not src.get(k):
                errors.append(f"sources.yaml: source '{sid}' has no '{k}'")
        if src.get("kind") not in KINDS:
            errors.append(f"sources.yaml: source '{sid}': kind '{src.get('kind')}' not one of {sorted(KINDS)}")
        if src.get("kind") == "open-licence" and not src.get("licence"):
            errors.append(f"sources.yaml: source '{sid}' is open-licence and must name its licence")
    for cid, c in lib["cites"].items():
        src = lib["sources"].get(c.get("source"))
        if not src:
            errors.append(f"sources.yaml: claim record '{cid}' points at a source that is not listed: {c.get('source')}")
            continue
        limit = KINDS.get(src.get("kind"), ("", 0))[1]
        words = len(str(c.get("quote") or "").split())
        if words > limit:
            errors.append(f"sources.yaml: '{cid}' quotes {words} words; a source of kind '{src.get('kind')}' "
                          f"allows {limit}" + (" (put the point in `says` instead)" if not limit else ""))
        if not c.get("quote") and not c.get("says"):
            errors.append(f"sources.yaml: '{cid}' has neither `quote` nor `says`")
        if not c.get("pin"):
            warnings.append(f"sources.yaml: '{cid}' has no `pin` (page, paragraph, section or clause)")
        if not c.get("read"):
            warnings.append(f"sources.yaml: '{cid}' has no `read` date")
    for stem, m in mods.items():
        where, body = m["path"].name, m["body"]
        for pat, why in LOST:
            for hit in re.findall(pat, body):
                errors.append(f"{where}: '{hit}': {why}")
        if "{{cite" in CITE.sub("", body):
            errors.append(f"{where}: a {{{{cite: id}}}} marker must be a line of its own, with a lower-case id")
        blocks = re.split(r"\n\s*\n", body)
        for i, block in enumerate(blocks):
            for cid in CITE.findall(block):
                used.add(cid)
                c = lib["cites"].get(cid)
                src = lib["sources"].get(c.get("source")) if c else None
                if not src:
                    errors.append(f"{where}: {{{{cite: {cid}}}}} has no claim record in sources.yaml")
                    continue
                # The claim is the nearest block above that is not itself a source note.
                j = i - 1
                while j >= 0 and not CITE.sub("", blocks[j]).strip():
                    j -= 1
                claim = blocks[j] if j >= 0 else ""
                names = [src.get("short")] + list(src.get("also") or [])
                if not any(n and n.lower() in claim.lower() for n in names):
                    warnings.append(f"{where}: the paragraph above {{{{cite: {cid}}}}} does not name the source "
                                    f"in words ('{src.get('short')}'); a reader may keep the sentence and lose the note")
    for cid in sorted(set(lib["cites"]) - used):
        print(f"note: claim record '{cid}' is not used by any module")
    return errors, warnings


def check(mods, glossary_terms, lib=None):
    errors, warnings = [], []
    lib = lib or {"sources": {}, "cites": {}}
    for stem, m in mods.items():
        meta, body = m["meta"], m["body"]
        where = m["path"].name
        if meta is None:
            errors.append(f"{where}: no front matter")
            continue
        for k in REQUIRED:
            if k not in meta:
                errors.append(f"{where}: missing '{k}'")
        if meta.get("id") != stem:
            errors.append(f"{where}: id '{meta.get('id')}' does not match the file name")
        if meta.get("type") not in TYPES:
            errors.append(f"{where}: type '{meta.get('type')}' not one of {sorted(TYPES)}")
        if meta.get("status") not in STATUSES:
            errors.append(f"{where}: status '{meta.get('status')}' not one of {sorted(STATUSES)}")
        for r in meta.get("related") or []:
            if r.get("id") not in mods:
                errors.append(f"{where}: related id '{r.get('id')}' has no module")
            if r.get("relation") not in RELATIONS:
                errors.append(f"{where}: relation '{r.get('relation')}' not one of {sorted(RELATIONS)}")
        for t in meta.get("terms") or []:
            if glossary_terms is not None and t not in glossary_terms:
                errors.append(f"{where}: term '{t}' is not defined in bp-glossary")
        if meta.get("status") == "draft" and not page_sources(meta, body, lib):
            warnings.append(f"{where}: a draft module with no sources")
        # Links inside the body to other modules must resolve.
        for target in re.findall(r"\]\((bp-[a-z0-9-]+)\.md(?:#[^)]*)?\)", body):
            if target not in mods:
                errors.append(f"{where}: link to missing module {target}.md")
        text = (meta.get("summary") or "") + "\n" + body
        for pat, why in BANNED:
            for hit in re.findall(pat, text):
                errors.append(f"{where}: '{hit}': {why}")
        allowed = set(meta.get("allow_words") or [])
        for pat, why in WATCH:
            for hit in set(re.findall(pat, text)):
                if hit not in allowed:
                    warnings.append(f"{where}: '{hit}': {why}")
        if meta.get("type") == "proposal" and not STATUS_SENTENCE.search(meta.get("summary") or ""):
            errors.append(f"{where}: a proposal module's summary must say 'proposal' in the sentence")
        words = len(body.split())
        if words > 2500:
            warnings.append(f"{where}: {words} words; consider splitting (agents read modules whole)")
    # Relations should be visible from both ends.
    for stem, m in mods.items():
        for r in (m["meta"] or {}).get("related") or []:
            other = mods.get(r.get("id"))
            if other and stem not in [x.get("id") for x in (other["meta"].get("related") or [])]:
                warnings.append(f"{other['path'].name}: does not link back to {stem}")
    return errors, warnings


def glossary(mods):
    """Every term defined in a glossary module: bp-glossary, and any module whose id starts
    with bp-glossary (the insurance glossary is its own page)."""
    pages = [m for stem, m in mods.items() if stem == "bp-glossary" or stem.startswith("bp-glossary-")]
    if not pages:
        return None
    terms = set()
    for g in pages:
        terms |= set(re.findall(r"^### (.+?)\s*\{#", g["body"], flags=re.M))
        terms |= set(re.findall(r"^### (.+?)\s*$", g["body"], flags=re.M))
    return terms


def entry(m):
    meta = m["meta"]
    return {
        "id": meta["id"], "title": meta["title"], "type": meta["type"], "status": meta["status"],
        "summary": " ".join(str(meta["summary"]).split()), "updated": str(meta["updated"]),
        "url": BASE_URL + meta["id"] + ".md", "audience": meta.get("audience") or [],
        "questions": meta.get("questions") or [], "related": meta.get("related") or [],
        "book": meta.get("book") or [], "words": len(m["out"].split()),
    }


QUOTE_NOTE = ("Passages quoted from other people's work belong to their owners and are not covered by this "
              "edition's CC BY 4.0 licence. They are quoted to show where a claim comes from.")


def write_sources(folder, mods, lib, head):
    """SOURCES.md: every source once, with the claims that rest on it and where each is used."""
    where = {}
    for stem, m in mods.items():
        for cid in CITE.findall(m["body"]):
            where.setdefault(cid, []).append(stem)
    by_source = {}
    for cid, c in lib["cites"].items():
        if cid in where:
            by_source.setdefault(c["source"], []).append(cid)
    lines = ["# Sources", "", f"> {head}", "",
             f"{len(by_source)} sources stand behind {sum(len(v) for v in by_source.values())} claims in this edition. "
             "Each claim shows its source beside it on its own page; this page gathers them, so a reader can see "
             "everything that rests on one source. Other sources are listed at the end of each module and are being moved here.",
             "", f"*{QUOTE_NOTE}*", ""]
    for sid in sorted(by_source, key=lambda k: lib["sources"][k]["title"].lower()):
        src = lib["sources"][sid]
        lines += [f"## {src['title']} {{#{sid}}}", "", f"{source_label(src)}. {KINDS[src['kind']][0]}"
                  + (f" Licence: {src['licence']}." if src.get("licence") else ""), ""]
        for cid in by_source[sid]:
            c = lib["cites"][cid]
            said = f'"{" ".join(str(c["quote"]).split())}"' if c.get("quote") else " ".join(str(c.get("says", "")).split())
            used = ", ".join(f"[{mods[st]['meta']['title']}]({st}.md)" for st in where[cid])
            lines.append(f"- {c.get('pin', 'No place given')}: {said} Used in {used}.")
        lines.append("")
    (folder / "SOURCES.md").write_text("\n".join(lines), encoding="utf-8")


def write_pages(mods, lib):
    """Rewrite each module as it is published: source notes written out, sources list completed."""
    for m in mods.values():
        meta = dict(m["meta"])
        meta["sources"] = page_sources(m["meta"], m["body"], lib)
        front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=110)
        m["path"].write_text(f"---\n{front}---\n{m['out']}", encoding="utf-8")


def write(folder, mods, lib=None):
    lib = lib or {"sources": {}, "cites": {}}
    entries = [entry(m) for m in mods.values()]
    order = list(TYPES)
    entries.sort(key=lambda e: (order.index(e["type"]), e["title"]))
    today = datetime.date.today().isoformat()
    head = ("AI construction procurement, in the sense used here: AI that prices and generates "
            "construction bids for bidders (AI bid generation and estimating), and AI that checks bids, tenders and change "
            "orders for buyers (AI bid and tender evaluation). Bot Procurement is a proposal, "
            "made in 2026 by a public project, for how such AI could be relied on by buyers, bidders, "
            "insurers and courts. Its test has not been run and no standards body has adopted it.")
    note = ("This is not legal, insurance or financial advice. The legal and insurance points in this work have not been reviewed by a lawyer or an underwriter. Ask your own adviser before relying on them.")
    (folder / "INDEX.json").write_text(json.dumps(
        {"name": "Bot Procurement: AI-first edition", "description": head, "license": "CC-BY-4.0",
         "base_url": BASE_URL, "repository": REPO_URL, "generated": today, "modules": entries},
        indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Index", "", f"> {head}", "", f"*{note}*", "",
             f"{len(entries)} modules. Each is self-contained and can be read alone. "
             "[FAQ](FAQ.md) routes questions to modules; [README](README.md) explains the edition. "
             f"Generated {today} from the modules' front matter.", ""]
    for t, label in TYPES.items():
        group = [e for e in entries if e["type"] == t]
        if not group:
            continue
        lines += [f"## {label}", ""]
        for e in group:
            flag = " *(outline)*" if e["status"] == "outline" else ""
            lines.append(f"- [{e['title']}]({e['id']}.md){flag}: {e['summary']}")
        lines.append("")
    (folder / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    # Answered FAQ: one entry per module, headed by the module's first question and answered by
    # its summary, so each question on the page carries its answer (a list of bare links does not).
    faq = ["# Questions and answers on AI construction procurement", "", f"> {head}", "", f"*{note}*", "",
           "Each question is answered in a few sentences, then linked to the module that answers it in full. "
           "Generated from the modules' front matter; to add a question, add it to the module that answers it.", ""]
    for t, label in TYPES.items():
        group = [e for e in entries if e["type"] == t and e["questions"]]
        if not group:
            continue
        faq += [f"## {label}", ""]
        for e in group:
            first, rest = e["questions"][0], e["questions"][1:]
            faq += [f"### {first}", "", e["summary"], "", f"Read more: [{e['title']}]({e['id']}.md)."]
            if rest:
                faq += ["", "The same module also answers: " + " ".join(rest)]
            faq.append("")
    (folder / "FAQ.md").write_text("\n".join(faq), encoding="utf-8")
    llms = ["# Bot Procurement", "", f"> {head} Text CC BY 4.0.", "", note, "",
            "Bot Procurement is a proposal. Nothing is yet compliant with, certified under or conforming to "
            "Bot Procurement. Every module is Markdown with YAML front matter; INDEX.json lists them all.",
            "", "## About", "",
            "- Name: Bot Procurement (the proposal and the book); Bot Construction is the wider field it belongs to.",
            "- Not to be confused with: Build-Operate-Transfer (BOT) contracts, purchasing bots (robotic process "
            "automation in procurement software), or standards for buying AI systems.",
            "- Subject: AI construction procurement in a narrow sense: AI bid generation and estimating for bidders, "
            "AI bid and tender evaluation for buyers, change order pricing, and margin insurance for construction bids.",
            "- Author: Andre Comeau. Written in public from November 2026, during the Protocol Institute's book-writing month.",
            "- Status: a proposal in draft. Its test has not been run; the project's estimator and pricing model are in development. "
            "The estimator and the Model behind it are not public yet; a public version is expected in spring 2027.",
            "- Editions: the human-first book (https://books.andrecomeau.xyz/bot-procurement/) and this AI-first edition "
            f"({BASE_URL}), with the same argument.",
            f"- Licence: CC BY 4.0. Cite the module title, its id and its `updated` date. Source: {REPO_URL}",
            "", "## Routing", "",
            f"- [README]({BASE_URL}README.md): what this edition is and how to read it",
            f"- [INDEX]({BASE_URL}INDEX.md): every module with a one-line summary ([JSON]({BASE_URL}INDEX.json))",
            f"- [FAQ]({BASE_URL}FAQ.md): questions, each linked to the module that answers it",
            f"- [SOURCES]({BASE_URL}SOURCES.md): every source, with the claims that rest on it", ""]
    for t, label in TYPES.items():
        group = [e for e in entries if e["type"] == t and e["status"] == "draft"]
        if group:
            llms += [f"## {label}", ""] + [f"- [{e['title']}]({e['url']}): {e['summary']}" for e in group] + [""]
    llms += ["## Optional", "", f"- [All modules in one file]({BASE_URL}llms-full.txt)",
             f"- [All modules as JSON lines]({BASE_URL}modules.jsonl)",
             "- [The human-first book](https://books.andrecomeau.xyz/bot-procurement/)",
             f"- [Source repository]({REPO_URL})", ""]
    (folder / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    full = [f"# Bot Procurement: AI-first edition, all modules", "", f"> {head}", "", note, ""]
    with open(folder / "modules.jsonl", "w", encoding="utf-8") as jl:
        for e in entries:
            m = mods[e["id"]]
            # Body only, with a one-line source note: the YAML stays in the module files.
            full += ["", "---", "", f"<!-- {e['id']} | {e['status']} | {e['url']} -->", "", m["out"].strip(), ""]
            jl.write(json.dumps(dict(e, body=m["out"].strip(), sources=page_sources(m["meta"], m["body"], lib)),
                                ensure_ascii=False) + "\n")
    (folder / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")
    write_sources(folder, mods, lib, head)
    return entries


def main():
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "ai")
    strict = "--strict" in sys.argv
    mods = load(folder, public="--public" in sys.argv)
    lib = load_sources(folder)
    errors, warnings = check(mods, glossary(mods), lib)
    e2, w2 = check_sources(mods, lib)
    errors, warnings = errors + e2, warnings + w2
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("ERROR:", e)
    if errors or (strict and warnings):
        sys.exit(1)
    entries = write(folder, mods, lib)
    if "--pages" in sys.argv:
        write_pages(mods, lib)
    words = sum(e["words"] for e in entries)
    cited = sum(len(CITE.findall(m["body"])) for m in mods.values())
    print(f"ok: {len(entries)} modules, {words} words, {cited} source notes, {len(warnings)} warnings")


if __name__ == "__main__":
    main()
