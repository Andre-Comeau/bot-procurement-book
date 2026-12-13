"""Build the book site (books.andrecomeau.xyz/bot-procurement/) from manuscript/.

Copies the chapters listed in PUBLISHED into _site_src/docs, strips the hidden
<!-- --> notes, writes the home page and mkdocs.yml, then `mkdocs build`
writes the site to _site/bot-procurement/. A _redirects file sends
the bare books.andrecomeau.xyz to the book until there is a shelf page, and every old
address of a renamed or removed chapter (MOVED) to the page that took its place.
Chapters not yet published still appear in the home page's contents, marked "in progress".

A chapter's web address is its file name without the .md, so renaming a file in
manuscript/ moves its page: add the old name to MOVED when you do.

Every chapter is also built into a "Working copy" section
(docs/working/), so the draft can be read without GitHub. The hidden notes are
stripped there too: they point at private folders and stay out of the site.

    pip install -r requirements.txt
    python build_site.py && mkdocs build -f _site_src/mkdocs.yml
"""
import json, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).parent
SRC, OUT = ROOT / "manuscript", ROOT / "_site_src"
SLUG = "bot-procurement"  # the book's path on books.andrecomeau.xyz
# Shown in link previews (Discord and the like) for pages without prose of their own.
DESCRIPTION = ("A free, open book on AI that prices construction bids: a public test of how far a bot's "
               "prices miss, margin insurance for construction bids, and what bidders, buyers, lawyers and "
               "insurers need before relying on one.")

# Link previews for chapters that have been worked on: their own figure (a card
# made by images/social_card.py) and their opening line as the description, in the
# working copy too. Every other page uses DESCRIPTION and images/social-card.png.
PREVIEWS = {
    "what-ai-gets-right.md": ("social-card.png",
        "The zombie garden: construction documents shamble as zombies between the designer and the buyer, with the bidders all round the wall"),
    "why-does-the-hard-bid-survive.md": ("social-card-delivery-methods.png",
        "Who works for whom, and how they deal: the delivery methods on two axes, Principal to Principal or to Agent, and competitive or cooperative"),
    "how-ai-fails.md": ("social-card-failure-modes.png",
        "How words and deeds go wrong: a stained-glass window of the Serpent, the Dragon, the Drunken Sailor and Who's on First, with the standard bot at its centre"),
    "the-estimator-and-the-evaluator.md": ("social-card-second-opinion.png",
        "Bot Procurement World: an overworld map from tender to change order, with the estimator's and evaluator's huts, the slow road of haunted fortresses, and the Standard in the next world"),
    "three-standards.md": ("social-card-world-2.png",
        "The Standard, World 2 of the overworld map: existing standards as levels, each with the change the book would ask of it, leading to a castle and a courthouse"),
    "insuring-the-bidders-margin.md": ("social-card-trigger-split.png",
        "Insuring the bidder's margin: on one $8 million bid, the bot's error is split from price rises, the bidder keeps the first 5% of the contract, and the policy pays 80% of the rest"),
    "the-tender-and-the-flood-of-ai-bids.md": ("social-card-oak-pruned.png",
        "The oak is pruned: the cost of bidding shaded the market for a century; AI cut that limb, the tender still stands, and a thicket races for the light"),
    "the-buyers.md": ("social-card-three-parties.png",
        "Three parties at the door: the buyers with more bids than eyes, the bidders racing for the light, the vendors selling shovels; what each needs, what a published check gives them, and the standard and the insurer beneath them"),
    "insuring-an-ai-estimator.md": ("social-card-trigger-split.png",
        "Insuring an AI estimator, on one $8 million bid: the bot's error is split from price rises, the contractor keeps the first 5%, and the policy pays 80% of the rest"),
    "ai-insurance-primer.md": ("social-card-pooling.png",
        "AI insurance, a primer: why pooling makes a risk insurable, and what it takes for an AI product's mistakes to be insured"),
    "pilot-term-sheet.md": ("social-card-trigger-split.png",
        "A draft term sheet for a pilot policy insuring an estimating bot's margin, for an underwriter to mark up"),
}

