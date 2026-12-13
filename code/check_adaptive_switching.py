"""Finite checks for Appendix H.3. Run with python -I -B check_adaptive_switching.py.

The unnormalized Bell kets have squared norm two. Integer contractions keep
all the teleportation checks exact. No code simulation or noise model is used.
"""

from itertools import product
from fractions import Fraction


BITS = range(2)
LABELS = range(4)


def bell(label, a, b):
    """Amplitude times sqrt(2) for (I tensor X^x Z^z) |Phi+>."""
    x, z = label >> 1, label & 1
    return (-1) ** (a * z) if b == (a ^ x) else 0


def bell_sign(label, basis):
    """Calculate a two-site expectation by direct matrix multiplication."""
    op = {"X": ((0, 1), (1, 0)), "Y": ((0, -1j), (1j, 0)),
          "Z": ((1, 0), (0, -1))}[basis]
    val = sum(bell(label, a, b) * op[a][c] * op[b][d] * bell(label, c, d)
              for a, b, c, d in product(BITS, repeat=4))
    assert val in (2, -2)
    return 1 if val == 2 else -1


def test_copies():
    assert [bell_sign(0, b) for b in "XYZ"] == [1, -1, 1]
    count, rates = 0, []
    for labels in product(LABELS, repeat=2):
        detected = 0
        for copy, basis in product(BITS, "XYZ"):
            detected += bell_sign(labels[copy], basis) != bell_sign(0, basis)
            count += 1
        assert detected == 2 * sum(lab != 0 for lab in labels)
        if labels != (0, 0):
            rates.append(Fraction(detected, 6))
    assert min(rates) == Fraction(1, 3)
    return count, min(rates)


def contraction_check():
    """Three links, simultaneous inner projections, then teleport an input.

    Compare both columns of the corrected map up to one common sign, so
    relative phase and the action on a reference are tested as well.
    """
    count = 0
    for p, q, r, u, v in product(LABELS, repeat=5):
        pair = [[sum(bell(p, a, b) * bell(q, c, d) * bell(r, e, f)
                     * bell(u, b, c) * bell(v, d, e)
                     for b, c, d, e in product(BITS, repeat=4))
                 for f in BITS] for a in BITS]
        assert sum(x ** 2 for row in pair for x in row) == 2
        for w in LABELS:
            raw = [[sum(bell(w, i, a) * pair[a][f] for a in BITS)
                    for i in BITS] for f in BITS]
            # Inverse of the known byproduct for a perfect resource.
            good = u ^ v ^ w
            corrected = tuple(sum(bell(good, j, f) * raw[f][i] for f in BITS)
                              for j, i in product(BITS, repeat=2))
            want = tuple(bell(p ^ q ^ r, i, j) for j, i in product(BITS, repeat=2))
            assert corrected in (want, tuple(-x for x in want))
            count += 1
    return count


D = 4
TILE = 12


def physical(x, y, axis, direction, incoming, copy):
    """One 2x2 square per network and per preimage of a folded tile."""
    a, b = min(x, D - 1 - x), min(y, D - 1 - y)
    cell = 2 * (x >= D // 2) + (y >= D // 2)
    lane = 2 * axis + direction
    # Incoming halves at opposite corners, outgoing at the other two.
    return (TILE * a + 2 * lane + copy,
            TILE * b + 2 * cell + (copy if incoming else 1 - copy))


def axis_point(axis, line, index):
    return (index, line) if axis == 0 else (line, index)


def edges_and_tests(pattern):
    """Reserve the tested halves, then expose all remaining half locations."""
    used, tested, links = set(), set(), {}
    for axis, direction, line, i in product(BITS, BITS, range(D), range(D)):
        tested_copy = (pattern >> (i % 2)) & 1
        for copy in BITS:
            start = axis_point(axis, line, i)
            end = axis_point(axis, line, (i + 1) % D)
            a = physical(*start, axis, direction, False, copy)
            b = physical(*end, axis, direction, True, copy)
            assert a not in used and b not in used and a != b
            used.update([a, b])
            if tested_copy == copy:
                tested.update([a, b])
            else:
                links[axis, direction, line, i] = (a, b)
    assert len(used) == D * D * 16 == 2 * len(tested)
    return tested, links


def verify_layer():
    """All home layouts, destinations and four local test patterns.

    Since D is even the four alternating copy patterns realize all four
    incoming and outgoing survivor choices at each interior vertex.
    """
    count = swaps = endpoints = 0
    for pattern in range(4):
        tested, edges = edges_and_tests(pattern)
        for x0, x1, y0, y1, col, row in product(range(2), range(2, 4),
                                               *[range(D)] * 4):
            used = set(tested)
            for i, (x, y) in enumerate(((x0, y0), (x1, y1))):
                dest = (row + i) % D
                for axis, line, start, end in ((1, x, y, dest), (0, dest, x, col)):
                    if start == end:
                        continue
                    for direction in BITS:
                        chain = [edges[axis, direction, line, (start + j) % D]
                                 for j in range((end - start) % D)]
                        for site in (chain[0][0], chain[-1][1]):
                            assert site not in used
                            used.add(site)
                            endpoints += 1
                        for (_, a), (b, _) in zip(chain, chain[1:]):
                            assert a not in used and b not in used
                            assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
                            used.update([a, b])
                            swaps += 1
            count += 1
    return count, swaps, endpoints


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    trials, rate = test_copies()
    count = contraction_check()
    layers, inner, endpoints = verify_layer()
    assert (trials, count, layers, inner, endpoints) == (96, 4096, 4096, 24576, 49152)
    print(f"Pauli test cases {trials}, minimum detection {rate}")
    print(f"Three-link teleportation maps {count}")
    print(f"Physical measurement layers {layers}, disjoint adjacent "
          f"Bell measurements {inner}, untouched endpoints {endpoints}")


if __name__ == "__main__":
    main()
