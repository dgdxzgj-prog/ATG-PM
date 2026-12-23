#!/usr/bin/env python3
"""Phase 2, Week 3: the square-approximation mechanism for general 2x2x2 tensors at p = 2
(Python 3.8, standard library only).  Supports Phase2/Week3_General.md.

Does not import any other script.  Valuations normalised by v(2) = 1, returned as Fractions.

Statements (HAND PROOF, Week3_General.md):
  Thm W3.1  for every finite L/Q_2, every X = gT (T over O_L, D = Det T != 0, g in G(O_L)):
            trop_L(X) <= U_L(D) := min(v(D), sigma_D(L) - 2),  sigma_D(L) = sup_{y in O_L} v(D - y^2).
  Thm W3.2  if some leg form Q_k(T) is nonzero mod pi_L ("rank >= 2 mod pi"), then
            kappa_L(T) = U_L(D) / 4, attained by an explicit g.
  Cor W3.3  L = Q_2: U = v(D) - delta, delta = 2 (v(D) odd), 1 (v(D) even, D/2^v(D) = 3 mod 4), 0 otherwise.
  Lemma W3.4 (reduction)  min(v(D - y^2), v(D) + 2) depends only on y mod 2^M O_L when M >= v(D) + 1.

Five categories (Step 0 review, V1.2.1):
  HAND PROOF / EXACT CERTIFICATE / EXACT EXHAUSTIVE / EXACT SAMPLE / REPORT ONLY.

EXACT EXHAUSTIVE:
  (P)  identities in Z[b00,b01,b10,b11,c]: Det(slices I, B) = (b00 - b11)^2 + 4 b01 b10 = tr^2 - 4 det;
       4 det(B - cI) = (tr B - 2c)^2 - Det.
  (K)  Cor W3.3 against Lemma W3.4 enumeration for every D = 0, 1 mod 4 with 0 < |D| <= 2048 (L = Q_2).
  (U)  U_L(8) = min(rho(L), 3) for the seven quadratic fields (consistency with Week 2, Thm W2.5).
EXACT CERTIFICATE (per instance; the general statement is Thm W3.2):
  (C)  random integral T of rank >= 2 mod pi over Q_2 and seven quadratic fields: the constructive
       proof of Thm W3.2 produces g in G(O_L) (checked: entries v >= 0, det v = 0), X = gT exactly,
       trop(X) = U_L(Det T), and explicit leg weights (LP weak duality) give m_L(X) >= U/4.
EXACT SAMPLE:
  (S)  random g in G(O_L): trop(gT) <= U_L(Det T) (Thm W3.1), for rank >= 2 and rank-1 tensors.
REPORT ONLY:
  (R)  rank-1-mod-2 tensors T = e000 + 2R: best trop found by hill climbing vs U_L (open case).
"""
import itertools
import math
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
    """2-adic valuation of a nonzero integer or Fraction."""
    n = Fr(n)
    a, b, k = abs(n.numerator), n.denominator, 0
    while a % 2 == 0:
        a //= 2
        k += 1
    while b % 2 == 0:
        b //= 2
        k -= 1
    return k


# ---------- fields: Q_2, and Q_2(w) with w^2 = d (d = 2, 3 mod 4) or w^2 = w - 1 (d = -3) ----------

