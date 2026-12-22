from cards import Deck


def test_deck_has_52_unique_cards():
    deck = Deck()
    assert len(deck.cards) == 52
    assert len(set(deck.cards)) == 52


def test_dealing_removes_cards():
    deck = Deck()
    dealt = deck.deal(5)
    assert len(dealt) == 5
    assert len(deck.cards) == 47
    for card in dealt:
        assert card not in deck.cards


def test_shuffle_keeps_same_cards():
    deck = Deck()
    before = sorted(deck.cards)
    deck.shuffle()
    assert sorted(deck.cards) == before
