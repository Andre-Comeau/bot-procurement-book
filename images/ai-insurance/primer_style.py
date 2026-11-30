"""Shared look for the insurance primer's figures (2026-11-29).

The book's palette as solid colours on its paper colour, a serif title that states the finding,
a grey sans subtitle, and one meaning per colour in every figure of the primer:

  rust   = a loss, a shortfall, an estimate that came in too low
  blue   = the insurer, and what a policy pays
  green  = the insured party's own money: the premium, the margin, the normal year
  greys  = context, and the part of a loss the insured party keeps

Needs matplotlib and numpy only. Fonts: Liberation Serif and Liberation Sans (metric twins of
Times and Arial), falling back to DejaVu.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

C = dict(action='#0064ff', action_t='#e6efff', sec='#0f6e56', sec_t='#e1f5ee',
         acc='#d85a30', acc_t='#faece7', canvas='#f9f8f5', hair='#e5e7eb',
         ink='#2c2c2a', ink2='#5f5e5a', grey='#b3b1ab', grey_t='#e4e2dc')


def mix(a, b, f):
    A = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    B = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(A[i] + (B[i] - A[i]) * f) for i in range(3))


# the solid colours darkened a fifth toward the ink, as in the book's later figures
D = {k: mix(C[k], C['ink'], 0.2) for k in ('action', 'sec', 'acc', 'ink2')}
RUST, BLUE, INK, INK2, GREY, GREY_T, PAPER = D['acc'], D['action'], C['ink'], C['ink2'], C['grey'], C['grey_t'], C['canvas']
GREEN = '#0c7a5c'    # the book's green, a touch stronger: the darkened one read as grey beside the blue (colour-blind check)
RUST_T, BLUE_T, GREEN_T = '#f3cdbd', '#c9dcff', '#bfe3d6'      # tints strong enough to read on the paper colour

SERIF = ['Liberation Serif', 'DejaVu Serif']
SANS = ['Liberation Sans', 'DejaVu Sans']
plt.rcParams.update({
    'font.family': SANS, 'font.size': 11.5, 'text.color': INK,
    'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2,
    'axes.edgecolor': INK2, 'axes.linewidth': 0.9, 'axes.facecolor': PAPER,
    'figure.facecolor': PAPER, 'savefig.facecolor': PAPER,
    'svg.fonttype': 'path', 'axes.spines.top': False, 'axes.spines.right': False,
    'xtick.major.size': 4, 'ytick.major.size': 4, 'legend.frameon': False,
    'text.parse_math': False,          # a dollar sign is a dollar sign
})

LEFT = 0.62          # left margin in inches, shared by every figure
W = 8.6              # figure width in inches (1,720 px at 200 dpi)


def new_fig(height, width=W):
    return plt.figure(figsize=(width, height))


def header(fig, kicker, title, subtitle=()):
    """Kicker, title and subtitle at the top left. Returns the inches used from the top."""
    w, h = fig.get_size_inches()
    x = LEFT / w
    y = 0.42
    fig.text(x, 1 - y / h, kicker.upper(), fontsize=9.5, color=INK2, fontweight='bold', va='baseline')
    lines = title if isinstance(title, (list, tuple)) else [title]
    for ln in lines:
        y += 0.42
        fig.text(x, 1 - y / h, ln, fontsize=21, fontweight='bold', family=SERIF, color=INK, va='baseline')
    y += 0.12
    for ln in subtitle:
        y += 0.25
        fig.text(x, 1 - y / h, ln, fontsize=12, color=INK2, va='baseline')
    return y + 0.25


def footer(fig, lines):
    w, h = fig.get_size_inches()
    y = 0.22 + 0.2 * (len(lines) - 1)
    for ln in lines:
        fig.text(LEFT / w, y / h, ln, fontsize=9.5, color=INK2, style='italic', va='baseline')
        y -= 0.2


def axes_in(fig, left, top, width, height):
    """An axes placed in inches: left edge, distance of its top from the figure's top, width, height."""
    w, h = fig.get_size_inches()
    return fig.add_axes([left / w, 1 - (top + height) / h, width / w, height / h])


def money(v, dec=0):
    return f'${v:,.{dec}f}'


def save(fig, here, name):
    fig.savefig(os.path.join(here, name + '.png'), dpi=200)
    fig.savefig(os.path.join(here, name + '.svg'))
    plt.close(fig)
    print('wrote', name)
