"""Multi-source Dijkstra over up to 32 directed weighted maps.

One pass over the integers builds each adjacency list; a binary heap
settles nodes in distance order. Answer per map: reachable count and
the sum of shortest distances from the nearest hub.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def solve(raw):
    it = iter(map(int, raw.split()))
    try:
        maps = next(it)
    except StopIteration:
        return ""
    lines = []
    for _ in range(maps):
        n, m, s = next(it), next(it), next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = next(it)
            adj[u].append((next(it), next(it)))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        reach = 0
        total = 0
        for d in dist:
            if d != INF:
                reach += 1
                total += d
        lines.append(f"{reach} {total}")
    return "\n".join(lines) + "\n"


def main():
    names = []
    if os.path.isdir("/input"):
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if not names:
        import sys

        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    os.makedirs("/output", exist_ok=True)
    for name in names:
        with open(os.path.join("/input", name), "rb") as fh:
            payload = fh.read()
        with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
            fh.write(solve(payload))


if __name__ == "__main__":
    main()
