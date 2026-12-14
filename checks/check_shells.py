"""Exhaust the first-use count of Theorem 10 on four surviving tiles.

One port per incident catalog edge lets simultaneous uses at a tile
act on disjoint sites. Each edge is absent, unused, or has a nonempty
use pattern over the prefix and the two subsequent layers.
"""

from itertools import combinations, product


TILES = range(4)
EDGES = tuple(combinations(TILES, 2))
TAIL = (2, 4)
INF = 10


def distances(graph, centers):
    """Graph distance from previously reported endpoints, including infinity."""
    d = [0 if v in centers else INF for v in TILES]
    for _ in range(3):
        for a, b in graph:
            d[a] = min(d[a], d[b] + 1)
            d[b] = min(d[b], d[a] + 1)
    return d


def counts(states, graph, tick):
    old = {v for edge, state in zip(EDGES, states)
           if state > 0 and state & (tick - 1) for v in edge}
    d = distances(graph, old)
    shells = [0] * len(EDGES)
    for (a, b), state in zip(EDGES, states):
        if state <= 0 or not state & tick:
            continue
        x, y = sorted((d[a], d[b]))
        if x != y:
            assert y == x + 1 and not state & (tick - 1)
            shells[x] += 1
    return shells


def main():
    histories = tests = outer = 0
    for states in product(range(-1, 8), repeat=len(EDGES)):
        # -1 means absent, 0 means available but unused.
        s = sum(state > 0 for state in states)
        if not s:
            continue
        histories += 1
        graph = [e for e, state in zip(EDGES, states) if state >= 0]
        rows = [counts(states, graph, tick) for tick in TAIL]
        for k in (1, 2):
            p = (s - 1) // (len(TAIL) * k)
            assert min(min(row[:p + 1]) for row in rows) < k
            if p and min(min(row[:p]) for row in rows) >= k:
                outer += 1
            tests += 1
    assert histories == 9**6 - 2**6 and outer > 0
    print(f"Shell counts: {histories:,} histories, {tests:,} tests, "
          f"{outer:,} requiring the outermost shell")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    main()
