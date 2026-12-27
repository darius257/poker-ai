# Notes

## Why Minimax doesn't work for poker

Minimax search solves a game by working backwards from the finished positions, taking the maximum on my turns and the minimum on my opponent's, until it finds the best move from where I am now. This only works when the full position is visible, because then I know which node I am at and every node has one definite value to pass up. In poker my opponent's cards are hidden, so I am not at a single node but somewhere inside an information set, a group of positions that look identical to me. For example, in Kuhn poker, if I hold the Q and face a bet, calling wins 2 chips against the J but loses 2 against the K, yet I have to make the same decision in both cases. Randomness alone is not the problem: backgammon has dice, but both players see the board and the dice odds are fixed, whereas the odds of each hidden hand depend on how my opponent plays. 

Always making the same move with every hand also fails, because my actions give away my cards and an opponent who spots the pattern can exploit it. A good poker strategy therefore has to be mixed, giving each action a probability at every information set, tuned so that my opponent cannot take advantage of it. Minimax search does not produce this kind of strategy, so my bot will use counterfactual regret minimisation (CFR), which plays against itself many times and shifts towards the actions it regrets not taking, so that its average strategy approaches a Nash equilibrium in two-player poker.

## Kuhn Poker

With perfect play, Player 1 loses 1/18 of a chip per hand on average (about -0.0556).
After 20,000 rounds of training, my AI got -0.0565.

It also learned to bluff: after a check, Player 2 bets with a Jack about 1/3 of the time.
If Player 2 only ever bet with a King, Player 1 would learn to fold a Queen to every bet,
so the King would win 1 chip instead of 2. Bluffing with some Jacks makes the bet
unpredictable, so Player 1 has to call sometimes, and the King gets paid.

I also tested what happens if the two reach probabilities are swapped. The code ran
without any error, but the value came out near 0 instead of -0.0556. My test caught it.