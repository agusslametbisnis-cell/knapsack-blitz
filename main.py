#!/usr/bin/env python3
"""0/1 Knapsack Blitz - exact solver, Python 3.13 stdlib only.

Reads the test batch from /input/<id>.in, writes answers to /output/<id>.out.
Input: T cases; each case: N W, then N lines "weight value".
Every case meets at least one of four bounds, so per case we pick the
cheapest exact method:
  * all usable items fit            -> sum of values
  * n * W small                     -> DP over capacities
  * n * total value small           -> DP over values (min weight per value)
  * n <= 30                         -> meet in the middle
"""
import bisect
import os


def dp_capacity(items, W):
    """items: list of (w, v). dp[c] = best value with capacity exactly <= c."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(dp[c], dp[c-w] + v) for c >= w; list comp is C-speed.
        dp[w:] = [a if a >= b else b
                  for a, b in zip(dp[w:], (x + v for x in dp[:W + 1 - w]))]
    return dp[W]


def dp_value(items, W, total_v):
    """dp[x] = min weight achieving value x (INF if unreachable)."""
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        # dp[x] = min(dp[x], dp[x-v] + w); INF + w stays huge, so unreachable
        # entries can never win the min.
        dp[v:] = [a if a <= b else b
                  for a, b in zip(dp[v:], (x + w for x in dp[:total_v + 1 - v]))]
    for x in range(total_v, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def _subsets(part, W):
    res = [(0, 0)]
    for w, v in part:
        res += [(sw + w, sv + v) for sw, sv in res if sw + w <= W]
    return res


def mitm(items, W):
    n = len(items)
    half = n // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    br = bisect.bisect_right
    for w, v in left:
        i = br(rw, W - w) - 1
        if i >= 0:
            t = v + rv[i]
            if t > ans:
                ans = t
    return ans


def solve_case(items, W):
    """items: list of (w, v) with 0 < w <= W and v > 0. Returns max value."""
    n = len(items)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # Estimated cell-update costs of the DP methods.
    cap_cost = n * W if W <= 5_000_000 else None
    val_cost = n * total_v
    if n <= 30:
        # Meet in the middle: ~2^(n/2) subsets per half.
        if cap_cost is None or cap_cost > (1 << (n // 2 + 4)):
            if val_cost > (1 << (n // 2 + 4)):
                return mitm(items, W)
    if cap_cost is not None and cap_cost <= val_cost:
        return dp_capacity(items, W)
    return dp_value(items, W, total_v)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    names.sort()
    in_name = names[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            w = nums[pos]
            v = nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
        out_lines.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(out_lines))
        f.write("\n")


if __name__ == "__main__":
    main()
