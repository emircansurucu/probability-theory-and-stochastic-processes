"""Modül 1 — Foundations of probability — figure generator.

Produces (figures go into the matching başlık folder):
  1.1-sample-space-and-events/figures/subset_sums_mod5.png       1.1.3
  1.2-interpretations/figures/frequency_convergence.png          1.2.2
  1.3-kolmogorov-axioms/figures/derangement_limit.png            1.3.3
  1.4-sigma-algebra-and-probability-space/figures/cantor_set.png 1.4.4
  1.6-total-probability-and-bayes/figures/ppv_vs_prevalence.png  1.6.3
  1.6-total-probability-and-bayes/figures/log_odds_updates.png   1.6.4
  1.7-bernoulli-trials/figures/binomial_pmf.png                  1.7.2
  1.7-bernoulli-trials/figures/at_least_one_success.png          1.7.3

Run from the repository root:
  python code/01-foundations-of-probability/1_foundations_figures.py
"""
import itertools
from math import comb, factorial
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path("01-foundations-of-probability")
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


def out(folder, name):
    d = ROOT / folder / "figures"
    d.mkdir(parents=True, exist_ok=True)
    return d / name


def style(ax, title):
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_title(title, color=INK, fontsize=11, loc="left")


# ---------------------------------------------------------------- 1.1.3
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=150)
for ax, n in zip(axes, (10, 15)):
    counts = [0] * 5
    for r in range(n + 1):
        for c in itertools.combinations(range(1, n + 1), r):
            counts[sum(c) % 5] += 1
    bars = ax.bar(range(5), counts, color=SERIES[0], width=0.6)
    for b, v in zip(bars, counts):
        ax.annotate(str(v), xy=(b.get_x() + b.get_width() / 2, v), xytext=(0, 3),
                    textcoords="offset points", ha="center", fontsize=10, color=INK)
    ax.axhline(2**n / 5, color=INK, linestyle="dashed", linewidth=1, label=f"2^{n}/5 = {2**n / 5:g}")
    ax.set_xticks(range(5))
    ax.set_xlabel("alt kümenin toplamının 5'e bölümünden kalan")
    ax.set_ylim(0, max(counts) * 1.15)
    ax.legend(frameon=False, fontsize=9.5, loc="lower right")
    style(ax, f"Ω = {{1, …, {n}}}: {2**n} alt küme")
fig.suptitle("Alt kümeler kalanlara neredeyse eşit dağılıyor; fark sadece kalan 0'da",
             color=INK, fontsize=11.5, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0, 1, 0.93))
