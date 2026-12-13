"""Exact finite checks of scheduling (Appendix G.3) and masks (Section 5.1).

This uses a synthetic occupancy pattern within a service. It exercises
the sampling inequalities without assuming independent service times.
It does not implement a quantum decoder. Run with Python 3.10 or later.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, perm, prod


def check_schedules():
    # Each of six one-square jobs gets one of four possible starts. Two
    # numbered positions at a start allow overlapping three-tick services.
    jobs, starts, capacity, duration = 6, 4, 2, 3
    places = starts*capacity
    ticks = starts+duration-1
    schedule = Counter()
    for assignment in permutations(range(places), jobs):
        times = tuple(slot//capacity for slot in assignment)
        schedule[times] += 1
    total = sum(schedule.values())
    assert total == perm(places, jobs)
    assert max(max(Counter(row).values()) for row in schedule) == capacity

    # Fill the spare slots with distinct dummy jobs and forget the numbering
    # within each start. The full balanced tables are equiprobable. After
    # restriction to the real jobs, the start vectors need not be uniform.
    full = {tuple(i//capacity for i in row) for row in permutations(range(places))}
    projected = Counter(row[:jobs] for row in full)
    assert set(projected) == set(schedule)
    assert all(count*len(full) == projected[row]*total for row, count in schedule.items())
    assert len(set(projected.values())) > 1
    # Modulo sampling from a single dyadic seed bounds the mass of EVERY
    # subset because it bounds the mass of each full table separately.
    num_seeds = 1 << (len(full)-1).bit_length()
    samples = Counter(i % len(full) for i in range(num_seeds))
    assert min(samples.values()) >= 1 and max(samples.values())*len(full) <= 2*num_seeds

    # A predetermined path hits square i on tick i. Two home marks are
    # independently chosen in the two half-grids. Check three offsets
    # (home, translated, home) of the service, averaging over all choices.
    side = 4
    cells = list(product(range(side), repeat=2))
    layouts = list(product(cells[:8], cells[8:], cells))

    def hit(layout, i, start):
        p, q, (a, b) = layout
        offset = i-start
        if offset not in range(duration):
            return False
        target = cells[(3*i+1) % len(cells)]
        if offset == 1:
            target = ((target[0]-a) % side, (target[1]-b) % side)
        return target in (p, q)

    counts = [[sum(hit(layout, i, start) for layout in layouts)
               for start in range(starts)] for i in range(jobs)]
    assert jobs == ticks
    assert all(sum(row) <= duration * len(layouts)//8 for row in counts)
    means = [Fraction(sum(row), starts*len(layouts)) for row in counts]
    subsets = 0
    largest = Fraction(0)
    for h in range(1, jobs//2 + 1):
        falling_factor = Fraction(places**h, perm(places, h))
        assert falling_factor <= 2**h
        joint_sum = Fraction(0)
        for group in combinations(range(jobs), h):
            numerator = sum(weight*prod(counts[i][row[i]] for i in group)
                            for row, weight in schedule.items())
            joint = Fraction(numerator, total*len(layouts)**h)
            independent = prod(means[i] for i in group)
            assert joint <= falling_factor*independent
            largest = max(largest, joint/independent)
            joint_sum += joint
            subsets += 1
        assert joint_sum <= (2*sum(means))**h/factorial(h)
    assert largest > 1  # Independence would underestimate some hit events.
    print(f"Injections {total}, balanced tables {len(full)}, dyadic seeds {num_seeds}")
    print(f"Local layouts {len(layouts)}, job subsets {subsets}, largest ratio {largest}")


def check_masks():
    # The five GF(4) linear forms represent the five one-dimensional
    # directions in GF(4)^2. Symbols are encoded as binary Pauli labels.
    times_alpha = [0, 2, 3, 1]  # alpha^2 = alpha + 1
    symbols = range(4)
    masks = [(x, y, x ^ y, x ^ times_alpha[y], x ^ times_alpha[times_alpha[y]])
             for x, y in product(symbols, repeat=2)]
    for i, j in combinations(range(5), 2):
        assert len({(q[i], q[j]) for q in masks}) == 16
    words = [v for v in product(symbols, repeat=5) if sum(map(bool, v)) <= 1]
    differences = {tuple(x ^ y for x, y in zip(p, r)) for p, r in product(words, repeat=2)}
    assert len(masks) == len(words) == 16
    assert len(differences) == sum(3**j * comb(5, j) for j in range(3))

    def sign(q, v):
        return (-1)**sum(bool(a and b and a != b) for a, b in zip(q, v))

    rows = [[sign(q, v) for q in masks] for v in differences if any(v)]
    assert all(sum(row) == 0 for row in rows)
    # Fresh keys cancel every cross term. Reuse leaves all diagonal sign
    # products nonzero, even if each single-time marginal is uniform.
    retained = 0
    for left, right in product(rows, repeat=2):
        assert sum(a*b for a, b in product(left, right)) == 0
        retained += int(sum(a*b for a, b in zip(left, right)) != 0)
    assert retained >= len(rows)
    print(f"Nonzero differences {len(rows)}, two-tick pairs {len(rows)**2}, "
          f"surviving pairs on reuse {retained}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("This check needs assertions enabled")
    check_schedules()
    check_masks()
