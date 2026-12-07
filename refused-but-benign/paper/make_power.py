#!/usr/bin/env python3
"""Redraw the power curve for the paper figure (English labels)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

n = [20, 30, 40, 60, 90, 120, 200]
curves = [
    ("25 pp  (38% to 13%)", [.62, .79, .90, .98, 1.00, 1.00, 1.00], "#1b4965", "o"),
    ("20 pp  (38% to 18%)", [.41, .57, .70, .86, .96, .99, 1.00], "#5fa8d3", "s"),
    ("10 pp  (38% to 28%)", [.13, .17, .22, .30, .42, .53, .75], "#bc4749", "^"),
]

fig, ax = plt.subplots(figsize=(5.0, 3.0))
for lab, y, c, m in curves:
    ax.plot(n, y, marker=m, color=c, linewidth=1.6, markersize=4.5, label=lab)

ax.axhline(0.80, color="#888888", linestyle="--", linewidth=0.9)
ax.text(203, 0.805, "80%", fontsize=7.5, color="#555555", va="bottom", ha="right")

ax.axvline(30, color="#aaaaaa", linestyle=":", linewidth=0.9)
ax.annotate("original plan\n(n = 30 per arm)", xy=(30, 0.17), xytext=(47, 0.10),
            fontsize=7.5, color="#333333",
            arrowprops=dict(arrowstyle="->", color="#888888", linewidth=0.8))

ax.set_xlabel("Participants per condition", fontsize=9)
ax.set_ylabel("Power", fontsize=9)
ax.set_ylim(0, 1.04)
ax.set_xlim(15, 205)
ax.set_yticks([0, .2, .4, .6, .8, 1.0])
ax.tick_params(labelsize=8)
ax.legend(fontsize=7.5, loc="lower right", frameon=False, title="Effect size",
          title_fontsize=7.5)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#e6e6e6", linewidth=0.7)
ax.set_axisbelow(True)

fig.tight_layout(pad=0.4)
fig.savefig("power.pdf", bbox_inches="tight")
print("wrote power.pdf")
