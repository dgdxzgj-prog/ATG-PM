#!/usr/bin/env python3
"""Phase 2, Week 2: extension stabilisation of T_2 over finite L/Q_2
(Python 3.8, standard library only).  Supports Phase2/Week2_T2.md.

Does not import any other script.  T_2 = 2 e000 + e011 + e101 + e110, Det(T_2) = 8, nu_2 = 3/4.
Valuations are normalised by v(2) = 1 and returned as Fractions.

Main statement (HAND PROOF, Week2_T2.md Thm W2.5):
  kappa_L(T_2) = min(rho(L), 3) / 4,   rho(L) = sup_{y in O_L} v_L(2 - y^2).
Construction: w = [[1, y], [1, y - 1]] (det w = -1), X = (w, w, w) T_2.

Five categories (Step 0 review, V1.2.1):
  HAND PROOF        proved in Week2_T2.md; listed, not asserted.
  EXACT CERTIFICATE an explicit g and an explicit dual certificate, checked in exact arithmetic.
  EXACT EXHAUSTIVE  exact arithmetic over a complete finite object / polynomial identity; failure -> exit 1.
  EXACT SAMPLE      exact arithmetic on seeded samples; evidence only; failure -> exit 1.
  REPORT ONLY       printed, not asserted.

EXACT EXHAUSTIVE:
  (P)  identities in Z[y]: entries of (w,w,w)T_2, det w = -1, Det((w,w,w)T_2) = 8,
       X000 + 3(2 - y^2) = 8, X001 + 3(2 - y^2) + 2y = 8, X011 - (y^2+1), X111 - (y^2+1) in 2Z[y].
  (Q)  rho(L) for the seven quadratic L = Q_2(sqrt d), d in {-1, 3, -3, 2, -2, 6, -6}:
       max over the 16 classes y = a + b w_d (a, b mod 4) of min(v(2 - y^2), 7/2)
       (reduction Lemma W2.9; w_d = sqrt d, or (1 + sqrt -3)/2 for d = -3).
       Scope: complete only for these seven quadratic fields (|O_L / 4 O_L| = 16).  The general
       unramified result (any f) is a hand proof (Prop W2.1, Cor W2.6) and does not use (Q).
EXACT CERTIFICATE:
  (C)  for each field: y* attaining rho, g = (w, w, w) with det w = -1 (unit),
       trop((w,w,w)T_2) = min(rho, 3), and the leg weights (-c, c), c = min(rho, 3)/4,
       satisfy v(X_x) + sum_k y_{x_k} >= c on supp X (LP weak duality => m_L(X) >= c);
       v(Det X) = 3 (upper bound 3/4).  Includes Q_2(sqrt 2) (y = sqrt 2) and Q_2(sqrt -6) (y = sqrt -6),
       and Eisenstein x^4 - 2, x^6 - 2 (y = pi^2, pi^3), x^3 - 2, Q_4, Q_8 (y = 0).
EXACT SAMPLE:
  (S)  random g in GL_2(O_L)^3 over the fields above: v(Det gT_2) = 3, 4 m_L(gT_2) <= min(rho, 3),
       and e odd => 4 m_L(gT_2) <= 1.
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

FAIL = []
COUNT = {"EXACT EXHAUSTIVE": 0, "EXACT CERTIFICATE": 0, "EXACT SAMPLE": 0}
CAT = ["EXACT EXHAUSTIVE"]


def check(cond, msg):
    COUNT[CAT[0]] += 1
    if not cond:
        FAIL.append(CAT[0] + ": " + msg)


def v2(n):
    if n == 0:
        return None
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


# ---------- rings ----------

class PolyZ:
    """Z[y], coefficient tuples low->high (trailing zeros stripped)."""
    name = "Z[y]"

    @staticmethod
    def _s(a):
        a = list(a)
        while a and a[-1] == 0:
            a.pop()
        return tuple(a)

    def const(self, c):
        return self._s([c])

    def zero(self):
        return ()

    def one(self):
        return (1,)

    def add(self, a, b):
        n = max(len(a), len(b))
        return self._s([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

    def neg(self, a):
        return tuple(-c for c in a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        if not a or not b:
            return ()
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] += x * y
        return self._s(r)


class Quad:
    """O_L = Z_2[w], w^2 = d (d = 2, 3 mod 4) or w^2 = w - 1 (d = -3, w = (1 + sqrt -3)/2).
    Elements (a, b) = a + b w.  v(x) = v_2(N(x)) / 2 (unique extension of v_2)."""

    def __init__(self, d):
        self.d = d
        self.name = f"Q_2(sqrt {d})"
        self.e, self.f = (1, 2) if d == -3 else (2, 1)

    def const(self, c):
        return (c, 0)

    def zero(self):
        return (0, 0)

    def one(self):
        return (1, 0)

    def gen(self):
        return (0, 1)

    def add(self, a, b):
        return (a[0] + b[0], a[1] + b[1])

    def sub(self, a, b):
        return (a[0] - b[0], a[1] - b[1])

    def mul(self, a, b):
        if self.d == -3:  # w^2 = w - 1
            bb = a[1] * b[1]
            return (a[0] * b[0] - bb, a[0] * b[1] + a[1] * b[0] + bb)
        return (a[0] * b[0] + self.d * a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def norm(self, a):
        if self.d == -3:  # N(a + b w) = a^2 + ab + b^2
            return a[0] * a[0] + a[0] * a[1] + a[1] * a[1]
        return a[0] * a[0] - self.d * a[1] * a[1]

    def is_zero(self, a):
        return a == (0, 0)

    def val(self, a):
        n = self.norm(a)
        return None if n == 0 else Fr(v2(n), 2)

    def rand(self, rng, lo=-4, hi=4):
        return (rng.randint(lo, hi), rng.randint(lo, hi))


class Ring:
    """Exact Z[x]/(P), P monic: Eisenstein (kind 'eis') or irreducible mod 2 (kind 'unr')."""

    def __init__(self, poly, kind, name):
        assert poly[-1] == 1
        self.poly, self.kind, self.name = poly, kind, name
        self.n = len(poly) - 1
        self.e = self.n if kind == "eis" else 1
        self.f = 1 if kind == "eis" else self.n

    def const(self, c):
        return tuple([c] + [0] * (self.n - 1))

    def zero(self):
        return self.const(0)

    def one(self):
        return self.const(1)

    def gen(self):
        return tuple([0, 1] + [0] * (self.n - 2))

    def add(self, a, b):
        return tuple(x + y for x, y in zip(a, b))

    def sub(self, a, b):
        return tuple(x - y for x, y in zip(a, b))

    def mul(self, a, b):
        n = self.n
        r = [0] * (2 * n - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        r[i + j] += x * y
        for k in range(2 * n - 2, n - 1, -1):
            c = r[k]
            if c:
                r[k] = 0
                for i in range(n):
                    r[k - n + i] -= c * self.poly[i]
        return tuple(r[:n])

    def pow(self, a, k):
        out = self.one()
        for _ in range(k):
            out = self.mul(out, a)
        return out

    def is_zero(self, a):
        return all(c == 0 for c in a)

    def val(self, a):
        best = None
        for i, c in enumerate(a):
            if c:
                w = Fr(v2(c)) + (Fr(i, self.e) if self.kind == "eis" else 0)
                best = w if best is None else min(best, w)
        return best

    def rand(self, rng, lo=-4, hi=4):
        return tuple(rng.randint(lo, hi) for _ in range(self.n))


# ---------- 2x2x2 tensors ----------

CUBE = list(itertools.product((0, 1), repeat=3))
PAIRS = [((0, 0, 0), (1, 1, 1)), ((0, 0, 1), (1, 1, 0)), ((0, 1, 0), (1, 0, 1)), ((1, 0, 0), (0, 1, 1))]
E_TET = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
O_TET = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]
CLASSES = [(x, x, y, y) for x, y in PAIRS] + [tuple(E_TET), tuple(O_TET)]
T2 = {(0, 0, 0): 2, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}


def t2(R):
    return {x: R.const(T2.get(x, 0)) for x in CUBE}


def act(R, X, gs):
    for leg in range(3):
        g, out = gs[leg], {}
        for x in CUBE:
            s = R.zero()
            for a in (0, 1):
                y = list(x)
                y[leg] = a
                s = R.add(s, R.mul(g[x[leg]][a], X[tuple(y)]))
            out[x] = s
        X = out
    return X


def det2(R, g):
    return R.sub(R.mul(g[0][0], g[1][1]), R.mul(g[0][1], g[1][0]))


def hyperdet(R, X):
    """Lemma S0.4: Det = S^2 - 4 sum_{i<j} P_i P_j + 4 (X^E + X^O)."""
    P = [R.mul(X[x], X[y]) for x, y in PAIRS]
    S = R.zero()
    for q in P:
        S = R.add(S, q)
    out = R.mul(S, S)
    four = R.const(4)
    for i, j in itertools.combinations(range(4), 2):
        out = R.sub(out, R.mul(four, R.mul(P[i], P[j])))
    E = R.mul(R.mul(X[E_TET[0]], X[E_TET[1]]), R.mul(X[E_TET[2]], X[E_TET[3]]))
    O = R.mul(R.mul(X[O_TET[0]], X[O_TET[1]]), R.mul(X[O_TET[2]], X[O_TET[3]]))
    return R.add(out, R.mul(four, R.add(E, O)))


def trop(R, X):
    best = None
    for c in CLASSES:
        vs = [R.val(X[x]) for x in c]
        if all(v is not None for v in vs):
            t = sum(vs)
            best = t if best is None else min(best, t)
    return best


def w_of(R, y):
    return [[R.one(), y], [R.one(), R.sub(y, R.one())]]


def dual_ok(R, X, c):
    """Leg weights (-c, c) on each leg: v(X_x) + c (2|x| - 3) >= c on supp X."""
    for x in CUBE:
        v = R.val(X[x])
        if v is not None and v + c * (2 * sum(x) - 3) < c:
            return False
    return True


# ---------- (P) ----------

def part_p():
    Z = PolyZ()
    y = (0, 1)
    w = w_of(Z, y)
    check(det2(Z, w) == (-1,), "(P) det w = -1")
    X = act(Z, t2(Z), [w, w, w])
    expect = {0: (2, 0, 3), 1: (2, -2, 3), 2: (3, -4, 3), 3: (5, -6, 3)}
    for x in CUBE:
        check(X[x] == expect[sum(x)], f"(P) entry {x}")
    check(hyperdet(Z, X) == (8,), "(P) Det((w,w,w)T_2) = 8")
    eta = (2, 0, -1)
    check(Z.add(X[(0, 0, 0)], Z.mul((3,), eta)) == (8,), "(P) X000 + 3 eta = 8")
    check(Z.add(Z.add(X[(0, 0, 1)], Z.mul((3,), eta)), (0, 2)) == (8,), "(P) X001 + 3 eta + 2y = 8")
    for x in ((0, 1, 1), (1, 1, 1)):
        r = Z.sub(X[x], (1, 0, 1))
        check(all(c % 2 == 0 for c in r), f"(P) X{x} = y^2 + 1 mod 2")
    return X


# ---------- (Q) ----------

QUAD_D = [-1, 3, -3, 2, -2, 6, -6]


def rho_quad(R):
    """max over a, b mod 4 of min(v(2 - y^2), 7/2) and a maximiser."""
    best, arg = None, None
    for a in range(4):
        for b in range(4):
            y = (a, b)
            v = R.val(R.sub(R.const(2), R.mul(y, y)))
            t = Fr(7, 2) if v is None else min(v, Fr(7, 2))
            if best is None or t > best:
                best, arg = t, y
    return best, arg


def part_q():
    rows = []
    for d in QUAD_D:
        R = Quad(d)
        t, arg = rho_quad(R)
        # d = 2: sqrt 2 in L, rho = infinity; otherwise rho <= 3 < 7/2 (Hensel, Lemma W2.8), so t = rho.
        if d == 2:
            check(t == Fr(7, 2), "(Q) d = 2 reaches the cap")
            rho = None
        else:
            check(t <= 3, f"(Q) d = {d}: max < 7/2, so rho = max")
            rho = t
        if R.e == 1:
            check(rho == 1, f"(Q) d = {d} unramified: rho = 1")
        else:
            check(rho is None or rho > 1, f"(Q) d = {d} e = 2: rho > 1")
        rows.append((d, R, rho, arg))
    return rows


# ---------- (C) ----------

def cert(R, y, rho):
    """Check the certificate for y; returns (A, B, trop, c)."""
    w = w_of(R, y)
    dw = det2(R, w)
    check(dw == R.const(-1), f"(C) det w = -1 {R.name}")
    X = act(R, t2(R), [w, w, w])
    check(R.val(hyperdet(R, X)) == 3, f"(C) v(Det X) = 3 {R.name}")
    target = Fr(3) if rho is None else min(rho, Fr(3))
    tr = trop(R, X)
    check(tr == target, f"(C) trop = min(rho, 3) {R.name}")
    c = target / 4
    check(dual_ok(R, X, c), f"(C) dual certificate c = {c} {R.name}")
    check(not dual_ok(R, X, c + Fr(1, 4 * R.e)), f"(C) certificate is sharp {R.name}")
    return R.val(X[(0, 0, 0)]), R.val(X[(0, 0, 1)]), tr, c


def part_c(qrows):
    rows = []
    for d, R, rho, arg in qrows:
        y = (0, 1) if d in (2, -6) else arg  # y = sqrt 2, sqrt -6 explicitly
        if d == -6:
            check(R.val(R.sub(R.const(2), R.mul(y, y))) == 3, "(C) 2 - (sqrt -6)^2 = 8")
        rows.append((R.name, R.e, R.f, rho, y) + cert(R, y, rho))
    others = [
        (Ring([-2, 0, 0, 1], "eis", "Q_2(2^(1/3))"), 0, Fr(1)),
        (Ring([-2, 0, 0, 0, 1], "eis", "Q_2(2^(1/4))"), 2, None),
        (Ring([-2, 0, 0, 0, 0, 0, 1], "eis", "Q_2(2^(1/6)) = L_3"), 3, None),
        (Ring([1, 1, 1], "unr", "Q_4 = Q_2(zeta_3)"), 0, Fr(1)),
        (Ring([1, 1, 0, 1], "unr", "Q_8 = Q_2(zeta_7)"), 0, Fr(1)),
    ]
    for R, k, rho in others:
        y = R.pow(R.gen(), k) if k else R.zero()
        if rho is None:
            check(R.is_zero(R.sub(R.const(2), R.mul(y, y))), f"(C) y^2 = 2 in {R.name}")
        rows.append((R.name, R.e, R.f, rho, y) + cert(R, y, rho))
    return rows, others


# ---------- (S) ----------

def rand_gl2(R, rng):
    g = [[R.one(), R.zero()], [R.zero(), R.one()]]
    for k in range(4):
        c = R.rand(rng, -3, 3)
        E = [[R.one(), c], [R.zero(), R.one()]] if k % 2 == 0 else [[R.one(), R.zero()], [c, R.one()]]
        g = [[R.add(R.mul(g[i][0], E[0][j]), R.mul(g[i][1], E[1][j])) for j in (0, 1)] for i in (0, 1)]
    if rng.random() < 0.5:  # diag(-1, 1) times an SL_2 element: a GL_2 element of det -1
        g = [[R.sub(R.zero(), g[0][0]), R.sub(R.zero(), g[0][1])], g[1]]
    return g


def part_s(fields):
    rng = random.Random(21)
    n, hi = 0, {}
    for R, rho in fields:
        bound = Fr(3) if rho is None else min(rho, Fr(3))
        for _ in range(60):
            gs = [rand_gl2(R, rng) for _ in range(3)]
            for g in gs:
                check(R.val(det2(R, g)) == 0, f"(S) g in GL_2(O_L) {R.name}")
            X = act(R, t2(R), gs)
            check(R.val(hyperdet(R, X)) == 3, f"(S) v(Det gT_2) = 3 {R.name}")
            tr = trop(R, X)
            check(tr <= bound, f"(S) 4m <= min(rho, 3) {R.name}")
            if R.e % 2 == 1:
                check(tr <= 1, f"(S) e odd => 4m <= 1 {R.name}")
            hi[R.name] = max(hi.get(R.name, tr), tr)
            n += 1
    return n, hi


def fmt(r):
    return "inf" if r is None else str(r)


def main():
    part_p()
    qrows = part_q()
    CAT[0] = "EXACT CERTIFICATE"
    crows, others = part_c(qrows)
    CAT[0] = "EXACT SAMPLE"
    fields = [(R, rho) for _, R, rho, _ in qrows] + [(R, rho) for R, _, rho in others]
    ns, hi = part_s(fields)
    print("EXACT EXHAUSTIVE (identities in Z[y]; complete residue systems mod 4 O_L)")
    print("  (P)  X = (w,w,w)T_2, w = [[1,y],[1,y-1]]: X000 = 3y^2+2, X001 = 3y^2-2y+2,")
    print("       X011 = 3y^2-4y+3, X111 = 3y^2-6y+5 (all permutations), det w = -1, Det X = 8")
    print("  (Q)  rho(L) for quadratic L (16 classes mod 4 O_L each):")
    for d, R, rho, arg in qrows:
        print(f"         d = {d:>2}  e = {R.e} f = {R.f}  rho = {fmt(rho)}  (attained at a + b w = {arg})")
    print("EXACT CERTIFICATE (explicit g = (w,w,w), dual weights (-c, c) on each leg)")
    for name, e, f, rho, y, A, B, tr, c in crows:
        print(f"  {name:<22} e={e} f={f} rho={fmt(rho):<4} y={y}  v(X000)={A} v(X001)={B}  "
              f"trop={tr}  m_L >= {c}")
    print("EXACT SAMPLE (seeded; evidence only, not a proof step)")
    print(f"  (S)  random g in GL_2(O_L)^3: v(Det gT_2) = 3, 4m <= min(rho,3), e odd => 4m <= 1: {ns} cases")
    print("HAND PROOF (Phase2/Week2_T2.md; not asserted here)")
    print("  Lemma W2.4 (obstruction trop <= rho), Thm W2.5 (kappa_L = min(rho,3)/4),")
    print("  Cor W2.6 (e odd => 1/4; all unramified L), Prop W2.7 (gain <=> e even),")
    print("  Lemma W2.8 (Hensel: sqrt 2 not in L => rho <= 3), Lemma W2.9 (reduction mod 4 O_L)")
    print("REPORT ONLY (not asserted): largest sampled 4 m_L(gT_2) per field (random g; not kappa)")
    for name, val in hi.items():
        print(f"         {name:<22} {val}")
    total = sum(COUNT.values())
    print(f"  assertions: {COUNT['EXACT EXHAUSTIVE']} exhaustive + {COUNT['EXACT CERTIFICATE']} certificate + "
          f"{COUNT['EXACT SAMPLE']} sample = {total}, failed: {len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
