# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chenawa39-ctrl/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chenawa39-ctrl/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![score](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chenawa39-ctrl/makefun-mst-blitz/score.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![cpu time](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/chenawa39-ctrl/makefun-mst-blitz/cpu_us.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun competition "Minimum Spanning Tree Blitz: Fastest Solver Wins"](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) — an exact MST solver in Python 3.13 (standard library only), scored on CPU time over 8 hidden tests (up to 50,000 vertices / 100,000 edges per test, weights up to 2^62 − 1, answers that can exceed 2^63).

## How it works

`main.py` reads the graph from `/input/<id>.in` and writes the MST total weight (or `-1` when disconnected) to `/output/<id>.out`. Kruskal's algorithm, with the constant factors squeezed out:

- **Parse:** one C-level `split()` + `map(int, ...)` over the whole file, then slice the flat int list into three parallel lists (`u`, `v`, `w`). No per-edge Python loop, no tuple allocation.
- **Order:** `sorted(range(m), key=ws.__getitem__)` — the sort compares plain ints (weights) instead of `(w, u, v)` tuples, and no edge tuples are ever built. Measured faster than tuple sort and faster than sorting with a `key=lambda`.
- **Union-find:** iterative path halving + union by size, fully inlined in the scan loop (no `find()` call overhead), early exit after `n − 1` edges.
- **Fast paths:** `n == 1` → `0`; `m < n − 1` → `-1`.

Exact Python ints throughout — no floats, no 64-bit truncation.

## Measured speed (local, Python 3.13.18, CPU time, min of 9 interleaved runs)

| case | naive Kruskal baseline | this solver | speedup |
|---|---|---|---|
| practice test (17,600 v / 50,600 e) | 102.6 ms | 85.8 ms | ~1.20× |
| dense (390 v / 77,865 e) | 110.0 ms | 95.5 ms | ~1.15× |
| many repeated weights (27,720 v / 87,120 e, w ∈ {1,2,3}) | 133.5 ms | 81.1 ms | ~1.65× |
| random (50,000 v / 100,000 e) | 244.8 ms | 208.9 ms | ~1.17× |
| long chain (49,800 v) | 131.1 ms | 117.1 ms | ~1.12× |
| star (39,600 v) | 113.2 ms | 99.1 ms | ~1.14× |

Correctness: 300 randomized small graphs (loops, repeated edges, weights 0 / 2^53 / 2^62 − 1, disconnected cases) checked against an independent heap-Prim implementation and the naive Kruskal baseline — 0 mismatches; all 7 public examples pass.

## Layout

- `main.py` — the solver (the entrypoint)
- `LICENSE` — MIT
- `.makefun/` — freshness anchor + owner claim
