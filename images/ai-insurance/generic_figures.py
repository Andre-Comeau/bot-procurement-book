"""Two illustrative figures for the general-distribution digest on insuring an AI product (2026-11-29).

A deliberately simple, generic model, not the estimator and not any real product:
  - each output misses the right value by e, Normal(0, s), in % of the value at stake; s = the typical miss
  - the policy pays the part of a miss beyond the deductible d (either direction)
  - one year in 15 is a shared bad year: every output leans 6% the wrong way at once
  - the insurer adds 25% of claims for its costs, and holds capital equal to the bad year's claims less the
    expected claims, charged at 10% a year (a 15% return less about 5% earned on the money held)
Run: python3 generic_figures.py   writes anticipated-losses.png/.svg, premium-build.png/.svg, generic-model.json
(The PNGs in this folder were then reduced to 256 colours to keep the repository small.)
"""
import json, os, sys
import numpy as np
from math import erf, exp, pi, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from primer_style import *   # noqa
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
P_BAD, LEAN, LOAD, COC = 1 / 15, 6.0, 0.25, 0.10
S = np.round(np.arange(1.0, 10.01, 0.25), 2)
DEDS = [0.0, 2.5, 5.0, 10.0]
Z = np.linspace(-8, 8, 4001)
PHI = np.exp(-Z ** 2 / 2) / sqrt(2 * pi)
DZ = Z[1] - Z[0]


def excess(s, d, lean=0.0):
    """Expected payment per output, % of value: E[max(|e| - d, 0)], e ~ N(lean, s)."""
    e = lean + s * Z
    return float((np.clip(np.abs(e) - d, 0, None) * PHI).sum() * DZ)


def price(s, d):
    ordy, bad = excess(s, d), excess(s, d, LEAN)
    el_ord, el_bad = (1 - P_BAD) * ordy, P_BAD * bad
    el = el_ord + el_bad
    costs = LOAD * el
    capital = max(bad - el, 0.0)
    return dict(el_ord=el_ord, el_bad=el_bad, el=el, costs=costs, capital=capital, cap_charge=COC * capital,
                premium=el + costs + COC * capital)


def label_ends(ax, x, ys, labels, gap):
    order = np.argsort(ys)
    pos = [None] * len(ys)
    last = -1e9
    for i in order:
        pos[i] = max(ys[i], last + gap)
        last = pos[i]
    for y, p_, lab in zip(ys, pos, labels):
        ax.text(x, p_, lab, va='center', fontsize=10.5, color=INK)


def line_panel(ax, ylab, ymax, step, xlabel=True):
    ax.set_xlim(1, 10); ax.set_ylim(0, ymax)
    ax.set_xticks(range(1, 11)); ax.set_xticklabels([f'{v}%' for v in range(1, 11)])
    yt = np.arange(0, ymax + 1e-9, step)
    ax.set_yticks(yt); ax.set_yticklabels(['0'] + [f'{v:g}%' for v in yt[1:]])
    ax.grid(axis='y', color=C['hair'], lw=0.8); ax.set_axisbelow(True)
    if xlabel:
        ax.set_xlabel("The product's typical miss (the spread of its outputs)")
    ax.set_ylabel(ylab)


DCOL = {0.0: GREY, 2.5: mix(BLUE, PAPER, 0.45), 5.0: BLUE, 10.0: INK}
L, RW = 1.25, 1.75     # left margin and right label room, inches


def fig_losses():
    h = 10.0
    fig = new_fig(h)
    top = header(fig, 'Figure 1 · Spread, deductible and anticipated losses',
                 ['The wider the spread, the more the policy pays;', 'the deductible takes the small misses'],
                 ['An illustrative model, not a real product. Misses are in % of the value at stake.'])
    ax1 = fig.add_axes([L / W, 1 - (top + 3.0) / h, 1 - (L + 0.4) / W, 2.85 / h])
    x = np.linspace(-25, 25, 1001)
    d = 5.0
    for i, s in enumerate((2, 4, 8)):
        y = np.exp(-(x / s) ** 2 / 2) / (s * sqrt(2 * pi))
        ax1.plot(x, y, color=[GREY, INK2, INK][i], lw=1.8)
        ax1.fill_between(x, 0, y, where=np.abs(x) > d, color=BLUE, alpha=[0.85, 0.55, 0.3][i], lw=0)
        yl = np.exp(-0.5) / (s * sqrt(2 * pi))
        ax1.annotate(f'Typical miss {s}%', xy=(-s, yl), xytext=(-s - 6.5 - 2 * (s == 2), yl + 0.012),
                     fontsize=10.5, color=INK, ha='right', arrowprops=dict(arrowstyle='-', color=INK2, lw=0.8))
    for v in (-d, d):
        ax1.axvline(v, color=INK2, lw=1, ls=(0, (3, 2)))
    ax1.text(0, 0.268, 'Deductible: the customer keeps any miss up to 5%', ha='center', va='top', fontsize=10.5, color=INK2,
             bbox=dict(boxstyle='square,pad=0.25', fc=PAPER, ec='none'))
    ax1.text(12, 0.085, 'Blue: the part of a miss\nthe policy pays', fontsize=10.5, color=BLUE)
    ax1.set_xlim(-25, 25); ax1.set_ylim(0, 0.27); ax1.set_yticks([])
    ax1.spines['left'].set_visible(False)
    ax1.set_xticks(range(-25, 26, 5)); ax1.set_xticklabels([f'{v}%' for v in range(-25, 26, 5)])
    ax1.set_xlabel('How far one output misses the right value')

    ax2 = fig.add_axes([L / W, 1 - (top + 6.55) / h, 1 - (L + RW) / W, 2.6 / h])
    ys = []
    for dd in DEDS:
        y = [price(s, dd)['el'] for s in S]
        ax2.plot(S, y, color=DCOL[dd], lw=2.3)
        ys.append(y[-1])
    label_ends(ax2, 10.15, ys, [f'Deductible {dd:g}%' for dd in DEDS], 0.45)
    line_panel(ax2, 'Anticipated loss per output,\n% of the value at stake', 8.5, 2)
    footer(fig, ['Top: misses spread in a bell curve, and the policy pays only the part beyond the deductible.',
                 'Bottom: the anticipated loss is the average payment per output. It includes one shared bad year in 15,',
                 'when every output leans 6% the wrong way at once.',
                 'Model: generic_figures.py, 29 November 2026. Illustrative assumptions, not measured on any product.'])
    for ext in ('png', 'svg'):
        fig.savefig(os.path.join(HERE, f'anticipated-losses.{ext}'), dpi=200)
    plt.close(fig)


