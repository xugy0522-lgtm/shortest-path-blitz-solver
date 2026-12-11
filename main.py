import os
import sys
from heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        if u != v:  # a self-loop can never shorten a path (weights >= 0)
            adj[u].append((v, w))

    answers = [-1] * q
    by_source = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = 0
        else:
            lst = by_source.get(s)
            if lst is None:
                by_source[s] = [(t, qi)]
            else:
                lst.append((t, qi))

    # Stamp arrays: dist[v] is only meaningful while seen[v] == stamp, so a
    # new source needs no O(reached) reset pass, however many sources there
    # are. Targets are marked in a bytearray for O(1) settled checks.
    dist = [0] * n
    seen = [0] * n
    is_target = bytearray(n)
    stamp = 0
    pop = heappop
    push = heappush
    for s, queries in by_source.items():
        stamp += 1
        targets = list({t for t, _ in queries})
        for t in targets:
            is_target[t] = 1
        left = len(targets)
        seen[s] = stamp
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if is_target[u]:
                is_target[u] = 0
                left -= 1
                if not left:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != stamp:
                    seen[v] = stamp
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for t in targets:
            is_target[t] = 0
        for t, qi in queries:
            if seen[t] == stamp:
                answers[qi] = dist[t]

    return "\n".join(map(str, answers)).encode()


def main():
    in_dir = "/input"
    name = None
    try:
        for entry in os.listdir(in_dir):
            if entry.endswith(".in"):
                name = entry
                break
    except OSError:
        name = None
    if name is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        out = solve(f.read())
    out_path = os.path.join("/output", name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
