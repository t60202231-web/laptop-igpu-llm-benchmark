import csv
import matplotlib.pyplot as plt

best = {}
for r in csv.DictReader(open("results.csv")):
    key = (r["test"], r["backend"])
    best[key] = max(best.get(key, 0), float(r["tokens_per_sec"]))

backends = ["cpu", "vulkan", "hybrid"]
fig, axes = plt.subplots(1, 2, figsize=(9, 4))
for ax, test in zip(axes, ["prompt reading", "reply writing"]):
    bars = ax.bar(backends, [best[(test, b)] for b in backends])
    ax.bar_label(bars)
    ax.set_title(test.capitalize())
    ax.set_ylabel("tokens per second")
plt.tight_layout()
plt.savefig("chart.png", dpi=150)