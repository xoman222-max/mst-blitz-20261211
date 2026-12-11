import os
import sys


def solve_from_bytes(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Edges as (w, u, v): the slices, zip and sort all run at C speed,
    # and sorting tuples orders by weight first (exact ints, never float).
    edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        if u != v:
            if sz[u] < sz[v]:
                u, v = v, u
            par[v] = u
            sz[u] += sz[v]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        ans = solve_from_bytes(data)
        out_id = name[:-3] if name.endswith(".in") else name
        with open("/output/" + out_id + ".out", "w") as f:
            f.write(str(ans) + "\n")
    else:
        # Local testing only: the grader always mounts /input.
        ans = solve_from_bytes(sys.stdin.buffer.read())
        sys.stdout.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
