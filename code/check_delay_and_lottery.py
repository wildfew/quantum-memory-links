"""Finite tests of conditional lotteries and a one-tick teleportation relay.

Run with python -I -B check_delay_and_lottery.py. Standard library only.
"""

from cmath import exp, pi
from fractions import Fraction
from itertools import product
from math import sqrt


def lottery():
    """A hypothetical hit both qualifies a job and makes its service fail."""
    first = both = prior_hit = selected_hit = 0
    tables = 0
    for bits in product(range(2), repeat=8):
        tables += 1
        prior_hit += bits[0]
        eligible = {i for i in range(4) if bits[i]}
        if len(eligible) < 2:
            continue
        for winner in eligible:
            p = Fraction(1, len(eligible))
            if winner != 0:
                continue
            first += p
            selected_hit += p * bits[0]
            pending = {i for i in range(4) if i != winner and bits[4+i]}
            if len(pending) >= 2 and 1 in pending:
                # Check the bound conditional on this whole prospective table.
                assert p / len(pending) <= Fraction(bits[0]*bits[5], 4)
                both += p / len(pending)
    prior_hit = Fraction(prior_hit, tables)
    first, both, selected_hit = (q / tables for q in (first, both, selected_hit))
    assert first == Fraction(11, 64) and both / first == Fraction(1, 6)
    assert selected_hit / first == 1 and prior_hit == Fraction(1, 2)
    assert both == Fraction(11, 384) < (prior_hit / 2)**2
    print(f"Lottery: {tables} tables, first {first}, conditional second "
          f"{both/first}, joint {both}, hit prior {prior_hit}, "
          f"hit given first win {selected_hit/first}")


def dagger(a):
    return tuple(tuple(x.conjugate() for x in row) for row in zip(*a))


def mul(a, b):
    columns = tuple(zip(*b))
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in columns)
                 for row in a)


def tensor(a, b):
    return tuple(tuple(x*y for x in ra for y in rb) for ra in a for rb in b)


def close(a, b):
    return max(abs(x-y) for r, s in zip(a, b) for x, y in zip(r, s)) < 1e-12


def same_channel(a, b):
    """Compare two unitary maps up to one common phase."""
    overlap = sum(x*y.conjugate() for r, s in zip(a, b) for x, y in zip(r, s))
    return abs(abs(overlap) - len(a)) < 1e-12


I = ((1, 0), (0, 1))
X = ((0, 1), (1, 0))
Z = ((1, 0), (0, -1))
H = ((1/sqrt(2), 1/sqrt(2)), (1/sqrt(2), -1/sqrt(2)))
T = ((1, 0), (0, exp(1j*pi/4)))
PAULIS = (I, X, Z, mul(X, Z))
ID = tensor(I, I)
CNOT = (ID[0], ID[1], ID[3], ID[2])
SWAP = (ID[0], ID[2], ID[1], ID[3])


def project(resource, bra, incoming):
    """Contract the Bell bras with the source wires and the two A ports.

    resource[b][a] gives amplitudes on the two B and two A wires. Suppress
    the overall factor 1/4 from two Bell resources and two Bell bras.
    """
    return tuple(tuple(sum(resource[b][a] * bra[a][s] * incoming[s][i]
                           for a, s in product(range(4), repeat=2))
                       for i in range(4)) for b in range(4))


def relay():
    """Two consecutive transmissions, allowing one fault in the first job."""
    errors = [ID] + [op for p in PAULIS[1:] for op in (tensor(p, I), tensor(I, p))]
    second_steps = []
    for next_gate, (r, s) in product((CNOT, SWAP), product(PAULIS, repeat=2)):
        next_outcome = tensor(r, s)
        next_correction = mul(mul(next_gate, dagger(next_outcome)), dagger(next_gate))
        assert any(same_channel(next_correction, tensor(x, y))
                   for x, y in product(PAULIS, repeat=2))
        second_steps.append((next_gate, next_outcome, next_correction))
    records = clean_records = negative = 0
    for (g, h), (p, q) in product(((T, H), (dagger(T), I)), product(PAULIS, repeat=2)):
        gate, outcome = tensor(g, h), tensor(p, q)
        correction = tensor(mul(mul(g, dagger(p)), dagger(g)),
                            mul(mul(h, dagger(q)), dagger(h)))
        # A fault on A acts on the second tensor index of the resource.
        cases = [(ID, ID, ID)]
        for error in errors[1:]:
            cases += [(error, ID, ID), (ID, error, ID), (ID, ID, error)]
        for a_fault, b_fault, slot_fault in cases:
            resource = mul(mul(gate, b_fault), tuple(zip(*a_fault)))
            raw = mul(slot_fault, project(resource, outcome, ID))
            clean = (a_fault, b_fault, slot_fault) == (ID, ID, ID)
            if clean:
                assert close(mul(correction, raw), gate)
                # Using only a Pauli inverse fails for some non-Clifford gates.
                if p in (X, mul(X, Z)):
                    assert not same_channel(mul(dagger(outcome), raw), gate)
                    negative += 1
            for next_gate, next_outcome, next_correction in second_steps:
                # Fold the pending single-site corrections into the new bras.
                out = project(next_gate, mul(next_outcome, correction), raw)
                corrected = mul(next_correction, out)
                assert close(mul(dagger(corrected), corrected), ID)
                if clean:
                    assert close(corrected, mul(next_gate, gate))
                    clean_records += 1
                records += 1
    assert (records, clean_records, negative) == (19456, 1024, 16)
    print(f"Relay: {records} two-step maps, {clean_records} clean maps, "
          f"{negative} clean first-step "
          "cases differ from an unrotated Pauli correction")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    lottery()
    relay()
