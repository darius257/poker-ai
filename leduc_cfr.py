import numpy as np
from kuhn_cfr import InfoSet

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