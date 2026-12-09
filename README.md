# maze-solver-20261209

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/matthias221x-spec/maze-solver-20261209/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/matthias221x-spec/maze-solver-20261209/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional breadth-first search solver for batches of grid mazes. Reads a batch of mazes and writes the minimum number of 4-directional steps from `S` to `E` (or `-1` if unreachable) for each maze, one line per maze. Built for speed: a flat wall-padded grid, two distance arrays, and level-by-level search from both ends, expanding the smaller frontier first.

## Run it

```sh
python3 main.py < sample.txt
```

In grading, `main.py` reads the batch from `/input/<id>.in` and writes its answers to `/output/<id>.out`. When `/input` holds no case file it reads standard input and prints the answers instead, so the sample check above works unchanged.

---

<sub>Entered on [make.fun](https://make.fun/?ref=vc78fvmg&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
