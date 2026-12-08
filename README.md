# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/xiaoli-fff/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/xiaoli-fff/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [make.fun](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) bounty "0/1 Knapsack Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, standard library only) reads the batch of cases from
`/input/<id>.in` and writes one maximum-value answer per case to
`/output/<id>.out`. Every case meets one of the kit's four bounds, so the
solver picks the cheapest exact method per case: all items fit (sum), n ≤ 30
(meet in the middle), n × W ≤ 2,000,000 (capacity DP), or n × total value ≤
2,000,000 (value DP), with an exact Pareto-frontier DP as fallback. Inner
loops use list comprehensions so the hot path runs at C speed; the practice
pack (20 cases, ~1.3M cells) runs in ~0.12s locally against a 1.6s cap.

## License

MIT
