import numpy as np
import pytest
from kuhn_cfr import InfoSet, payoff


def test_strategy_from_regrets():
    info_set = InfoSet()
    info_set.regret_sum = np.array([-0.75, 0.75])
    assert list(info_set.get_strategy()) == pytest.approx([0, 1])


def test_new_info_set_is_fifty_fifty():
    # a new InfoSet should give [0.5, 0.5] for both strategies
    info_set = InfoSet()
    assert list(info_set.get_strategy()) == pytest.approx([0.5, 0.5])
    assert list(info_set.get_average_strategy()) == pytest.approx([0.5, 0.5])


def test_average_strategy():
    # set strategy_sum to [1, 3] and check the average
    info_set = InfoSet()
    info_set.strategy_sum = np.array([1, 3])
    assert list(info_set.get_average_strategy()) == pytest.approx([0.25, 0.75])


def test_payoffs():
    assert payoff([1, 0], "pp") == 1      # Q beats J
    # one line for each of the other four endings,
    #       and one checking that "pb" gives None
    assert payoff([1, 0], "pbp") == -1    # player 1 folds
    assert payoff([0, 2], "pbb") == -2    # K beats J
    assert payoff([1, 2], "bp") == 1      # player 2 folds
    assert payoff([2, 1], "bb") == 2      # K beats Q
    assert payoff([1, 0], "pb") is None   # incomplete