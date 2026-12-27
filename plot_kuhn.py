import os
from itertools import permutations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from kuhn_cfr import cfr

ROUNDS = 20000
deals = list(permutations([0, 1, 2], 2))
info_sets = {}
total = 0
values = []    # average value to Player 1 so far
bluffs = []    # how often Jp bets
calls = []     # how often Qb calls

for t in range(1, ROUNDS + 1):
    # play all the deals and add to total, as in train
    for cards in deals:
        total += cfr(info_sets, cards, "", 1, 1)
    average = total / (t * len(deals))
    # append the average value so far to values
    values.append(average)
    # append the average strategy's b for "Jp" to bluffs,
    #         and for "Qb" to calls
    bluffs.append(info_sets["Jp"].get_average_strategy()[1])
    calls.append(info_sets["Qb"].get_average_strategy()[1])


x = range(1, ROUNDS + 1)
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4))

left.plot(x, values)
left.axhline(-1 / 18, color="black", linestyle="--", label="exact value, -1/18")
left.set_xscale("log")
left.set_xlabel("Round")
left.set_ylabel("Average value to Player 1")
left.legend()

right.plot(x, bluffs, label="bets a Jack after a check (bluff)")
right.plot(x, calls, label="calls a bet with a Queen")
right.axhline(1 / 3, color="black", linestyle="--", label="exact answer, 1/3")
right.set_xscale("log")
right.set_ylim(0, 1)
right.set_xlabel("Round")
right.set_ylabel("How often")
right.legend()

plt.tight_layout()
os.makedirs("results", exist_ok=True)
plt.savefig("results/kuhn_convergence.png", dpi=150)