class Field:
    """Elements (a, b) = a + b w with Fraction coordinates (b = 0 for Q_2).
    v(x) = v_2(N(x)) / [L:Q_2] (unique extension); O_L = {v >= 0} = Z_2 + Z_2 w."""

    def __init__(self, d):
        self.d = d
        if d is None:
            self.name, self.deg, self.e, self.f = "Q_2", 1, 1, 1
        elif d == -3:
            self.name, self.deg, self.e, self.f = "Q_2(sqrt -3)", 2, 1, 2
        else:
            self.name, self.deg, self.e, self.f = f"Q_2(sqrt {d})", 2, 2, 1

    def const(self, c):
        return (Fr(c), Fr(0))

    def zero(self):
        return (Fr(0), Fr(0))

    def one(self):
        return (Fr(1), Fr(0))

    def w(self):
        return (Fr(0), Fr(1))

    def add(self, x, y):
        return (x[0] + y[0], x[1] + y[1])

    def sub(self, x, y):
        return (x[0] - y[0], x[1] - y[1])

    def neg(self, x):
        return (-x[0], -x[1])

    def mul(self, x, y):
        if self.d == -3:
            bb = x[1] * y[1]
            return (x[0] * y[0] - bb, x[0] * y[1] + x[1] * y[0] + bb)
        d = 0 if self.d is None else self.d
        return (x[0] * y[0] + d * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def conj(self, x):
        if self.d is None:
            return x
        if self.d == -3:
            return (x[0] + x[1], -x[1])
        return (x[0], -x[1])

    def norm(self, x):
        if self.d is None:
            return x[0]
        return self.mul(x, self.conj(x))[0]

    def inv(self, x):
        if self.d is None:
            return (1 / x[0], Fr(0))
        n = self.norm(x)
        c = self.conj(x)
        return (c[0] / n, c[1] / n)

    def is_zero(self, x):
        return x[0] == 0 and x[1] == 0

    def val(self, x):
        if self.is_zero(x):
            return None
        return Fr(v2(self.norm(x)), self.deg)

    def reps(self, M):
        """A complete residue system of O_L / 2^M O_L (integer coordinates)."""
        q = 2 ** M
        if self.d is None:
            return [(Fr(a), Fr(0)) for a in range(q)]
        return [(Fr(a), Fr(b)) for a in range(q) for b in range(q)]

    def p1_points(self):
        """Lifts of the points of P^1(residue field)."""
        pts = [(self.one(), self.zero()), (self.zero(), self.one()), (self.one(), self.one())]
        if self.d == -3:  # residue field F_4: also (1, w), (1, w - 1)
            pts += [(self.one(), self.w()), (self.one(), self.sub(self.w(), self.one()))]
        return pts

    def rand_int(self, rng, lo, hi):
        if self.d is None:
            return (Fr(rng.randint(lo, hi)), Fr(0))
        return (Fr(rng.randint(lo, hi)), Fr(rng.randint(lo, hi)))


FIELDS = [Field(None)] + [Field(d) for d in (-1, 3, -3, 2, -2, 6, -6)]


# ---------- 2x2x2 tensors ----------

CUBE = list(itertools.product((0, 1), repeat=3))
PAIRS = [((0, 0, 0), (1, 1, 1)), ((0, 0, 1), (1, 1, 0)), ((0, 1, 0), (1, 0, 1)), ((1, 0, 0), (0, 1, 1))]
E_TET = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
O_TET = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]
CLASSES = [(x, x, y, y) for x, y in PAIRS] + [tuple(E_TET), tuple(O_TET)]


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


def trop(F, X):
    best = None
    for c in CLASSES:
        vs = [F.val(X[x]) for x in c]
        if all(v is not None for v in vs):
            t = sum(vs)
            best = t if best is None else min(best, t)
    return best


def mat_mul(F, a, b):
    return [[F.add(F.mul(a[i][0], b[0][j]), F.mul(a[i][1], b[1][j])) for j in (0, 1)] for i in (0, 1)]


def det2(F, g):
    return F.sub(F.mul(g[0][0], g[1][1]), F.mul(g[0][1], g[1][0]))


def inv2(F, g):
    di = F.inv(det2(F, g))
    return [[F.mul(g[1][1], di), F.mul(F.neg(g[0][1]), di)], [F.mul(F.neg(g[1][0]), di), F.mul(g[0][0], di)]]


def in_gl2(F, g):
    return all(F.is_zero(g[i][j]) or F.val(g[i][j]) >= 0 for i in (0, 1) for j in (0, 1)) and F.val(det2(F, g)) == 0


def ident(F):
    return [[F.one(), F.zero()], [F.zero(), F.one()]]


def leg_form(F, X, leg):
    """Coefficients of Q_leg(x, y) = det(x A + y B), A, B the slices along `leg`."""
    A = [[None, None], [None, None]]
    B = [[None, None], [None, None]]
    others = [k for k in range(3) if k != leg]
    for j in (0, 1):
        for l in (0, 1):
            ia, ib = [0, 0, 0], [0, 0, 0]
            ia[leg], ib[leg] = 0, 1
            ia[others[0]] = ib[others[0]] = j
            ia[others[1]] = ib[others[1]] = l
            A[j][l], B[j][l] = X[tuple(ia)], X[tuple(ib)]
    mid = F.sub(F.add(F.mul(A[0][0], B[1][1]), F.mul(A[1][1], B[0][0])),
                F.add(F.mul(A[0][1], B[1][0]), F.mul(A[1][0], B[0][1])))
    return det2(F, A), mid, det2(F, B)


def rank2_mod_pi(F, X):
    """Some leg form Q_k is nonzero mod pi (a coefficient is a unit)."""
    for leg in range(3):
        if any(not F.is_zero(c) and F.val(c) == 0 for c in leg_form(F, X, leg)):
            return leg
    return None


def permute(X, leg):
    """Move `leg` to position 0 (cyclic shift); trop and kappa are invariant under leg permutation."""
    return {x: X[tuple(x[(k - leg) % 3] for k in range(3))] for x in CUBE}


