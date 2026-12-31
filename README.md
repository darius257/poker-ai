# poker-ai

A poker AI that teaches itself to play. I only give it the rules: it plays against itself thousands of times and shifts towards the moves it regrets not making. Nobody tells it to bluff, but it learns to, because never bluffing makes it too easy to read.

## Results

| Game | My result | Known answer |
|---|---|---|
| Rock paper scissors | 0.332 / 0.332 / 0.336 | 1/3 each |
| Kuhn poker (value to Player 1) | -0.0558 after 100,000 rounds | -1/18 = -0.0556 |
| Leduc poker (value to Player 1) | -0.0874 after 5,000 rounds | -0.0856 |

The value is how many chips Player 1 wins per hand on average. It is negative because Player 1 has to act first, which gives Player 2 more information. One round means playing every possible deal once.

### Kuhn poker (3 cards, 1 betting round)

![Kuhn convergence](results/kuhn_convergence.png)

**Left:** the value swings a lot at first, then settles close to the exact answer of -1/18.

**Right:** after Player 1 checks, Player 2 learns to bet a Jack about 1/3 of the time, even though a Jack can never win a showdown. If Player 2 only bet with a King, Player 1 would learn to fold a Queen every time, and the King would win 1 chip instead of 2. Bluffing with some Jacks means Player 1 has to call sometimes, so the King gets paid.

### Leduc poker (6 cards, 2 betting rounds)

![Leduc convergence](results/leduc_convergence.png)

**Left:** the value climbs quickly in the first few hundred rounds, then flattens out just below the published value. Part of the gap is that my average still includes the early rounds, when the AI was playing almost at random.

**Right:** Player 1 opens with a bet about 8% of the time with a Jack, which is a bluff, and about 76% of the time with a Queen or a King. It sometimes checks a King as a trap, so a check doesn't always mean a weak hand.


## How it works

Regret is how much better another move would have done than the one I made. Say I play rock and my opponent plays paper, so I lose 1. Paper would have tied (regret 1) and scissors would have won (regret 2), so next round I play paper 1/3 of the time and scissors 2/3 of the time. This is called regret matching: the more I regret not playing a move, the more often I play it.

The strategy at any one moment isn't the answer, because it keeps swinging as the opponent adapts. When my rock paper scissors run ended, Player 1's current strategy was 70% rock, 30% paper and 0% scissors, which is easy to beat. The swings cancel out over time, though, so its *average* strategy was within 0.003 of the perfect 1/3 each.

Counterfactual regret minimisation (CFR) does the same thing for poker. It keeps separate regrets for every situation a player can be in, which means their own card, any shared card and the betting so far, but not the opponent's card. Each regret is weighted by how likely the deal and the opponent's play were to lead there. Kuhn poker has 12 of these situations and Leduc has 288.

## How to run it

```bash
git clone https://github.com/darius257/poker-ai.git
cd poker-ai
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest           # run the tests
python kuhn_cfr.py         # train on Kuhn and print the strategy
python plot_leduc.py       # train on Leduc for 5,000 rounds and save the graph
```

The tests check the Kuhn strategy against the known solution. They matter because a CFR bug doesn't always crash: when I swapped two probabilities on purpose, the code ran without errors but the Kuhn value came out near 0 instead of -0.0556, and the test caught it.

## Files

| File | What it does |
|---|---|
| `rps.py` | Learns rock paper scissors with regret matching |
| `kuhn_cfr.py` | Kuhn poker rules, the `InfoSet` class (regrets and average strategy for one situation) and CFR training |
| `leduc_cfr.py` | Leduc poker rules and CFR training, reusing `InfoSet` |
| `cards.py` | A 52-card deck that can be shuffled and dealt from |
| `hand_eval.py` | Scores two Hold'em hands with `treys` and says which one wins |
| `equity.py` | Estimates how often a hand wins, against a known or random opponent, by dealing out thousands of random hands |
| `ev.py` | Pot odds and expected value: is calling this bet worth it? |
| `plot_kuhn.py`, `plot_leduc.py`, `plot_equity.py` | Draw the convergence graphs in `results/` |
| `test_*.py` | Tests for every file above except the plot scripts |
| `NOTES.md` | My notes, including why minimax doesn't work for poker | 

## What's next

- Measure exploitability: how much a perfect opponent could win against my strategy. This is a stronger check than the average value alone.
- Build a Texas Hold'em bot. `cards.py`, `hand_eval.py`, `equity.py` and `ev.py` are the first pieces of it. Hold'em is far too big to store every situation, so I'll need to group similar hands together.

## References

- Todd Neller and Marc Lanctot, *An Introduction to Counterfactual Regret Minimization* (2013)
- Marc Lanctot et al., [*A Unified Game-Theoretic Approach to Multiagent Reinforcement Learning*](https://arxiv.org/abs/1711.00832) (2017). Appendix E.2 gives the Leduc value
- [treys](https://github.com/ihendley/treys), the poker hand evaluator used in `hand_eval.py`