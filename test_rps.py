import numpy as np
import pytest
from rps import get_regrets, get_strategy, train


def test_strategy_from_regrets():
    result = get_strategy(np.array([6, -4, 2]))
    assert list(result) == pytest.approx([0.75, 0, 0.25])


def test_regrets_for_a_loss():
    # 0 = rock, 1 = paper, 2 = scissors
    # call get_regrets for: I play paper, they play scissors
    # assert the result is [2, 0, 1]
    result = get_regrets(1, 2)
    assert list(result) == pytest.approx([2, 0, 1])


def test_learns_one_third():
    average1, average2, current1, history = train(20000)
    # assert average1 is close to [1/3, 1/3, 1/3], using abs=0.03
    assert list(average1) == pytest.approx([1 / 3, 1 / 3, 1 / 3], abs=0.03)