# Descriptions for pages whose first paragraph does not say what they are.
DESCRIPTIONS = {
    "the-proposal-in-brief.md":
        "Bot Procurement in brief: the problem, three standards, margin insurance "
        "on one $8 million job, the rungs to a bot that bids on its own, and what exists today.",
    "prologue.md":
        "The prologue of Bot Procurement: once AI can read a tender and price it, the hard question "
        "is liability. Construction will need documents written for machines and a standard bot to read them.",
    "how-high-the-bots-can-climb.md":
        "The opening of Part IV of Bot Procurement: automated procurement has "
        "an economic height, as a skyscraper does, and six parties decide "
        "how high it goes.",
    "why-does-the-hard-bid-survive.md":
        "Five ways to hire a builder on one map, from the hard bid to the partnership, "
        "with the General Contractor in the centre. What each trades away, and why "
        "public work returns to the hard bid.",
    "the-vendors.md":
        "What construction software makers are building with AI, who carries the risk under their "
        "terms today, and why a public test and insurance sold with the tool would suit them.",
    "how-ai-fails.md":
        "Four ways AI goes wrong in a tender: manipulation, miscommunication, "
        "malice and misadventure. Each has its own remedy, and a standard "
        "bot has a part to play in all four.",
    "what-ai-gets-right.md":
        "What a bot does well in a tender: it finds averages, it works fast, and it reads. What that "
        "makes possible, from sealed alternates to robots that program themselves, and what can go wrong.",
    "glossary.md":
        "Glossary of Bot Procurement: the terms used for AI that prices and checks construction "
        "bids, tenders and change orders, each with one meaning and the chapter that uses it most.",
    "bibliography.md":
        "Bibliography of Bot Procurement: the works the book draws on, on construction tendering, "
        "cost estimating, AI liability, insurance and standards, with the chapters that use each.",
    "insuring-an-ai-estimator.md":
        "A worked example of insuring an AI estimator, in brief: one $8 million construction bid, "
        "the policy, the price, whether the insurance is worth buying and where the design strains.",
    "ai-insurance-primer.md":
        "How insurance works and how it could cover an AI product: a primer for "
        "builders of AI construction estimating tools and the bidders who use them.",
}


# Chapters with written text, as against an outline (a brief, notes and source
# passages laid out for writing). Add a file here once its text is drafted; every
# other chapter is marked "Outline" on the contents pages and at the top of the page.
DRAFTED = {
    "the-proposal-in-brief.md", "how-high-the-bots-can-climb.md",
    "prologue.md", "the-estimator-and-the-evaluator.md",
    "why-does-the-hard-bid-survive.md", "how-ai-fails.md",
    "what-ai-gets-right.md", "insuring-the-bidders-margin.md",
    "three-standards.md", "bibliography.md", "pilot-term-sheet.md",
    "the-tender-and-the-flood-of-ai-bids.md", "the-buyers.md", "the-bidders.md", "the-vendors.md", "the-designers.md", "the-insurers.md",
    "the-legal-department.md", "where-bids-already-travel-as-data.md",
    "the-trades.md", "bigger-ideas-set-aside.md",
    "front-matter.md",
    "two-centuries-of-tendering.md", "the-goal.md",
    "procurement-machines.md", "reading-list.md", "glossary.md",
    "who-to-talk-to-first.md", "one-page-for-each-stakeholder.md",
    "insuring-an-ai-estimator.md", "ai-insurance-primer.md",
}

# The labels, in plain words, and the line at the top of each working-copy page.
BADGE = '<span class="book-status book-status--{kind}">{label}</span>'
STATUS = {
    "ready": ("Ready to read", "This chapter is published on the home page."),
    "drafted": ("Drafted", "The chapter is written and still being revised."),
    "outline": ("Outline", "Not written yet: what follows is the plan for the chapter, "
                           "with notes and passages gathered to write it from."),
}


def status(name):
    return "ready" if name in PUBLISHED else "drafted" if name in DRAFTED else "outline"


def badge(name):
    kind = status(name)
    return BADGE.format(kind=kind, label=STATUS[kind][0])

PARTS = [
    # A file's name is its page's web address, so it carries no chapter number or appendix
    # letter and stays the same when chapters move. This list is the reading order.
    # The part names are the book's questions, and each stakeholder has its own chapter number.
    ("Front matter", [("front-matter.md", "Front matter")]),
    ("Overview. Why do we need a standard?", [
        ("the-proposal-in-brief.md", "The proposal in brief"),
        ("prologue.md", "Prologue")]),
    ("Part I. What is the problem?", [
        ("the-tender-and-the-flood-of-ai-bids.md", "1. The tender and the flood of AI bids")]),
    ("Part II. How should we solve it?", [
        ("insuring-the-bidders-margin.md", "2. Insuring the bidder's margin")]),
    ("Part III. Why not use other tools? Why not change the contract type?", [
        ("why-does-the-hard-bid-survive.md", "3. Why does the hard bid survive?"),
        ("where-bids-already-travel-as-data.md", "4. Where bids already travel as data"),
        ("bigger-ideas-set-aside.md", "5. Bigger ideas set aside for now")]),
    ("Part IV. What do the stakeholders stand to gain?", [
        ("how-high-the-bots-can-climb.md", "How high the bots can climb"),
        ("the-buyers.md", "6. The buyers: more bids than they can read"),
        ("the-bidders.md", "7. The bidders: what a check and insurance change"),
        ("the-trades.md", "8. The trades: who sets up the machines"),
        ("the-designers.md", "9. The designers and consultants: checking the documents before issue"),
        ("the-vendors.md", "10. The software vendors: why a shared test suits them"),
        ("the-legal-department.md", "11. What a legal department needs before relying on a bot"),
        ("the-insurers.md", "12. The insurers: a pilot, then a standard")]),
    ("Part V. How are we going to get there?", [
        ("how-ai-fails.md", "13. How AI fails, and a remedy for each"),
        ("what-ai-gets-right.md", "14. What AI gets right"),
        ("the-estimator-and-the-evaluator.md", "15. The estimator and the evaluator: a second opinion on every price"),
        ("three-standards.md", "16. Three standards, and how they could stick")]),
    ("Part VI. How have things changed in the past?", [
        ("two-centuries-of-tendering.md", "17. Two centuries of tendering")]),
    ("Part VII. Where does this end up?", [
        ("the-goal.md", "18. The goal: more autonomy for the people who build")]),
    ("Appendices", [
        ("procurement-machines.md", "A. Procurement Machines"),
        ("reading-list.md", "B. Reading list"),
        ("glossary.md", "C. Glossary"),
        ("bibliography.md", "D. Bibliography"),
        ("pilot-term-sheet.md", "E. A draft term sheet for a pilot policy"),
        ("who-to-talk-to-first.md", "F. Who to talk to first"),
        ("one-page-for-each-stakeholder.md", "G. One page for each stakeholder"),
        ("insuring-an-ai-estimator.md", "H. Insuring an AI estimator: the worked example in brief")]),
    ("Companion", [
        ("ai-insurance-primer.md", "AI insurance: a primer")]),
]


