import numpy as np
from kuhn_cfr import InfoSet
from itertools import permutations

CARD_NAMES = "JQK"      # 0 = J, 1 = Q, 2 = K
BET_SIZES = [2, 4]      # round 1, round 2
# c = check or call, b = bet or raise, f = fold, / = end of round 1


def current_round(history):
    # the letters after the last "/", or all of them if there's no "/"
    rounds = history.split("/")
    return rounds[-1]


def round_over(letters):
    # True if there are at least 2 letters and the last one is "c"
    return (len(letters) >= 2) and (letters[-1] == 'c')


def legal_actions(letters):
    # "cb" if nobody has bet, "fcb" if facing a bet,
    #         "fc" if two bets have already been made
    NumberOfbs = letters.count("b")
    if (NumberOfbs == 0):
        return "cb"
    elif (NumberOfbs == 1):
        return "fcb"
    return "fc"


def chips_in(history):
    # what each player has put in, such as [7, 11]
    paid = [1, 1]
    turn = 0        # 0 = player 1, 1 = player 2
    bet = BET_SIZES[0]
    for move in history:
        opponent = 1 - turn
        if (move == 'c'):
            paid[turn] = paid[opponent]
            turn = opponent
        elif (move == 'b'):
            paid[turn] = paid[opponent] + bet
            turn = opponent
        elif (move == '/'):
            turn = 0
            bet = BET_SIZES[1]
        elif (move == 'f'):
            return paid
    return paid


def payoff(cards, history):
    # cards = (Player 1's card, Player 2's card, shared card)
    letters = current_round(history)
    paid = chips_in(history)
    # someone folded. Who was it? They lose what they put in
    if (letters.endswith("f")):
        folder = (len(letters) - 1) % 2
        return -paid[folder] if folder == 0 else paid[folder]
    # round 2 is over. A pair, same card,  then the higher card
    elif (('/' in history) and (round_over(letters))):
        if (cards[0] == cards[2]):
            return paid[1]
        elif (cards[1] == cards[2]):
            return -paid[0]
        elif (cards[0] == cards[1]):
            return 0
        elif (cards[0] > cards[1]):
            return paid[1]
        return -paid[0]
    # otherwise the hand isn't over
    return None


def cfr(info_sets, cards, history, reach1, reach2):
    # returns what this point is worth to Player 1
    result = payoff(cards, history)
    if result is not None:
        return result

    letters = current_round(history)

    # TODO 8 (new): if round 1 just ended, return cfr(...) with "/" added.
    #               Nobody made a choice, so both reaches stay the same
    if (round_over(letters)):
        return cfr(info_sets, cards, history + '/', reach1, reach2)

    # TODO 9 (changed): whose turn is it? Use letters, not history
    turn = len(letters) % 2

    # TODO 10 (changed): the situation's name
    #   round 1: own card, space, history              "K cb"
    #   round 2: own card, shared card, space, history "KQ cc/b"
    if ('/' in history):
        name = CARD_NAMES[cards[turn]] + CARD_NAMES[cards[2]] + " " + history
    else:
        name = CARD_NAMES[cards[turn]] + " " + history
    
    actions = legal_actions(letters)
    if name not in info_sets:
        info_sets[name] = InfoSet(len(actions))
    strategy = info_sets[name].get_strategy()


    # TODO 11 (changed): actions = legal_actions(letters)
    #   use len(actions) for the InfoSet size, np.zeros and the loop
    
    values = np.zeros(len(actions))
    for i in range(len(actions)):
        next_history = history + actions[i]
        if turn == 0:
            values[i] = cfr(info_sets, cards, next_history, reach1 * strategy[i], reach2)
        else:
            values[i] = cfr(info_sets, cards, next_history, reach1 , reach2 * strategy[i])

    # TODO 12: the rest is the same as Kuhn
    node_value = np.dot(values, strategy)

    
    regrets = values - node_value

    if turn == 0:
        
        own_reach = reach1
        opponent_reach = reach2
    else:
        
        own_reach = reach2
        opponent_reach = reach1
        regrets *= -1


    info_sets[name].regret_sum += regrets * opponent_reach
    info_sets[name].strategy_sum += strategy * own_reach
    return node_value

def train(rounds):
    info_sets = {}
    deals = sorted(permutations([0, 0, 1, 1, 2, 2], 3))[::4]
    # TODO 13: the rest is the same as Kuhn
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
    info_sets, value = train(1000)
    print("situations:", len(info_sets), "  value to Player 1:", round(value, 4))
    for name in ["J ", "Q ", "K ", "J c", "Q c", "K c"]:
        check, bet = info_sets[name].get_average_strategy()
        print(name.ljust(4), "check", round(check, 3), "  bet", round(bet, 3))