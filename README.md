[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Andy74453533/makefun-tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Andy74453533/makefun-tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — the strongest checkers engine in 4 KB of Python

A checkers engine in a single `main.py` (3,744 bytes) for the [make.fun tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): English draughts (OpenSpiel dialect — compulsory captures, multi-jumps, crowning ends the move, 40-ply no-capture draw, 400-ply cap) played through the contest env over HTTP.

## How it plays

- **Alpha-beta search** with iterative deepening to a **fixed node budget** (16,000 nodes/move — never a clock, so every trial replays deterministically).
- **Quiescence**: the search runs on through every forced capture, so a leaf is never a position with a capture to make.
- **Transposition table** (bounded, 262,144 entries) plus a **history heuristic** for move ordering; captures ordered by value (MVV).
- **Evaluation**: material (man 100, king 130) plus piece-square terms (modest advancement, centre bonus, back-rank guards, centre-seeking kings) and a trade bonus that grows as pieces come off — the side ahead in material gets more ahead.
- **Draw awareness**: the search knows the 40-ply no-capture rule and scores a line that reaches it as a draw.
- A position with a single legal move is played at once, with no search.

## Local results (practice trials, kit env)

| trial | Elo | W–D–L |
|-------|-----|-------|
| trial-0 | 1269 | 4–16–4 |
| trial-1 | 1173 | 5–16–3 |

For reference the house ladder rates depth-6 at 1087, depth-8 at 1235 and nodes-125k at 1385. The engine was built and tuned against the kit's local env; the house engines vary by the trial's sealed seed, so results move a little from run to run.

## Run it

`main.py` is the whole engine: Python 3.13 standard library only, no other files read. Point it at the env and it plays the gauntlet:

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## Credits

Built from the kit's starter by an AI coding agent (Muse). The evaluation follows the house engines' own shape (modest piece-square terms, king 130) — tuned by measurement, not by copying their code.
