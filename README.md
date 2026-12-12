# Bot Procurement

A book about pricing construction tenders with AI, and what has to exist before a bidder can rely on a bot's price. Bots are starting to read tenders and price them. The book proposes a public standard for that work, a test any estimating bot can sit, and margin insurance for construction bids, so that a bidder whose bot misses is not ruined by it. The bidder is the primary user; buyers, trades, designers, software vendors, lawyers and insurers each get a chapter on what they stand to gain.

Read it at [books.andrecomeau.xyz/bot-procurement](https://books.andrecomeau.xyz/bot-procurement/). The AI-first edition, one short module per question with its sources beside each claim, is under [`/ai/`](https://books.andrecomeau.xyz/bot-procurement/ai/).

The book began in public during the Protocol Institute's [PiBoWriMo 2026](https://protocol-institute.org/events/pibowrimo-2026/), from a construction procurement case study for the Institute's Protocols for Business group.

**Why:** "I work in this industry, I saw a problem, I built a tool to understand it, and I wrote a book to think it through. The standard will be public so anyone can run it. I don't have a plan for what comes after." (Andre Comeau)

**Status:** version 0.9, December 2026: a complete draft, published before the author's own read-through of the whole book. Version 1.0 follows that read-through. Work on the book continues in public in this repository. The estimator and the Model behind it are not public yet, and a public version is expected in spring 2027.

## What is in it

- **Overview:** the proposal in brief, and the prologue, on why we need a standard.
- **Part I, the problem:** the tender and the flood of AI bids.
- **Part II, the solution:** insuring the bidder's margin.
- **Part III, why not something else:** why the hard bid survives; where bids already travel as data; bigger ideas set aside for now.
- **Part IV, what each party gains:** an opening page on how far automation can go, then buyers, bidders, trades, designers and consultants, software vendors, legal departments, insurers.
- **Part V, how we get there:** how AI fails and a remedy for each; what AI gets right; the estimator and the evaluator; three standards and how they could stick.
- **Parts VI and VII:** two centuries of tendering, and where this ends up.
- **Appendices:** Procurement Machines cards, a reading list, a glossary, a bibliography, a draft term sheet for a pilot policy, who to talk to first, one page for each stakeholder, and a worked example of insuring an AI estimator, in brief.
- **Companion:** a primer on insuring any AI product, published beside the book.

## Layout

- `manuscript/`: one Markdown file per chapter. Working notes for each chapter (brief, sources, open questions) are kept outside this repository.
  - A file's name is its page's web address: `the-buyers.md` is read at `/bot-procurement/the-buyers/`. The names carry no chapter numbers, so they stay the same when chapters move. `PARTS` in `build_site.py` holds the reading order and the chapter numbers.
  - Renaming a file moves its page. Add the old name to `MOVED` in `build_site.py`, and the site redirects the old address to the new one.
  - `prologue.md` is the author's status write-up for the Institute, placed as the prologue.
- `outline.md`: a map of the book in reading order, one paragraph per chapter.
- `ai/`: the AI-first edition, written for AI assistants and search engines: one short Markdown module per question, with its sources beside each claim. `ai/README.md` explains the format, and `ai/sources.yaml` holds the sources and the passages quoted from them.
- `tools/`: `build_ai.py` checks the modules and writes their index, FAQ and sources page; `ai_sync.py` reports which modules to revisit after the book has changed; `release_check.py` runs the checks before a release; `build_book.py` builds the whole book as one Markdown file, plain text, EPUB and PDF.
- `images/`: figures for the book, the site and the listing.
- `TONE.md`: working notes on the book's voice, with before-and-after examples.
- `CLAUDE.md`: house rules for the AI assistant that helps with drafting.

Paths in the chapter notes point to the author's own working folders, which are not part of this repository.

## Rebuilding the AI edition after the book changes

Each module names the chapters it draws on (`book:` in its front matter). After a batch of book edits has merged:

1. `python tools/ai_sync.py` lists the paragraphs that changed in each chapter and the modules that draw on them.
2. Revise those modules. To give a claim a source note, add the source and the passage to `ai/sources.yaml` and put `{{cite: <id>}}` on its own line under the paragraph that makes the claim.
3. `python tools/build_ai.py ai --strict` checks every module: links, glossary terms, quoting limits and the wording rules.
4. `python tools/ai_sync.py --mark` records that the modules are in line with the book again.

The site build (`python build_site.py`, then `mkdocs build -f _site_src/mkdocs.yml`) runs the same check and publishes the modules under `/ai/`.

## Formats and releases

One Markdown source builds the website and the whole-book files.

- `python tools/release_check.py` builds the site and checks links, the sitemap, the insurance numbers, and that no private material has crept in. It runs on every pull request.
- `python tools/build_book.py --version v1.0` writes `dist/bot-procurement-v1.0.md`, `.txt`, `.epub` and `.pdf`. The EPUB needs pandoc; the PDF also needs Playwright.
- Pushing a tag such as `v1.0` runs both, checks the EPUB with epubcheck, and drafts a GitHub release with the files attached and `RELEASE_NOTES.md` as its text.

## Licence

The text is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0); see [LICENSE](LICENSE). Cover art and typeset files are not covered by this licence and remain © Andre Comeau, all rights reserved.

Nothing in this book is legal or procurement advice.
