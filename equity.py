from cards import Deck
from hand_eval import compare


def equity(hand1, hand2=None, trials=10000, board=None):
    if board is None:
        board = []
    known_cards = hand1 + board
    if hand2 is not None:
        known_cards += hand2
    
    wins = 0
    ties = 0
    for _ in range(trials):
        deck = Deck()
        # Remove known cards from the deck
        for card in known_cards:
            deck.cards.remove(card)
        deck.shuffle()
        if hand2 is None:
            opponent_hand = deck.deal(2)
        else:
            opponent_hand = hand2
        full_board = deck.deal(5 - len(board)) + board
        # compare hand1 + full_board with opponent_hand + full_board
        result = compare(hand1 + full_board, opponent_hand + full_board)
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