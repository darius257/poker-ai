from treys import Card, Evaluator

evaluator = Evaluator()


def score(cards):
    treys_cards = [Card.new(card) for card in cards]
    return evaluator.evaluate([], treys_cards)


def compare(hand1, hand2):
    # treys: lower score = better hand
    score1 = score(hand1)
    score2 = score(hand2)
    if score1 < score2:
        return 1
    elif score2 < score1:
        return -1
    else:
        return 0