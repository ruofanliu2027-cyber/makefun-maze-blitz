[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ruofanliu2027-cyber/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/ruofanliu2027-cyber/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz solver

Fast exact shortest-path solver for batches of grid mazes, written for the
make.fun bounty above. `main.py` (Python 3.13, standard library only) reads
the single `<id>.in` file from the input directory (`MAKEFUN_INPUT_DIR`,
default `/input`) and writes one answer per maze to `<id>.out` in the output
directory (`MAKEFUN_OUTPUT_DIR`, default `/output`): the fewest
4-directional steps from `S` to `E`, or `-1` if unreachable.

## How it is fast

- **Bidirectional BFS, smaller frontier first.** Open grids search roughly
  half the area of a one-way BFS, a walled-in `S`/`E` pocket exhausts after
  a few layers instead of flooding the whole maze, and long corridors are
  walked from both ends at once.
- **First meeting is optimal.** The first time an expansion touches a cell
  visited by the other search, that cell must lie in the other frontier and
  no shorter path can exist, so the search stops mid-layer with distance
  `da + db + 1` instead of finishing the layer.
- **Zero-encoded flat grid.** One C-speed `bytes.translate` pass maps
  `.`/`#`/`S`/`E` to `0`/`1`/`2`/`3`, so the inner loop's open-cell test is
  just `if not v`. The stride is `C + 1`, keeping each row-ending newline as
  a wall between rows, and padded wall rows guard the top and bottom, so
  neighbour offsets (`-1`, `+1`, `-w`, `+w`) need no bounds checks.
- **Minimal everything else.** Headers are scanned byte by byte (no
  splitting the grid into lines), only `os` is imported, I/O is low-level
  `os.open`/`os.read`/`os.write`, and the process exits via `os._exit`
  after the output file is written and closed.

Deterministic: identical input always produces identical output.