# Chapters that go on the public site, outside the draft.
# Version 0.9: every chapter and appendix.
# Not yet version 1.0: the author reads the whole book first. Move up the 0.x numbers until then.
PUBLISHED = {p for _, items in PARTS for p, _ in items}

# Old addresses. A chapter that is renamed, folded into another or removed leaves its old
# file name here, with the page (and, after "/#", the heading) that took its place. The build
# writes a permanent redirect for each one, from its published address and from its draft
# address. Point an entry at a page that exists today, never at another old name;
# tools/release_check.py checks that every redirect lands on a page.
MOVED = {
    # December 2026: every address became the page's plain name. The numbers at the front of
    # the old names had stopped matching the chapter numbers, and some names still carried
    # titles the chapters no longer have.
    "00-front-matter": "front-matter",
    "00a-the-proposal-in-brief": "the-proposal-in-brief",
    "00b-prologue": "prologue",
    "02-the-tender-is-the-api": "the-tender-and-the-flood-of-ai-bids",
    "06e-the-underwriters-chapter": "insuring-the-bidders-margin",
    "03-how-a-price-is-judged-today": "why-does-the-hard-bid-survive",
    "08b-the-zombie-lost-to-a-file-format": "where-bids-already-travel-as-data",
    "09b-the-monsters-we-kept": "bigger-ideas-set-aside",
    "02a-how-high-the-bots-can-climb": "how-high-the-bots-can-climb",
    "02b-the-buyers": "the-buyers",
    "02c-the-bidders": "the-bidders",
    "09a-the-trades-who-holds-the-jig": "the-trades",
    "02e-the-designers": "the-designers",
    "02d-the-vendors": "the-vendors",
    "06c-the-blessing-of-the-legal-department": "the-legal-department",
    "06f-the-insurers": "the-insurers",
    "03b-what-do-we-do-with-a-drunken-sailor": "how-ai-fails",
    "00c-introduction": "what-ai-gets-right",
    "07-building-an-estimator-in-public": "the-estimator-and-the-evaluator",
    "09-the-protocol-that-follows": "three-standards",
    "04-two-centuries-of-one-loop": "two-centuries-of-tendering",
    "10-the-meta-goal": "the-goal",
    "app-a-the-cards": "procurement-machines",
    "app-b-reading-list": "reading-list",
    "app-c-glossary": "glossary",
    "app-d-bibliography": "bibliography",
    "app-e-pilot-term-sheet": "pilot-term-sheet",
    "app-f-who-to-talk-to-first": "who-to-talk-to-first",
    "app-g-one-pagers": "one-page-for-each-stakeholder",
    "app-h-ai-insurance-primer": "insuring-an-ai-estimator",
    "companion-ai-insurance-primer": "ai-insurance-primer",
    # Chapters folded into others, or removed, before that.
    "05-liability-shifts": "the-legal-department/#who-answers-for-the-reading",
    "06-the-banana-peel": "how-ai-fails/#the-banana-peel",
    "06b-the-bot-in-the-witness-box": "three-standards/#the-bot-in-the-witness-box",
    # "Tensions built into the tender" was removed; its Texas evidence is in the chapter on bids as data.
    "01-expecting-a-divorce": "where-bids-already-travel-as-data",
    # The insurance overview became Appendix H's worked example; the full primer became the companion.
    "app-f-ai-insurance-overview": "insuring-an-ai-estimator",
    "app-h-ai-insurance-overview": "insuring-an-ai-estimator",
    "app-g-ai-insurance-full-primer": "ai-insurance-primer",
    "app-i-ai-insurance-full-primer": "ai-insurance-primer",
}

