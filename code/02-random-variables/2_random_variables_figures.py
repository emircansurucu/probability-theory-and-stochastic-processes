"""Modül 2 — Random variables — figure generator.

Produces (figures go into the matching başlık folder):
  2.1-random-variable-as-function/figures/two_dice_sum.png        2.1.1
  2.2-cdf-pmf-pdf/figures/cdf_discrete_continuous.png              2.2.1
  2.2-cdf-pmf-pdf/figures/density_above_one.png                    2.2.3
  2.2-cdf-pmf-pdf/figures/lidar_mixed_cdf.png                      2.2.4
  2.3-function-of-a-random-variable/figures/square_of_gaussian.png 2.3.2
  2.3-function-of-a-random-variable/figures/flow_bimodal.png       2.3.3
  2.4-expectation-and-moments/figures/skewed_mean_median_mode.png  2.4.3
  2.4-expectation-and-moments/figures/kurtosis_tails.png           2.4.3
  2.4-expectation-and-moments/figures/cauchy_running_mean.png      2.4.4
  2.5-inequalities/figures/markov_chebyshev_bounds.png             2.5.2
  2.5-inequalities/figures/jensen_concave_log.png                  2.5.3
  2.6-mgf-and-characteristic-function/figures/mgf_slopes.png       2.6.1
  2.6-mgf-and-characteristic-function/figures/cf_uniform_sums.png  2.6.3

Run from the repository root:
  python code/02-random-variables/2_random_variables_figures.py
"""
from math import gamma, pi, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path("02-random-variables")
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
rng = np.random.default_rng(0)


def out(folder, name):
    d = ROOT / folder / "figures"
    d.mkdir(parents=True, exist_ok=True)
    return d / name


def style(ax, title):
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_title(title, color=INK, fontsize=11, loc="left")


# ---------------------------------------------------------------- 2.1.1
s = np.arange(2, 13)
pmf = (6 - np.abs(s - 7)) / 36
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
ax.bar(s, pmf, width=0.8, color=SERIES[0], edgecolor="white", linewidth=2)
for x, p in zip(s, pmf):
    ax.text(x, p + 0.004, f"{int(round(p * 36))}/36", ha="center", fontsize=9, color=INK)