# ---------- U_L(D) by Lemma W3.4 ----------

def U_of(F, D):
    vD = F.val(D)
    cap = vD + 2
    M = math.ceil(vD) + 1
    tau = None
    for y in F.reps(M):
        v = F.val(F.sub(D, F.mul(y, y)))
        t = cap if v is None else min(v, cap)
        tau = t if tau is None or t > tau else tau
    return min(vD, tau - 2), tau


def U_Q2_int(D):
    """Lemma W3.4 enumeration over Q_2 with integers only."""
    vD = v2(D)
    cap, q = vD + 2, 2 ** (vD + 1)
    tau = 0
    for y in range(q):
        r = D - y * y
        t = cap if r == 0 else min(v2(r), cap)
        if t > tau:
            tau = t
    return min(vD, tau - 2)


def U_Q2_formula(D):
    k = v2(D)
    u = D // 2 ** k
    if k % 2 == 1:
        return k - 2
    return k - 1 if u % 4 == 3 else k


# ---------- (P) symbolic identities ----------

class Poly:
    """Z[b00, b01, b10, b11, c] as {exponent tuple: coefficient}."""
    NV = 5

    def _s(self, d):
        return {k: v for k, v in d.items() if v != 0}

    def var(self, i):
        e = [0] * self.NV
        e[i] = 1
        return {tuple(e): 1}

    def const(self, c):
        return self._s({(0,) * self.NV: c})

    def zero(self):
        return {}

    def one(self):
        return self.const(1)

    def add(self, a, b):
        r = dict(a)
        for k, v in b.items():
            r[k] = r.get(k, 0) + v
        return self._s(r)

    def neg(self, a):
        return {k: -v for k, v in a.items()}

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        r = {}
        for k1, v1 in a.items():
            for k2, v2_ in b.items():
                k = tuple(x + y for x, y in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2_
        return self._s(r)


def part_p():
    Z = Poly()
    b00, b01, b10, b11, c = (Z.var(i) for i in range(5))
    X = {x: Z.zero() for x in CUBE}
    X[(0, 0, 0)], X[(0, 1, 1)] = Z.one(), Z.one()
    X[(1, 0, 0)], X[(1, 0, 1)], X[(1, 1, 0)], X[(1, 1, 1)] = b00, b01, b10, b11
    D = hyperdet(Z, X)
    dd = Z.sub(b00, b11)
    check(D == Z.add(Z.mul(dd, dd), Z.mul(Z.const(4), Z.mul(b01, b10))), "(P) Det(I, B) = (b00-b11)^2 + 4 b01 b10")
    tr = Z.add(b00, b11)
    dt = Z.sub(Z.mul(b00, b11), Z.mul(b01, b10))
    check(D == Z.sub(Z.mul(tr, tr), Z.mul(Z.const(4), dt)), "(P) Det(I, B) = tr^2 - 4 det")
    Bc = [[Z.sub(b00, c), b01], [b10, Z.sub(b11, c)]]
    dc = Z.sub(Z.mul(Bc[0][0], Bc[1][1]), Z.mul(Bc[0][1], Bc[1][0]))
    z = Z.sub(tr, Z.mul(Z.const(2), c))
    check(Z.mul(Z.const(4), dc) == Z.sub(Z.mul(z, z), D), "(P) 4 det(B - cI) = (tr - 2c)^2 - Det")


# ---------- (K), (U) ----------

def part_k():
    n = 0
    for D in range(-2048, 2049):
        if D == 0 or D % 4 not in (0, 1):
            continue
        check(U_Q2_int(D) == U_Q2_formula(D), f"(K) Cor W3.3 at D = {D}")
        n += 1
    return n


def part_u():
    rows = []
    rho = {-1: Fr(3, 2), 3: Fr(3, 2), -3: Fr(1), 2: None, -2: Fr(5, 2), 6: Fr(5, 2), -6: Fr(3)}
    for F in FIELDS[1:]:
        U, _ = U_of(F, F.const(8))
        r = rho[F.d]
        check(U == (Fr(3) if r is None else min(r, Fr(3))), f"(U) U_L(8) = min(rho, 3) {F.name}")
        rows.append((F.name, U))
    return rows


# ---------- (C) the constructive proof of Thm W3.2 ----------

def construct(F, T):
    """Returns (gs, X) with X = gs . T' where T' = permute(T, leg); follows the proof of Thm W3.2."""
    leg = rank2_mod_pi(F, T)
    T1 = permute(T, leg)
    gs = [ident(F), ident(F), ident(F)]

    def apply(k, g):
        nonlocal T1
        h = [ident(F), ident(F), ident(F)]
        h[k] = g
        T1 = act(F, T1, h)
        gs[k] = mat_mul(F, g, gs[k])

    # step 1: a point (x, y) of P^1(k) with det(xA + yB) a unit; complete to g1 in GL_2(O_L)
    qa, qm, qb = leg_form(F, T1, 0)
    for x, y in F.p1_points():
        val = F.add(F.add(F.mul(qa, F.mul(x, x)), F.mul(qm, F.mul(x, y))), F.mul(qb, F.mul(y, y)))
        if not F.is_zero(val) and F.val(val) == 0:
            break
    else:
        raise AssertionError("no unit value of Q_1")
    g1 = [[x, y], [F.zero(), F.one()]] if F.val(x) == 0 else [[x, y], [F.one(), F.zero()]]
    apply(0, g1)
    # step 2: slice 0 -> I via leg 2
    A = [[T1[(0, j, l)] for l in (0, 1)] for j in (0, 1)]
    apply(1, inv2(F, A))
    # step 3: shift B -> B - cI with c = (z + t)/2, z attaining U (Lemma W3.4 enumeration)
    B = [[T1[(1, j, l)] for l in (0, 1)] for j in (0, 1)]
    t = F.add(B[0][0], B[1][1])
    Dn = F.sub(F.mul(t, t), F.mul(F.const(4), det2(F, B)))
    vD = F.val(Dn)
    cap, M = vD + 2, math.ceil(vD) + 1
    best, z = None, None
    for y in F.reps(M):
        v = F.val(F.sub(Dn, F.mul(y, y)))
        s = cap if v is None else min(v, cap)
        if best is None or s > best:
            best, z = s, y
    c = F.mul(F.add(z, t), F.const(Fr(1, 2)))
    apply(0, [[F.one(), F.zero()], [F.neg(c), F.one()]])
    # step 4: conjugate B' to [[0, -det B'/mu], [mu, tr B']] with a cyclic vector of B'/mu
    Bp = [[T1[(1, j, l)] for l in (0, 1)] for j in (0, 1)]
    ents = [Bp[i][j] for i in (0, 1) for j in (0, 1) if not F.is_zero(Bp[i][j])]
    mu = min(ents, key=lambda a: F.val(a))
    for vec in ((F.one(), F.zero()), (F.zero(), F.one()), (F.one(), F.one())):
        Bv = [F.add(F.mul(Bp[i][0], vec[0]), F.mul(Bp[i][1], vec[1])) for i in (0, 1)]
        col = [F.mul(Bv[i], F.inv(mu)) for i in (0, 1)]
        P = [[vec[0], col[0]], [vec[1], col[1]]]
        if not F.is_zero(det2(F, P)) and in_gl2(F, P):
            break
    else:
        raise AssertionError("no cyclic vector")
    apply(1, inv2(F, P))
    apply(2, [[P[0][0], P[1][0]], [P[0][1], P[1][1]]])  # P^T on leg 3
    return gs, T1, permute(T, leg)


def weights_for(F, X, c):
    """Leg weights from the proof of Thm W3.2 for X with slices (I, [[0, a], [b, g]])."""
    al, be = F.val(X[(1, 0, 1)]), F.val(X[(1, 1, 0)])
    q = (al - be) / 4 if al is not None else c - be / 2
    return [(c, -c), (-q, q), (q, -q)]


def dual_ok(F, X, ws, c):
    for k in range(3):
        if ws[k][0] + ws[k][1] != 0:
            return False
    for x in CUBE:
        v = F.val(X[x])
        if v is not None and v + sum(ws[k][x[k]] for k in range(3)) < c:
            return False
    return True


def rand_tensor(F, rng, rank1=False):
    while True:
        if rank1:
            X = {x: F.mul(F.const(2), F.rand_int(rng, -3, 3)) for x in CUBE}
            X[(0, 0, 0)] = F.add(F.const(1), X[(0, 0, 0)])
        else:
            X = {x: F.rand_int(rng, -3, 3) for x in CUBE}
        D = hyperdet(F, X)
        if F.is_zero(D) or F.val(D) > 5:
            continue
        if (rank2_mod_pi(F, X) is None) != rank1:
            continue
        return X, D


def rand_gl2(F, rng):
    g = ident(F)
    for k in range(4):
        a = F.rand_int(rng, -3, 3)
        E = [[F.one(), a], [F.zero(), F.one()]] if k % 2 == 0 else [[F.one(), F.zero()], [a, F.one()]]
        g = mat_mul(F, g, E)
    if rng.random() < 0.5:
        g = [[F.neg(g[0][0]), F.neg(g[0][1])], g[1]]
    return g


def part_c():
    rng = random.Random(31)
    rows, n = [], 0
    for F in FIELDS:
        hist = {}
        for _ in range(12):
            T, D = rand_tensor(F, rng)
            U, _ = U_of(F, D)
            gs, X, T1 = construct(F, T)
            for g in gs:
                check(in_gl2(F, g), f"(C) g in GL_2(O_L) {F.name}")
            check(act(F, T1, gs) == X, f"(C) X = g T {F.name}")
            check(trop(F, X) == U, f"(C) trop(gT) = U_L(Det T) {F.name}")
            c = U / 4
            check(dual_ok(F, X, weights_for(F, X, c), c), f"(C) dual certificate m >= U/4 {F.name}")
            key = (F.val(D), U)
            hist[key] = hist.get(key, 0) + 1
            n += 1
        rows.append((F.name, F.e, F.f, sorted(hist.items())))
    return n, rows


# ---------- (S), (R) ----------

def climb(F, T, iters, rng):
    best, X = trop(F, T), T
    for _ in range(iters):
        g = [ident(F), ident(F), ident(F)]
        a = F.rand_int(rng, -2, 2)
        g[rng.randrange(3)] = [[F.one(), a], [F.zero(), F.one()]] if rng.random() < .5 else [[F.one(), F.zero()], [a, F.one()]]
        Y = act(F, X, g)
        t = trop(F, Y)
        if t is not None and t >= best:
            best, X = t, Y
    return best


def part_s_r():
    rng = random.Random(37)
    ns, rep = 0, []
    for F in FIELDS:
        for rank1 in (False, True):
            for _ in range(6):
                T, D = rand_tensor(F, rng, rank1)
                U, _ = U_of(F, D)
                for _ in range(8):
                    X = act(F, T, [rand_gl2(F, rng) for _ in range(3)])
                    t = trop(F, X)
                    check(t is not None and t <= U, f"(S) trop(gT) <= U {F.name}")
                    ns += 1
    for F in (FIELDS[0], Field(2), Field(-1), Field(-6)):
        found = []
        for _ in range(6):
            T, D = rand_tensor(F, rng, True)
            U, _ = U_of(F, D)
            b = max(climb(F, T, 400, rng) for _ in range(3))
            found.append((F.val(D), U, b))
        rep.append((F.name, found))
    return ns, rep


def main():
    part_p()
    nk = part_k()
    urows = part_u()
    CAT[0] = "EXACT CERTIFICATE"
    nc, crows = part_c()
    CAT[0] = "EXACT SAMPLE"
    ns, rep = part_s_r()
    print("EXACT EXHAUSTIVE")
    print("  (P)  Det(I, B) = tr^2 - 4 det; 4 det(B - cI) = (tr - 2c)^2 - Det  (identities in Z[b, c])")
    print(f"  (K)  Cor W3.3 = Lemma W3.4 enumeration over Q_2 for all {nk} D = 0,1 mod 4, 0 < |D| <= 2048")
    print("  (U)  U_L(8) = min(rho(L), 3) (Week 2):", ", ".join(f"{a}: {b}" for a, b in urows))
    print("EXACT CERTIFICATE (constructive proof of Thm W3.2, per instance)")
    print(f"  (C)  {nc} random rank>=2 tensors: g in G(O_L), X = gT, trop(X) = U_L(Det T), dual weights")
    for name, e, f, hist in crows:
        print(f"         {name:<14} e={e} f={f}  (v(D), U): " + ", ".join(f"({a},{b})x{k}" for (a, b), k in hist))
    print("EXACT SAMPLE (seeded; evidence only)")
    print(f"  (S)  trop(gT) <= U_L(Det T) for random g (rank >= 2 and rank 1): {ns} cases")
    print("HAND PROOF (Phase2/Week3_General.md; not asserted here)")
    print("  Thm W3.1, Lemma W3.4, Thm W3.2, Cor W3.3, Cor W3.5 (stabilisation over Q_2(sqrt D)), Cor W3.6")
    print("REPORT ONLY (not asserted): rank-1-mod-2 tensors e000 + 2R, hill climbing; (v(D), U, best trop found)")
    for name, found in rep:
        print(f"         {name:<14} " + " ".join(f"({a},{b},{c})" for a, b, c in found))
    total = sum(COUNT.values())
    print(f"  assertions: {COUNT['EXACT EXHAUSTIVE']} exhaustive + {COUNT['EXACT CERTIFICATE']} certificate + "
          f"{COUNT['EXACT SAMPLE']} sample = {total}, failed: {len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
