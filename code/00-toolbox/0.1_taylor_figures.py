"""0.1 Taylor series — figure generator.

Produces (in 00-toolbox/0.1-taylor-series/figures/):
  exp_taylor_partial_sums.png        0.1.1  partial sums of e^x
  sin_taylor_animation.gif           0.1.1  Taylor polynomials of sin x, degrees 1-19
  binomial_to_poisson.png            0.1.2  Bin(10, 0.3), Bin(50, 0.06) vs Poisson(3)
  finite_difference_error.png        0.1.3  forward O(h) vs central O(h^2) difference error
  two_variable_taylor_contours.png   0.1.4  e^x cos y vs its second-order Taylor polynomial
  quadratic_variation.png            0.1.5  sum of squared increments: Wiener path vs smooth path

Run from the repository root:
  python code/00-toolbox/0.1_taylor_figures.py
"""
from math import factorial
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

OUT = Path("00-toolbox/0.1-taylor-series/figures")
OUT.mkdir(parents=True, exist_ok=True)

# Validated categorical slots (light surface) + text inks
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


def taylor_exp(x, n):
    """Degree-n Maclaurin polynomial of e^x."""
    return sum(x**k / factorial(k) for k in range(n + 1))


def taylor_sin(x, n):
    """Maclaurin polynomial of sin x containing all terms up to degree n."""
    total = np.zeros_like(x)
    for k in range(0, n + 1):
        if k % 2 == 1:
            sign = (-1) ** ((k - 1) // 2)
            total = total + sign * x**k / factorial(k)
    return total


# ---------------------------------------------------------------- figure 1
x = np.linspace(-2, 2, 400)
fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8)
ax.plot(x, np.exp(x), color=INK, linewidth=2.5, label=r"$e^x$ (gerçek)")
labels = [
    r"$T_0 = 1$",
    r"$T_1 = 1 + x$",
    r"$T_2 = 1 + x + x^2/2!$",
    r"$T_3 = 1 + x + x^2/2! + x^3/3!$",
]
for n in range(4):
    ax.plot(x, taylor_exp(x, n), color=SERIES[n], linewidth=2, label=labels[n])
ax.axvline(0, color=INK_2, linewidth=0.8, linestyle=":")
ax.annotate("yaklaşım noktası a = 0", xy=(0, 6.2), xytext=(0.08, 6.2),
            color=INK_2, fontsize=10, va="center")
