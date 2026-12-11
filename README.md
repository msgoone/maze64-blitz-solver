# 64-Maze Blitz — bitboard bidirectional BFS, 64 mazes, 250,000 cells, 4 shifts per layer

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=badge&utm_medium=readme)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/msgoone/maze64-blitz-solver/rank.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=badge&utm_medium=readme)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/msgoone/maze64-blitz-solver/reward.svg)](https://make.fun/c/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=badge&utm_medium=readme)

Exact shortest paths for batches of up to 64 grid mazes (2–120 rows and
columns each), read from the single file in `/input` and written to
`/output/<id>.out`, one answer per maze.

## How it works

- Each maze becomes one Python big integer: the raw block is translated in C
  (`#` and newline to `0`, everything else to `1`) and parsed as a binary
  number. The newline doubles as the padding column, so the stride is
  `cols + 1` and no row can leak into the next.
- Breadth-first search from both ends at once. A whole frontier is one
  integer; expanding a layer is four shifts and two ANDs
  (`<<1`, `>>1`, `<<width`, `>>width`, masked by the unseen open cells) —
  no per-cell Python work at all.
- Meeting checks use the other side's unseen mask, so no visited sets or
  distance arrays are kept. Unreachable exits end when either frontier dies,
  which makes walled pockets finish in a few layers.
- One `os.write` and `os._exit(0)` at the end; a stdin fallback covers the
  public sample check.

## Verification

- All 3 public examples exact, including the 40-maze, ~212,000-cell
  practice test.
- 30 random batches (up to 20 mazes, 2–30 rows/columns, wall densities
  0–0.7) matched a reference BFS exactly.
- Practice test solved in ~13 ms in-process at best on a heavily throttled
  shared VM (median far higher under load); the same algorithm measured
  roughly 3.5× faster than a flat-array bidirectional BFS locally.

Python 3.13, standard library only. MIT licensed.
