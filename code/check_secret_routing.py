"""Finite checks for Appendix F.2–F.5. Run with Python 3.10+.

The simulation uses cyclic coordinates and unit-cost lane edges. It tests
SWAP schedules with distinct labels, including unused slots, and checks
load estimates by exact enumeration. It does not compile tiles, simulate
a quantum code or validate asymptotic constants.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, log
from random import Random


def cycle_order(n):
    """Successive port positions of the label starting at position zero."""
    return list(range(0, n, 2)) + list(reversed(range(1, n, 2)))


def pairs(chain, parity):
    return list(zip(chain[parity::2], chain[parity + 1::2]))


def check_cycles():
    cases = 0
    for n in range(1, 65):
        tokens = list(range(n))
        for i in range(n):
            assert tokens[0] == cycle_order(n)[-i]
            for parity in range(2):
                for u, v in pairs(range(n), parity):
                    tokens[u], tokens[v] = tokens[v], tokens[u]
            cases += 1
        assert tokens == list(range(n))
    return cases


def layout(side, z, d, rng):
    """Return one chain per batch and the storage positions along it."""
    if d >= z:
        path = [(side, "path", 0, j) for j in range(z)]
        return [(path, list(path))]
    h = d // 2
    r = ceil(z / h)
    assert d % 2 == 0 and r <= d // 4
    rows = [rng.choice(range(i, d, r)) for i in range(r)]
    a, b = rng.randrange(d), rng.randrange(d)

    def site(lane, row, col):
        return side, lane, (a + row) % d, (b + col) % d

    batches = []
    for i, row in enumerate(rows):
        chain = [site("port", u, 0) for u in range(row + 1)]
        storage = [site("store", row, v) for v in range(d)]
        assert d + 1 <= len(chain + storage) <= 2 * d
        batches.append((chain + storage, rng.sample(storage, min(h, z - i*h))))
    return batches


def trial(z, da, db, rng):
    left, right = layout(0, z, da, rng), layout(1, z, db, rng)
    sites = sorted({p for chain, _ in left + right for p in chain})
    labels = dict(zip(sites, range(len(sites))))
    initial = labels.copy()
    ports = (left[0][0][0], right[0][0][0])
    marked = [labels[p] for _, slots in left for p in slots]
    assert len(marked) == len(set(marked)) == z
    marked_set = set(marked)
    logbook = []

    def tick(swaps):
        if not swaps:
            return
        assert len({p for uv in swaps for p in uv}) == 2 * len(swaps)
        for u, v in swaps:
            if u[0] != v[0]:
                assert (u, v) == ports
            else:
                d = (da, db)[u[0]]
                distance = sum(min(abs(a-b), d-abs(a-b)) for a, b in zip(u[2:], v[2:]))
                assert distance + (u[1] != v[1]) == 1
            labels[u], labels[v] = labels[v], labels[u]
        logbook.append(swaps)

    def place(chain, desired):
        """Complete a partial assignment and route it by adjacent swaps."""
        rank = {token: i for i, pos in enumerate(chain)
                if pos in desired for token in [desired[pos]]}
        free = iter(i for i, pos in enumerate(chain) if pos not in desired)
        for pos in chain:
            if labels[pos] not in rank:
                rank[labels[pos]] = next(free)
        for step in range(len(chain)):
            tick([(u, v) for u, v in pairs(chain, step % 2)
                  if rank[labels[u]] > rank[labels[v]]])
        assert all(labels[pos] == value for pos, value in desired.items())

    i = j = a = b = pauses = 0
    for t in range(z):
        src, outgoing = left[i]
        dst, incoming = right[j]
        if not a:
            assert set(marked[t:t+len(outgoing)]) == {labels[p] for p in outgoing}
            order = cycle_order(len(src))
            place(src, {src[order[-u]]: labels[p] for u, p in enumerate(outgoing)})
            pauses += int(b != 0)
        if not b:
            assert not any(labels[p] in marked_set for p in dst)
        assert labels[src[0]] == marked[t] and labels[dst[0]] not in marked_set
        tick([ports])
        for parity in range(2):
            tick(pairs(src, parity) + pairs(dst, parity))
        a += 1
        b += 1
        if a == len(outgoing):
            assert not any(labels[p] in marked_set for p in src)
            i, a = i + 1, 0
        if b == len(incoming):
            place(dst, dict(zip(incoming, marked[t+1-b:t+1])))
            pauses += int(a != 0)
            j, b = j + 1, 0
    assert [labels[p] for _, slots in right for p in slots] == marked
    assert len(logbook) <= 16*z
    # Test inversion on a random partial schedule with all labels retained.
    stop = rng.randrange(1, len(logbook) + 1)
    state = initial.copy()
    prefix = logbook[:stop]
    for layer in prefix + prefix[::-1]:
        for u, v in layer:
            state[u], state[v] = state[v], state[u]
    assert state == initial
    return pauses, len(logbook)


def check_shifts():
    count = 0
    for d in range(2, 34, 2):
        fold = list(range(d // 2)) + list(reversed(range(d // 2)))
        assert all(abs(fold[j] - fold[j-1]) <= 1 for j in range(d))
        for delta in range(d):
            storage = list(range(d))
            buffer = list(range(d, 2*d))
            for _ in range(delta):
                for j in range(d):
                    k = (j + 1) % d
                    storage[j], buffer[k] = buffer[k], storage[j]
                storage, buffer = buffer, storage
            assert all(storage[(j + delta) % d] == j for j in range(d))
            count += 1
    return count


def check_loads():
    """F.4 on a 12 by 12 grid with one short last batch.

    The same three coordinates are hit every tick. Active charges use
    the translated row/column union. Waiting charges include every row.
    Verify both raw means and both truncated means with integer sums.
    """
    d, z, r = 12, 13, 3
    pools = [range(i, d, r) for i in range(r)]
    hits = [(0, 0), (0, 2), (5, 0)]
    raw_active = clipped_active = raw_wait = clipped_wait = count = 0
    num_rows = (d // r)**r
    for a, b in product(range(d), repeat=2):
        subtotal = 0
        for rows in product(*pools):
            selected = [(row + a) % d for row in rows]
            active = d * sum(y == b or x == row
                             for row in selected for x, y in hits)
            waits = [d*r*sum(x == row for x, _ in hits) for row in selected]
            subtotal += sum(waits)
            raw_active += active
            clipped_active += min(active, z)
            raw_wait += sum(waits)
            clipped_wait += sum(min(w, d) for w in waits)
            count += 1
        assert subtotal == num_rows * len(hits) * r**2
    exposure = len(hits) * r*d
    assert raw_active*d*d == count * exposure * (2*d-1)
    assert raw_wait*d == count * exposure * r
    assert clipped_active <= raw_active and clipped_wait <= raw_wait
    return count, Fraction(clipped_active, count*z), Fraction(clipped_wait, count*d)


def check_parameters():
    count = 0
    for d in range(12, 130, 2):
        for z in range(d+1, d//2 * (d//4) + 1):
            r = ceil(2*z / d)
            assert 2*z <= r*d <= 3*z
            for ratio in (3, 8, 64, 1024):
                length = z * ratio
                assert r*log(length/z) >= log(length/d)
                assert length/(1+d*d/length) <= (length/d)**2
                count += 1
    return count


def main():
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    print(f"Port arrivals {check_cycles()}, cyclic shifts {check_shifts()}")
    rng = Random(137)
    trials = pauses = depth = 0
    for z in range(13, 34):
        sides = [z] + [d for d in range(12, z, 2) if ceil(2*z/d) <= d//4]
        for da, db in product(sides, repeat=2):
            p, h = trial(z, da, db, rng)
            trials += 1
            pauses += p
            depth = max(depth, h)
    print(f"Transfers {trials}, asynchronous batch changes {pauses}, max layers {depth}")
    n, active, waiting = check_loads()
    print(f"Layouts {n}, mean clipped active load {active}, waiting load {waiting}")
    print(f"Parameter cases {check_parameters()}")


if __name__ == "__main__":
    main()
