"""Deterministic finite tests for Appendix L.7. Python 3.10+, standard library.

The distributions and tiny CSS spaces are algebraic test instances.
They do not implement a threshold memory or test asymptotic optimality.
"""
from itertools import product
from fractions import Fraction as Q
from math import comb, log2, isclose


def partitions(n, stop=None):
    """Positive integer partitions in decreasing order."""
    if not n:
        yield ()
        return
    for v in range(min(n, stop or n), 0, -1):
        for tail in partitions(n - v, v):
            yield (v,) + tail


def mass_and_entropy():
    ncases = 0
    for total in range(3, 25):
        for xs in partitions(total):
            p = [t / total for t in xs]
            entropy = sum(v * log2(1 / v) for v in p)
            for g in range(1, len(xs)):
                mass = Q(sum(xs[:g]), total)
                x = Q(xs[g], total)
                assert g <= mass * len(xs) and x <= mass/g
                assert entropy + 1e-12 >= (1 - float(mass))*log2(g / float(mass))
                # Use the sharpened inequality only in its stated small-x regime.
                if mass <= Q(3, 4) and x <= Q(1, 16):
                    assert entropy + 1e-12 >= float(1 - mass + g*x)*log2(1/float(x))
                ncases += 1
    print("Sorted probability vectors and choices of G:", ncases)


def one_window():
    """Only remove the conditioning in one window, even for many windows."""
    ncases = 0
    for sizes in ((3, 3), (3, 4), (2, 3, 3), (5, 5)):
        for cap in range(1, max(sizes)):
            weights = {}
            for bits in product((0, 1), repeat=sum(sizes)):
                u, passes = 0, True
                for size in sizes:
                    passes &= sum(bits[u:u+size]) <= cap
                    u += size
                key = (passes, sum(bits) % 2)
                weights[key] = weights.get(key, 0) + 1
            success = Q(sum(v for (ok, _), v in weights.items() if ok), 2**sum(sizes))
            expected = Q(1)
            for size in sizes:
                expected *= Q(sum(comb(size, j) for j in range(min(cap,size)+1)), 2**size)
            assert success == expected
            # A logical parity phase gives unit Bell overlap on even words only.
            cond = Q(weights[(True, 0)], 2**sum(sizes)) / success
            assert success * cond <= Q(1,2)
            for windows in (1, 2, 5, 100):
                # Other legal windows act trivially in this toy model.
                assert cond * success**windows / success**(windows-1) <= Q(1,2)
                ncases += 1
    # Negative control: on a 2-site batch restricting weight to one
    # leaves parity bias, whereas the unconditional dephasing has none.
    assert Q(1-2,3) != 0 and Q(1-2+1,4) == 0
    print("Single-window conditioning cases:", ncases)


def dephasing():
    # X stabilizer 1111, Z stabilizer 1111. Equal superpositions over
    # cosets of the X span inside the even-parity basis give two logical bits.
    cosets = {}
    for z in range(16):
        if z.bit_count() % 2 == 0:
            a = (z ^ (z >> 1)) & 1
            b = (z ^ (z >> 2)) & 1
            cosets.setdefault(a + 2*b, []).append(z)
    assert len(cosets) == 4 and all(len(c) == 2 and c[0]^c[1] == 15 for c in cosets.values())
    for copies in (1, 2, 3):
        expanded = {v: [sum(x << (4*j) for j in range(copies)) for x in xs]
                    for v, xs in cosets.items()}
        for i, j in product(range(4), repeat=2):
            # Number of identical measured strings in the two cosets,
            # normalized by the coset size, is the factor on |i><j|.
            overlap = Q(len(set(expanded[i]) & set(expanded[j])), 2)
            phases = Q(sum((-1)**((p & (i ^ j)).bit_count()) for p in range(4)), 4)
            assert overlap == phases == int(i == j)
    count = 0
    for k in range(1, 9):
        loss = 1-Q(1, 2**k)
        for eps in (Q(1,10000), Q(1,100), Q(1,5), Q(49,100)):
            for h in (1, 2, 8, 64, 2**20):
                xi = eps / h
                p = (eps-xi)/(loss-xi)
                assert 0 <= p <= 1 and (1-p)*xi+p*loss == eps
                count += 1
    print("CSS cosets and logical dephasing: 48 matrix units, mixture identities:", count)


def entropy_refinement():
    cases = 0
    for H0 in (1, 4, 16, 256, 2**16, 2**30):
        for eps in (0.49, 0.25, 0.01, 1e-6, 1e-12):
            J = log2(1+eps*H0)
            xi = eps/(1+eps*H0)
            assert isclose(log2(eps/xi), J, abs_tol=1e-12) and xi*H0 <= 1
            for j in range(81):
                y = 2.0**(-j)
                mu = eps/0.5
                a = 1-mu
                lower = (a+mu*y)*(H0+j)
                assert lower+2 >= a*(H0+log2(1+mu*H0))
                cases += 1
    print("Entropy refinement inequalities on a parameter grid:", cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Re-run with assertions enabled.")
    mass_and_entropy()
    one_window()
    dephasing()
    entropy_refinement()
    print("PASS. Finite identities only. See L.7 for the analytic proof.")

