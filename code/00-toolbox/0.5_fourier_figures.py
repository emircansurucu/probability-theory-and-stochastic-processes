"""0.5 Fourier transform, convolution, Dirac delta — figure generator.

Produces (in 00-toolbox/0.5-fourier-convolution-delta/figures/):
  fourier_pairs.png               0.5.1  rect <-> sinc and Gaussian <-> Gaussian at two widths
  zero_padding.png                0.5.1  zero padding interpolates; only a longer window resolves two tones
  convolution_slide.gif           0.5.2  flip-and-slide: rect * rect = triangle
  uniform_sum_to_gaussian.png     0.5.2  density of a sum of n uniforms vs the normal with the same variance
  delta_limits.png                0.5.3  narrowing unit-area pulses; staircase CDF of a die and its impulses

Run from the repository root:
  python code/00-toolbox/0.5_fourier_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

OUT = Path("00-toolbox/0.5-fourier-convolution-delta/figures")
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

# ---------------------------------------------------------------- figure 1 (0.5.1)
t = np.linspace(-3, 3, 2001)
f = np.linspace(-4, 4, 2001)
fig, axes = plt.subplots(2, 2, figsize=(11, 7), dpi=150)
ax = axes[0, 0]
for T, color in [(1.0, SERIES[0]), (0.5, SERIES[1])]:
    ax.plot(t, np.where(np.abs(t) < T / 2, 1.0, 0.0), color=color, linewidth=2,
            label=f"genişlik T = {T}")
ax.set_title("Zaman: dikdörtgen darbe", color=INK, fontsize=11, loc="left")
ax.set_xlabel("t")
ax.legend(frameon=False, fontsize=9.5)
ax = axes[0, 1]
for T, color in [(1.0, SERIES[0]), (0.5, SERIES[1])]:
    ax.plot(f, T * np.sinc(T * f), color=color, linewidth=2, label=f"T·sinc(Tf), ilk sıfır ±{1 / T:g}")
ax.axhline(0, color=INK_2, linewidth=0.8)
ax.set_title("Frekans: sinc; darbe daraldıkça spektrum genişliyor", color=INK, fontsize=11, loc="left")
ax.set_xlabel("f")
ax.legend(frameon=False, fontsize=9.5)
ax = axes[1, 0]
for s, color in [(1.0, SERIES[0]), (0.5, SERIES[1])]:
    ax.plot(t, np.exp(-np.pi * (t / s) ** 2), color=color, linewidth=2, label=f"e^(−π(t/{s:g})²)")
ax.set_title("Zaman: Gaussian", color=INK, fontsize=11, loc="left")
ax.set_xlabel("t")
ax.legend(frameon=False, fontsize=9.5)
ax = axes[1, 1]
for s, color in [(1.0, SERIES[0]), (0.5, SERIES[1])]:
    ax.plot(f, s * np.exp(-np.pi * (s * f) ** 2), color=color, linewidth=2, label=f"{s:g}·e^(−π({s:g}f)²)")
ax.set_title("Frekans: yine Gaussian; s = 1 kendi dönüşümü", color=INK, fontsize=11, loc="left")
ax.set_xlabel("f")
ax.legend(frameon=False, fontsize=9.5)
for ax in axes.flat:
    ax.grid(True, color=GRID, linewidth=0.8)
fig.tight_layout()
fig.savefig(OUT / "fourier_pairs.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 2 (0.5.1)
fs = 100.0
f1, f2 = 10.0, 10.6
fig, axes = plt.subplots(1, 3, figsize=(12, 4.2), dpi=150, sharey=True)
cases = [("1 s pencere, N = 100", 1.0, None), ("1 s pencere, 4096'ya sıfır dolgu", 1.0, 4096),
         ("4 s pencere, 4096'ya sıfır dolgu", 4.0, 4096)]
for ax, (title, Tw, nfft) in zip(axes, cases):
    n = np.arange(int(Tw * fs))
    x = np.cos(2 * np.pi * f1 * n / fs) + np.cos(2 * np.pi * f2 * n / fs)
    N = nfft or len(x)
    X = np.abs(np.fft.rfft(x, N)) / len(x)
    freqs = np.fft.rfftfreq(N, 1 / fs)
    style = dict(color=SERIES[0], linewidth=1.8)
    if nfft is None:
        ax.plot(freqs, X, "o-", markersize=4, **style)
    else:
        ax.plot(freqs, X, **style)
    for fr in (f1, f2):
        ax.axvline(fr, color=SERIES[1], linewidth=1, linestyle="dashed")
    ax.set_xlim(6, 15)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_title(title, color=INK, fontsize=10.5, loc="left")
    ax.set_xlabel("frekans (Hz)")
axes[0].set_ylabel("|X(f)| (normalize)")
fig.suptitle("10 ve 10.6 Hz: sıfır dolgu eğriyi yumuşatıyor ama ayırmıyor; ayıran daha uzun pencere",
             color=INK, fontsize=11.5, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(OUT / "zero_padding.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 3 (0.5.2): GIF
z_grid = np.linspace(-1.6, 1.6, 641)
rect = lambda x: np.where(np.abs(x) <= 0.5, 1.0, 0.0)
tri = np.maximum(1 - np.abs(z_grid), 0)
frames = []
shifts = np.linspace(-1.4, 1.4, 29)
for z in shifts:
    fig, axes = plt.subplots(2, 1, figsize=(7, 5.6), dpi=110, gridspec_kw={"height_ratios": [1, 1]})
    ax = axes[0]
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.plot(z_grid, rect(z_grid), color=SERIES[0], linewidth=2, label="f(τ)")
    ax.plot(z_grid, rect(z - z_grid), color=SERIES[1], linewidth=2, label="g(z − τ), çevrilmiş ve kaydırılmış")
    overlap = rect(z_grid) * rect(z - z_grid)
    ax.fill_between(z_grid, overlap, color=INK, alpha=0.18, linewidth=0, label="çarpım: alanı (f*g)(z)")
    ax.set_ylim(-0.05, 1.45)
    ax.set_xlim(-1.6, 1.6)
    ax.set_xlabel("τ")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left", ncol=1)
    ax.set_title(f"z = {z:+.2f}", color=INK, fontsize=11, loc="right")
    ax = axes[1]
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.plot(z_grid, tri, color=INK_2, linewidth=1, linestyle="dotted")
    mask = z_grid <= z
    ax.plot(z_grid[mask], tri[mask], color=INK, linewidth=2, label="(f*g)(z) = üçgen")
    ax.scatter([z], [max(1 - abs(z), 0)], color=INK, s=30, zorder=5)
    ax.set_ylim(-0.05, 1.2)
    ax.set_xlim(-1.6, 1.6)
    ax.set_xlabel("z")
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    fig.tight_layout()
    fig.canvas.draw()
    frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]))
    plt.close(fig)
frames[0].save(OUT / "convolution_slide.gif", save_all=True, append_images=frames[1:],
               duration=160, loop=0)

# ---------------------------------------------------------------- figure 4 (0.5.2)
dx = 0.002
x = np.arange(-3, 3 + dx / 2, dx)
u = rect(x)  # density of U(-1/2, 1/2)
fig, axes = plt.subplots(1, 4, figsize=(12.5, 3.8), dpi=150, sharey=True)
dens = u.copy()
for n, ax in enumerate(axes, start=1):
    if n > 1:
        dens = np.convolve(dens, u, mode="same") * dx
    var = n / 12
    normal = np.exp(-x**2 / (2 * var)) / np.sqrt(2 * np.pi * var)
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.plot(x, normal, color=INK, linewidth=1.5, linestyle="dashed", label="normal, aynı variance")
    ax.plot(x, dens, color=SERIES[0], linewidth=2, label="toplamın density'si")
    err = np.max(np.abs(dens - normal))
    ax.set_title(f"n = {n}: en büyük fark {err:.3f}", color=INK, fontsize=10.5, loc="left")
    ax.set_xlim(-2.2, 2.2)
    ax.set_xlabel("z")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, frameon=False, fontsize=9.5, loc="upper right", ncol=2)
fig.suptitle("n tane U(−½, ½)'nin toplamı: her convolution şekli Gaussian'a yaklaştırıyor",
             color=INK, fontsize=11.5, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.savefig(OUT / "uniform_sum_to_gaussian.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 5 (0.5.3)
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.6), dpi=150)
ax = axes[0]
ax.grid(True, color=GRID, linewidth=0.8)
tt = np.linspace(-1.2, 1.2, 2401)
for D, color in [(1.0, SERIES[0]), (0.5, SERIES[1]), (0.2, SERIES[2])]:
    ax.plot(tt, np.where(np.abs(tt) <= D / 2, 1 / D, 0.0), color=color, linewidth=2,
            label=f"S_Δ(t), Δ = {D:g}: yükseklik {1 / D:g}, alan 1")
ax.plot(tt, np.cos(tt) * 4, color=INK, linewidth=1, linestyle="dotted", label="f(t) = cos t (4 ile ölçekli)")
ax.set_ylim(-0.2, 5.6)
ax.set_xlabel("t")
ax.set_title("Alanı 1 kalan, daralan darbeler", color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")

ax = axes[1]
ax.grid(True, color=GRID, linewidth=0.8)
xs = np.arange(0, 8)
cdf = np.clip(xs / 6, 0, 1)
ax.step(np.concatenate([[-0.5], xs, [7.5]]), np.concatenate([[0], cdf, [1]]), where="post",
        color=INK, linewidth=2, label="CDF F(x): merdiven")
for k in range(1, 7):
    ax.annotate("", xy=(k, 1 / 6 + 0.06), xytext=(k, 0), arrowprops=dict(arrowstyle="-|>", color=SERIES[0], lw=2))
ax.plot([], [], color=SERIES[0], linewidth=2, label="density: (1/6)·δ(x − k) okları")
ax.set_xlim(-0.5, 7.5)
ax.set_ylim(-0.03, 1.08)
ax.set_xlabel("x (zar)")
ax.set_title("Kesikli dağılım: basamakların türevi delta'lar", color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
fig.tight_layout()
fig.savefig(OUT / "delta_limits.png")
plt.close(fig)

print("done:", sorted(p.name for p in OUT.iterdir()))