# AI edition modules that were split or renamed: the old id, and the module that took its place.
# The build redirects the old page and its Markdown twin. An id is never reused.
AI_MOVED = {
    # December 2026: the bibliography grew, and its page for I to R became two pages.
    "bp-bibliography-i-r": "bp-bibliography-i-m",
}

HOME = """# Bot Procurement Book

*A book written in public during the Protocol Institute's PiBoWriMo, November 2026.*

<p class="book-lead">{description}</p>

## Two editions, one argument

The same ideas are written twice: once as a book for people to read from start to finish, and once as short, sourced modules for AI assistants to look things up in.

<div class="grid cards book-doors" markdown>

-   **For people: the book**

    ---

    Chapters that build one argument, from the problem through the people who gain to the road there. Read it in order, or start with your own chapter.

    [The proposal in brief](the-proposal-in-brief.md) · [Prologue](prologue.md) · [Contents](#contents) · [Outline](working/outline.md)

-   **For AI assistants: the AI edition**

    ---

    Short modules, each answering its own questions, with the sources beside each claim and the asides the book leaves out. Point your assistant here.

    [AI edition](ai/README.md) · [Index](ai/INDEX.md) · [Sources](ai/SOURCES.md) · [llms.txt](ai/llms.txt)

</div>

*This is not legal, insurance or financial advice. The legal and insurance points in this work have not been reviewed by a lawyer or an underwriter. Ask your own adviser before relying on them.*

![The machinery: the procurement system, the estimator and bot procurement on one ground; BIM, BIM for bots, bot admin and robotic construction on another, with what each machine makes for the next](images/machinery-thicket.png)

*The machinery, from today's procurement system to robotic construction: what each machine makes for the next.*

## Contents

This is version 0.9 (December 2026). The next edition is drafted in public in the [next edition (draft)](working/index.md), and changes often. Chapters marked {drafted} can be read only there. The source is on [GitHub](https://github.com/Andre-Comeau/bot-procurement-book).

{toc}

---

By Andre Comeau. Text licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
"""

SITE_NAME = "Bot Procurement Book"

# The edition named in every page's footer. Change it here when a version is tagged.
VERSION = "Version 0.9, December 2026"

CONFIG = """site_name: Bot Procurement Book
site_url: https://books.andrecomeau.xyz/{slug}/
site_description: {description}
site_author: Andre Comeau
copyright: {version}. Text by Andre Comeau, CC BY 4.0. Passages quoted from other people's work belong to their owners and are not covered by this licence.
repo_url: https://github.com/Andre-Comeau/bot-procurement-book
docs_dir: docs
hooks: [hooks.py]
site_dir: ../_site/{slug}
theme:
  name: material
  custom_dir: overrides
  features: [navigation.sections, navigation.footer, navigation.top]
  font: false
  palette:
    - media: "(prefers-color-scheme: light)"
      scheme: default
      primary: custom
      accent: custom
      toggle: {{icon: material/brightness-4, name: Dark mode}}
    - media: "(prefers-color-scheme: dark)"
      scheme: slate
      primary: custom
      accent: custom
      toggle: {{icon: material/brightness-7, name: Light mode}}
extra_css: [stylesheets/book.css]
markdown_extensions: [attr_list, footnotes, admonition, md_in_html, pymdownx.details]
nav:
  - Home: index.md
{nav}"""


WORKING_BANNER = """!!! warning "Next edition (draft)"
    Draft text for the next edition, rebuilt from the manuscript on every change. None of it is final yet. Version 0.9 is on the [home page](../index.md). [Back to the draft contents](index.md)

"""

WORKING_HOME = """# Next edition (draft)

Every chapter as it stands in the manuscript today, with a one-page outline of the book.

{ready} chapters are also on the [home page](../index.md). {drafted} chapters are written
and still being revised. The outline is a one-page map of the whole book.

- [Outline](outline.md)

{toc}
"""


def strip_notes(text):
    return re.sub(r"<!--.*?-->\s*", "", text, flags=re.S)


def with_description(text, name, prefix=""):
    """Put the chapter's first paragraph of prose in its front matter, for link
    previews, with its card from PREVIEWS if it has one. `prefix` (the working-copy
    banner) goes after the front matter."""
    meta = {}
    if name in PREVIEWS:
        meta["image"], meta["image_alt"] = PREVIEWS[name]
    for para in re.split(r"\n\s*\n", text):
        para = para.strip()
        # Skip headings, figures, admonitions, tables, quotes, lists, HTML and rules.
        if not para or para.startswith(("#", "!", "|", ">", "- ", "* ", "1. ", "<", "---")):
            continue
        plain = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", para)  # links and images to their text
        plain = re.sub(r"[*_`]", "", " ".join(plain.split()))
        # Curly quotes: Material writes the description into an attribute unescaped.
        plain = re.sub(r'"([^"]*)"', "\u201c\\1\u201d", plain).replace('"', "\u201d")
        if len(plain) < 40:
            continue
        if len(plain) > 200:
            plain = plain[:200].rsplit(" ", 1)[0].rstrip(",;:") + "\u2026"
        meta["description"] = plain
        break
    if not meta:
        return prefix + text
    front = "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in meta.items())
    return f"---\n{front}---\n\n" + prefix + text


