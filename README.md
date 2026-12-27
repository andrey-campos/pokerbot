# pokerbot

A from-scratch poker engine and game-theory solver in Python, built to learn how imperfect-information games work.

**End goal:** a heads-up, river-only No-Limit Texas Hold'em solver (2-3 bet sizes) using Counterfactual Regret Minimization (CFR), with exploitability measured and plotted as iterations increase.

> **Status:** early development. Everything here is offline analysis and self-play. See the [disclaimer](#disclaimer).

## Roadmap

Each step is a finished, tested project that the next one builds on.

- [x] Card and deck data structure
- [x] 5-card hand evaluator
- [ ] Exhaustive validation of the evaluator against all 2,598,960 five-card hands
- [ ] 7-card evaluator (best 5 of 7)
- [ ] Monte Carlo equity calculator (hand vs. hand, hand vs. range)
- [ ] Regret matching on rock-paper-scissors
- [ ] CFR on Kuhn poker (check: player 1 game value = -1/18)
- [ ] CFR on Leduc Hold'em (validate against OpenSpiel)
- [ ] Heads-up push/fold solver
- [ ] River-only Hold'em solver with exploitability convergence plot

## How the hand evaluator works

`five_card_evaluator(cards)` takes five `Card(rank, suit)` tuples and returns a tuple:

```
(category, tiebreaker_1, tiebreaker_2, ...)
```

Python compares tuples element by element, so two hands can be compared directly with `>`, `<` and `==`. Ties are equal tuples.

| Category | Hand |
|---|---|
| 8 | Straight flush |
| 7 | Four of a kind |
| 6 | Full house |
| 5 | Flush |
| 4 | Straight |
| 3 | Three of a kind |
| 2 | Two pair |
| 1 | One pair |
| 0 | High card |

Tiebreakers are the distinct ranks sorted by (count, rank) descending. That ordering puts the trips rank before the pair rank in a full house, and pair ranks before kickers, with no special cases. Ranks run 2-14 (ace = 14). The wheel (A-2-3-4-5) is handled as a 5-high straight.

Example:

```python
from card_evaluator import CardDeck, five_card_evaluator

deck = CardDeck()
board = deck.deal(5)
print(five_card_evaluator(board))   # e.g. (6, 12, 13) = queens full of kings
```

## Testing

The evaluator is validated by enumerating every 5-card hand and comparing category counts against the known frequencies:

| Category | Expected hands |
|---|---|
| Straight flush (incl. royal) | 40 |
| Four of a kind | 624 |
| Full house | 3,744 |
| Flush | 5,108 |
| Straight | 10,200 |
| Three of a kind | 54,912 |
| Two pair | 123,552 |
| One pair | 1,098,240 |
| High card | 1,302,540 |

_Test results: not yet run._

## Measuring solver quality

Solver progress is measured with **exploitability**: how much a best-response opponent wins against the current strategy. At a Nash equilibrium it is zero. Convergence plots (exploitability vs. iterations) will be added here as each solver is completed.

## References

- Neller & Lanctot, *An Introduction to Counterfactual Regret Minimization*
- Zinkevich et al., *Regret Minimization in Games with Incomplete Information* (2007)
- Chen & Ankenman, *The Mathematics of Poker*
- [OpenSpiel](https://github.com/google-deepmind/open_spiel) (Google DeepMind), used to cross-check results

## Requirements

Python 3.9+ (standard library only so far).

## Disclaimer

This project is for learning and research. It is offline and self-play only, and is not intended for use on real-money poker sites, which prohibit bots.