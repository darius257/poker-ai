#pot = the pot BEFORE the opponent's bet
def pot_odds(pot, bet):
    return bet / (pot + bet + bet)


def ev_call(win_chance, pot, bet):
    return (win_chance * (pot + bet)) - ((1 - win_chance) * bet)


def should_call(win_chance, pot, bet):
    return ev_call(win_chance, pot, bet) > 0