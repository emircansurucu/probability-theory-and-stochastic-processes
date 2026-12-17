"""0.1 Taylor series — figure generator.

Produces:
  00-toolbox/0.1-taylor-series/figures/exp_taylor_partial_sums.png
  00-toolbox/0.1-taylor-series/figures/sin_taylor_animation.gif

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
print("done:", sorted(p.name for p in OUT.iterdir()))
