from leduc_cfr import cfr, chips_in, current_round, legal_actions, payoff, round_over, train


def test_current_round():
    assert current_round("cb") == "cb"
    assert current_round("cbc/b") == "b"
    assert current_round("cbc/") == ""


def test_round_over():
    assert not round_over("")
    assert round_over("cbc")
    assert not round_over("c")
    assert round_over("bbc")
    assert not round_over("bf")


def test_legal_actions():
    assert legal_actions("") == "cb"
    assert legal_actions("c") == "cb"
    assert legal_actions("b") == "fcb"
    assert legal_actions("cb") == "fcb"
    assert legal_actions("bb") == "fc"
    assert legal_actions("cbb") == "fc"


def test_chips_in():
    assert chips_in("cbc/bbf") == [7, 11]
    assert chips_in("bbc/cbbf") == [13, 9]
    assert chips_in("bf") == [3, 1]
    assert chips_in("bc/b") == [7, 3]


def test_payoff_fold():
    assert payoff((1, 0, 2), "cbf") == -1
    assert payoff((2, 0, 1), "bc/bf") == 3


def test_payoff():
    assert payoff((2, 1, 1), "cc/bc") == -5    # K against Q, shared card Q
    assert payoff((0, 2, 0), "bbc/cc") == 5
    assert payoff((1, 0, 2), "cbf") == -1
    assert payoff((2, 0, 1), "bc/bf") == 3
    assert payoff((1, 1, 2), "bc/bbc") == 0
    assert payoff((2, 1, 1), "cc/b") is None
    assert payoff((2, 1, 1), "cc") is None     # only round 1 is over


def test_cfr_first_call():
    assert abs(cfr({}, (1, 2, 0), "", 1, 1) - -2.34375) < 1e-9
    assert abs(cfr({}, (0, 2, 0), "", 1, 1) - 2.1875) < 1e-9


def test_leduc_training():
    info_sets, value = train(1000)
    assert len(info_sets) == 288
    assert -0.11 < value < -0.08