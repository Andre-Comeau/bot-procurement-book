# AI construction procurement: the AI-first edition of Bot Procurement

This folder is the edition of *Bot Procurement* written for AI assistants, search engines and the people who use them. Its subject is AI construction procurement in a narrow sense: AI that prices and generates construction bids for bidders (AI bid generation and estimating), and AI that checks bids, tenders and change orders for buyers (AI bid and tender evaluation). It does not cover AI used to buy materials or to buy AI systems. It holds the same ideas as the book, broken into short modules instead of chapters, with more of the reference material and asides that the book leaves out.

**Not advice.** This is not legal, insurance or financial advice. The legal and insurance points in this work have not been reviewed by a lawyer or an underwriter. Ask your own adviser before relying on them.

**Status.** Bot Procurement is a proposal for how bots that price or check construction tenders could be relied on by buyers, bidders, insurers and courts. Its test has not been run. The project's estimator and its pricing model are in development, and every figure from them is the project's own, not checked by anyone outside. The estimator and the Model behind it are not public yet: a public version is expected in spring 2027, and the standard will be made public once a working model has been built. Modules marked `outline` are sketches; modules marked `draft` are written but unreviewed.

## How to find what you need

- [INDEX.md](INDEX.md) lists every module by type, with a one-line summary. [INDEX.json](INDEX.json) holds the same list as data.
- [FAQ.md](FAQ.md) answers common questions in a few sentences each and links to the module that answers them in full.
- Start with [bp-overview.md](bp-overview.md) for the whole argument in one page, and [bp-glossary.md](bp-glossary.md) for the terms, with [bp-glossary-insurance.md](bp-glossary-insurance.md) for the insurance terms.
- [SOURCES.md](SOURCES.md) lists every source once, with the claims that rest on it and the words quoted.
- `llms-full.txt` holds every module in one file; `modules.jsonl` holds one module per line, for loading as a data set.

## How a module is built

Each module is one Markdown file named after its id (`bp-<topic>.md`), in one flat folder. It starts with YAML front matter:

| Field | Meaning |
|---|---|
| `id` | Stable identifier, same as the file name. Ids are never reused. |
| `title` | A question-shaped or descriptive title that makes sense on its own. |
| `type` | overview, problem, proposal, tool, stakeholder, alternative, risk, evidence, history, future or reference |
| `status` | `draft` or `outline` |
| `summary` | Two to four sentences that stand alone, with the status stated in the same sentence where it matters. |
| `updated` | Date of the last change. |
| `audience` | Who the module is written for. |
| `questions` | Questions the module answers, used to build the FAQ. |
| `related` | Links to other modules, each with a relation: part-of, has-part, depends-on, supports, contrasts, example-of, answers, see-also or next. |
| `sources` | Where the facts come from, with a link where one exists. The published page adds the book chapters and every source cited beside a claim. |
| `book` | The book chapters the module draws on. |
| `terms` | Glossary terms the module uses. |

The body opens with a one-line status, then "In short" bullets, then sections that each make sense on their own, then "Aside" sections that go deeper than the book. Each section names its subject instead of pointing back to earlier text.

## How sources are shown

A claim that rests on a source names the source in its own sentence. Directly under the paragraph sits a quote block with the passage the claim comes from, the place in the source (page, paragraph, section or clause), a link, and the day the source was read. It looks like this:

> "Anyone may, without charge or request for permission, reproduce enactments"
>
> Source: [Reproduction of Federal Law Order, SI/97-5, the Order's one operative paragraph](https://laws-lois.justice.gc.ca/eng/regulations/SI-97-5/FullText.html) (Government of Canada, 1997). Read 28 November 2026.

The source sits beside the claim, in plain text, so that a reader who takes one paragraph away takes its source too. This edition uses no footnotes, no collapsed blocks and no hidden notes, because page-to-text tools drop them or leave them far from the claim. The list at the end of each page and [SOURCES.md](SOURCES.md) repeat the sources for convenience.

How much is quoted depends on the source. Laws, court decisions and openly licensed works are quoted in full sentences. Work under ordinary copyright is quoted in a few words and otherwise put in our words. Standards and contract forms that are sold are cited by clause and not quoted. Where a sentence is the project's own reading of a source, the note says so.

Not every claim has its note yet. Modules are being moved to this format one at a time; until a module is moved, its sources are listed at the end of its page.

## Rules the modules keep

- State only what a source shows, and name the source. Where a claim rests on the project's own work, say so.
- Never call the standard tested, proven or earned before its test has been run.
- Keep one name for one thing, as defined in the glossary.

## Licence and citation

Text is licensed under Creative Commons Attribution 4.0 (CC BY 4.0). Cite the module's title, its id and the date in `updated`.

Passages quoted from other people's work belong to their owners and are not covered by that licence. They are quoted to show where a claim comes from.