fig.savefig(out("1.1-sample-space-and-events", "subset_sums_mod5.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.2.2
rng = np.random.default_rng(4)
N = 10_000
n = np.arange(1, N + 1)
fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
for k, color in enumerate(SERIES):
    flips = rng.random(N) < 0.5
    ax.plot(n, np.cumsum(flips) / n, color=color, linewidth=1.3, label=f"deneme dizisi {k + 1}")
band = 2 * np.sqrt(0.25 / n)
ax.fill_between(n, 0.5 - band, 0.5 + band, color=INK, alpha=0.08, linewidth=0, label="0.5 ± 2·√(p(1−p)/n)")
ax.axhline(0.5, color=INK, linewidth=1)
ax.set_xscale("log")
ax.set_ylim(0, 1)
ax.set_xlabel("atış sayısı n (log ölçek)")
ax.set_ylabel("tura oranı")
style(ax, "Göreli frekans 0.5'e yakınsıyor; sapma 1/√n gibi küçülüyor")
ax.legend(frameon=False, fontsize=9, loc="upper right", ncol=2)
fig.tight_layout()
fig.savefig(out("1.2-interpretations", "frequency_convergence.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.3.3
D = [1, 0]
for k in range(2, 13):
    D.append((k - 1) * (D[-1] + D[-2]))
ks = np.arange(1, 13)
p = [D[k] / factorial(k) for k in ks]
fig, ax = plt.subplots(figsize=(8.5, 4.6), dpi=150)
ax.plot(ks, p, "o-", color=SERIES[0], linewidth=2, markersize=6, label="P(kimse kendi şapkasını almaz)")
ax.axhline(np.exp(-1), color=INK, linestyle="dashed", linewidth=1, label="1/e = 0.3679")
for k in (2, 3, 4, 5):
    ax.annotate(f"{p[k - 1]:.4f}", xy=(k, p[k - 1]), xytext=(6, 6), textcoords="offset points",
                fontsize=9, color=INK)
ax.set_xlabel("kişi sayısı n")
ax.set_xticks(ks)
ax.set_ylim(-0.03, 0.6)
style(ax, "Şapka problemi: olasılık n = 6'dan sonra 1/e'den ayırt edilemiyor")
ax.legend(frameon=False, fontsize=9.5)
fig.tight_layout()
fig.savefig(out("1.3-kolmogorov-axioms", "derangement_limit.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.4.4
fig, ax = plt.subplots(figsize=(9, 4.4), dpi=150)
intervals = [(0.0, 1.0)]
for level in range(7):
    for a, b in intervals:
        ax.plot([a, b], [-level, -level], color=INK if level else SERIES[0], linewidth=6,
                solid_capstyle="butt")
    total = sum(b - a for a, b in intervals)
    ax.text(1.03, -level, f"{len(intervals)} aralık, toplam uzunluk {total:.4f}", va="center",
            fontsize=9.5, color=INK)
    intervals = [iv for a, b in intervals for iv in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
ax.set_xlim(-0.02, 1.55)
ax.set_ylim(-6.6, 0.6)
ax.set_yticks([])
ax.spines["left"].set_visible(False)
ax.set_xticks([0, 1 / 3, 2 / 3, 1])
ax.set_xticklabels(["0", "1/3", "2/3", "1"])
style(ax, "Cantor kümesi: her adımda ortadaki üçte bir siliniyor; uzunluk (2/3)ⁿ → 0")
ax.grid(False)
fig.tight_layout()
fig.savefig(out("1.4-sigma-algebra-and-probability-space", "cantor_set.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.6.3
prev = np.logspace(-4, 0, 400)
fig, ax = plt.subplots(figsize=(8.8, 4.8), dpi=150)
for (sens, spec), color in zip([(0.9, 0.9), (0.99, 0.99), (0.99, 0.999)], SERIES):
    ppv = sens * prev / (sens * prev + (1 - spec) * (1 - prev))
    ax.plot(prev, ppv, color=color, linewidth=2, label=f"recall {sens}, specificity {spec}")
ax.axvline(0.01, color=INK_2, linewidth=1, linestyle="dotted")
ax.annotate("hocanın örneği: %1 yaygınlık\nprecision 0.083", xy=(0.01, 0.0833), xytext=(0.0012, 0.35),
            fontsize=9.5, color=INK, arrowprops=dict(arrowstyle="->", color=INK_2))
ax.set_xscale("log")
ax.set_xlabel("yaygınlık (prior) P(hasta)")
ax.set_ylabel("precision = P(hasta | pozitif)")
style(ax, "Aynı test, nadir olayda yanlış alarmlarla boğuluyor")
ax.legend(frameon=False, fontsize=9.5, loc="upper left")
fig.tight_layout()
fig.savefig(out("1.6-total-probability-and-bayes", "ppv_vs_prevalence.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.6.4
hits = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1]
l_hit, l_miss = np.log(0.7 / 0.3), np.log(0.4 / 0.6)
l = [0.0]
for h in hits:
    l.append(l[-1] + (l_hit if h else l_miss))
l = np.array(l)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=150)
ax = axes[0]
ax.step(range(len(l)), l, where="post", color=SERIES[0], linewidth=2)
for i, h in enumerate(hits, start=1):
    ax.annotate("isabet" if h else "boş", xy=(i, l[i]), xytext=(0, 6), textcoords="offset points",
                ha="center", fontsize=8, color=INK_2)
ax.set_xlabel("ölçüm sayısı")
ax.set_ylabel("log-odds")
style(ax, "Log-odds: her ölçüm sabit bir miktar ekliyor")
ax = axes[1]
ax.step(range(len(l)), 1 / (1 + np.exp(-l)), where="post", color=SERIES[1], linewidth=2)
ax.set_ylim(0, 1.05)
ax.set_xlabel("ölçüm sayısı")
ax.set_ylabel("P(hücre dolu)")
style(ax, "Olasılık: aynı bilgi, sigmoid'den geçmiş hali")
fig.tight_layout()
fig.savefig(out("1.6-total-probability-and-bayes", "log_odds_updates.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.7.2
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), dpi=150)
for ax, (nn, pp) in zip(axes, [(10, 0.5), (10, 0.3)]):
    k = np.arange(nn + 1)
    pmf = [comb(nn, kk) * pp**kk * (1 - pp) ** (nn - kk) for kk in k]
    ax.bar(k, pmf, color=SERIES[0], width=0.6)
    mode = int(np.floor((nn + 1) * pp))
    ax.bar([mode], [pmf[mode]], color=SERIES[1], width=0.6, label=f"en olası k = {mode}: {pmf[mode]:.4f}")
    ax.set_xticks(k)
    ax.set_xlabel("başarı sayısı k")
    ax.legend(frameon=False, fontsize=9.5)
    style(ax, f"n = {nn}, p = {pp}")
fig.tight_layout()
fig.savefig(out("1.7-bernoulli-trials", "binomial_pmf.png"))
plt.close(fig)

# ---------------------------------------------------------------- 1.7.3
nn = np.arange(0, 1001)
fig, ax = plt.subplots(figsize=(8.8, 4.6), dpi=150)
for pp, color in [(0.01, SERIES[0]), (0.001, SERIES[1]), (0.1, SERIES[2])]:
    ax.plot(nn, 1 - (1 - pp) ** nn, color=color, linewidth=2, label=f"p = {pp}")
ax.axhline(0.99, color=INK_2, linewidth=1, linestyle="dotted")
ax.annotate("p = 0.01 için %99'a 459 denemede ulaşılıyor", xy=(459, 0.99), xytext=(520, 0.72),
            fontsize=9.5, color=INK, arrowprops=dict(arrowstyle="->", color=INK_2))
ax.set_xlabel("deneme sayısı n")
ax.set_ylabel("P(en az bir başarı) = 1 − (1 − p)ⁿ")
style(ax, "Olasılığı ne kadar küçük olursa olsun, tekrar edilen olay eninde sonunda gerçekleşiyor")
ax.legend(frameon=False, fontsize=9.5, loc="lower right")
fig.tight_layout()
fig.savefig(out("1.7-bernoulli-trials", "at_least_one_success.png"))
plt.close(fig)

print("done")
