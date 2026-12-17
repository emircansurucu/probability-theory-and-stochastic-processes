"""0.4 Linear algebra — figure generator.

Produces (in 00-toolbox/0.4-linear-algebra/figures/):
  eigen_directions.png        0.4.1  v -> Av on the unit circle; eigen directions keep their line
  non_normal_transient.png    0.4.1  |A^k x| for a non-normal matrix with eigenvalues 0.9
  symmetric_ellipse.png       0.4.2  a symmetric matrix maps the unit circle to an ellipse along its eigenvectors
  quadratic_forms.png         0.4.3  x'Ax for positive definite, positive semi-definite, indefinite A
  svd_low_rank.png            0.4.4  low-rank approximations of a synthetic image and its singular values

Run from the repository root:
  python code/00-toolbox/0.4_linear_algebra_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path("00-toolbox/0.4-linear-algebra/figures")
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


def arrow(ax, start, end, color, lw=1.2, alpha=1.0):
    ax.annotate("", xy=end, xytext=start,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, alpha=alpha,
                                shrinkA=0, shrinkB=0, mutation_scale=9))


# ---------------------------------------------------------------- figure 1 (0.4.1)
mats = [("A = [[2, 1], [1, 2]]  (simetrik)", np.array([[2.0, 1.0], [1.0, 2.0]])),
        ("B = [[2, 1], [0, 1]]  (simetrik değil)", np.array([[2.0, 1.0], [0.0, 1.0]]))]
fig, axes = plt.subplots(1, 2, figsize=(11, 5.4), dpi=150)
theta = np.linspace(0, 2 * np.pi, 400)
circle = np.stack([np.cos(theta), np.sin(theta)])
for ax, (title, M) in zip(axes, mats):
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.plot(*circle, color=INK_2, linewidth=1, linestyle="dotted")
    img = M @ circle
    ax.plot(*img, color=INK_2, linewidth=1)
    for ang in np.linspace(0, 2 * np.pi, 16, endpoint=False):
        v = np.array([np.cos(ang), np.sin(ang)])
        arrow(ax, (0, 0), v, "#b0b0b0", lw=0.9)
        arrow(ax, v, M @ v, "#b0b0b0", lw=0.6, alpha=0.8)
    w, V = np.linalg.eig(M)
    for k in range(2):
        d = np.real(V[:, k]) / np.linalg.norm(np.real(V[:, k]))
        ax.plot([-3.4 * d[0], 3.4 * d[0]], [-3.4 * d[1], 3.4 * d[1]], color=SERIES[k],
                linewidth=1, linestyle="dashed")
        arrow(ax, (0, 0), d, SERIES[k], lw=2)
        arrow(ax, (0, 0), np.real(w[k]) * d, SERIES[k], lw=1.2)
        ax.annotate(f"λ = {np.real(w[k]):.0f}", xy=np.real(w[k]) * d, xytext=(6, 6),
                    textcoords="offset points", color=INK, fontsize=10)
    ax.set_xlim(-3.4, 3.4)
    ax.set_ylim(-3.4, 3.4)
    ax.set_aspect("equal")
    ax.set_title(title, color=INK, fontsize=11, loc="left")
axes[0].text(-3.3, -3.25, "gri: v → Av,  renkli: yönü değişmeyen vektörler", fontsize=9, color=INK_2)
fig.suptitle("Çoğu vektör döner; eigenvector'lar kendi doğrultusunda kalıp sadece ölçeklenir",
             color=INK, fontsize=11.5, x=0.01, ha="left")
fig.tight_layout()
fig.savefig(OUT / "eigen_directions.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 2 (0.4.1)
N = np.array([[0.9, 10.0], [0.0, 0.9]])
D = np.diag([0.9, 0.9])
x0 = np.array([0.0, 1.0])
ks = np.arange(0, 61)
nN = [np.linalg.norm(np.linalg.matrix_power(N, k) @ x0) for k in ks]
nD = [np.linalg.norm(np.linalg.matrix_power(D, k) @ x0) for k in ks]
fig, ax = plt.subplots(figsize=(8.5, 4.6), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8)
ax.plot(ks, nN, color=SERIES[1], linewidth=2, label="[[0.9, 10], [0, 0.9]]")
ax.plot(ks, nD, color=SERIES[0], linewidth=2, label="[[0.9, 0], [0, 0.9]]")
ax.annotate(f"k = 9: {max(nN):.1f}", xy=(9, max(nN)), xytext=(16, 36), fontsize=9.5, color=INK,
            arrowprops=dict(arrowstyle="->", color=INK_2))
ax.set_xlabel("adım k")
ax.set_ylabel("‖Aᵏ x₀‖")
ax.set_title("İki matrisin de eigenvalue'ları 0.9; biri sönmeden önce 39 katına çıkıyor",
             color=INK, fontsize=11, loc="left")
ax.legend(frameon=False, fontsize=9.5)
fig.tight_layout()
fig.savefig(OUT / "non_normal_transient.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 3 (0.4.2)
S = np.array([[5.0, 2.0], [2.0, 2.0]])
w, Q = np.linalg.eigh(S)
fig, ax = plt.subplots(figsize=(7, 6), dpi=150)
ax.grid(True, color=GRID, linewidth=0.8)
ax.plot(*circle, color=INK_2, linewidth=1.2, linestyle="dotted", label="birim çember")
ax.plot(*(S @ circle), color=INK, linewidth=2, label="S ile dönüştürülmüş hali")
for k, color in zip((1, 0), (SERIES[0], SERIES[1])):
    q = Q[:, k] * np.sign(Q[0, k] if abs(Q[0, k]) > 1e-9 else 1)
    arrow(ax, (0, 0), q, color, lw=2)
    arrow(ax, (0, 0), w[k] * q, color, lw=1.2)
    ax.annotate(f"λ = {w[k]:.0f}, q = ({q[0]:.2f}, {q[1]:.2f})", xy=w[k] * q, xytext=(8, -14),
                textcoords="offset points", color=INK, fontsize=9.5)
ax.set_xlim(-6.5, 6.5)
ax.set_ylim(-5, 5)
ax.set_aspect("equal")
ax.set_title("Simetrik S = [[5, 2], [2, 2]]: çember, eksenleri eigenvector'lar olan bir elipse gidiyor",
             color=INK, fontsize=10, loc="left")
ax.legend(frameon=False, fontsize=9.5, loc="lower right")
fig.tight_layout()
fig.savefig(OUT / "symmetric_ellipse.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 4 (0.4.3)
forms = [("positive definite\n[[2, 1], [1, 2]]: λ = 1, 3", np.array([[2.0, 1.0], [1.0, 2.0]])),
         ("positive semi-definite\n[[1, −1], [−1, 1]]: λ = 0, 2", np.array([[1.0, -1.0], [-1.0, 1.0]])),
         ("indefinite\n[[1, 2], [2, 1]]: λ = −1, 3", np.array([[1.0, 2.0], [2.0, 1.0]]))]
g = np.linspace(-2, 2, 300)
X, Y = np.meshgrid(g, g)
fig, axes = plt.subplots(1, 3, figsize=(12, 4.4), dpi=150)
for ax, (title, M) in zip(axes, forms):
    Z = M[0, 0] * X**2 + 2 * M[0, 1] * X * Y + M[1, 1] * Y**2
    levels = np.linspace(-8, 16, 25)
    ax.contourf(X, Y, Z, levels=levels, cmap="RdBu_r", vmin=-16, vmax=16, extend="both")
    if np.isclose(np.linalg.det(M), 0):
        ax.plot([-2, 2], [-2, 2], color=INK, linewidth=1.5)  # the zero set is the line x1 = x2
    else:
        ax.contour(X, Y, Z, levels=[0], colors=INK, linewidths=1.5)
    ax.set_aspect("equal")
    ax.set_title(title, color=INK, fontsize=10.5, loc="left")
    ax.set_xticks([-2, 0, 2])
    ax.set_yticks([-2, 0, 2])
axes[0].set_ylabel("x₂")
for ax in axes:
    ax.set_xlabel("x₁")
fig.suptitle("xᵀAx: kase, oluk ve eyer (kırmızı pozitif, mavi negatif, siyah çizgi sıfır seviyesi)",
             color=INK, fontsize=11.5, x=0.01, ha="left")
fig.tight_layout(rect=(0, 0.03, 1, 0.93))
fig.savefig(OUT / "quadratic_forms.png")
plt.close(fig)

# ---------------------------------------------------------------- figure 5 (0.4.4)
h, wdt = 120, 160
yy, xx = np.mgrid[0:h, 0:wdt] / np.array([[[h]], [[wdt]]])
rng = np.random.default_rng(3)
# shapes that are not aligned with the axes (a disk, a ring, a tilted blob, tilted stripes)
# have slowly decaying singular values; axis-aligned shapes would be almost rank one
u = (xx - 0.72) * np.cos(0.6) + (yy - 0.62) * np.sin(0.6)
v = -(xx - 0.72) * np.sin(0.6) + (yy - 0.62) * np.cos(0.6)
r1 = np.hypot(xx - 0.28, (yy - 0.38) * 0.75)
stripes = np.sin(2 * np.pi * 9 * (xx * np.cos(0.5) + yy * np.sin(0.5)))
img = (0.6 * (r1 < 0.16)
       + 0.35 * (np.abs(np.hypot(xx - 0.28, yy - 0.8) - 0.12) < 0.025)
       + 0.55 * np.exp(-(u**2 / 0.03 + v**2 / 0.004))
       + 0.2 * stripes * (np.hypot(xx - 0.75, yy - 0.2) < 0.15)
       + 0.25 * yy)
smooth_noise = np.real(np.fft.ifft2(np.fft.fft2(rng.normal(size=(h, wdt)))
                                    * np.exp(-0.002 * (np.fft.fftfreq(h)[:, None]**2 * h**2
                                                        + np.fft.fftfreq(wdt)[None, :]**2 * wdt**2))))
img = img + 0.08 * smooth_noise / smooth_noise.std()
U, s, Vt = np.linalg.svd(img, full_matrices=False)
fig = plt.figure(figsize=(12, 6.2), dpi=150)
gs = fig.add_gridspec(2, 4, height_ratios=[1, 1])
for i, r in enumerate([1, 5, 20, None]):
    ax = fig.add_subplot(gs[0, i])
    if r is None:
        approx, label = img, "orijinal (rank 120)"
    else:
        approx = (U[:, :r] * s[:r]) @ Vt[:r]
        err = np.linalg.norm(img - approx) / np.linalg.norm(img)
        label = f"rank {r}: göreli hata %{100 * err:.1f}"
    ax.imshow(approx, cmap="Greys_r", vmin=img.min(), vmax=img.max())
    ax.set_title(label, color=INK, fontsize=10, loc="left")
    ax.axis("off")
ax = fig.add_subplot(gs[1, :])
ax.grid(True, color=GRID, linewidth=0.8, which="both")
ax.semilogy(np.arange(1, len(s) + 1), s, "o", color=SERIES[0], markersize=3.5)
for r in (1, 5, 20):
    ax.axvline(r + 0.5, color=SERIES[1], linewidth=1, linestyle="dashed")
ax.set_xlabel("i")
ax.set_ylabel("σᵢ")
ax.set_title("Birkaç büyük singular value, sonra uzun bir kuyruk (kesikli çizgiler: rank 1, 5, 20 kesimleri)",
             color=INK, fontsize=11, loc="left")
fig.tight_layout()
fig.savefig(OUT / "svd_low_rank.png")
plt.close(fig)

print("done:", sorted(p.name for p in OUT.iterdir()))
