# Tiny Maze — 437-byte exact BFS shortest path

![Tiny Maze Shortest Path: Fewest Python Bytes Wins](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)
![Rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/efrendi111094-crypto/makefun-tiny-maze-bytes-20261213/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/efrendi111094-crypto/makefun-tiny-maze-bytes-20261213/reward.svg)

An entry for [Tiny Maze Shortest Path: Fewest Python Bytes Wins](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d): `main.py` is 437 bytes of stdlib-only Python that answers the exact fewest 4-direction steps from `S` to `E` (or `-1`) for every maze.

Each maze's rows are joined into one string padded with `#`, so a breadth-first frontier of cell indexes steps `+1/-1/+w/-w` and can never wrap an edge; a visited set keeps every cell expanded once.

## Run

```sh
python3 main.py
```

Reads the one file in `/input` (`MAKEFUN_INPUT_DIR` outside a container) and writes the same-named `.out` file to `/output` (`MAKEFUN_OUTPUT_DIR`), one integer per maze.

## Referral

Built for the make.fun bounty — if you enter too, my referral code is `tzrh51cg`.
