"""Exhaust a small family of schedules for the cut in Appendix D.3.

The same attack clears the rectangles on the newly arrived report at
each slot. A surviving tensor path only defeats this cut certificate.
This finite grid does not test the theorem's asymptotic budget range.
"""

from itertools import combinations, product


SIDE = 6
N = SIDE**2
TICKS = 4
SITES = range(N)
LAYERS = range(TICKS)
BUDGET = 32


def region(i):
    row, col = divmod(i, SIDE)
    return 2 * (row // 3) + col // 3


RECTANGLES = tuple({i for i in SITES if region(i) == t} for t in LAYERS)
SEAMS = {i for i in SITES if any(x in (2, 3) for x in divmod(i, SIDE))}


def ordinary(t, axis):
    """Use equal-parity nearest-neighbor pairs along the chosen axis."""
    step = (SIDE, 1)[axis]
    for i in SITES:
        pos = divmod(i, SIDE)[axis]
        if pos % 2 == t % 2 and pos + 1 < SIDE:
            yield i, i + step


def layout(edge, uses, axes):
    """Each used extra pair preempts both incident local gates."""
    layers = []
    for t in LAYERS:
        occupied = set(edge) if uses[t] else set()
        pairs = [edge] if uses[t] else []
        pairs.extend((i, j) for i, j in ordinary(t, axes[t])
                     if i not in occupied and j not in occupied)
        assert 2 * len(pairs) == len({v for pair in pairs for v in pair})
        layers.append(pairs)
    return layers


def clear(edge, uses, delay):
    """Sweep one rectangle per slot. React only to the arriving report."""
    cuts = []
    for t in LAYERS:
        erased = SEAMS | RECTANGLES[t]
        if t >= delay and uses[t - delay]:
            for i in edge:
                erased.update(RECTANGLES[region(i)])
        assert len(erased) <= BUDGET
        cuts.append(erased)
    return cuts


def connected(layers, cuts):
    """Test undirected tensor connectivity without assigning cut times.

    A vertex (t,i) is the whole local gate on site i at tick t. Identify
    vertices on the same two-wire gate. Join consecutive gates exactly
    where an intervening wire segment survives. Merge all input terminals
    since any one of them may witness a path to any surviving output.
    """
    parent = list(range(N * TICKS))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(i, j):
        parent[root(i)] = root(j)

    for i in SITES:
        join(0, i)
    for t in LAYERS:
        base = N * t
        for i, j in layers[t]:
            join(base + i, base + j)
        if t:
            for i in SITES:
                if i not in cuts[t - 1]:
                    join(base - N + i, base + i)
    return any(root((TICKS - 1) * N + i) == root(0)
               for i in SITES if i not in cuts[-1])


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    assert len(SEAMS) == 20
    edges = [(i, j) for i, j in combinations(sorted(set(SITES) - SEAMS), 2)
             if region(i) != region(j)]
    words = list(product(range(2), repeat=TICKS))
    connected_count = [0, 0]
    total = 0
    for edge, uses in product(edges, words):
        cuts = [clear(edge, uses, delay) for delay in (0, 1)]
        for axes in words:
            layers = layout(edge, uses, axes)
            immediate, late = (connected(layers, cut) for cut in cuts)
            assert not immediate
            # In this family a first use on the final tick can carry a
            # survivor out of the final rectangle to any earlier one.
            assert late == (uses == (0, 0, 0, 1)
                            and any(region(i) == TICKS - 1 for i in edge))
            connected_count[0] += immediate
            connected_count[1] += late
            total += 1
    assert total == 24576
    assert connected_count == [0, 768]

    # Concrete witness. Let all other gates be identities and SWAP
    # the bottom-right and top-left corners in the last layer.
    edge, uses = (0, N - 1), (0, 0, 0, 1)
    for delay in (0, 1):
        cuts = clear(edge, uses, delay)
        assert all(N - 1 not in erased for erased in cuts[:-1])
        assert (0 not in cuts[-1]) == (delay == 1)
    print(f"Cases {total}, peak budget {BUDGET}/{N}")
    print(f"Connected with immediate reports {connected_count[0]}, "
          f"with one-tick delay {connected_count[1]}")


if __name__ == "__main__":
    main()
