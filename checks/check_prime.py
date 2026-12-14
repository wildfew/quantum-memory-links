"""Finite algebra checks for Appendix B.2. Run with Python 3.10+.

The two small primes are examples. These checks do not establish a
Ramanujan bound or the large-degree hypotheses of the local code theorem.
"""

from itertools import product
from math import isqrt


def check_base_group(q, generators):
    """Traverse the Cayley graph at level one, identifying A and -A."""
    identity = (1, 0, 0, 1)
    seen, pending = {identity}, [identity]
    while pending:
        a, b, c, d = pending.pop()
        for e, f, g, k in generators:
            m = ((a*e + b*g) % q, (a*f + b*k) % q,
                 (c*e + d*g) % q, (c*f + d*k) % q)
            if (m[0] or m[1]) > q // 2:
                m = tuple(-x % q for x in m)
            if m not in seen:
                seen.add(m)
                pending.append(m)
    assert len(seen) == q * (q*q - 1) // 2
    return len(seen)


def check_level(q, h, y0, c0, labels, previous):
    """Rebuild the generators independently at each precision."""
    # Elements of F_q[u]/(u^h) store coefficients in ascending order.
    def const(x):
        return (x % q,) + (0,) * (h - 1)

    def add(x, y):
        assert len(x) == len(y)
        return tuple((a + b) % q for a, b in zip(x, y))

    def neg(x):
        return tuple(-a % q for a in x)

    def mul(x, y):
        assert len(x) == len(y)
        return tuple(sum(x[i] * y[k-i] for i in range(k+1)) % q
                     for k in range(len(x)))

    def inv(x):
        a = pow(x[0], -1, q)
        t = [a]
        for k in range(1, h):
            t.append(-a * sum(x[i]*t[k-i] for i in range(1, k+1)) % q)
        assert mul(x, t) == one
        return tuple(t)

    def sqrt_lift(x, root):
        t = [root]
        for k in range(1, h):
            cross = sum(t[i]*t[k-i] for i in range(1, k))
            t.append((x[k] - cross) * pow(2*root, -1, q) % q)
        assert mul(t, t) == x
        return tuple(t)

    # Matrices use row-major order in the basis (1,i), i^2 = -1.
    def matrix(a):
        x, y = map(const, a)
        return x, neg(y), y, x

    def scalar(x):
        return x, zero, zero, x

    def scale(x, m):
        return tuple(mul(x, a) for a in m)

    def mm(m, n):
        a, b, c, d = m
        e, f, g, k = n
        return (add(mul(a, e), mul(b, g)), add(mul(a, f), mul(b, k)),
                add(mul(c, e), mul(d, g)), add(mul(c, f), mul(d, k)))

    def det(m):
        a, b, c, d = m
        return add(mul(a, d), neg(mul(b, c)))

    def project(m):
        # Divide by a unit entry, so equality tests ignore all unit scalars.
        return scale(inv(next(x for x in m if x[0])), m)

    def check_kernel():
        """Test all q^4 lifts of the identity and count projective classes."""
        # In SL the two lifts of a projective kernel class reduce to +/-I.
        # Fix the positive sign and enumerate (I + u^(h-1) X) at this level.
        # Precompute the two products in det(A) = A11 A22 - A12 A21.
        # This also tests that the determinant condition forces trace(X)=0.
        high = [(0,)*(h-1) + (x,) for x in range(q)]
        diagonal = [add(one, x) for x in high]
        right = [(b, c, add(one, mul(b, c))) for b in high for c in high]
        images = set()
        for a, d in product(range(q), repeat=2):
            left = mul(diagonal[a], diagonal[d])
            for b, c, target in right:
                assert (left == target) == ((a+d) % q == 0)
                if left == target:
                    images.add(project((diagonal[a], b, c, diagonal[d])))
        assert len(images) == q**3
        return len(images)

    zero, one = const(0), const(1)
    u = (0, 1, 0)[:h]
    y = add(const(y0), u)
    r = add(one, y)
    w = sqrt_lift(add(one, mul(u, inv(const(1+y0)))), 1)
    delta = mul(y, inv(r))
    root = sqrt_lift(delta, 2)  # xi = 4
    identity = scalar(one)
    sigma = (one, zero, zero, neg(one))
    z = scale(w, mm(matrix(c0), sigma))
    assert mm(z, z) == scalar(r)
    z_inv = scale(inv(r), z)
    assert mm(z, z_inv) == identity

    generators = {}
    classes = set()
    for a in labels:
        conjugate = (a[0], -a[1] % q)
        m = matrix(a)
        assert mm(z, m) == mm(matrix(conjugate), z)
        t = mm(m, z_inv)
        assert add(t[0], t[3]) == zero
        assert mm(t, t) == scalar(inv(r))
        g = tuple(add(x, neg(v)) for x, v in zip(identity, t))
        assert det(g) == delta
        s = scale(inv(root), g)
        assert det(s) == one and project(s) == project(g)
        assert project(g) != identity
        classes.add(project(g))
        generators[a] = s
    assert len(classes) == q+1

    for (x, y), s in generators.items():
        assert mm(s, generators[-x % q, -y % q]) == identity

    if previous is None:
        base = [tuple(x[0] for x in s) for s in generators.values()]
        status = f"base group order={check_base_group(q, base)}"
    else:
        lower_w, lower_z, lower_generators = previous
        assert w[:-1] == lower_w and tuple(x[:-1] for x in z) == lower_z
        for a, s in generators.items():
            # Equality of the chosen SL lifts implies projective compatibility.
            assert tuple(x[:-1] for x in s) == lower_generators[a]
        # For one fixed basepoint, test the double corner a g b of every
        # labelled face. Distinct labels can give the same diagonal endpoint.
        g = mm(generators[1, 0], generators[0, 1])
        base = mm(lower_generators[1, 0], lower_generators[0, 1])
        for a, b in product(labels, repeat=2):
            corner = mm(mm(generators[a], g), generators[b])
            lower = mm(mm(lower_generators[a], base), lower_generators[b])
            assert tuple(x[:-1] for x in corner) == lower
        status = f"kernel {h}->{h-1} order={check_kernel()}"
        status += f"  face reductions at one basepoint={len(labels)**2}"
    print(f"  h={h}  w={w}  labels={len(classes)}  {status}  PASS")
    return w, z, generators


def check_prime(q):
    assert q > 17 and q % 4 == 3
    assert all(q % p for p in range(2, isqrt(q)+1))
    xi = 4
    y0 = xi * pow(1-xi, -1, q) % q
    assert y0 * pow(1+y0, -1, q) % q == xi

    # F_(q^2) = F_q[i]. Frobenius conjugates i to -i.
    def norm(a):
        x, y = a
        return (x*x + y*y) % q

    field = list(product(range(q), repeat=2))
    c0 = next(a for a in field if norm(a) == (1+y0) % q)
    labels = [a for a in field if norm(a) == 1]
    assert len(labels) == q+1
    # v/conjugate(v) = v^2 / norm(v).
    orbit = set()
    for x, y in field:
        if x or y:
            d = pow(norm((x, y)), -1, q)
            orbit.add(((x*x - y*y)*d % q, 2*x*y*d % q))
    assert orbit == set(labels)

    print(f"q={q}  xi={xi}  y0={y0}  c0={c0} in basis (1,i)")
    previous = None
    for h in (1, 2, 3):
        previous = check_level(q, h, y0, c0, labels, previous)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that checks are enabled.")
    for prime in (19, 23):
        check_prime(prime)
    print("Finite algebra checks passed. Spectrum and large-degree code conditions are outside this test.")
