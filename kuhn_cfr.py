import numpy as np

CARD_NAMES = "JQK"   # 0 = J, 1 = Q, 2 = K
ACTIONS = "pb"       # p = check or fold, b = bet or call


class InfoSet:
    def __init__(self):
        self.regret_sum = np.zeros(2)     # one for p, one for b
        self.strategy_sum = np.zeros(2)

    def get_strategy(self):
        # same as get_strategy in rps.py, but with 2 choices
        positive_regret = np.maximum(self.regret_sum, 0)
        total_positive = np.sum(positive_regret)
        if total_positive == 0:
            return np.array([0.5, 0.5])
        return positive_regret / total_positive

    def get_average_strategy(self):
        # strategy_sum divided by its total
        #         if the total is 0, return 50/50
        total = np.sum(self.strategy_sum)
        if total == 0:
            return np.array([0.5, 0.5])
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



def cfr(cards, history, reach1, reach2):
    # Tomorrow
    pass