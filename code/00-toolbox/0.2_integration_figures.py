"""0.2 Integration tools — figure generator.

Produces (in 00-toolbox/0.2-integration-tools/figures/):
  inverse_transform_exponential.png   0.2.1  u -> y = -ln(u): stretched strips, histogram vs density
  gaussian_polar_rings.png            0.2.2  1D bell area sqrt(pi); 2D bell sliced into rings
  gamma_function.png                  0.2.3  Gamma(x) with factorial points and poles
  stirling_error.png                  0.2.3  relative error of Stirling's formula vs 1/(12n)

Run from the repository root:
  python code/00-toolbox/0.2_integration_figures.py
"""
from math import factorial, gamma, lgamma, log, pi, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Wedge

OUT = Path("00-toolbox/0.2-integration-tools/figures")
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

# ---------------------------------------------------------------- figure 1 (0.2.1)
# Inverse transform: Y = -ln(U). Equal-width u strips become unequal y intervals.
rng = np.random.default_rng(0)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), dpi=150)

ax = axes[0]
ax.grid(True, color=GRID, linewidth=0.8)
u = np.linspace(0.005, 1, 400)
ax.plot(u, -np.log(u), color=INK, linewidth=2, label="y = −ln u")
edges = np.linspace(0, 1, 6)  # five strips of width 0.2
for i in range(5):
    lo, hi = edges[i], edges[i + 1]
    y_lo, y_hi = abs(-log(hi)), (-log(lo) if lo > 0 else 4.6)
    color = SERIES[i % 2]
    ax.axvspan(lo, hi, ymin=0, ymax=0.04, color=color, alpha=0.9)
    ax.fill_betweenx([y_lo, y_hi], 0, 0.035, color=color, alpha=0.9)
    label = f"[{y_lo:.2f}, {y_hi:.2f}]" if lo > 0 else f"[{y_lo:.2f}, ∞)"
    ax.annotate(label, xy=(0.045, (y_lo + min(y_hi, 4.6)) / 2), fontsize=8.5,
                color=INK_2, va="center")
ax.set_xlim(0, 1.02)
ax.set_ylim(0, 4.6)
ax.set_xlabel("u (uniform)")
ax.set_ylabel("y")
ax.set_title("Eşit genişlikte u şeritleri, eşit olmayan y aralıklarına gider",
             color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, loc="upper right", fontsize=9.5)

ax = axes[1]
ax.grid(True, color=GRID, linewidth=0.8)
U = rng.random(100_000)
Y = -np.log(U)
ax.hist(Y, bins=np.arange(0, 6.01, 0.2), density=True, color=SERIES[0],
        edgecolor="white", linewidth=0.8, label="Y = −ln U histogramı (100 000 örnek)")
yy = np.linspace(0, 6, 300)
ax.plot(yy, np.exp(-yy), color=INK, linewidth=2, label="exponential density e^(−y)")
ax.set_xlabel("y")
ax.set_ylabel("yoğunluk")
ax.set_title("Sonuç: Y'nin dağılımı exponential", color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "inverse_transform_exponential.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 2 (0.2.2)
# Gaussian integral: 1D area, and the 2D bell sliced into thin rings.
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), dpi=150,
                         gridspec_kw={"width_ratios": [1.25, 1]})
ax = axes[0]
ax.grid(True, color=GRID, linewidth=0.8)
x = np.linspace(-3.2, 3.2, 500)
ax.fill_between(x, np.exp(-x**2), color=SERIES[0], alpha=0.25, linewidth=0)
ax.plot(x, np.exp(-x**2), color=INK, linewidth=2, label="e^(−x²)")
ax.text(0, 0.18, "alan = √π ≈ 1.7725", ha="center", color=INK, fontsize=10.5)
ax.set_xlabel("x")
ax.set_ylim(0, 1.1)
ax.set_title("Tek boyutta: antiderivative yok, alan yine de √π",
             color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9.5)

