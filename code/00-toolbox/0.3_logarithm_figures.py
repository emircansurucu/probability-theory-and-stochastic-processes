"""0.3 Logarithm and bit — figure generator.

Produces (in 00-toolbox/0.3-logarithm-and-bit/figures/):
  log_concavity_jensen.png            0.3.1  ln is concave: mean of logs < log of mean
  surprise_and_binary_entropy.png     0.3.2  log2(1/p) and binary entropy H(p)
  growth_rates.png                    0.3.3  log n ... n^n on a log scale
  ball_in_cube.png                    0.3.3  share of the cube's volume inside the inscribed ball

Run from the repository root:
  python code/00-toolbox/0.3_logarithm_figures.py
"""
from math import gamma, lgamma, log, pi
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path("00-toolbox/0.3-logarithm-and-bit/figures")
OUT.mkdir(parents=True, exist_ok=True)

SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600"]
INK = "#191919"
INK_2 = "#666666"
GRID = "#e6e6e6"

plt.rcParams.update({
    "font.size": 11,
    "axes.edgecolor": INK_2,
    "axes.labelcolor": INK,
    "xtick.color": INK_2,
    "ytick.color": INK_2,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

# ---------------------------------------------------------------- figure 1 (0.3.1)
# Concavity of ln: the chord lies below the curve.
a, b = 0.6, 1.5
fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8)
x = np.linspace(0.3, 2.0, 400)
ax.plot(x, np.log(x), color=INK, linewidth=2, label="ln x")
ax.plot([a, b], [log(a), log(b)], color=SERIES[0], linewidth=1.8, linestyle="dashed",
        label="iki noktayı birleştiren kiriş")
m = (a + b) / 2
ax.scatter([a, b], [log(a), log(b)], color=SERIES[0], s=40, zorder=5)
ax.scatter([m], [log(m)], color=INK, s=50, zorder=5)
ax.scatter([m], [(log(a) + log(b)) / 2], color=SERIES[1], s=50, zorder=5)
ax.annotate(f"ln(ortalama) = ln {m:.2f} = {log(m):.3f}", xy=(m, log(m)), xytext=(m - 0.62, 0.22),
            fontsize=9.5, color=INK, arrowprops=dict(arrowstyle="->", color=INK_2))
ax.annotate(f"ln'lerin ortalaması = {(log(a) + log(b)) / 2:.3f}", xy=(m, (log(a) + log(b)) / 2),
            xytext=(m + 0.12, -0.38), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="->", color=INK_2))
ax.set_xlabel("x")
ax.set_title("ln içbükey: ortalamanın logaritması, logaritmaların ortalamasından büyük",
             color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, loc="lower right", fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "log_concavity_jensen.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 2 (0.3.2)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), dpi=150)
ax = axes[0]
ax.grid(True, color=GRID, linewidth=0.8)
p = np.linspace(0.005, 1, 500)
ax.plot(p, np.log2(1 / p), color=INK, linewidth=2, label="log₂(1/p)")
for pv, lab in [(0.5, "yazı-tura: 1 bit"), (1 / 6, "zarda 6: 2.58 bit"), (0.01, "p = 0.01: 6.64 bit")]:
    ax.scatter([pv], [np.log2(1 / pv)], color=SERIES[0], s=45, zorder=5)
    ax.annotate(lab, xy=(pv, np.log2(1 / pv)), xytext=(10, 4), textcoords="offset points",
                fontsize=9.5, color=INK)
ax.set_xlabel("olayın olasılığı p")
ax.set_ylabel("bit")
ax.set_title("Nadir olay çok bilgi taşıyor", color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9.5)

ax = axes[1]
ax.grid(True, color=GRID, linewidth=0.8)
p = np.linspace(0.001, 0.999, 500)
H = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
ax.plot(p, H, color=INK, linewidth=2, label="H(p) = p log₂(1/p) + (1−p) log₂(1/(1−p))")
for pv in (0.5, 0.9):
    hv = -(pv * np.log2(pv) + (1 - pv) * np.log2(1 - pv))
    ax.scatter([pv], [hv], color=SERIES[1], s=45, zorder=5)
    ax.annotate(f"p = {pv}: {hv:.3f} bit", xy=(pv, hv), xytext=(-62 if pv > 0.6 else -30, -22),
                textcoords="offset points", fontsize=9.5, color=INK)
ax.set_ylim(0, 1.25)
ax.set_xlabel("tura olasılığı p")
ax.set_ylabel("bit / atış")
ax.set_title("Ortalama bilgi en çok hilesiz parada", color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9, loc="upper center")
fig.tight_layout()
fig.savefig(OUT / "surprise_and_binary_entropy.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 3 (0.3.3)
n = np.arange(1, 31)
log10 = np.log(10)
curves = [
    ("ln n", np.log10(np.maximum(np.log(n), 1e-9)), "#9a9a9a"),
    ("n", np.log10(n), "#7a7a7a"),
    ("n ln n", np.log10(np.maximum(n * np.log(n), 1e-9)), "#555555"),
    ("n²", np.log10(n**2.0), INK),
    ("eⁿ", n / log10, SERIES[0]),
    ("n!", np.array([lgamma(k + 1) for k in n]) / log10, SERIES[1]),
    ("nⁿ", n * np.log10(n), SERIES[2]),
]
fig, ax = plt.subplots(figsize=(9, 5.4), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8)
for name, y, color in curves:
    start = 1 if name in ("ln n", "n ln n") else 0  # ln 1 = 0 has no logarithm
    ax.plot(n[start:], y[start:], color=color, linewidth=2)
    # the four slow curves end close together: spread their labels by hand
    label_y = {"n²": 4.2, "n ln n": 2.6, "n": 1.0, "ln n": -0.6}.get(name, y[-1])
    ax.annotate(name, xy=(n[-1], y[-1]), xytext=(n[-1] + 0.5, label_y), va="center",
                fontsize=10, color=INK)
ax.set_xlim(1, 33)
ax.set_ylim(-1.2, 45)
ax.set_xlabel("n")
ax.set_ylabel("log₁₀ (değer)  —  basamak sayısı")
ax.set_title("Polinomlar yerde sürünüyor; eⁿ, n! ve nⁿ basamak sayısını doğrusal ya da daha hızlı artırıyor",
             color=INK, fontsize=10.5, loc="left")
fig.tight_layout()
fig.savefig(OUT / "growth_rates.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 4 (0.3.3)
d = np.arange(1, 21)
frac = np.array([pi ** (k / 2) / gamma(k / 2 + 1) / 2**k for k in d])
fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8, which="both")
ax.semilogy(d, frac, "o-", color=SERIES[0], linewidth=2, markersize=6,
            markeredgecolor="white", markeredgewidth=1.2)
for k in (3, 10, 20):
    ax.annotate(f"d = {k}: {frac[k - 1]:.3g}", xy=(k, frac[k - 1]), xytext=(8, 6),
                textcoords="offset points", fontsize=9.5, color=INK)
ax.set_xlabel("boyut d")
ax.set_ylabel("küpün hacminin topun içindeki payı")
ax.set_xticks([1, 5, 10, 15, 20])
ax.set_title("Yüksek boyutta küpün hacmi köşelere kaçıyor: d = 20'de içteki top hacmin 10⁻⁸'i",
             color=INK, fontsize=10.5, loc="left")
fig.tight_layout()
fig.savefig(OUT / "ball_in_cube.png")
plt.close(fig)

print("done:", sorted(p.name for p in OUT.iterdir()))
