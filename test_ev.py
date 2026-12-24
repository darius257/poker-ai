import pytest
from ev import ev_call, pot_odds, should_call


def test_paper_answers():
    # win chance, pot, bet, EV from paper, call?
    spots = [
        (8 / 46, 100, 50, -15.217, False),
        (9 / 46, 100, 20, 7.39, True),
        (4 / 46, 100, 10, 0.43478, True),
        (15 / 46, 100, 50, 15.217, True),
        (378 / 1081, 100, 50, 19.935, True),
    ]
    for win_chance, pot, bet, expected, call in spots:
        assert ev_call(win_chance, pot, bet) == pytest.approx(expected, abs=0.01)
        assert should_call(win_chance, pot, bet) == call


def test_pot_odds():
    assert pot_odds(100, 50) == pytest.approx(0.25)


def test_break_even():
    win_chance = pot_odds(100, 50)
    ev = ev_call(win_chance, 100, 50)
    assert ev == pytest.approx(0)