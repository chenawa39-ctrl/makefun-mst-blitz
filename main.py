"""Minimum Spanning Tree Blitz: fastest exact solver (Python 3.13, stdlib only).

Reads the graph from /input/<id>.in, writes the MST total weight (or -1 when
the graph is not connected) to /output/<id>.out.

Algorithm: Kruskal with an index sort.
  * Parse: one C-level split + map(int) over the whole file, then slice the
    flat int list into three parallel lists (u, v, w) -- no per-edge Python
    loop, no tuple allocation.
  * Order: sorted(range(m), key=ws.__getitem__) -- the sort compares plain
    ints (the weights) instead of tuples, which is measurably faster than
    sorting (w, u, v) tuples or sorting with a key lambda. No edge tuples
    are ever built.
  * Union-find: iterative path halving + union by size, fully inlined in the
    scan loop (no find() call overhead), early exit after n-1 edges taken.
  * Fast paths: n == 1 -> 0; m < n - 1 -> -1 (too few edges to connect).

Correctness notes: exact Python ints throughout (weights up to 2**62 - 1,
answer may exceed 2**63); loops and repeated edges are handled naturally
(a loop's ends always share a root); isolated vertices are detected because
fewer than n - 1 edges can ever be taken.
"""

import os


def solve_file(path):
    with open(path, "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    ws = nums[4::3]
    us = nums[2::3]
    vs = nums[3::3]
    order = sorted(range(m), key=ws.__getitem__)
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        w = ws[i]
        u = us[i]
        v = vs[i]
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        rv = v
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main(input_dir=None, output_dir=None):
    # Under the process driver the mounts are stand-ins named by these
    # variables; in the docker sandbox they are unset and /input, /output
    # are the real mounts (same fallback the house null entry uses).
    if input_dir is None:
        input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(input_dir)
    name = names[0]
    ans = solve_file(os.path.join(input_dir, name))
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