ax = axes[1]
g = np.linspace(-2.6, 2.6, 400)
X, Yg = np.meshgrid(g, g)
ax.imshow(np.exp(-(X**2 + Yg**2)), extent=(-2.6, 2.6, -2.6, 2.6), origin="lower",
          cmap="Greys", vmin=0, vmax=1.4)
r, dr = 1.0, 0.18
ax.add_patch(Wedge((0, 0), r + dr, 0, 360, width=dr, facecolor=SERIES[1],
                   edgecolor="none", alpha=0.9))
for rr in (0.5, 1.5, 2.0):
    ax.add_patch(Circle((0, 0), rr, fill=False, edgecolor=INK_2, linewidth=0.6,
                        linestyle="dotted"))
ax.annotate("r yarıçaplı, dr kalınlıklı halka\nalan ≈ 2πr·dr, yükseklik e^(−r²)",
            xy=(0.82, 0.82), xytext=(0.6, 2.05), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="->", color=INK_2))
ax.set_xlim(-2.6, 2.6)
ax.set_ylim(-2.6, 2.6)
ax.set_aspect("equal")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("İki boyutta: halkalara bölünce hesap kolaylaşıyor",
             color=INK, fontsize=11, loc="left")
fig.tight_layout()
fig.savefig(OUT / "gaussian_polar_rings.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 3 (0.2.3)
# Gamma function: smooth curve through the factorial points, poles at 0, -1, -2, ...
fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8)
segments = [(-3.0 + 1e-3, -2.0 - 1e-3), (-2.0 + 1e-3, -1.0 - 1e-3),
            (-1.0 + 1e-3, -1e-3), (1e-3, 5.0)]
for k, (a, b) in enumerate(segments):
    xs = np.linspace(a, b, 800)
    ys = np.array([gamma(v) for v in xs])
    ax.plot(xs, np.where(np.abs(ys) < 30, ys, np.nan), color=INK, linewidth=2,
            label="Γ(x)" if k == 3 else None)
for p in (0, -1, -2, -3):
    ax.axvline(p, color=INK_2, linewidth=0.8, linestyle="dashed")
ns = np.arange(1, 6)
ax.scatter(ns, [factorial(n - 1) for n in ns], s=60, color=SERIES[0], zorder=5,
           edgecolor="white", linewidth=1.5, label="Γ(n) = (n − 1)!")
ax.scatter([0.5, 1.5], [sqrt(pi), sqrt(pi) / 2], s=60, color=SERIES[1], zorder=5,
           edgecolor="white", linewidth=1.5, label="Γ(1/2) = √π,  Γ(3/2) = √π/2")
for n in ns:
    ax.annotate(f"{factorial(n - 1)}", xy=(n, factorial(n - 1)), xytext=(9, -4),
                textcoords="offset points", fontsize=9, color=INK_2, va="top")
ax.set_ylim(-6, 26)
ax.set_xlim(-3, 5.4)
ax.set_xlabel("x")
ax.set_title("Γ(x) faktöriyel noktalarından geçiyor; 0, −1, −2, ... noktalarında sonsuza gidiyor",
             color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.43, 0.97), fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "gamma_function.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 4 (0.2.3)
# Stirling: relative error vs n, compared with the first correction term 1/(12n).
n = np.unique(np.round(np.logspace(0, 3, 40)).astype(int))
stirling_log = 0.5 * np.log(2 * pi * n) + n * np.log(n) - n
exact_log = np.array([lgamma(k + 1) for k in n])
rel_err = 1 - np.exp(stirling_log - exact_log)
fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8, which="both")
ax.loglog(n, rel_err, "o", color=SERIES[0], markersize=5, label="göreli hata: 1 − Stirling / n!")
ax.loglog(n, 1 / (12 * n), color=INK, linewidth=1.5, linestyle="dashed", label="1 / (12n)")
ax.set_xlabel("n")
ax.set_title("Stirling'in göreli hatası 1/(12n) gibi küçülüyor: n = 10'da %0.83, n = 100'de %0.083",
             color=INK, fontsize=10.5, loc="left")
ax.legend(frameon=False, fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "stirling_error.png")
plt.close(fig)

print("done:", sorted(p.name for p in OUT.iterdir()))
