"""Independent DC checks against the Unit 1 exam PNGs. Requires SymPy."""
from sympy import Rational as F, Symbol, simplify, solve, symbols, sympify


def voltage(fixed, edges, injection, target):
    """Solve KCL with fixed node potentials and positive current injections."""
    v = dict(fixed)
    for a, b, _ in edges:
        for node in (a, b):
            v.setdefault(node, Symbol(node))
    unknown = [n for n in v if n not in fixed]
    equations = []
    for n in unknown:
        outgoing = sum((v[n] - v[b if n == a else a]) / sympify(r)
                       for a, b, r in edges if n in (a, b))
        equations.append(outgoing - injection.get(n, 0))
    return solve(equations, [v[n] for n in unknown], dict=True)[0][v[target]]


# M1-25 B2 and M1-23 B2b. Preserve the intermediate series junction.
edges = [('x', 'm', 8), ('m', 'a', 2), ('y', 'a', 20)]
for load, expected in [(None, 16), (3, F(48, 29)), (8, F(12, 11))]:
    circuit = edges + ([('a', 'b', load)] if load else [])
    assert voltage(dict(x=8, y=32, b=0), circuit, {}, 'a') / (load or 1) == expected

# M1-23 B1b and E-25 B1b. Inject one ampere without reducing the bridge.
for x, y, z, t, r, series, expected in [
    (3, 2, 4, 5, 1, 0, F(203, 59)),
    (30, 60, 40, 50, 10, 20 + 80, F(14090, 99)),
]:
    edges = [('a', 'u', x), ('a', 'v', y), ('u', 'b', z),
             ('v', 'b', t), ('u', 'v', r)]
    assert voltage(dict(b=0), edges, dict(a=1), 'a') + series == expected

# January 2026 BEE and BEEE B2. Verify Rth from open and short tests.
for v, a, b, r, i, load, voc, rth, current in [
    (25, 5, 20, 4, 3, 8, 32, 8, 2),  # 8 ohms is a test load only
    (32, 4, 12, 1, 2, 6, 30, 4, 3),
]:
    edges = [('x', 'm', a), ('m', 'g', b), ('m', 'p', r)]
    assert voltage(dict(x=v, g=0), edges, dict(m=i), 'p') == voc
    short = voltage(dict(x=v, g=0, p=0), edges, dict(m=i), 'm') / r
    assert voc / short == rth
    edges.append(('p', 'g', load))
    assert voltage(dict(x=v, g=0), edges, dict(m=i), 'p') / load == current

# E-25 B2 and E-24JAN B1.
edges = [('a', 't', 12), ('b', 't', 12), ('t', 'g', 7)]
assert voltage(dict(a=25, b=30, g=0), edges, {}, 't') / 7 == F(55, 26)
edges = [('a', 't', 60), ('a', 'n', 40), ('n', 't', 20),
         ('t', 'g', 50), ('t', 'g', 100), ('t', 'g', 100)]
assert voltage(dict(a=110, g=0), edges, {}, 't') / 50 == 1

# E-24JAN B2. The upper battery terminal fixes node a.
edges = [('n', 't', 2), ('t', 'm', 6), ('m', 'g', 6),
         ('m', 'a', 5), ('t', 'g', 4)]
for v, i, numerator in [(20, 0, 6), (0, 5, 24), (20, 5, 30)]:
    assert voltage(dict(a=v, g=0), edges, dict(n=i), 't') / 4 == F(numerator, 7)

# E-26BEEE B1b. Keep all twelve physical resistors.
x, y, z = symbols('R1 R2 R3', positive=True)
edges = [('a', 'b', x), ('b', 'c', y), ('c', 'g', z)] * 4
assert simplify(voltage(dict(g=0), edges, dict(a=1), 'a') - (x + y + z)/4) == 0
print('All ten Unit 1 circuit checks passed.')
