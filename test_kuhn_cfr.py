import numpy as np
import pytest
from kuhn_cfr import InfoSet, payoff, train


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

def test_kuhn_equilibrium():
    info_sets, value = train(20000)

    def bet(name):
        # how often the average strategy picks b
        return info_sets[name].get_average_strategy()[1]

    alpha = bet("J")

    assert value == pytest.approx(-1 / 18, abs=0.005)
    assert bet("K") == pytest.approx(3 * alpha, abs=0.03)
    # alpha is between 0 and 1/3
    assert 0 <= alpha <= 1 / 3 + 0.01
    # Qpb is alpha + 1/3
    assert bet("Qpb") == pytest.approx(alpha + 1/3, abs=0.03)
    # Jp and Qb are both 1/3
    assert bet("Jp") == pytest.approx(1 / 3, abs=0.03)
    assert bet("Qb") == pytest.approx(1 / 3, abs=0.03)
    # Q, Qp, Jb and Jpb are all 0
    for x in ["Q", "Qp", "Jb", "Jpb"]:
        assert bet(x) == pytest.approx(0, abs=0.01)
    # Kp, Kb and Kpb are all 1
    for y in ["Kp", "Kb", "Kpb"]:
        assert bet(y) == pytest.approx(1, abs=0.01)