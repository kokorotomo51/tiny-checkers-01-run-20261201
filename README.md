# Tiny Checkers Engine

A strong English-draughts engine in under 4 KB of Python 3.13 (standard
library only). `main.py` is the whole engine: bitboards, a negamax
alpha-beta search with a transposition table and capture-only quiescence,
iterative deepening to a fixed node budget. No clock, no randomness, no
other files: the same position always gets the same move, so every trial
replays identically.

[![Bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kokorotomo51/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kokorotomo51/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Bounty: [The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## How it plays

- 32-bit bitboards, precomputed step/jump tables derived from board
  geometry — no lookup literals, which keeps the file under the cap.
- Compulsory captures with full multi-jump sequences; crowning ends a move.
- Evaluation: material (man 100, king 175), piece-square tables, and an
  endgame term that rewards converting a material lead as pieces leave.
- Iterative deepening to a fixed 12,000-node budget per move (6,000 once
  100 plies pass with no capture), transposition table with depth-aware
  cutoffs, capture-first ordering, lone legal move played at once.
- Talks to the env only through `POST /game` and `POST /move`.

## Layout

- `main.py` — the engine (3,996 bytes as committed, under the 4,096 cap).
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file naming the linked wallet.