def with_meta(text, **meta):
    """Add keys to a page's front matter, making one if it has none. Used for
    `robots: noindex` on outline pages (search and AI indexes skip the outlines;
    drafted chapters stay findable; people can read every page)."""
    lines = "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in meta.items())
    if text.startswith("---\n"):
        front, rest = text[4:].split("---\n", 1)
        # A key given here replaces the same key already in the front matter.
        front = "".join(l for l in front.splitlines(True) if l.split(":", 1)[0] not in meta)
        return "---\n" + lines + front + "---\n" + rest
    return f"---\n{lines}---\n\n" + text


# Files for machines: llms.txt (https://llmstxt.org/) at the domain root and in the
# book's folder, and llms-full.txt, the readable text in one file. Outlines are left
# out of both; the hidden notes and any source passages are stripped.
LLMS_SUMMARY = (DESCRIPTION + " Bot Procurement is a book written in public, now at version 0.9, on how "
                "that AI could be relied on by buyers, bidders, insurers and courts. Bot "
                "Procurement is a proposal; its test has not been run and no standards body has adopted it. "
                "Bot Construction is the wider field it belongs to. Text CC BY 4.0, by Andre Comeau. "
                "This is not legal, insurance or financial advice. The legal and insurance points in this work have not been reviewed by a lawyer or an underwriter. Ask your own adviser before relying on them.")


def page_url(name, working=False):
    stem = name[:-3]
    return f"https://books.andrecomeau.xyz/{SLUG}/" + ("working/" if working else "") + f"{stem}/"


