import numpy as np
from itertools import permutations

CARD_NAMES = "JQK"   # 0 = J, 1 = Q, 2 = K
ACTIONS = "pb"       # p = check or fold, b = bet or call


class InfoSet:
    def __init__(self, n_actions=2):
        self.regret_sum = np.zeros(n_actions)     # one for p, one for b
        self.strategy_sum = np.zeros(n_actions)

    def get_strategy(self):
        # same as get_strategy in rps.py, but with 2 choices
        positive_regret = np.maximum(self.regret_sum, 0)
        total_positive = np.sum(positive_regret)
        if total_positive == 0:
            return np.ones(len(self.regret_sum)) / len(self.regret_sum)
        return positive_regret / total_positive

    def get_average_strategy(self):
        # strategy_sum divided by its total
        #         if the total is 0, return 50/50
        total = np.sum(self.strategy_sum)
        if total == 0:
            return np.ones(len(self.regret_sum)) / len(self.regret_sum)
        return self.strategy_sum / total


def payoff(cards, history):
    # cards[0] is Player 1's card, cards[1] is Player 2's
    # return what Player 1 gets, or None if the hand isn't over
    if cards[0] > cards[1]:
        x = 1
    else:
        x = -1
    if (history in ("bb", "pbb")):
        return x * 2
    elif (history == "bp"):
        return 1
    elif (history == "pbp"):
        return -1
    elif (history == "pp"):
        return x * 1
    else:
        return None



def cfr(info_sets, cards, history, reach1, reach2):
    # returns what this point is worth to Player 1

    # 1. Is the hand over?
    result = payoff(cards, history)
    if result is not None:
        return result

    # 2. Whose turn is it? 0 = Player 1, 1 = Player 2
    player = len(history) % 2


    # 3. Find this situation, or create it the first time
    name = CARD_NAMES[cards[player]] + history
    if name not in info_sets:
        info_sets[name] = InfoSet()
    strategy = info_sets[name].get_strategy()

    # 4. What is each choice worth?
    values = np.zeros(2)
    for i in range(2):
        next_history = history + ACTIONS[i]
        # values[i] = cfr(...) with next_history
        #         multiply the reach of the player who is acting by strategy[i]
        if player == 0:
            values[i] = cfr(info_sets, cards, next_history, reach1 * strategy[i], reach2)
        else:
            values[i] = cfr(info_sets, cards, next_history, reach1 , reach2 * strategy[i])

    # 5. What is this point worth?
    # node_value = the average of values, weighted by strategy
    node_value = np.dot(values, strategy)

    # 6. Regret for each choice
    # regrets = what each choice is worth - what this point is worth
    regrets = values - node_value

    # 7. Whose chance is whose?
    if player == 0:
        # own_reach = ...  and  opponent_reach = ...
        own_reach = reach1
        opponent_reach = reach2
    else:
        # the same for Player 2, and flip the sign of regrets
        own_reach = reach2
        opponent_reach = reach1
        regrets *= -1

    # 8. Add to the two totals
    # regret_sum   += regrets  x whose reach?
    # strategy_sum += strategy x whose reach?
    info_sets[name].regret_sum += regrets * opponent_reach
    info_sets[name].strategy_sum += strategy * own_reach
    return node_value

def train(rounds):
    info_sets = {}
    deals = list(permutations([0, 1, 2], 2))   # all 6 possible deals
    total = 0
    for _ in range(rounds):
        # for each deal, call cfr from the start of the hand
        #         and add what it returns to total
        for cards in deals:
            total += cfr(info_sets, cards, "", 1, 1)
    # average = total divided by the number of hands played
    average = total / (rounds * len(deals))
    return info_sets, average


if __name__ == "__main__":
    info_sets, value = train(100000)
    print("value to Player 1:", round(value, 4), " perfect play:", round(-1 / 18, 4))
    for name in sorted(info_sets, key=lambda n: (len(n), n[1:], CARD_NAMES.index(n[0]))):
        p, b = info_sets[name].get_average_strategy()
        print(name.ljust(4), "check/fold", round(p, 3), "  bet/call", round(b, 3))