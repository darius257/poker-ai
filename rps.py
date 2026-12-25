import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# 0 = rock, 1 = paper, 2 = scissors
# UTILITY[my move][their move] = what I earn
UTILITY = np.array([
    [0, -1, 1],
    [1, 0, -1],
    [-1, 1, 0],
])


def get_strategy(regret_sum):
    # treat negative regrets as 0, then divide by their sum
    #         if the sum is 0, return 1/3 for each move
    positive_regrets = np.maximum(regret_sum, 0)
    total_positive = np.sum(positive_regrets)
    if total_positive > 0:
        return positive_regrets / total_positive
    else:
        return np.array([1 / 3, 1 / 3, 1 / 3])


def get_regrets(my_move, their_move):
    # return 3 numbers, one per move:
    #         what that move would have earned - what I actually earned
    return UTILITY[:, their_move] - UTILITY[my_move, their_move]


def train(rounds, seed=0):
    rng = np.random.default_rng(seed)
    regret1, regret2 = np.zeros(3), np.zeros(3)
    strategy_sum1, strategy_sum2 = np.zeros(3), np.zeros(3)
    history = []

    for t in range(1, rounds + 1):
        strategy1 = get_strategy(regret1)
        strategy2 = get_strategy(regret2)
        strategy_sum1 += strategy1
        strategy_sum2 += strategy2

        move1 = rng.choice(3, p=strategy1)
        move2 = rng.choice(3, p=strategy2)

        # add this round's regrets to regret1 and regret2
        #         careful: for player 2, whose move is "mine"?

        regrets1 = get_regrets(move1, move2)
        regrets2 = get_regrets(move2, move1)

        regret1 += regrets1
        regret2 += regrets2

        history.append(strategy_sum1 / t)

    return strategy_sum1 / rounds, strategy_sum2 / rounds, strategy1, history


if __name__ == "__main__":
    average1, average2, current1, history = train(100000)
    print("player 1 average", average1.round(3))
    print("player 2 average", average2.round(3))
    print("player 1 current", current1.round(3))

    os.makedirs("results", exist_ok=True)
    plt.plot(history, label=["rock", "paper", "scissors"])
    plt.axhline(1 / 3, color="black", linestyle="--")
    plt.xscale("log")
    plt.xlabel("Round")
    plt.ylabel("Average strategy")
    plt.legend()
    plt.savefig("results/rps_convergence.png", dpi=150)