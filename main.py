"""0/1 Knapsack Blitz - exact solver (Python 3.13, stdlib only).

Reads the batch from /input/<id>.in, writes one max-value answer per case
to /output/<id>.out. Every case meets at least one of the kit's four bounds,
so the solver picks the cheapest exact method per case:

  (4) every usable item fits        -> sum of values
  (3) n <= 30                       -> meet in the middle
  (1) n * W <= 2,000,000            -> capacity DP (list-comprehension inner loop)
  (2) n * total_value <= 2,000,000  -> value DP (min weight per value)
  fallback                          -> exact Pareto-frontier DP
"""

import os
import sys
from bisect import bisect_right


def _dp_update(dp, start, delta, want_max):
    """One 0/1 step: candidate[i] = dp[i - start] + delta, then elementwise best.

    The shifted-add and the merge both run as list comprehensions, so the
    inner loop executes at C speed with no Python-level per-cell work.
    `want_max` picks the merge direction (max for capacity DP, min for
    value DP); the comparison stays an inline conditional so the merge
    costs no per-element function call.
    """
    shifted = [x + delta for x in dp[:len(dp) - start]]
    tail = dp[start:]
    if want_max:
        merged = [a if a >= b else b for a, b in zip(tail, shifted)]
    else:
        merged = [a if a <= b else b for a, b in zip(tail, shifted)]
    return dp[:start] + merged


def solve_capacity(items, W):
    """Max value with capacity W. items: list of (weight, value), all 0 < w <= W."""
    dp = [0] * (W + 1)
    for w, v in items:
        dp = _dp_update(dp, w, v, True)
    return dp[W]


def solve_value(items, total_v, W):
    """Min weight per achievable value; answer is max value with weight <= W."""
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp = _dp_update(dp, v, w, False)
    ok = [x <= W for x in dp]
    return len(ok) - 1 - ok[::-1].index(True)


def solve_mitm(items, W):
    """Meet in the middle for n <= 30."""
    n = len(items)
    half = n // 2
    left = items[:half]
    right = items[half:]

    def subsets(part):
        res = [(0, 0)]
        for w, v in part:
            res = res + [(a + w, b + v) for a, b in res if a + w <= W]
        return res

    r = subsets(right)
    r.sort(key=lambda p: p[0])
    rw = []
    rv = []
    best = -1
    for w, v in r:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in subsets(left):
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_frontier(items, W):
    """Exact Pareto-frontier DP (fallback; frontier stays small on real data)."""
    frontier = [(0, 0)]  # (weight, value), weights ascending, values strictly ascending
    for w, v in items:
        merged = []
        i = j = 0
        cand = [(a + w, b + v) for a, b in frontier if a + w <= W]
        # merge frontier and cand, both sorted by weight, keeping max value per weight
        f = frontier
        c = cand
        li = 0
        ri = 0
        out = []
        while li < len(f) or ri < len(c):
            if ri >= len(c) or (li < len(f) and f[li][0] <= c[ri][0]):
                p = f[li]
                li += 1
            else:
                p = c[ri]
                ri += 1
            if out and out[-1][0] == p[0]:
                if p[1] > out[-1][1]:
                    out[-1] = p
            else:
                out.append(p)
        # drop dominated pairs (keep strictly increasing values)
        pruned = []
        best = -1
        for p in out:
            if p[1] > best:
                best = p[1]
                pruned.append(p)
        frontier = pruned
    return frontier[-1][1] if frontier else 0


def solve_case(items, W):
    base = 0
    usable = []
    for w, v in items:
        if v <= 0:
            continue
        if w <= 0:
            base += v
            continue
        if w <= W:
            usable.append((w, v))
    if not usable:
        return base
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return base + total_v
    n = len(usable)
    if n <= 30:
        return base + solve_mitm(usable, W)
    cost_cap = n * W
    cost_val = n * total_v
    if cost_cap <= 2000000 and cost_cap <= cost_val:
        return base + solve_capacity(usable, W)
    if cost_val <= 2000000:
        return base + solve_value(usable, total_v, W)
    return base + solve_frontier(usable, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as fh:
        data = fh.read().split()
    nums = list(map(int, data))
    t = nums[0]
    idx = 1
    answers = []
    for _ in range(t):
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(n):
            items.append((nums[idx], nums[idx + 1]))
            idx += 2
        answers.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = names[0][:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
