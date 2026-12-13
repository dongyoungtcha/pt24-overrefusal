"""Plot recorded condition-only simulation results; no hard-coded power values."""
import argparse
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True, type=Path)
ap.add_argument("--out", required=True, type=Path)
a = ap.parse_args()
with a.input.open() as f:
    rows = list(csv.DictReader(f))
if not rows:
    ap.error("empty simulation output")
fig, ax = plt.subplots(figsize=(6, 3.5))
for design in sorted({r["design"] for r in rows}):
    group = sorted((r for r in rows if r["design"] == design), key=lambda r: int(r["n"]))
    ax.plot([int(r["n"]) for r in group], [float(r["power"]) for r in group], marker="o", label=design)
ax.axhline(.8, linestyle="--", color="gray")
ax.set(xlabel="Participants (total)", ylabel="Rejection proportion", ylim=(0,1.02), title="Condition-only simulation (planning assumptions)")
ax.legend(); fig.tight_layout(); fig.savefig(a.out)
