from hand_eval import compare, score


def test_flush_beats_straight():
    flush = ["2h", "5h", "9h", "Jh", "Kh"]
    straight = ["5s", "6d", "7h", "8c", "9s"]
    assert compare(flush, straight) == 1


def test_identical_hands_tie():
    high_card1 = ["2h", "5d", "9s", "Jh", "Kh"]
    high_card2 = ["2c", "5s", "9d", "Jc", "Kd"]
    assert compare(high_card1, high_card2) == 0



def test_best_five_of_seven():
    seven_cards = ["2h", "2d", "9s", "9h", "Kh", "9c", "6s"]
    best_five = ["9s", "9h", "9c", "2h", "2d"]
    assert score(seven_cards) == score(best_five)