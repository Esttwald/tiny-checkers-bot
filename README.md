# Tiny Checkers Bot (4 KB Python)

A deterministic, zero-dependency 8x8 English Draughts (Checkers) engine written in pure Python 3.13 (`main.py` <= 4,096 bytes) for the [make.fun tiny-checkers-01](https://make.fun/bounty/tiny-checkers-01-run-20261201) challenge.

## Features

- **32-bit Bitboard Engine**: Fast legal step and multi-jump capture generation with immediate crowning-ends-move handling.
- **Deterministic Search**: Fixed node-budget iterative deepening (no wall-clock cutoffs), aspiration windows, PVS alpha-beta, late move reductions (LMR), capture quiescence, transposition table, killer moves, and history heuristic.
- **Checkers Evaluation**: Piece-square tables, golden-bridge back-rank guard, passed-man detection, trading/simplification bonus, endgame king mop-up, and 40-ply no-capture draw awareness.

## Run

```bash
python3 -P -s main.py
```

## License

MIT
