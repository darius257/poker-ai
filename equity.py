from cards import Deck
from hand_eval import compare


def equity(hand1, hand2=None, trials=10000):
    wins = 0
    ties = 0
    for _ in range(trials):
        deck = Deck()
        # Remove the cards in hand1 from the deck and also hand2 if provided
        for card in hand1:
            deck.cards.remove(card)
        if hand2:
            for card in hand2:
                deck.cards.remove(card)
        # shuffle the deck and deal 2 cards for opponent if hand2 is not provided, then deal 5 community cards
        deck.shuffle()
        if hand2 is None:
            opponent_hand = deck.deal(2)
        else:
            opponent_hand = hand2
        board = deck.deal(5)
        # compare hand1 + board with opponent_hand + board
        result = compare(hand1 + board, opponent_hand + board)
        # Count wins and ties
        if result > 0:
            wins += 1
        elif result == 0:
            ties += 1
    return (wins + ties / 2) / trials


if __name__ == "__main__":
    print("AA vs KK:", equity(["As", "Ah"], ["Ks", "Kh"]))
    print("AA vs random:", equity(["As", "Ah"]))
    print("72 vs random:", equity(["7s", "2h"]))