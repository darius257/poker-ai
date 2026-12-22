import random

RANKS = "23456789TJQKA"
SUITS = "shdc"


class Deck:
    def __init__(self):
        self.cards = []
        for suit in SUITS:
            for rank in RANKS:
                self.cards.append(rank + suit)

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, n):
        if n > len(self.cards):
            raise ValueError("Not enough cards in the deck to deal.")
        dealt_cards = []
        for _ in range(n):
                dealt_cards.append(self.cards.pop())
        return dealt_cards