ax.set_xlim(-2, 2)
ax.set_ylim(-1.5, 7)
ax.set_xlabel("x")
ax.set_ylabel("değer")
ax.set_title(r"$e^x$ ve Maclaurin polynomial'ları: terim ekledikçe yaklaşım genişler",
             color=INK, fontsize=12, loc="left")
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(OUT / "exp_taylor_partial_sums.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 2 (GIF)
x = np.linspace(-2 * np.pi, 2 * np.pi, 600)
frames = []
for n in range(1, 20, 2):
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=100)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.plot(x, np.sin(x), color=INK, linewidth=2.5, label=r"$\sin x$")
    ax.plot(x, taylor_sin(x, n), color=SERIES[0], linewidth=2,
            label=f"derece {n} polynomial")
    ax.set_xlim(-2 * np.pi, 2 * np.pi)
    ax.set_ylim(-2.5, 2.5)
    ax.set_xticks(np.arange(-2, 3) * np.pi)
    ax.set_xticklabels([r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$"])
    ax.set_title(f"sin x'in Maclaurin yaklaşımı — derece {n}",
                 color=INK, fontsize=12, loc="left")
    ax.legend(frameon=False, loc="lower left")
    fig.tight_layout()
    fig.canvas.draw()
    frame = Image.frombuffer("RGBA", fig.canvas.get_width_height(),
                             fig.canvas.buffer_rgba()).convert("RGB")
    frames.append(frame.quantize(colors=64))
    plt.close(fig)

frames[0].save(OUT / "sin_taylor_animation.gif", save_all=True,
               append_images=frames[1:], duration=900, loop=0)

# ---------------------------------------------------------------- figure 3 (0.1.2)
# Binomial(n, 3/n) approaches Poisson(3) as n grows
from scipy.stats import binom, poisson

k = np.arange(0, 11)
fig, ax = plt.subplots(figsize=(8, 4.8), dpi=150)
ax.grid(True, axis="y", color=GRID, linewidth=0.8)
width = 0.38
ax.bar(k - width / 2, binom.pmf(k, 10, 0.3), width=width, color=SERIES[0],
       label="Binomial(n = 10, p = 0.3)")
ax.bar(k + width / 2, binom.pmf(k, 50, 0.06), width=width, color=SERIES[1],
       label="Binomial(n = 50, p = 0.06)")
ax.plot(k, poisson.pmf(k, 3), "o", color=INK, markersize=7,
        label="Poisson(a = 3)")
ax.set_xticks(k)
ax.set_xlabel("k (olay sayısı)")
ax.set_ylabel("P(X = k)")
ax.set_title("np = 3 sabitken n büyüdükçe binomial, Poisson'a yaklaşıyor",
             color=INK, fontsize=12, loc="left")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(OUT / "binomial_to_poisson.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 4 (0.1.3)
# Error of forward and central differences for d/dx e^x at x = 1
hs = 10.0 ** -np.arange(1, 14, 0.25)
fwd = np.abs((np.exp(1 + hs) - np.exp(1)) / hs - np.e)
cen = np.abs((np.exp(1 + hs) - np.exp(1 - hs)) / (2 * hs) - np.e)
fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
ax.grid(True, which="major", color=GRID, linewidth=0.8)
ax.loglog(hs, fwd, color=SERIES[0], linewidth=2, label="forward difference (hata ~ h)")
ax.loglog(hs, cen, color=SERIES[1], linewidth=2, label="central difference (hata ~ h²)")
ax.invert_xaxis()
ax.set_xlabel("adım boyu h (sağa doğru küçülüyor)")
ax.set_ylabel("|yaklaşık türev − gerçek türev|")
ax.set_title("h küçüldükçe hata önce düşüyor, sonra yuvarlama hatası yüzünden yükseliyor",
             color=INK, fontsize=11.5, loc="left")
ax.annotate("Taylor hatası baskın", xy=(6e-2, 2e-7), color=INK_2, fontsize=10)
ax.annotate("yuvarlama hatası baskın", xy=(2e-8, 3e-2), color=INK_2, fontsize=10)
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
fig.savefig(OUT / "finite_difference_error.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 5 (0.1.4)
# Contours of f(x, y) = e^x cos y and its second-order Taylor approximation at (0, 0)
xs = np.linspace(-1.2, 1.2, 300)
X, Y = np.meshgrid(xs, xs)
F = np.exp(X) * np.cos(Y)
Q = 1 + X + (X**2 - Y**2) / 2
levels = [0.4, 0.7, 1.0, 1.3, 1.6, 2.0]
fig, ax = plt.subplots(figsize=(6.5, 7), dpi=150)
c1 = ax.contour(X, Y, F, levels=levels, colors=INK, linewidths=2)
c2 = ax.contour(X, Y, Q, levels=levels, colors=SERIES[0], linewidths=1.8,
                linestyles="dashed")
ax.clabel(c1, fmt="%.1f", fontsize=9, colors=INK)
ax.plot(0, 0, "o", color=SERIES[1], markersize=8)
ax.annotate("yaklaşım noktası (0, 0)", xy=(-0.75, 0.06), color=INK_2, fontsize=10)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_aspect("equal")
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], color=INK, linewidth=2, label="f(x, y) = eˣ cos y"),
                   Line2D([], [], color=SERIES[0], linewidth=1.8, linestyle="dashed",
                          label="ikinci derece Taylor: 1 + x + (x² − y²)/2")],
          frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=1, fontsize=9.5)
ax.set_title("Eş yükselti eğrileri merkezde örtüşüyor, uzaklaştıkça ayrılıyor",
             color=INK, fontsize=11.5, loc="left")
fig.tight_layout()
fig.savefig(OUT / "two_variable_taylor_contours.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 6 (0.1.5)
# Quadratic variation: sum of squared increments of a Wiener path vs a smooth path
rng = np.random.default_rng(7)
N = 2000
T = 1.0
dt = T / N
t = np.linspace(0, T, N + 1)
dW = rng.normal(0, np.sqrt(dt), N)
W = np.concatenate([[0], np.cumsum(dW)])
smooth = 0.5 * np.sin(2 * np.pi * t)
qv_w = np.concatenate([[0], np.cumsum(dW**2)])
qv_s = np.concatenate([[0], np.cumsum(np.diff(smooth) ** 2)])

fig, axes = plt.subplots(1, 2, figsize=(11, 4.6), dpi=150)
ax = axes[0]
ax.grid(True, color=GRID, linewidth=0.8)
ax.plot(t, W, color=SERIES[0], linewidth=1.2, label="Wiener path W(t)")
ax.plot(t, smooth, color=SERIES[1], linewidth=2, label="pürüzsüz path 0.5·sin(2πt)")
ax.set_xlabel("t")
ax.set_title("İki path", color=INK, fontsize=11.5, loc="left")
ax.legend(frameon=False, fontsize=9.5)
ax = axes[1]
ax.grid(True, color=GRID, linewidth=0.8)
ax.plot(t, t, color=INK, linewidth=1.5, linestyle="dashed", label="t")
ax.plot(t, qv_w, color=SERIES[0], linewidth=2, label="Σ (ΔW)²  (Wiener)")
ax.plot(t, qv_s, color=SERIES[1], linewidth=2, label="Σ (Δx)²  (pürüzsüz)")
ax.set_xlabel("t")
ax.set_title("Kare adımların toplamı: Wiener'de ≈ t, pürüzsüzde ≈ 0",
             color=INK, fontsize=11.5, loc="left")
ax.legend(frameon=False, fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "quadratic_variation.png")
plt.close(fig)

print("done:", sorted(p.name for p in OUT.iterdir()))
