"""Check the geometry in B.2, B.3 and B.5 at q=27, h=2, i=1 (Python >= 3.10).

Enumerate G_1 and the kernel of reduction, not all of G_2. Test the four
corners and the transported labels at one lift, then build the entire simple
quotient graph and assign one port per neighbor. No local codes, decoding,
spectral bounds, grid layout or fault estimates are tested.
"""

from array import array
from bisect import bisect_left
from itertools import product


# F_27 = F_3[t]/(t^3-t-1), encoded by ternary coefficient digits.
F = range(27)


def digits(x):
    return x % 3, x // 3 % 3, x // 9


def encode(a, b, c):
    return a % 3 + 3*(b % 3) + 9*(c % 3)


def multiply(x, y):
    a, b, c = digits(x)
    d, e, f = digits(y)
    high = b*f + c*e
    return encode(a*d + high, a*e + b*d + high + c*f, a*f + b*e + c*d + c*f)


ADD = [[encode(*(a+b for a, b in zip(digits(x), digits(y)))) for y in F] for x in F]
NEG = [encode(*(-a for a in digits(x))) for x in F]
MUL = [[multiply(x, y) for y in F] for x in F]
INV = [None] + [MUL[x].index(1) for x in range(1, 27)]
ZERO = (0, 0, 0, 0)
ID = (1, 0, 0, 1)
UNIT = ID, ZERO


def sub(x, y):
    return ADD[x][NEG[y]]


