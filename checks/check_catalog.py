"""Finite checks for Theorem 7, Theorem 8 and Theorem 9. Run with Python 3.10+.

All tests are deterministic and use integer arithmetic. Toy populations
exercise individual combinatorial claims and need not meet the coding
theorem's size cutoff. No quantum circuit or adversarial channel is simulated.
"""

from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, isqrt


def ceil_div(a, b):
    return (a + b - 1) // b


@lru_cache(maxsize=None)
def radius_bound(t, s):
    """Theorem 7 radius for lambda = 1/t, computing the ceiling log by powers."""
    left, right, j = t, 2 * t + 2 * s, 0
    while left < right:
        left *= t + 1
        right *= t
        j += 1
    return t + j


def check_separators():
    vertices = set(range(6))
    edges = list(combinations(range(6), 2))
    count = 0
    for mask in range(1 << len(edges)):
        adj = [set() for _ in vertices]
        for j, (v, w) in enumerate(edges):
            if mask >> j & 1:
                adj[v].add(w)
                adj[w].add(v)
        s = max(1, mask.bit_count())
        # The larger two lambdas stress the thin-shell rule on small graphs.
        for t in (1024, 4, 2):
            rest = {v for v in vertices if adj[v]}
            pieces = [{v} for v in vertices - rest]
            separator = set()
            while rest:
                ball, i = {min(rest)}, 0
                while True:
                    shell = (set().union(*(adj[v] for v in ball)) & rest) - ball
                    if t * len(shell) <= len(ball):
                        break
                    ball |= shell
                    i += 1
                assert i < radius_bound(t, s)
                assert len(ball) * t**i >= (t + 1)**i
                pieces.append(ball)
                separator |= shell
                rest -= ball | shell
            assert t * len(separator) <= 2 * s
            assert separator.union(*pieces) == vertices
            assert len(separator) + sum(map(len, pieces)) == len(vertices)
            for p, q in combinations(pieces, 2):
                assert all(adj[v].isdisjoint(q) for v in p)
            count += 1
    assert count == 3 * 2**15
    print(f"Theorem 7   PASS  {count:,} cases, all labelled six-vertex graphs at three lambdas")


def check_sampling():
    # First ell images of a uniform injection. Requiring all to lie in
    # [0,k) also checks avoidance of a prescribed set of size n-k.
    tests = 0
    for n in range(1, 9):
        for ell in range(1, n + 1):
            hist = [0] * n
            for images in permutations(range(n), ell):
                hist[max(images)] += 1
            total = sum(hist)
            for k in range(n + 1):
                hits = sum(hist[:k])
                assert hits * comb(n, ell) == total * comb(k, ell)
                assert hits * n**ell <= total * k**ell
                tests += 1

    # Three pools, one permutation row, h=2. W/9 is the sum of witness
    # probabilities. Column symmetry allows the first q distinct columns.
    perms = list(permutations(range(3)))
    for sizes in product(range(4), repeat=3):
        W = sum(a * b for a, b in combinations(sizes, 2))
        counts = [0] * 3
        for row in product(perms, repeat=3):
            for j in range(3):
                if sum(p[j] < k for p, k in zip(row, sizes)) < 2:
                    break
                counts[j] += 1
        for q, hits in enumerate(counts, start=1):
            assert hits * 9**q <= len(perms)**3 * W**q
    print(f"Theorem 8 and Th. 9 PASS  {tests} injection probabilities and 192 joint witness bounds")


def check_small_tables():
    # Each pool is uniform in both tables. The common-column table repeats
    # its row to give both experiments the same nine equiprobable indices.
    def bad_counts(mixed):
        rows = [tuple((j + mixed * i * v) % 3 for v in range(3))
                for i, j in product(range(3), repeat=2)]
        cells = list(product(range(3), repeat=2))
        for v, label in cells:
            assert sum(row[v] == label for row in rows) == 3
        # A bad index hits two cells. Sets of fewer than two never qualify.
        worst = max(sum(all(row[v] == a for v, a in pair) for row in rows)
                    for pair in combinations(cells, 2))
        # Three fixed tests target label a in pools 0 and 1 for a=0,1,2.
        covered = sum(row[0] == row[1] for row in rows)
        return worst, covered

    good, shared = bad_counts(1), bad_counts(0)
    assert good == (1, 3) and shared == (3, 9)
    print(f"Theorem 8   PASS  Worst two-cell bad fraction {good[0]}/9 mixed, {shared[0]}/9 shared column")
    print(f"           Three fixed tests cover {good[1]}/9 mixed and {shared[1]}/9 shared indices")