def write_llms(site_root, docs):
    """llms.txt at the domain root (site_root) and, with llms-full.txt, in the book's
    folder (docs, which mkdocs copies as they are: its build empties _site/{SLUG})."""
    readable = [(n, t) for _, chapters in PARTS for n, t in chapters if status(n) != "outline"]
    lines = [f"# {SITE_NAME}", "", f"> {LLMS_SUMMARY}", "",
             "Bot Procurement is a proposal. Nothing is yet compliant with, certified "
             "under or conforming to Bot Procurement.", "", "## Chapters", ""]
    for name, title in readable:
        lines.append(f"- [{title}]({page_url(name, name not in PUBLISHED)}): "
                     f"{STATUS[status(name)][0]}")
    lines += ["", "## Optional", "",
              f"- [Whole text in one file](https://books.andrecomeau.xyz/{SLUG}/llms-full.txt)",
              f"- [Working copy contents](https://books.andrecomeau.xyz/{SLUG}/working/): "
              "every chapter as it stands",
              f"- [AI edition](https://books.andrecomeau.xyz/{SLUG}/ai/llms.txt): the same ideas "
              "in short, sourced modules, with their own llms.txt",
              "- [Source repository](https://github.com/Andre-Comeau/bot-procurement-book)", ""]
    index = "\n".join(lines)
    full = [f"# {SITE_NAME}", "", f"> {LLMS_SUMMARY}", ""]
    for name, title in readable:
        body = strip_notes((SRC / name).read_text(encoding="utf-8"))
        # Drafted chapters may still end with source passages kept for rewriting: leave them out.
        body = re.split(r"^## Source passages", body, maxsplit=1, flags=re.M)[0].strip()
        full += ["", "---", "", f"<!-- {title} | {STATUS[status(name)][0]} | {page_url(name, name not in PUBLISHED)} -->",
                 "", body, ""]
    for folder in (site_root, docs):
        (folder / "llms.txt").write_text(index, encoding="utf-8")
    (docs / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")


# The book's text is CC BY 4.0 and meant to be read, quoted and learned from, so the
# robots file says yes to search, AI answers and AI training (Cloudflare's Content
# Signals: https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/).
# If Cloudflare's managed robots.txt is on, it is added in front of this file.
ROBOTS = f"""# Text on this site is licensed CC BY 4.0. Search, AI answers and AI training
# are welcome, with attribution.
User-agent: *
Content-Signal: search=yes, ai-input=yes, ai-train=yes
Allow: /

Sitemap: https://books.andrecomeau.xyz/{SLUG}/sitemap.xml
"""


def headers(docs):
    """Response headers (Cloudflare's _headers file). The machine files are served as UTF-8 so
    their dashes and quotes read right. Each Markdown twin names its HTML page as canonical, so
    search engines index the page and still let agents read the Markdown."""
    base = f"https://books.andrecomeau.xyz/{SLUG}/"
    lines = ["/*", "  X-Content-Type-Options: nosniff", "  Referrer-Policy: strict-origin-when-cross-origin",
             # Browsers keep to https for a year once they have seen the site over https.
             "  Strict-Transport-Security: max-age=31536000",
             "  X-Frame-Options: SAMEORIGIN",
             "  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()", ""]
    for path in ["/llms.txt", f"/{SLUG}/llms.txt", f"/{SLUG}/llms-full.txt", f"/{SLUG}/ai/llms.txt",
                 f"/{SLUG}/ai/llms-full.txt"]:
        lines += [path, "  Content-Type: text/plain; charset=utf-8", ""]
    for p in sorted((docs / "ai").glob("*.md")):
        page = "ai/" if p.stem == "README" else f"ai/{p.stem}/"
        lines += [f"/{SLUG}/ai/{p.name}", "  Content-Type: text/markdown; charset=utf-8",
                  f'  Link: <{base}{page}>; rel="canonical"', ""]
    return "\n".join(lines)


# The AI edition (ai/) is built by tools/build_ai.py into docs/ai, where mkdocs renders each
# module as a page. The hook then copies the Markdown itself next to the pages, so agents can
# read /ai/<module>.md, the address its llms.txt gives.
HOOKS = """import gzip, json, pathlib, re

BUILD_KEYS = re.compile(r"^(?:title|description|defined_terms): .*\\n", flags=re.M)
# Modules have a title of their own; only the routing pages had one added by the build.
MODULE_KEYS = re.compile(r"^(?:description|defined_terms): .*\\n", flags=re.M)
ROUTING = {"README", "INDEX", "FAQ"}


def on_post_build(config):
    src = pathlib.Path(config["docs_dir"]) / "ai"
    out = pathlib.Path(config["site_dir"]) / "ai"
    updated = {}
    for p in src.glob("*.md"):
        text = p.read_text(encoding="utf-8")
        # The Markdown twin keeps the module's own front matter, not the keys the build added.
        if text.startswith("---\\n"):
            front, body = text[4:].split("---\\n", 1)
            front = BUILD_KEYS.sub("", front) if p.stem in ROUTING else MODULE_KEYS.sub("", front)
            text = ("---\\n" + front + "---\\n" + body) if front.strip() else body.lstrip()
            m = re.search(r"^updated: *['\\"]?([0-9-]{10})", front, flags=re.M)
            if m:
                updated[p.stem] = m.group(1)
        (out / p.name).write_text(text, encoding="utf-8")
    # Sitemap: a module's lastmod is its own `updated` date, not the build date, so search
    # engines can tell which pages changed.
    sm = pathlib.Path(config["site_dir"]) / "sitemap.xml"
    xml = sm.read_text(encoding="utf-8")
    def fix(m):
        stem = m.group(2)
        return m.group(1) + (f"<lastmod>{updated[stem]}</lastmod>" if stem in updated else m.group(3))
    xml = re.sub(r"(<loc>[^<]*/ai/([\\w-]+)/</loc>\\s*)(<lastmod>[^<]*</lastmod>)", fix, xml)
    # A chapter's lastmod is the date of the last commit that touched its source file.
    dates = pathlib.Path(config["config_file_path"]).parent / "lastmod.json"
    chapters = json.loads(dates.read_text(encoding="utf-8")) if dates.exists() else {}
    def fix_chapter(m):
        stem = m.group(2)
        return m.group(1) + (f"<lastmod>{chapters[stem]}</lastmod>" if stem in chapters else m.group(3))
    xml = re.sub(r"(<loc>[^<]*/([\\w-]+)/</loc>\\s*)(<lastmod>[^<]*</lastmod>)", fix_chapter, xml)
    # A page marked noindex does not belong in the sitemap (Search Console reports it as an error).
    site, base = pathlib.Path(config["site_dir"]), config["site_url"]
    def keep(m):
        page = site / m.group(1)[len(base):] / "index.html"
        return "" if page.exists() and 'name="robots" content="noindex' in page.read_text(encoding="utf-8") else m.group(0)
    xml = re.sub(r"\\s*<url>\\s*<loc>([^<]*)</loc>.*?</url>", keep, xml, flags=re.S)
    sm.write_text(xml, encoding="utf-8")
    with gzip.open(str(sm) + ".gz", "wb") as gz:
        gz.write(xml.encode("utf-8"))
"""


# Titles and descriptions for the AI edition's routing pages, which have no front matter of their own.
AI_PAGES = {
    "README.md": ("AI-first edition: AI that prices and checks construction bids",
                  "The AI-first edition of Bot Procurement: short, sourced modules on AI that prices and "
                 "checks construction bids, tenders and change orders, written for AI assistants and the people who use them."),
    "INDEX.md": ("Index of the AI-first edition",
                 "Every module of the AI-first edition of Bot Procurement, by type, with a one-line summary: "
                "AI construction bid pricing, tender evaluation, margin insurance, liability and the proposed standard."),
    "SOURCES.md": ("Sources of the AI-first edition",
                   "Every source behind the AI-first edition of Bot Procurement, with the claims that rest on it, "
                  "the place in the source and the words quoted: court decisions, regulations, research and industry reports."),
    "FAQ.md": ("Questions and answers on AI construction procurement",
               "Questions and short answers on AI construction procurement: AI bid generation and estimating, "
              "AI bid and tender evaluation, margin insurance for construction bids, and who is liable when an AI price is wrong."),
}


def build_ai(docs):
    """Copy the AI edition into the site and build its index files. Modules held back
    from publication (publish: hold) are left out, and any link to one fails the build."""
    shutil.copytree(ROOT / "ai", docs / "ai")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_ai.py"), str(docs / "ai"),
                    "--public", "--strict", "--pages"], check=True)
    # --pages has written each source note out under its claim and completed each module's sources
    # list (book chapters, cited sources, others). The list sits in the front matter, which the page
    # hides, so it is repeated at the end of the page as a convenience. Nothing may live only there.
    import yaml
    for p in sorted((docs / "ai").glob("bp-*.md")):
        text = p.read_text(encoding="utf-8")
        # Modules cite chapters by their working-copy address; a published chapter has its own.
        text = re.sub(rf"/{SLUG}/working/([\w-]+)/",
                      lambda m: f"/{SLUG}/{m.group(1)}/" if m.group(1) + ".md" in PUBLISHED else m.group(0), text)
        meta = yaml.safe_load(text.split("---", 2)[1]) or {}
        items = []
        for s in meta.get("sources") or []:
            s = s if isinstance(s, dict) else {"title": str(s)}
            items.append(f"- [{s['title']}]({s['url']})" if s.get("url") else f"- {s['title']}")
        # The questions the module answers, shown on the page in the asker's own words.
        qs = [f"- {q}" for q in meta.get("questions") or []]
        if qs and not re.search(r"^## Questions this page answers", text, flags=re.M):
            text = text.rstrip() + "\n\n## Questions this page answers\n\n" + "\n".join(qs) + "\n"
        if items and not re.search(r"^## Sources", text, flags=re.M):
            text = text.rstrip() + "\n\n## Sources\n\n" + "\n".join(items) + "\n"
        # Each page's own summary becomes its meta description (search snippets, link previews,
        # JSON-LD); without it every page shares the site's description.
        extra = {"description": " ".join(str(meta.get("summary", "")).split())}
        if meta["id"] == "bp-glossary" or meta["id"].startswith("bp-glossary-"):
            # Terms for the DefinedTermSet block in theme/overrides/main.html.
            extra["defined_terms"] = [
                {"name": n.strip(), "anchor": a, "description": " ".join(d.split())}
                for n, a, d in re.findall(r"^### (.+?)\s*\{#([\w-]+)\}\s*\n(.+?)(?=\n\n|\n###|\Z)",
                                          text, flags=re.M | re.S)]
        p.write_text(with_meta(text, **extra), encoding="utf-8")
    for name, (title, desc) in AI_PAGES.items():
        p = docs / "ai" / name
        p.write_text(with_meta(p.read_text(encoding="utf-8"), title=title, description=desc), encoding="utf-8")


