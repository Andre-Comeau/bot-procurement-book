# Figures for the AI insurance appendices

Figures for [Appendix F, AI Insurance - Overview](../../manuscript/app-f-ai-insurance-overview.md) and
[Appendix G, AI Insurance - Full Primer](../../manuscript/app-g-ai-insurance-full-primer.md), made 29 November 2026.
The PNGs are reduced to 256 colours to keep the repository small.

- `anticipated-losses.png` and `premium-build.png` (Appendix F) are drawn by `generic_figures.py`, with the look in
  `primer_style.py`. They come from a simple illustrative model, not from any product: misses follow a bell curve,
  one shared bad year in 15 moves every output 6% the same way, the insurer's costs are 25% of claims, and it charges
  10% a year on capital equal to the bad year's claims less the average.
- The other 26 figures (Appendix G) are drawn from the project's pricing model and test record. That code is kept in
  the project's working files and is not in this repository. Each figure's alt text, in the appendix, says what it shows.