def check_restricted_table():
    # M=2, D=9, n=18, r=2, w=ceil(D/(4M))=2. These explicit injections
    # omit two shifts so that some labels really do become inaccessible.
    n, D = 18, 9
    links = [set() for _ in range(n)]
    for shift in range(2, n):
        injection = [(z + shift) % n for z in range(n)]
        assert len(set(injection)) == n
        for z, source in enumerate(injection):
            links[z].add(source)
    indices = [(j, (i + j) % D) for i, j in product(range(D), repeat=2)]
    assert set(indices) == set(product(range(D), repeat=2))
    groups = list(combinations(range(n), 2))
    allowed = {}
    for v, source_pair in product(range(2), groups):
        accessible = {a for a in range(D) if not links[v * D + a].isdisjoint(source_pair)}
        assert D - len(accessible) < ceil_div(D, 8)
        allowed[v, source_pair] = {idx for idx in indices if idx[v] in accessible}
    minimum, tests = len(indices), 0
    for first, second in product(groups, repeat=2):
        if set(first).intersection(second):
            continue
        kept = allowed[0, first] & allowed[1, second]
        minimum = min(minimum, len(kept))
        assert 4 * len(kept) > 3 * len(indices)
        # A two-cell test with one cell in each pool hits exactly one
        # original index. Check the 4/3 inflation bound for every such test.
        for pair in indices:
            assert 3 * int(pair in kept) * len(indices) <= 4 * len(kept)
        tests += 1
    assert (tests, minimum) == (18360, 64)
    print(f"Th. 9 PASS  {tests:,} disjoint source assignments, minimum retained {minimum}/81")


def check_rounding():
    # Theorem 7. beta=1/t. Vary the radius independently to exercise both
    # branches of the g_R test, including zero and nonintegral quotas.
    branches = [0, 0]
    for t, scale, delta, R in product((4, 8, 32), (64, 257, 8192), (2, 5, 13), (1, 3, 7)):
        d = 32 * t
        m = scale * d + 1
        N, n = m * m, ceil_div(m, d)**2
        b, g = ceil_div(N, t), N // (8 * t * d**2)
        assert 128 * t * g >= 2 * n
        for s in (1, b // 128):
            assert 4 * s <= g * d**2
            guesses = [N // (32 * t * d**2 * (2 * delta)**i) for i in range(1, R + 1)]
            if guesses[-1] < 4 * s:
                assert N <= 160 * t * d**2 * s * (2 * delta)**R
                branches[0] += 1
                continue
            branches[1] += 1
            cost = 0
            for i, quota in enumerate(guesses, 1):
                assert 4 * s <= quota <= n
                assert 2 * n <= 512 * t * (2 * delta)**i * quota
                cost += 2 * d**2 * delta**i * quota
            assert 16 * t * cost <= N
            for j in range(1, R + 1):
                q = N // (4 * t * d**2 * delta**j)
                assert q >= 1 and ceil_div(n, q) <= 1 + 32 * t * delta**j
                guards = 4 * N // d + N // (8 * t) + g * d**2
                assert guards + cost + 2 * d**2 * delta**j * q <= b
    assert all(branches)

    # Theorem 8. theta=a/c and epsilon=p/z. Replacing e by 3 in the cutoff
    # provides a conservative integer test of the witness-count arithmetic.
    for (a, c), (p, z), T in product(((1, 4), (3, 17), (1, 47)), ((1, 100), (7, 20)), (1, 11, 317)):
        bits = (ceil_div(3 * T * z, p) - 1).bit_length()
        M = (isqrt(ceil_div(2 * c * bits, a) - 1) + 1)**2
        h, B = a * M // c + 1, ceil_div(64 * T * c * z, a * p)
        assert 2 * bits <= h <= M
        for D in (6, 7, 13, 97):
            q = p * B * D // (z * T) + 1
            assert 1 <= q <= B * D and h * q > 64 * M * D

    # Theorem 8 and Theorem 9. Include grid sizes immediately around floor changes.
    tests = 0
    for M, scale, offset in product((1, 4, 25, 100), (96, 112, 144), (-1, 0, 1)):
        N = scale * M + offset
        if N < 96 * M:
            continue
        D, D6 = N // (8 * M), ceil_div(N, 16 * M)
        assert 16 * M * D >= N and 16 * M * D6 >= N
        assert 6 * M * D6 <= N // 2
        for F in range(M, N + 1):
            R = min(F // M, N // (48 * M))
            assert M * R <= F and N // 6 - M * R >= M * D
            assert 96 * M * R >= F and F * ceil_div(D, R) <= 13 * N
            if F >= 2 * M:
                r, w = F // (2 * M), ceil_div(D6, 4 * M)
                d = ceil_div(512 * M**3 * N, F)
                assert 2 * M * r <= F <= 4 * M * r
                assert d * r * w >= 2 * N**2
                assert 4 * M * (w - 1) < D6
            tests += 1
    print(f"Math PASS  Both Theorem 7 quota branches, Theorem 8 rounding and {tests:,} area cases")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that checks are enabled.")
    check_separators()
    check_sampling()
    check_small_tables()
    check_restricted_table()
    check_rounding()
    print("Finite checks only. They do not replace the proofs or test quantum error correction.")
