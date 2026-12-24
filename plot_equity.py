import os

import matplotlib
matplotlib.use("Agg")   # save to a file instead of opening a window
import matplotlib.pyplot as plt

from equity import equity

EXACT = 0.8264
trial_counts = [10, 30, 100, 300, 1000, 3000, 10000, 30000]

for run in range(5):
    estimates = []
    for trials in trial_counts:
        est = equity(["As", "Ah"], ["Ks", "Kh"], trials=trials)
        estimates.append(est)
    plt.plot(trial_counts, estimates, marker="o")

plt.axhline(EXACT, color="black", linestyle="--", label="exact answer")
plt.xscale("log")
plt.xlabel("Number of trials")
plt.ylabel("Estimated equity of AA vs KK")
plt.legend()

os.makedirs("results", exist_ok=True)
plt.savefig("results/equity_convergence.png", dpi=150)