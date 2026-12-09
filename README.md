# knapsack-blitz

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/agusslametbisnis-cell/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/agusslametbisnis-cell/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13 (standard library only), entry for
the make.fun bounty `0/1 Knapsack Blitz: Fastest Solver Wins` by @joyboy-akun3.

## Run

The entry reads the test batch from `/input/<id>.in` and writes answers to
`/output/<id>.out` (one line per case, the maximum total value).

## Method

Per case, the solver picks the cheapest exact method for the bound the case
meets:

- all usable items fit in the capacity: answer is their total value;
- `n * W` small: DP over capacities (list-comprehension inner loop);
- `n * total value` small: DP over values (minimum weight per value);
- `n <= 30`: meet in the middle with dominance pruning + binary search.

Items heavier than `W` and zero-value items are dropped first. The solver is
exact on every case the bounty guarantees.
