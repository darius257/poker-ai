from itertools import permutations
import matplotlib.pyplot as plt
from leduc_cfr import cfr

ROUNDS = 5000
PUBLISHED_VALUE = -0.0856   # Lanctot et al. 2017, arXiv:1711.00832

info_sets = {}
# identical cards repeat each deal, so keep every 4th
deals = sorted(permutations([0, 0, 1, 1, 2, 2], 3))[::4]
total = 0
rounds_seen = []
values = []
bets = {"J ": [], "Q ": [], "K ": []}

for r in range(1, ROUNDS + 1):
    # same loop as train(), repeated here so we can record progress
    for cards in deals:
        total += cfr(info_sets, cards, "", 1, 1)
    average = total / (r * len(deals))
    if r % 10 == 0:
        rounds_seen.append(r)
        values.append(average)
        # index 1 is "bet" (index 0 is "check")
        for name in bets:
            betting = info_sets[name].get_average_strategy()[1]
            bets[name].append(betting)

print("final value:", round(values[-1], 4))

fig, (left, right) = plt.subplots(1, 2, figsize=(12, 4.5))
# left: value to Player 1 against the published value
left.plot(rounds_seen, values, label="my average")
left.axhline(PUBLISHED_VALUE, linestyle="--", color="grey", label="published value")
left.set_title("Value to Player 1")
left.set_xlabel("rounds of training")
left.set_ylabel("chips per hand")
left.legend()
# right: how often each card bets first
for name in bets:
    right.plot(rounds_seen, bets[name], label=name)
right.set_title("How often Player 1 bets first")
right.set_xlabel("rounds of training")
right.set_ylabel("chance of betting")
right.set_ylim(0, 1)
right.legend()

fig.tight_layout()
fig.savefig("results/leduc_convergence.png")