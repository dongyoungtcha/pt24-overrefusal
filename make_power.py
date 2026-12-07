#!/usr/bin/env python3
"""
Design comparison figure.

Power to detect the H1 contrast (38% to 18%) as a function of the number of
participants, under three design variants. Points are Monte Carlo estimates from
400 to 500 simulated studies each, fitted with the same mixed-effects logistic
estimator used for the planned analysis. Monte Carlo error is about +/- 0.02.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A_n = [30, 45, 60, 75, 90, 120, 150]
A_p = [.15, .31, .42, .49, .61, .73, .84]

C_n = [20, 30, 40, 50, 60]
C_p = [.35, .48, .62, .68, .81]

E_n = [8, 10, 12, 16, 20, 24, 30, 36]
E_p = [.17, .24, .38, .45, .62, .73, .78, .84]

fig, ax = plt.subplots(figsize=(5.4, 3.1))

ax.plot(E_n, E_p, marker="o", color="#1b4965", lw=1.7, ms=4.5,
        label="Within, 3 conditions, 6 trials")
ax.plot(C_n, C_p, marker="s", color="#5fa8d3", lw=1.7, ms=4.5,
        label="Between, 2 conditions, 4 trials")
ax.plot(A_n, A_p, marker="^", color="#bc4749", lw=1.7, ms=4.5,
        label="Between, 3 conditions, 2 trials")

ax.axhline(.80, color="#888888", ls="--", lw=.9)
ax.text(3, .807, "80%", fontsize=7.5, color="#555555", va="bottom", ha="left")

for n, c in ((36, "#1b4965"), (60, "#5fa8d3"), (150, "#bc4749")):
    ax.plot([n], [.84 if n != 60 else .81], marker="o", ms=9, mfc="none",
            mec=c, mew=1.3)

ax.annotate("36", xy=(36, .84), xytext=(40, .70), fontsize=8, color="#1b4965",
            arrowprops=dict(arrowstyle="->", color="#1b4965", lw=.8))
ax.annotate("60", xy=(60, .81), xytext=(64, .62), fontsize=8, color="#5fa8d3",
            arrowprops=dict(arrowstyle="->", color="#5fa8d3", lw=.8))
ax.annotate("150", xy=(150, .84), xytext=(126, .93), fontsize=8, color="#bc4749",
            arrowprops=dict(arrowstyle="->", color="#bc4749", lw=.8))

ax.set_xlabel("Participants (total)", fontsize=9)
ax.set_ylabel("Power", fontsize=9)
ax.set_xlim(0, 158)
ax.set_ylim(0, 1.02)
ax.set_yticks([0, .2, .4, .6, .8, 1.0])
ax.tick_params(labelsize=8)
ax.legend(fontsize=7.3, loc="lower right", frameon=False)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#e8e8e8", lw=.7)
ax.set_axisbelow(True)

fig.tight_layout(pad=0.4)
fig.savefig("power.pdf", bbox_inches="tight")
print("wrote power.pdf")
