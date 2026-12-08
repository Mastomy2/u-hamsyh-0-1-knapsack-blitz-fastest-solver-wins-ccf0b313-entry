import os
from bisect import bisect_right


def solve_case(items, W):
    # items: list of (weight, value), usable only (w <= W, v > 0)
    n = len(items)
    if n == 0 or W <= 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    # NOTE: no dominance/dedupe pruning here. Single-item dominance is
    # NOT valid for 0/1 knapsack: e.g. (4,40) "dominates" (6,30), yet the
    # optimum for W=10 uses both (70, not 40). Only value-0 and overweight
    # items (already filtered by the caller) are safe to drop.
    if n == 1:
        return items[0][1]
    cap_cost = n * (W + 1)
    val_cost = n * (total_v + 1) + total_v
    mitm_cost = (1 << (n // 2 + 3)) if n <= 34 else 1 << 62
    # Only trust a method when its cost is within the guaranteed bounds
    # (n*W or n*V <= 2,000,000, or n <= 30 for MITM). Otherwise fall back
    # to the exact Pareto-frontier method instead of allocating a huge DP.
    best = cap_cost
    method = 0
    if val_cost < best:
        best = val_cost
        method = 1
    if mitm_cost < best:
        best = mitm_cost
        method = 2
    if best > 2000000:
        return frontier(items, W)
    if method == 0:
        return dp_capacity(items, W)
    if method == 1:
        return dp_value(items, W, total_v)
    return mitm(items, W)


def frontier(items, W):
    front = [(0, 0)]
    for w, v in items:
        cand = [(fw + w, fv + v) for fw, fv in front if fw + w <= W]
        merged = sorted(front + cand)
        new = []
        best = -1
        for fw, fv in merged:
            if fv > best:
                new.append((fw, fv))
                best = fv
        front = new
    return front[-1][1]


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        # Snapshot dp[0..W-w] first: a 0/1 item must not be reused.
        src = dp[:W + 1 - w]
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], src)]
    return dp[W]


def dp_value(items, W, total_v):
    INF = 1 << 62
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        src = dp[:total_v + 1 - v]
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], src)]
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def mitm(items, W):
    half = len(items) // 2
    left = subset_sums(items[:half])
    right = subset_sums(items[half:])
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def subset_sums(items):
    sums = [(0, 0)]
    for w, v in items:
        sums += [(sw + w, sv + v) for sw, sv in sums]
    return sums


def main():
    # The harness mounts the case at /input and /output; on drivers that
    # run the program on the host it instead names those directories in
    # MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR, so read the variables first
    # and fall back to the mount paths.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    path = in_dir + "/" + names[0]
    with open(path, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    idx = 0
    t = nums[idx]
    idx += 1
    out = []
    for _ in range(t):
        n0 = nums[idx]
        W = nums[idx + 1]
        idx += 2
        if n0 == 0 or W == 0:
            idx += 2 * n0
            out.append("0")
            continue
        items = []
        for _ in range(n0):
            w = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name
    try:
        with open(out_dir + "/" + stem + ".out", "w") as f:
            f.write("\n".join(out) + "\n")
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_dir + "/" + stem + ".out", "w") as f:
            f.write("\n".join(out) + "\n")


main()
