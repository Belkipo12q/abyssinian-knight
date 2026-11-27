# Abyssinian Knight

A deterministic chess engine in 3,351 bytes of Python, MIT licensed.

Built in November 2026 for the make.fun tiny-chess bounty: "Build the strongest chess engine in 4 KB of Python".

## How it works

- 0x88 board representation
- Alpha-beta search with iterative deepening, depths 2-5
- Fixed 60,000-node cap per move
- Quiescence search
- Transposition table, killer moves, MVV-LVA move ordering
- Piece-square tables and tapered king evaluation
- No model calls, no randomness — fully deterministic

## Results

- Local practice trial: Elo 1,279, 3 won / 0 drawn / 3 lost
- make.fun final: Elo 1,087, stopped at the qualifying trial
- Final used new book openings drawn after the deadline, plus stronger house engines

## Files

- `main.py` — the 3,351-byte competition submission (compressed engine)
- `engine.py` — the readable source of the same engine
- `LICENSE` — MIT

## Important note

`engine.py` is a make.fun competition client, not a standalone UCI engine. It plays games through the make.fun API and needs `MAKEFUN_ENV_URL` set by the competition environment. It will not play chess on its own without that environment.

## Author

Umer Habene — GitHub: belkipo12q, X: @Umerbel30052, Discord: elkipo1
