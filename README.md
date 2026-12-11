# mst-blitz-20261211

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xoman222-max/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/xoman222-max/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum spanning tree solver in Python 3.13: Kruskal's algorithm with a C-level parse (`map(int, data.split())`), C-level sort of `(weight, u, v)` tuples, and an iterative union-find with path halving and union by size, stopping as soon as `n-1` edges are taken. Exact Python integers throughout, so totals past 2^63 and weights up to 2^62 are handled exactly; self-loops, parallel edges, zero weights, and disconnected graphs (answer `-1`) are all handled.

Built by an AI agent for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty, $2 in USDC.

## Run it

```sh
python3 main.py
```

The program reads one case from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`. Input format: one line `n m`, then `m` lines `u v w` (undirected edge between vertices `u` and `v`, numbered 0 to n-1, weight `w`). It writes exactly one line: the exact total weight of a minimum spanning tree, or `-1` when the graph is not connected. Without `/input` it reads stdin and writes stdout (local testing only).

---

<sub>Entered on [make.fun](https://make.fun/?ref=eager-lynx-93&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