def fig_premium():
    h = 10.2
    fig = new_fig(h)
    top = header(fig, 'Figure 2 · From anticipated losses to a premium',
                 ['A deductible cuts the premium, but the more', 'reliable the product, the more of it is the bad year'],
                 ['The same illustrative model. Premium per output, in % of the value at stake.'])
    ax1 = fig.add_axes([L / W, 1 - (top + 2.85) / h, 1 - (L + RW) / W, 2.6 / h])
    ys = []
    for dd in DEDS:
        y = [price(s, dd)['premium'] for s in S]
        ax1.plot(S, y, color=DCOL[dd], lw=2.3)
        ys.append(y[-1])
    label_ends(ax1, 10.15, ys, [f'Deductible {dd:g}%' for dd in DEDS], 0.55)
    line_panel(ax1, 'Premium per output,\n% of the value at stake', 10.5, 2, xlabel=False)

    ax2 = fig.add_axes([L / W, 1 - (top + 6.65) / h, 1 - (L + RW) / W, 2.75 / h])
    R = [price(s, 5.0) for s in S]
    layers = [('el_ord', 'Claims in ordinary years', BLUE),
              ('el_bad', 'Claims in the\nshared bad year', RUST),
              ('costs', "The insurer's costs", GREY),
              ('cap_charge', 'Return on capital held\nfor the shared bad year', GREEN)]
    base = np.zeros(len(S)); mids = []
    for k, lab, c in layers:
        v = np.array([100 * r[k] / r['premium'] for r in R])
        ax2.fill_between(S, base, base + v, color=c, lw=0, alpha=0.92)
        ax2.plot(S, base + v, color=PAPER, lw=1.5)
        mids.append(base[4] + v[4] / 2)
        base = base + v
    for (k, lab, c), m in zip(layers, mids):
        pass
    # labels inside the bands at a spread of 2% (index 4) where every band is visible, and at the right end
    v_end = [100 * R[-1][k] / R[-1]['premium'] for k, _, _ in layers]
    ends = np.cumsum([0] + v_end[:-1]) + np.array(v_end) / 2
    pos = list(ends)
    for i in range(len(pos) - 1, 0, -1):
        pos[i - 1] = min(pos[i - 1], pos[i] - 11)
    for i in range(1, len(pos)):
        pos[i] = max(pos[i], pos[i - 1] + 11)
    for (k, lab, c), y, p_ in zip(layers, ends, pos):
        ax2.annotate(lab, xy=(10, y), xytext=(10.25, p_), va='center', fontsize=10.5, color=INK,
                     arrowprops=dict(arrowstyle='-', color=c, lw=1.4))
    ax2.set_xlim(1, 10); ax2.set_ylim(0, 100)
    ax2.set_xticks(range(1, 11)); ax2.set_xticklabels([f'{v}%' for v in range(1, 11)])
    ax2.set_yticks([0, 25, 50, 75, 100]); ax2.set_yticklabels(['0', '25%', '50%', '75%', '100%'])
    ax2.set_xlabel("The product's typical miss (the spread of its outputs)")
    ax2.set_ylabel('Share of the premium,\nwith a 5% deductible')
    footer(fig, ["Premium = anticipated claims + the insurer's costs (25% of claims) + a 10% yearly charge on capital equal to",
                 "the bad year's claims less the average (a 15% return, less about 5% earned on the money held).",
                 'A bigger deductible removes ordinary claims but not the shared bad year, so that share grows.',
                 'Model: generic_figures.py, 29 November 2026. Illustrative assumptions, not measured on any product.'])
    for ext in ('png', 'svg'):
        fig.savefig(os.path.join(HERE, f'premium-build.{ext}'), dpi=200)
    plt.close(fig)


if __name__ == '__main__':
    fig_losses(); fig_premium()
    tab = {f'{s:g}': {f'{d:g}': {k: round(v, 4) for k, v in price(s, d).items()} for d in DEDS} for s in S}
    json.dump(dict(assumptions=dict(p_bad=P_BAD, lean=LEAN, load=LOAD, cost_of_capital=COC), by_spread=tab),
              open(os.path.join(HERE, 'generic-model.json'), 'w'), indent=1)
    for s in (2, 4, 6, 8):
        for d in (0, 2.5, 5, 10):
            r = price(s, d)
            print(f"s {s}% d {d:>4}%: loss {r['el']:.3f}% (bad {r['el_bad']:.3f})  premium {r['premium']:.3f}%  cap share {r['cap_charge']/r['premium']:.0%}  x{r['premium']/r['el']:.2f}")
