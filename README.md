# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Mastomy2/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Mastomy2/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
($2, top 3 paid; entries close 12 Dec 2026 06:00 WITA).

## Program

`main.py` — Python 3.13, standard library only, no network. It reads the
batch from `/input/<id>.in` (the only file in `/input`) and writes one answer
per case to `/output/<id>.out`. Standard input is closed and standard output
is not read, per the bounty rules.

## Method

Exact optimum per case, dispatching on the cheapest guaranteed method:

- Drop items heavier than `W` and items of value 0 (they can never help).
- If every usable item fits, the answer is the total value.
- Otherwise pick the cheapest of: DP over capacities (`n*W`), DP over
  values (`n*total_value`), or meet-in-the-middle (`n <= 30`), by estimated
  cell count. A Pareto-frontier exact method is the fallback if no bound
  applies, so the program never allocates a DP it cannot afford.
- Both DPs use slice-snapshot + list-comprehension updates (fastest pure
  Python form measured here, ~2x faster than `map(max, ...)`).

## Local test evidence

- All 4 public examples pass: ex1-brief (70), ex2-brief (0, 11),
  ex3-edges, p1-practice (20 cases) — p1 in 0.107 s locally (cap 1.6 s).
- 440 randomized cases vs brute force / independent reference DPs: 0 fails
  (small cases, meet-in-the-middle n = 17–30, value-DP zone, capacity-DP
  zone).
- Hidden-shaped worst cases, all correct vs independent references:
  3x N=15,000 all-fit 0.068 s; N=20,000 W=4,000 (250 usable) 0.081 s;
  MITM n=26/28/30 0.116 s; N=150 W=8,000 0.095 s; N=20,000 W=60 0.114 s;
  2x N=500 values 1–4 0.161 s; 1,500 small cases 0.043 s; 40 mixed cases
  0.043 s. Caps are 1.0–1.6 s per test.