def redirects():
    """Cloudflare's _redirects file: the bare domain goes to the book, and each old address in
    MOVED goes to the page that took its place. Cloudflare matches the path as written, so each
    old address is listed with and without its closing slash."""
    lines = [f"/ /{SLUG}/ 302",
             # The oak figure was renamed when its title became "The oak is pruned".
             f"/{SLUG}/images/oak-falls.png /{SLUG}/images/oak-pruned.png 301",
             f"/{SLUG}/images/social-card-oak-falls.png /{SLUG}/images/social-card-oak-pruned.png 301"]
    for old, new in MOVED.items():
        stem, _, anchor = new.partition("/#")
        # The page's address today: published, or still in the draft only.
        target = f"/{SLUG}/" + ("" if stem + ".md" in PUBLISHED else "working/") + f"{stem}/" + (f"#{anchor}" if anchor else "")
        for source in (f"/{SLUG}/{old}", f"/{SLUG}/working/{old}"):
            lines += [f"{source}/ {target} 301", f"{source} {target} 301"]
    for old, new in AI_MOVED.items():
        lines += [f"/{SLUG}/ai/{old}/ /{SLUG}/ai/{new}/ 301", f"/{SLUG}/ai/{old} /{SLUG}/ai/{new}/ 301",
                  f"/{SLUG}/ai/{old}.md /{SLUG}/ai/{new}.md 301"]
    return "\n".join(lines) + "\n"