def mm(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (ADD[MUL[a][e]][MUL[b][g]], ADD[MUL[a][f]][MUL[b][h]],
            ADD[MUL[c][e]][MUL[d][g]], ADD[MUL[c][f]][MUL[d][h]])


def plus(x, y):
    return tuple(ADD[a][b] for a, b in zip(x, y))


def scale(c, x):
    return tuple(MUL[c][a] for a in x)


def det(x):
    a, b, c, d = x
    return sub(MUL[a][d], MUL[b][c])


def canonical(x):
    """Projective class at level one."""
    return scale(INV[next(a for a in x if a)], x)


# Lifted matrices are pairs (x, dx) representing x + u dx modulo u^2.
def compose(g, h):
    x, dx = g
    y, dy = h
    return mm(x, y), plus(mm(x, dy), mm(dx, y))


def determinant(g):
    x, (e, f, r, s) = g
    a, b, c, d = x
    return det(x), sub(ADD[MUL[a][s]][MUL[d][e]], ADD[MUL[b][r]][MUL[c][f]])


def projective(g):
    x, dx = g
    p = next(i for i, a in enumerate(x) if a)
    inv = INV[x[p]]
    y = scale(inv, x)
    return y, scale(inv, plus(dx, scale(NEG[dx[p]], y)))


def norm(a):
    # F_(27^2) = F_27[i], i^2 = -1, with Frobenius i -> -i.
    x, y = a
    return ADD[MUL[x][x]][MUL[y][y]]


def multiplication_matrix(a):
    x, y = a
    return x, NEG[y], y, x


def labels():
    # xi=t^2, y=y0+u, w=1+u/(2(1+y0)), z=m_(c0 w) sigma.
    assert 2 not in {MUL[x][x] for x in F}
    xi = MUL[3][3]
    y0 = MUL[xi][INV[sub(1, xi)]]
    base = ADD[1][y0]
    c0 = next(a for a in product(F, repeat=2) if norm(a) == base)
    z0 = mm(multiplication_matrix(c0), (1, 0, 0, 2))
    slope = INV[MUL[2][base]]
    z = z0, scale(slope, z0)
    assert compose(z, z) == (scale(base, ID), ID)
    inv = scale(INV[base], z0)
    z_inv = inv, scale(NEG[slope], inv)
    assert compose(z, z_inv) == UNIT
    out = {}
    for a in product(F, repeat=2):
        if norm(a) == 1:
            x, dx = compose((multiplication_matrix(a), ZERO), z_inv)
            g = plus(ID, scale(2, x)), scale(2, dx)
            assert determinant(g) == (xi, MUL[INV[base]][INV[base]])
            out[a] = g
    for (a, b), g in out.items():
        # At level one compute z_0^{-1} independently by the adjugate.
        p, r, s, t = z0
        inverse = scale(INV[det(z0)], (t, NEG[r], NEG[s], p))
        first = plus(ID, scale(2, mm(multiplication_matrix((a, b)), inverse)))
        assert canonical(g[0]) == canonical(first)
        assert projective(compose(g, out[NEG[a], NEG[b]])) == UNIT
    assert len(out) == 28
    assert len({canonical(g[0]) for g in out.values()} | {ID}) == 29
    return out


def kernel():
    # Every projective kernel class has a determinant-one lift reducing
    # to I after a possible change of sign. Enumerate all four entries.
    lifts = set()
    for dx in product(F, repeat=4):
        g = ID, dx
        if determinant(g) == (1, 0):
            lifts.add(projective(g))
    assert len(lifts) == 27**3
    assert all(x == ID for x, dx in lifts)
    return lifts


def check_faces(S):
    # One nonconstant lift of a nonscalar group element.
    g = (1, 3, 0, 1), (0, 1, 0, 0)
    assert determinant(g) == (1, 0)
    for a, b in product(S, repeat=2):
        A, B = S[a], S[b]
        ai, bi = (S[NEG[x], NEG[y]] for x, y in (a, b))
        gb = compose(g, B)
        corners = g, compose(A, g), gb, compose(A, gb)
        for k, p in enumerate(corners):
            i, j = divmod(k, 2)
            base = compose(compose(ai if j else UNIT, p), bi if i else UNIT)
            assert projective(base) == projective(g)
            projected = mm(mm(A[0] if j else ID, g[0]), B[0] if i else ID)
            assert canonical(p[0]) == canonical(projected)
        # Z-sector transport (g,a,b) -> (gb,a,b^-1) flips the first bit.
        other = gb, compose(A, gb), compose(gb, bi), compose(compose(A, gb), bi)
        assert all(projective(p) == projective(other[k ^ 2])
                   for k, p in enumerate(corners))
    print(f"B.2-B.3: {len(S)} compatible labels, {len(S)**2} faces at one lift,"
          " all four corners and both sectors")


def quotient_ports(S):
    group = sorted({canonical(x) for x in product(F, repeat=4) if det(x) == 1})
    index = {g: i for i, g in enumerate(group)}
    assert len(group) == 27*(27**2-1)//2
    moves = [ID] + [g[0] for g in S.values()]
    # For every p, tabulate both sets of moves as vertex indices.
    left = [[index[canonical(mm(a, p))] for a in moves] for p in group]
    right = [[index[canonical(mm(p, b))] for b in moves] for p in group]
    ports = []
    for i, row in enumerate(left):
        neighbors = {k for j in row for k in right[j]} - {i}
        # Local port number is the rank in the sorted simple neighbor list.
        ports.append(array("H", sorted(neighbors)))
    bound = len(moves)**2 - 1
    degrees = [len(row) for row in ports]
    assert max(degrees) <= bound
    # Stream the matching. Pair port (i,k) with the unique reverse port
    # (j,l). Mark both to detect reuse or a missing reverse incidence.
    used = [bytearray(d) for d in degrees]
    edges = 0
    for i, row in enumerate(ports):
        for k, j in enumerate(row):
            if i < j:
                rev = ports[j]
                l = bisect_left(rev, i)
                assert l < len(rev) and rev[l] == i
                assert not used[i][k] and not used[j][l]
                used[i][k] = used[j][l] = 1
                edges += 1
    assert all(all(row) for row in used)
    assert 2*edges == sum(degrees) <= bound*len(group)
    assert (min(degrees), max(degrees), edges) == (778, 801, 3_863_552)
    print(f"B.5: {len(group)} quotient vertices, degrees {min(degrees)}..{max(degrees)}"
          f" (bound {bound}), {edges} edges, {2*edges} distinct ports")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. These checks use assertions.")
    generators = labels()
    print(f"B.2: {len(kernel())} projective classes in the identity fiber")
    check_faces(generators)
    quotient_ports(generators)
