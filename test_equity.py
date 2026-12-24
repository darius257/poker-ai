import pytest
from equity import equity


def test_aces_vs_kings():
    assert equity(["As", "Ah"], ["Ks", "Kh"]) == pytest.approx(0.826, abs=0.02)

def test_ak_suited_vs_queens():
    assert equity(["As", "Ks"], ["Qd", "Qh"]) == pytest.approx(0.462, abs=0.02)

def test_both_sides_add_to_one():
    assert equity(["As", "Ks"], ["Qd", "Qh"]) + equity(["Qd", "Qh"], ["As", "Ks"]) == pytest.approx(1.0, abs=0.03)

def test_flush_draw_on_turn():
    result = equity(["8h", "7h"], ["Ks", "Qd"], board=["Kh", "9h", "4s", "2c"])
    assert result == pytest.approx(9 / 44, abs=0.02)