ax.set_xticks(s)
ax.set_xlabel("X = iki zarın toplamı")
ax.set_ylabel("P(X = x)")
style(ax, "36 eşit olası sonuç, 11 değere toplanıyor: 7 en olası (6/36)")
fig.tight_layout()
fig.savefig(out("2.1-random-variable-as-function", "two_dice_sum.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.2.1
fig, axes = plt.subplots(1, 2, figsize=(11, 4), dpi=150)
ax = axes[0]
xs = np.arange(1, 7)
F = xs / 6
ax.hlines(0, -0.5, 1, color=INK, linewidth=2)
for i, x in enumerate(xs):
    right = xs[i + 1] if i < 5 else 7.5
    ax.hlines(F[i], x, right, color=INK, linewidth=2)
    ax.plot(x, F[i], "o", color=INK, markersize=6)
    ax.plot(x, F[i] - 1 / 6, "o", color="white", markeredgecolor=INK, markersize=6)
ax.set_xlim(-0.5, 7.5)
ax.set_xlabel("x")
ax.set_ylabel("F(x) = P(X ≤ x)")
style(ax, "Zar: CDF basamaklı, her sıçrama 1/6 = PMF")
ax = axes[1]
x = np.linspace(-0.5, 4, 400)
lam = 1.0
Fc = np.where(x < 0, 0, 1 - np.exp(-lam * x))
fc = np.where(x < 0, 0, lam * np.exp(-lam * x))
ax.plot(x, Fc, color=INK, linewidth=2, label="CDF F(x) = 1 − e^(−x)")
ax.plot(x, fc, color=SERIES[0], linewidth=2, label="PDF f(x) = e^(−x)")
ax.fill_between(x, 0, fc, where=(x >= 0.5) & (x <= 1.5), color=SERIES[0], alpha=0.25)
ax.text(1.55, 0.42, "alan = F(1.5) − F(0.5)\n= 0.383", color=INK, fontsize=9)
ax.set_xlabel("x")
ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(1, 0.12))
style(ax, "Exponential: CDF sürekli, PDF onun eğimi")
fig.tight_layout()
fig.savefig(out("2.2-cdf-pmf-pdf", "cdf_discrete_continuous.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.2.3
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
x = np.linspace(-0.3, 1.3, 800)
for w, c in zip((1.0, 0.5, 0.1), (INK, SERIES[0], SERIES[1])):
    y = np.where((x >= 0) & (x <= w), 1 / w, 0)
    ax.plot(x, y, color=c, linewidth=2, label=f"Uniform[0, {w}]: yükseklik {1 / w:g}")
ax.set_xlabel("x (saniye)")
ax.set_ylabel("f(x)")
ax.legend(frameon=False)
style(ax, "Density bir olasılık değil: alan hep 1, yükseklik 10'a çıkabiliyor")
fig.tight_layout()
fig.savefig(out("2.2-cdf-pmf-pdf", "density_above_one.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.2.4
RMAX, MEAN = 120.0, 60.0
fig, axes = plt.subplots(1, 2, figsize=(11, 4), dpi=150)
r = np.linspace(0, RMAX, 400)
Fr = 1 - np.exp(-r / MEAN)
ax = axes[0]
ax.plot(r, Fr, color=INK, linewidth=2)
ax.hlines(1, RMAX, 140, color=INK, linewidth=2)
ax.plot(RMAX, 1, "o", color=INK)
ax.plot(RMAX, Fr[-1], "o", color="white", markeredgecolor=INK)
ax.annotate("", xy=(RMAX + 3, 1), xytext=(RMAX + 3, Fr[-1]),
            arrowprops=dict(arrowstyle="<->", color=SERIES[1]))
ax.text(RMAX - 38, 0.92, f"sıçrama = e^(−2)\n= {np.exp(-2):.3f}", color=SERIES[1], fontsize=9)
ax.set_xlabel("raporlanan menzil (m)")
ax.set_ylabel("F(x)")
ax.set_xlim(0, 140)
style(ax, "Mixed CDF: 0–120 m sürekli, 120 m'de bir sıçrama")
ax = axes[1]
samples = np.minimum(rng.exponential(MEAN, 200_000), RMAX)
ax.hist(samples[samples < RMAX], bins=60, range=(0, RMAX), density=False,
        color=SERIES[0], edgecolor="white", linewidth=0.5,
        weights=np.full((samples < RMAX).sum(), 1 / samples.size))
ax.bar([RMAX + 4], [np.mean(samples == RMAX)], width=4, color=SERIES[1])
ax.annotate(f"P(X = 120) ≈ {np.mean(samples == RMAX):.3f}", xy=(RMAX + 2, 0.11), xytext=(70, 0.11),
            color=INK, fontsize=9, va="center", arrowprops=dict(arrowstyle="->", color=INK_2))
ax.set_xlabel("raporlanan menzil (m)")
ax.set_ylabel("olasılık (2 m'lik kutu başına)")
ax.set_xlim(0, 140)
style(ax, "200 000 ölçüm: sürekli kısım + 120 m'de bir kütle")
fig.tight_layout()
fig.savefig(out("2.2-cdf-pmf-pdf", "lidar_mixed_cdf.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.3.2
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
y = rng.standard_normal(200_000) ** 2
ax.hist(y, bins=120, range=(0, 6), density=True, color=SERIES[0], alpha=0.55,
        edgecolor="white", linewidth=0.3, label="X² histogram (200 000 örnek)")
yy = np.linspace(0.01, 6, 500)
ax.plot(yy, np.exp(-yy / 2) / np.sqrt(2 * pi * yy), color=INK, linewidth=2,
        label="f_Y(y) = e^(−y/2) / √(2πy)")
ax.set_ylim(0, 1.6)
ax.set_xlabel("y")
ax.legend(frameon=False)
style(ax, "Y = X², X ~ N(0,1): iki dal toplanıyor, y → 0'da density sonsuza gidiyor")
fig.tight_layout()
fig.savefig(out("2.3-function-of-a-random-variable", "square_of_gaussian.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.3.3
A, B = 2.0, 4.0


def flow(z):
    return z + A * np.tanh(B * z)


def dflow(z):
    return 1 + A * B / np.cosh(B * z) ** 2


fig, axes = plt.subplots(1, 3, figsize=(13, 3.8), dpi=150)
z = np.linspace(-4, 4, 1000)
pz = np.exp(-z**2 / 2) / sqrt(2 * pi)
axes[0].plot(z, pz, color=INK, linewidth=2)
style(axes[0], "Taban: z ~ N(0, 1)")
axes[0].set_xlabel("z")
axes[1].plot(z, flow(z), color=SERIES[0], linewidth=2)
style(axes[1], "Monoton dönüşüm x = z + 2 tanh(4z)")
axes[1].set_xlabel("z")
axes[1].set_ylabel("x")
x_s = flow(rng.standard_normal(200_000))
axes[2].hist(x_s, bins=120, range=(-6, 6), density=True, color=SERIES[0], alpha=0.5,
             edgecolor="white", linewidth=0.3, label="örnekler")
axes[2].plot(flow(z), pz / dflow(z), color=INK, linewidth=2, label="p(z) / |dx/dz|")
axes[2].legend(frameon=False, fontsize=9)
axes[2].set_xlabel("x")
style(axes[2], "Sonuç: iki tepeli density")
fig.tight_layout()
fig.savefig(out("2.3-function-of-a-random-variable", "flow_bimodal.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.4.3 (a)
mu, sig = 0.0, 0.75
x = np.linspace(0.001, 6, 800)
f = np.exp(-(np.log(x) - mu) ** 2 / (2 * sig**2)) / (x * sig * sqrt(2 * pi))
mode, median, mean = np.exp(mu - sig**2), np.exp(mu), np.exp(mu + sig**2 / 2)
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
ax.plot(x, f, color=INK, linewidth=2)
for v, name, c in ((mode, "mode", SERIES[0]), (median, "median", SERIES[1]), (mean, "mean", SERIES[2])):
    ax.axvline(v, color=c, linewidth=2, label=f"{name} = {v:.3f}")
ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.legend(frameon=False)
style(ax, "Sağa çarpık (log-normal, σ = 0.75): mode < median < mean")
fig.tight_layout()
fig.savefig(out("2.4-expectation-and-moments", "skewed_mean_median_mode.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.4.3 (b)
x = np.linspace(-8, 8, 1000)
gauss = np.exp(-x**2 / 2) / sqrt(2 * pi)
b = 1 / sqrt(2)
laplace = np.exp(-np.abs(x) / b) / (2 * b)
nu = 5
sc = sqrt((nu - 2) / nu)
t5 = gamma((nu + 1) / 2) / (sqrt(nu * pi) * gamma(nu / 2)) * (1 + (x / sc) ** 2 / nu) ** (-(nu + 1) / 2) / sc
fig, axes = plt.subplots(1, 2, figsize=(11, 4), dpi=150)
for ax, logy in zip(axes, (False, True)):
    ax.plot(x, gauss, color=INK, linewidth=2, label="Gauss, kurtosis 3")
    ax.plot(x, laplace, color=SERIES[0], linewidth=2, label="Laplace, kurtosis 6")
    ax.plot(x, t5, color=SERIES[1], linewidth=2, label="Student-t (ν = 5), kurtosis 9")
    ax.set_xlabel("x (hepsinde variance = 1)")
    if logy:
        ax.set_yscale("log")
        ax.set_ylim(1e-8, 1)
        style(ax, "Log ölçek: farkı kuyruklar yapıyor")
    else:
        ax.set_xlim(-4, 4)
        style(ax, "Aynı mean ve variance, farklı kurtosis")
        ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
fig.savefig(out("2.4-expectation-and-moments", "kurtosis_tails.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.4.4
n = 100_000
k = np.arange(1, n + 1)
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
ax.plot(k, np.cumsum(rng.standard_normal(n)) / k, color=INK, linewidth=1.5, label="Gauss N(0, 1)")
ax.plot(k, np.cumsum(rng.standard_cauchy(n)) / k, color=SERIES[1], linewidth=1.5, label="Cauchy")
ax.axhline(0, color=INK_2, linewidth=0.8)
ax.set_xscale("log")
ax.set_ylim(-6, 6)
ax.set_xlabel("örnek sayısı n")
ax.set_ylabel("ilk n örneğin ortalaması")
ax.legend(frameon=False)
style(ax, "Gauss ortalaması 0'a oturuyor; Cauchy'ninki hiç durulmuyor")
fig.tight_layout()
fig.savefig(out("2.4-expectation-and-moments", "cauchy_running_mean.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.5.2
a = np.linspace(1.05, 8, 400)
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
ax.plot(a, np.exp(-a), color=INK, linewidth=2, label="gerçek: P(X ≥ a) = e^(−a)")
ax.plot(a, np.minimum(1 / a, 1), color=SERIES[0], linewidth=2, label="Markov: 1/a")
ax.plot(a, np.minimum(1 / (a - 1) ** 2, 1), color=SERIES[1], linewidth=2, label="Chebyshev: 1/(a − 1)²")
ax.set_yscale("log")
ax.set_ylim(1e-4, 1.5)
ax.set_xlabel("a")
ax.legend(frameon=False)
style(ax, "Exponential(1) kuyruğu: sınırlar doğru ama çok gevşek")
fig.tight_layout()
fig.savefig(out("2.5-inequalities", "markov_chebyshev_bounds.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.5.3
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
x = np.linspace(0.2, 5, 400)
ax.plot(x, np.log(x), color=INK, linewidth=2, label="log x (concave)")
x1, x2 = 0.5, 4.0
ax.plot([x1, x2], [np.log(x1), np.log(x2)], color=SERIES[0], linewidth=2, label="kiriş")
m = (x1 + x2) / 2
ax.plot(m, np.log(m), "o", color=SERIES[1], markersize=8, label=f"log E[X] = log {m} = {np.log(m):.3f}")
ax.plot(m, (np.log(x1) + np.log(x2)) / 2, "o", color=SERIES[0], markersize=8,
        label=f"E[log X] = {(np.log(x1) + np.log(x2)) / 2:.3f}")
ax.set_xlabel("x")
ax.legend(frameon=False, loc="lower right")
style(ax, "Jensen: concave bir fonksiyonda E[log X] ≤ log E[X]")
fig.tight_layout()
fig.savefig(out("2.5-inequalities", "jensen_concave_log.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.6.1
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
s = np.linspace(-1.5, 0.8, 400)
ax.plot(s, 1 / (1 - s), color=SERIES[0], linewidth=2, label="Exponential(1): 1/(1 − s), s < 1")
ax.plot(s, np.exp(s**2 / 2), color=INK, linewidth=2, label="N(0, 1): e^(s²/2)")
ss = np.linspace(-0.6, 0.6, 10)
ax.plot(ss, 1 + ss, color=SERIES[0], linewidth=1.2, linestyle="--", label="s = 0'da eğim 1 = mean")
ax.plot(ss, np.ones_like(ss), color=INK, linewidth=1.2, linestyle="--", label="s = 0'da eğim 0 = mean")
ax.set_ylim(0, 5)
ax.set_xlabel("s")
ax.set_ylabel("Φ(s) = E[e^(sX)]")
ax.legend(frameon=False, fontsize=9, loc="upper left")
style(ax, "MGF'nin s = 0'daki eğimi ortalamayı veriyor")
fig.tight_layout()
fig.savefig(out("2.6-mgf-and-characteristic-function", "mgf_slopes.png"))
plt.close(fig)

# ---------------------------------------------------------------- 2.6.3
fig, ax = plt.subplots(figsize=(7.5, 4), dpi=150)
w = np.linspace(-8, 8, 800)
for n, c in zip((1, 2, 5), (SERIES[0], SERIES[1], SERIES[2])):
    # sum of n Uniform[-1,1], standardized: Var = n/3
    scale = sqrt(n / 3)
    ax.plot(w, np.sinc(w / scale / pi) ** n, color=c, linewidth=2, label=f"n = {n}: sinc^n")
ax.plot(w, np.exp(-w**2 / 2), color=INK, linewidth=2, linestyle="--", label="Gauss: e^(−ω²/2)")
ax.axhline(0, color=INK_2, linewidth=0.8)
ax.set_xlabel("ω")
ax.set_ylabel("φ(ω)")
ax.legend(frameon=False, fontsize=9)
style(ax, "Standartlaştırılmış uniform toplamlarının CF'si Gauss'a yaklaşıyor")
fig.tight_layout()
fig.savefig(out("2.6-mgf-and-characteristic-function", "cf_uniform_sums.png"))
plt.close(fig)

print("done")