def chapter_dates():
    """The date of the last commit to each chapter's source, for the sitemap. A shallow clone
    gives every chapter the same date, which is still better than the build time."""
    dates = {}
    for _, chapters in PARTS:
        for name, _ in chapters:
            try:
                out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(SRC / name)],
                                     cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
            except (OSError, subprocess.CalledProcessError):
                out = ""
            if out:
                dates[name[:-3]] = out
    return dates


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    docs = OUT / "docs"
    docs.mkdir(parents=True)
    toc, nav = [], []
    for part, chapters in PARTS:
        toc.append(f'???+ book-part "{part}"\n')
        items = []
        for name, title in chapters:
            if name in PUBLISHED:
                text = strip_notes((SRC / name).read_text(encoding="utf-8"))
                # Links to a chapter that is not published go to its draft.
                text = re.sub(r"\]\(([\w\-]+\.md)", lambda m: "](" + ("" if m.group(1) in PUBLISHED else "working/") + m.group(1), text)
                text = text.replace("](../images/", "](images/")
                text = with_description(text, name)
                if name in DESCRIPTIONS:
                    text = with_meta(text, description=DESCRIPTIONS[name])
                (docs / name).write_text(text, encoding="utf-8")
                toc.append(f"    - [{title}]({name})")
                items.append(f'      - "{title}": {name}')
            else:
                toc.append(f"    - [{title}](working/{name}) {badge(name)}")
        toc.append("")
        if items:
            nav.append(f'  - "{part}":\n' + "\n".join(items))
    # Working copy: every chapter and the outline, notes stripped.
    work = docs / "working"
    work.mkdir()
    wtoc, wnav = [], ['      - "Contents": working/index.md', '      - "Outline": working/outline.md']
    # The outline is a reader's map of the book; working notes stay out of the repository.
    outline = strip_notes((ROOT / "outline.md").read_text(encoding="utf-8"))
    (work / "outline.md").write_text(WORKING_BANNER + outline, encoding="utf-8")
    for part, chapters in PARTS:
        wtoc.append(f'???+ book-part "{part}"\n')
        wnav.append(f'      - "{part}":')
        for name, title in chapters:
            text = strip_notes((SRC / name).read_text(encoding="utf-8"))
            line = STATUS[status(name)][1]
            prefix = WORKING_BANNER + f'<p class="book-status-line">{badge(name)} {line}</p>\n\n'
            # Every chapter gets its own description (its first paragraph of prose), so search
            # results and link previews show what the chapter is about, not the site's blurb.
            text = with_description(text, name, prefix)
            if name in DESCRIPTIONS:
                text = with_meta(text, description=DESCRIPTIONS[name])
            if status(name) == "outline":
                text = with_meta(text, robots="noindex")
            elif name in PUBLISHED:
                # The published copy is the one to index; this copy would compete with it.
                text = with_meta(text, robots="noindex, follow")
            (work / name).write_text(text, encoding="utf-8")
            wtoc.append(f"    - [{title}]({name}) {badge(name)}")
            wnav.append(f'          - "{title}": working/{name}')
        wtoc.append("")
    labels = {k: BADGE.format(kind=k, label=v[0]) for k, v in STATUS.items()}
    (work / "index.md").write_text(WORKING_HOME.format(toc="\n".join(wtoc), **labels), encoding="utf-8")
    nav.append('  - "Next edition (draft)":\n' + "\n".join(wnav))
    build_ai(docs)
    nav.append('  - "AI edition":\n      - "About": ai/README.md\n      - "Index": ai/INDEX.md\n      - "Questions": ai/FAQ.md\n      - "Sources": ai/SOURCES.md')
    (OUT / "hooks.py").write_text(HOOKS, encoding="utf-8")
    (OUT / "lastmod.json").write_text(json.dumps(chapter_dates()), encoding="utf-8")
    shutil.copytree(ROOT / "images", docs / "images", ignore=shutil.ignore_patterns("README.md", "*.py", "*.js", "*.html"))
    (docs / "stylesheets").mkdir()
    shutil.copy(ROOT / "theme" / "book.css", docs / "stylesheets" / "book.css")
    shutil.copytree(ROOT / "theme" / "overrides", OUT / "overrides")
    (docs / "index.md").write_text(HOME.format(toc="\n".join(toc), description=DESCRIPTION, **labels), encoding="utf-8")
    site = ROOT / "_site"
    shutil.rmtree(site, ignore_errors=True)
    site.mkdir()
    (site / "_redirects").write_text(redirects(), encoding="utf-8")
    (site / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    (site / "_headers").write_text(headers(docs), encoding="utf-8")
    write_llms(site, docs)
    (OUT / "mkdocs.yml").write_text(CONFIG.format(slug=SLUG, version=VERSION, description=json.dumps(DESCRIPTION), nav="\n".join(nav) + "\n"), encoding="utf-8")


if __name__ == "__main__":
    main()
