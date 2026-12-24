#!/usr/bin/env python3
"""Phase 3, Week 2: the extension response spectrum of non-degenerate 2x2x2 tensors, mod-p rank 1
(Python 3.8, standard library only).  Supports Phase3/Week2_Response.md.

Does not import any other script.  Valuations normalised by v(p) = 1, returned as Fractions.

Statement (HAND PROOF, Week2_Response.md, Theorem W2.1): for every prime p, every finite L/Q_p and every
T in O_L^{2x2x2} with D = Det T != 0,
    kappa_L(T) = U_L(D) / 4,   U_L(D) := min(v(D), sigma_D(L) - 2 v(2)),   sigma_D(L) = sup_y v(D - y^2);
for p odd U_L(D) = v(D).  The value is attained by an explicit g in G(O_L):
  step 0  normal form N = e000 + d e011 + f e101 + g e110 + h e111 (monomial, scaling, clearing);
  step 1  if trop(N) >= U: done;
  step 2  else take y with Psi(y) = U (Lemma W3.4 enumeration for p = 2, y = 0 for p odd), sign with
          v(h - y) >= Sigma/2 + v(2), Sigma = v(d) + v(f) + v(g);
  step 3  if the largest of v(d), v(f), v(g) is >= Sigma/2: L-move on that leg, realising h' = y;
          otherwise U-moves with r = (h - y)/2: epsilon = -r/d, gamma = -r/f, beta = -r/g.

Five categories (Step 0 review, V1.2.1):
  HAND PROOF / EXACT CERTIFICATE / EXACT EXHAUSTIVE / EXACT SAMPLE / REPORT ONLY.

EXACT EXHAUSTIVE:
  (P)  polynomial identities over Q: Det(N) = h^2 + 4dfg; the clearing formulas; the L-move formulas and
       4 fg d' = D - h'^2; the U-move entries; 4(dfg + r^2) = (D - y^2) - 4ry for r = (h - y)/2;
       (y + 2r)(w - r^2) - 3r(w - r^2) - r^3 = y(w - r^2) - r w; y(w - r^2) - r w = (E/4)(y - r) - r y^2
       for w = E/4 - r y.
  (E)  e_min over Q_2: for representatives D of all eight classes of Q_2^x/(Q_2^x)^2 and their multiples
       by 4 and 16, U_L(D) = v(D) in L = Q_2 and in the unramified quadratic L = Q_2(sqrt -3) iff
       v(D) even and D/2^v(D) = 1 mod 4; and in L = Q_2(sqrt D) (one of the seven quadratic fields)
       U_L(D) = v(D), with e_L = 1 iff the same condition holds (Lemma W3.4 enumeration).
EXACT CERTIFICATE (per instance; the general statement is Theorem W2.1):
  (C)  rank-1 tensors T = g0 N over Q_2, seven quadratic extensions of Q_2, Q_3, Q_5, Q_7 and four
       quadratic extensions of Q_3, Q_5 (both triangle and non-triangle valuations, both branches):
       g in G(O_L) (entries v >= 0, det v = 0), X = gT exactly, Det X / Det T a unit square,
       trop(X) = U_L(Det T); m_L(X) = trop(X)/4 by the vertex lemma B4.  Also O_L-coefficient tensors
       (W3.8 as stated) and a few rank >= 2 tensors (the proof does not use the rank).
EXACT SAMPLE:
  (S)  random g in G(O_L): trop(gT) <= U_L(Det T) (Theorem W3.1 for p = 2, W1.5' + S0.3 for p odd).
REPORT ONLY: none.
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


def vp(p, n):
    """p-adic valuation of a nonzero Fraction."""
    n = Fr(n)
    a, b, k = abs(n.numerator), n.denominator, 0
    while a % p == 0:
        a //= p
        k += 1
    while b % p == 0:
        b //= p
        k -= 1
    return k


# ---------- fields: Q_p and Q_p(w), w^2 = d (w^2 = w - 1 for p = 2, d = -3) ----------

class Field:
    """Elements (a, b) = a + b w with Fraction coordinates (b = 0 for Q_p).
    v(x) = v_p(N(x)) / [L:Q_p]; O_L = {v >= 0} = Z_p + Z_p w for every field used here."""

    def __init__(self, p, d=None):
        self.p, self.d = p, d
        if d is None:
            self.name, self.deg, self.e, self.f = f"Q_{p}", 1, 1, 1
        else:
            self.name, self.deg = f"Q_{p}(sqrt {d})", 2
            if p == 2:
                self.e, self.f = (1, 2) if d == -3 else (2, 1)
            else:
                self.e, self.f = (2, 1) if d % p == 0 else (1, 2)
        self.v2 = Fr(1) if p == 2 else Fr(0)
        self.pi = self._uniformizer()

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
        if self.p == 2 and self.d == -3:
            bb = x[1] * y[1]
            return (x[0] * y[0] - bb, x[0] * y[1] + x[1] * y[0] + bb)
        d = 0 if self.d is None else self.d
        return (x[0] * y[0] + d * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    def conj(self, x):
        if self.d is None:
            return x
        if self.p == 2 and self.d == -3:
            return (x[0] + x[1], -x[1])
        return (x[0], -x[1])

    def norm(self, x):
        if self.d is None:
            return x[0]
        return self.mul(x, self.conj(x))[0]

    def inv(self, x):
        n = self.norm(x)
        if self.d is None:
            return (1 / x[0], Fr(0))
        c = self.conj(x)
        return (c[0] / n, c[1] / n)

    def div(self, x, y):
        return self.mul(x, self.inv(y))

    def is_zero(self, x):
        return x[0] == 0 and x[1] == 0

    def val(self, x):
        if self.is_zero(x):
            return None
        return Fr(vp(self.p, self.norm(x)), self.deg)

    def integral(self, x):
        return self.is_zero(x) or self.val(x) >= 0

    def power(self, x, n):
        out = self.one()
        for _ in range(n):
            out = self.mul(out, x)
        return out

    def _uniformizer(self):
        rng = range(-8, 9)
        for a, b in itertools.product(rng, rng if self.d is not None else [0]):
            x = (Fr(a), Fr(b))
            if not self.is_zero(x) and self.val(x) == Fr(1, self.e):
                return x
        raise AssertionError("no uniformizer")

    def reps(self, M):
        """A complete residue system of O_L / 2^M O_L (p = 2 only)."""
        q = 2 ** M
        if self.d is None:
            return [(Fr(a), Fr(0)) for a in range(q)]
        return [(Fr(a), Fr(b)) for a in range(q) for b in range(q)]

    def rand_int(self, rng, lo, hi):
        if self.d is None:
            return (Fr(rng.randint(lo, hi)), Fr(0))
        return (Fr(rng.randint(lo, hi)), Fr(rng.randint(lo, hi)))

    def rand_unit(self, rng):
        while True:
            x = self.rand_int(rng, -9, 9)
            if not self.is_zero(x) and self.val(x) == 0:
                return x

    def rand_val(self, rng, k):
        """A random element of valuation exactly k / e."""
        return self.mul(self.rand_unit(rng), self.power(self.pi, k))


VMAX2, VMAXQ = 16, 10  # bounds on v(Det T) for p = 2 (the W3.4 enumeration runs over O_L / 2^(v+1))
FIELDS2 = [Field(2)] + [Field(2, d) for d in (-1, 3, -3, 2, -2, 6, -6)]
FIELDSP = [Field(3), Field(5), Field(7), Field(3, -1), Field(3, 3), Field(5, 2), Field(5, 5)]


# ---------- 2x2x2 tensors ----------

CUBE = list(itertools.product((0, 1), repeat=3))
PAIRS = [((0, 0, 0), (1, 1, 1)), ((0, 0, 1), (1, 1, 0)), ((0, 1, 0), (1, 0, 1)), ((1, 0, 0), (0, 1, 1))]
E_TET = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
O_TET = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]
CLASSES = [(x, x, y, y) for x, y in PAIRS] + [tuple(E_TET), tuple(O_TET)]
COEF = [(0, 1, 1), (1, 0, 1), (1, 1, 0)]  # d, f, g: the coefficient attached to legs 1, 2, 3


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


def in_gl2(F, g):
    return all(F.integral(g[i][j]) for i in (0, 1) for j in (0, 1)) and F.val(det2(F, g)) == 0


def ident(F):
    return [[F.one(), F.zero()], [F.zero(), F.one()]]


def lower(F, t):
    """x_k = 1 slice += t * (x_k = 0 slice)."""
    return [[F.one(), F.zero()], [t, F.one()]]


def leg_form(F, X, leg):
    others = [k for k in range(3) if k != leg]
    A = [[None, None], [None, None]]
    B = [[None, None], [None, None]]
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


def rank_mod_pi(F, X):
    """D2 with pi_L in place of p: 0, 1 or 2 (= 'rank >= 2')."""
    if all(not F.is_zero(X[x]) and F.val(X[x]) > 0 or F.is_zero(X[x]) for x in CUBE):
        return 0
    for leg in range(3):
        if any(not F.is_zero(c) and F.val(c) == 0 for c in leg_form(F, X, leg)):
            return 2
    return 1


# ---------- U_L(D) ----------

def U_and_y(F, D):
    """U_L(D) and some y in O_L with Psi(y) = min(v(D), v(D - y^2) - 2 v(2)) = U_L(D).
    p odd: U = v(D), y = 0.  p = 2: Lemma W3.4 enumeration modulo 2^M, M = ceil(v(D)) + 1, restricted to
    y in pi^k O_L, k = ceil(e v(D) / 2): if 2 v(y) < v(D) the capped value is 2 v(y) < v(D), which y = 0
    already beats, so the maximum is attained on pi^k O_L; z runs over O_L / 2^M' with v(pi^k 2^M') >= M."""
    vD = F.val(D)
    if F.p != 2:
        return vD, F.zero()
    cap, M = vD + 2, math.ceil(vD) + 1
    k = math.ceil(F.e * vD / 2)
    Mp = max(0, math.ceil(M - Fr(k, F.e)))
    pk = F.power(F.pi, k)
    tau, ybest = None, None
    for z in F.reps(Mp):
        y = F.mul(pk, z)
        v = F.val(F.sub(D, F.mul(y, y)))
        t = cap if v is None else min(v, cap)
        if tau is None or t > tau:
            tau, ybest = t, y
            if tau == cap:
                break
    return min(vD, tau - 2), ybest


def U_full(F, D):
    """Lemma W3.4 enumeration over all of O_L / 2^M (p = 2), for cross-checking U_and_y."""
    vD = F.val(D)
    cap, M = vD + 2, math.ceil(vD) + 1
    tau = None
    for y in F.reps(M):
        v = F.val(F.sub(D, F.mul(y, y)))
        t = cap if v is None else min(v, cap)
        tau = t if tau is None or t > tau else tau
    return min(vD, tau - 2)


def psi(F, D, y):
    v = F.val(F.sub(D, F.mul(y, y)))
    vD = F.val(D)
    return vD if v is None else min(vD, v - 2 * F.v2)


# ---------- (P) polynomial identities ----------

class Poly:
    """Q[x_0, ..., x_{n-1}] as {exponent tuple: Fraction}."""

    def __init__(self, n):
        self.NV = n

    def _s(self, d):
        return {k: v for k, v in d.items() if v != 0}

    def var(self, i):
        e = [0] * self.NV
        e[i] = 1
        return {tuple(e): Fr(1)}

    def const(self, c):
        return self._s({(0,) * self.NV: Fr(c)})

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

    def scale(self, c, a):
        return self.mul(self.const(c), a)


def normal_poly(Z, d, f, g, h):
    X = {x: Z.zero() for x in CUBE}
    X[(0, 0, 0)], X[(0, 1, 1)], X[(1, 0, 1)], X[(1, 1, 0)], X[(1, 1, 1)] = Z.one(), d, f, g, h
    return X


def part_p():
    # Det of the normal form; L-move on leg 1
    Z = Poly(5)
    d, f, g, h, mu = (Z.var(i) for i in range(5))
    N = normal_poly(Z, d, f, g, h)
    D = Z.add(Z.mul(h, h), Z.scale(4, Z.mul(d, Z.mul(f, g))))
    check(hyperdet(Z, N) == D, "(P) Det(N) = h^2 + 4dfg")
    gs = [[[Z.one(), mu], [Z.zero(), Z.one()]], lower(Z, Z.neg(Z.mul(mu, g))), lower(Z, Z.neg(Z.mul(mu, f)))]
    X = act(Z, N, gs)
    fg = Z.mul(f, g)
    dn = Z.sub(Z.add(d, Z.mul(mu, h)), Z.mul(Z.mul(mu, mu), fg))
    hn = Z.sub(h, Z.scale(2, Z.mul(mu, fg)))
    check(X == normal_poly(Z, dn, f, g, hn), "(P) L-move on leg 1 gives (d + mu h - mu^2 fg, f, g, h - 2 mu fg)")
    check(Z.scale(4, Z.mul(fg, dn)) == Z.sub(D, Z.mul(hn, hn)), "(P) 4 fg d' = D - h'^2")
    # U-moves with independent parameters
    Z = Poly(7)
    d, f, g, h, be, ga, ep = (Z.var(i) for i in range(7))
    X = act(Z, normal_poly(Z, d, f, g, h), [lower(Z, ep), lower(Z, ga), lower(Z, be)])
    want = {(0, 0, 0): Z.one(), (0, 0, 1): be, (0, 1, 0): ga, (1, 0, 0): ep,
            (0, 1, 1): Z.add(d, Z.mul(be, ga)), (1, 0, 1): Z.add(f, Z.mul(be, ep)), (1, 1, 0): Z.add(g, Z.mul(ga, ep)),
            (1, 1, 1): Z.add(Z.add(Z.add(h, Z.mul(ep, d)), Z.add(Z.mul(ga, f), Z.mul(be, g))),
                             Z.mul(be, Z.mul(ga, ep)))}
    check(X == want, "(P) U-move entries")
    # clearing: general T with t000 = 1
    Z = Poly(7)
    b, c, d, e, f, g, h = (Z.var(i) for i in range(7))
    T = {(0, 0, 0): Z.one(), (0, 0, 1): b, (0, 1, 0): c, (0, 1, 1): d,
         (1, 0, 0): e, (1, 0, 1): f, (1, 1, 0): g, (1, 1, 1): h}
    X = act(Z, T, [lower(Z, Z.neg(e)), lower(Z, Z.neg(c)), lower(Z, Z.neg(b))])
    hs = Z.add(Z.sub(h, Z.add(Z.add(Z.mul(b, g), Z.mul(c, f)), Z.mul(d, e))), Z.scale(2, Z.mul(b, Z.mul(c, e))))
    check(X == normal_poly(Z, Z.sub(d, Z.mul(b, c)), Z.sub(f, Z.mul(b, e)), Z.sub(g, Z.mul(c, e)), hs),
          "(P) clearing formulas")
    check(hyperdet(Z, X) == hyperdet(Z, T), "(P) clearing preserves Det")
    # r = (h - y)/2: 4(dfg + r^2) = (D - y^2) - 4ry
    Z = Poly(5)
    d, f, g, h, y = (Z.var(i) for i in range(5))
    r = Z.scale(Fr(1, 2), Z.sub(h, y))
    dfg = Z.mul(d, Z.mul(f, g))
    D = Z.add(Z.mul(h, h), Z.scale(4, dfg))
    check(Z.scale(4, Z.add(dfg, Z.mul(r, r))) == Z.sub(Z.sub(D, Z.mul(y, y)), Z.scale(4, Z.mul(r, y))),
          "(P) 4 omega = (D - y^2) - 4 r y")
    # h_X * dfg with dfg = w - r^2 and h = y + 2r
    Z = Poly(3)
    y, r, w = (Z.var(i) for i in range(3))
    W = Z.sub(w, Z.mul(r, r))
    lhs = Z.sub(Z.sub(Z.mul(Z.add(y, Z.scale(2, r)), W), Z.scale(3, Z.mul(r, W))), Z.mul(r, Z.mul(r, r)))
    check(lhs == Z.sub(Z.mul(y, W), Z.mul(r, w)), "(P) (h - 3r) dfg - r^3 = y dfg - r omega")
    Z = Poly(3)
    y, r, E = (Z.var(i) for i in range(3))
    w = Z.sub(Z.scale(Fr(1, 4), E), Z.mul(r, y))
    W = Z.sub(w, Z.mul(r, r))
    check(Z.sub(Z.mul(y, W), Z.mul(r, w)) == Z.sub(Z.mul(Z.scale(Fr(1, 4), E), Z.sub(y, r)), Z.mul(r, Z.mul(y, y))),
          "(P) y dfg - r omega = (E/4)(y - r) - r y^2")


# ---------- (E) e_min over Q_2 ----------

def part_e():
    rows = []
    Q2, Q2u = FIELDS2[0], FIELDS2[3]
    assert Q2u.d == -3 and Q2u.e == 1
    cls_field = {1: None, 3: 3, 5: -3, 7: -1, 2: 2, 6: 6, 10: -6, 14: -2}
    for base in (1, 3, 5, 7, 2, 6, 10, 14):
        for mult in (1, 4, 16):
            Dn = base * mult
            k = vp(2, Dn)
            cond = (k % 2 == 0) and ((Dn >> k) % 4 == 1)
            for F in (Q2, Q2u):
                U, _ = U_and_y(F, F.const(Dn))
                check((U == F.val(F.const(Dn))) == cond, f"(E) U = v(D) iff cond, {F.name}, D = {Dn}")
            d = cls_field[base]
            if d is None:
                check(cond, f"(E) squares satisfy cond, D = {Dn}")
                rows.append((Dn, cond, "Q_2", 1))
                continue
            L = [F for F in FIELDS2 if F.d == d][0]
            U, _ = U_and_y(L, L.const(Dn))
            check(U == L.val(L.const(Dn)), f"(E) U = v(D) in Q_2(sqrt D), D = {Dn}")
            check((L.e == 1) == cond, f"(E) e(Q_2(sqrt D)) = 1 iff cond, D = {Dn}")
            rows.append((Dn, cond, L.name, L.e))
    # restricted enumeration (y in pi^k O_L) = full Lemma W3.4 enumeration
    nx = 0
    for F in FIELDS2:
        for Dn in (1, 3, 5, 7, 2, 6, 10, 14, 12, 20, 28, 8, 24):
            for D in (F.const(Dn), F.add(F.const(Dn), F.mul(F.const(4), F.w() if F.d is not None else F.one()))):
                if F.is_zero(D) or F.val(D) > 3:
                    continue
                check(U_and_y(F, D)[0] == U_full(F, D), f"(E) restricted = full enumeration {F.name} D = {D}")
                nx += 1
    return rows, nx


# ---------- (C) the construction of Theorem W2.1 ----------

def normal_form(F, T):
    """Returns (gs, N) with N = gs . T in normal form (t000 = 1, t001 = t010 = t100 = 0)."""
    x0 = next(x for x in CUBE if not F.is_zero(T[x]) and F.val(T[x]) == 0)
    swap = [[F.zero(), F.one()], [F.one(), F.zero()]]
    gs = [swap if x0[k] else ident(F) for k in range(3)]
    X = act(F, T, gs)
    a = X[(0, 0, 0)]
    sc = [[F.inv(a), F.zero()], [F.zero(), F.one()]]
    X = act(F, X, [sc, ident(F), ident(F)])
    gs[0] = mat_mul(F, sc, gs[0])
    cl = [lower(F, F.neg(X[(1, 0, 0)])), lower(F, F.neg(X[(0, 1, 0)])), lower(F, F.neg(X[(0, 0, 1)]))]
    X = act(F, X, cl)
    gs = [mat_mul(F, cl[k], gs[k]) for k in range(3)]
    return gs, X


def construct(F, T):
    D = hyperdet(F, T)
    U, _ = U_and_y(F, D)
    gs0, N = normal_form(F, T)
    for x in ((0, 0, 1), (0, 1, 0), (1, 0, 0)):
        check(F.is_zero(N[x]), f"(C) normal form zero pattern {F.name}")
    check(N[(0, 0, 0)] == F.one(), f"(C) normal form t000 = 1 {F.name}")
    DN = hyperdet(F, N)
    UN, y = U_and_y(F, DN)
    check(UN == U, f"(C) U(Det N) = U(Det T) (unit square factor) {F.name}")
    DT, D = D, DN
    h = N[(1, 1, 1)]
    cs = [N[x] for x in COEF]
    if trop(F, N) >= U:
        return gs0, N, DT, U, "N"
    check(all(not F.is_zero(c) for c in cs), f"(C) d f g nonzero when trop(N) < U {F.name}")
    vs = [F.val(c) for c in cs]
    Sig = sum(vs)
    check(U > Sig, f"(C) trop(N) < U forces U > Sigma {F.name}")
    check(psi(F, D, y) == U, f"(C) Psi(y) = U {F.name}")
    if F.is_zero(F.sub(h, y)) or (not F.is_zero(F.add(h, y)) and F.val(F.add(h, y)) > F.val(F.sub(h, y))):
        y = F.neg(y)
    hy = F.sub(h, y)
    check(F.val(hy) >= Sig / 2 + F.v2, f"(C) v(h - y) >= Sigma/2 + v(2) {F.name}")
    k = max(range(3), key=lambda i: vs[i])
    if vs[k] >= Sig / 2:
        i, j = [m for m in range(3) if m != k]
        mu = F.div(hy, F.mul(F.const(2), F.mul(cs[i], cs[j])))
        check(F.integral(mu), f"(C) L-move mu integral {F.name}")
        gl = [None, None, None]
        gl[k] = [[F.one(), mu], [F.zero(), F.one()]]
        gl[i] = lower(F, F.neg(F.mul(mu, cs[j])))
        gl[j] = lower(F, F.neg(F.mul(mu, cs[i])))
        kind = "L"
    else:
        r = F.mul(hy, F.const(Fr(1, 2)))
        gl = [lower(F, F.neg(F.div(r, cs[m]))) for m in range(3)]
        kind = "O"
    X = act(F, N, gl)
    if kind == "L":
        check(X[(1, 1, 1)] == y and all(F.is_zero(X[x]) for x in ((0, 0, 1), (0, 1, 0), (1, 0, 0))),
              f"(C) L-move realises h' = y {F.name}")
    gs = [mat_mul(F, gl[m], gs0[m]) for m in range(3)]
    return gs, X, DT, U, kind


def certify(F, T, tag, stats):
    gs, X, D, U, kind = construct(F, T)
    for g in gs:
        check(in_gl2(F, g), f"(C) g in GL_2(O_L) {F.name}")
    check(act(F, T, gs) == X, f"(C) X = g T {F.name}")
    dg = F.one()
    for g in gs:
        dg = F.mul(dg, det2(F, g))
    check(hyperdet(F, X) == F.mul(F.mul(dg, dg), D), f"(C) Det X = (prod det g)^2 Det T {F.name}")
    check(trop(F, X) == U, f"(C) trop(gT) = U_L(Det T) {F.name} {tag} {kind}")
    key = (F.name, tag, kind)
    stats[key] = stats.get(key, 0) + 1
    return D, U


def rand_gl2(F, rng):
    g = ident(F)
    for k in range(3):
        a = F.rand_int(rng, -3, 3)
        g = mat_mul(F, g, [[F.one(), a], [F.zero(), F.one()]] if k % 2 == 0 else lower(F, a))
    u = F.rand_unit(rng)
    return mat_mul(F, g, [[u, F.zero()], [F.zero(), F.one()]])


def normal_elem(F, d, f, g, h):
    X = {x: F.zero() for x in CUBE}
    X[(0, 0, 0)], X[(0, 1, 1)], X[(1, 0, 1)], X[(1, 1, 0)], X[(1, 1, 1)] = F.one(), d, f, g, h
    return X


def gen_rank1(F, rng, kind, vmax):
    """kind 'tri': v(d), v(f), v(g) satisfy the strict triangle inequality and h is near 2 sqrt(-dfg);
    'non': the largest valuation is at least the sum of the other two; 'rnd': random rank 1.
    Valuations in units 1/e.  Returns T = g0 N (Z_p coefficients when F = Q_p)."""
    e = F.e
    while True:
        if kind == "tri":
            a, b = rng.randint(1, 2 * e), rng.randint(1, 2 * e)
            m = rng.randint(max(a, b) + 1, a + b)
            c = 2 * m - a - b
            if not (c < a + b and c >= 1 and m > max(a, b)):
                continue
            d, f = F.rand_val(rng, a), F.rand_val(rng, b)
            r0 = F.rand_val(rng, m)
            eta = F.rand_val(rng, 2 * m + rng.randint(1, 2 * e))
            g = F.div(F.add(F.neg(F.mul(r0, r0)), eta), F.mul(d, f))
            y0 = F.zero() if rng.random() < 0.25 else F.rand_val(rng, m + rng.randint(1, 2 * e))
            h = F.add(F.mul(F.const(2), r0), y0) if rng.random() < 0.75 else F.rand_val(rng, m + e * int(F.v2) + rng.randint(1, 2 * e))
        elif kind == "non":
            b, c = rng.randint(1, 2 * e), rng.randint(1, 2 * e)
            a = b + c + rng.randint(0, 2 * e)
            d, f, g = F.rand_val(rng, a), F.rand_val(rng, b), F.rand_val(rng, c)
            h = F.zero() if rng.random() < 0.2 else F.rand_val(rng, rng.randint(1, a + b + c + 2 * e))
        else:
            d, f, g, h = (F.rand_val(rng, rng.randint(1, 3 * e)) for _ in range(4))
        N = normal_elem(F, d, f, g, h)
        D = hyperdet(F, N)
        if F.is_zero(D):
            continue
        lim = vmax if F.p == 2 else 12
        if F.val(D) > lim:
            continue
        return act(F, N, [rand_gl2(F, rng) for _ in range(3)])


def part_c():
    rng = random.Random(20261224)
    stats, n, nontriv = {}, 0, 0
    plan = [(F, VMAX2 if F.d is None else VMAXQ) for F in FIELDS2] + [(F, 12) for F in FIELDSP]
    for F, vmax in plan:
        for kind, cnt in (("tri", 8), ("non", 5), ("rnd", 3)):
            for _ in range(cnt):
                T = gen_rank1(F, rng, kind, vmax)
                check(rank_mod_pi(F, T) == 1, f"(C) generated tensor has rank 1 mod pi {F.name}")
                if F.d is None:
                    check(all(T[x][1] == 0 and T[x][0].denominator % F.p != 0 for x in CUBE),
                          f"(C) Z_p coefficients {F.name}")
                certify(F, T, kind, stats)
                n += 1
        # O_L-coefficient tensors (W3.8 as stated) and rank >= 2 tensors
        if F.d is not None:
            for _ in range(2):
                while True:
                    T = {x: F.mul(F.pi, F.rand_int(rng, -3, 3)) for x in CUBE}
                    T[(0, 0, 0)] = F.add(F.rand_unit(rng), T[(0, 0, 0)])
                    D = hyperdet(F, T)
                    if not F.is_zero(D) and F.val(D) <= (vmax if F.p == 2 else 12) and rank_mod_pi(F, T) == 1:
                        break
                certify(F, T, "O_L", stats)
                n += 1
        for _ in range(2):
            while True:
                T = {x: F.rand_int(rng, -3, 3) for x in CUBE}
                D = hyperdet(F, T)
                if not F.is_zero(D) and F.val(D) <= (vmax if F.p == 2 else 12) and rank_mod_pi(F, T) == 2:
                    break
            certify(F, T, "rk2", stats)
            n += 1
    for key, cnt in stats.items():
        if key[2] != "N":
            nontriv += cnt
    return n, nontriv, stats


# ---------- (S) ----------

def part_s():
    rng = random.Random(77)
    ns = 0
    for F in (FIELDS2[0], FIELDS2[1], FIELDS2[5], FIELDSP[0], FIELDSP[4]):
        for kind in ("tri", "non"):
            for _ in range(3):
                T = gen_rank1(F, rng, kind, VMAX2 if F.d is None else VMAXQ)
                U, _ = U_and_y(F, hyperdet(F, T))
                for _ in range(6):
                    X = act(F, T, [rand_gl2(F, rng) for _ in range(3)])
                    t = trop(F, X)
                    check(t is not None and t <= U, f"(S) trop(gT) <= U {F.name}")
                    ns += 1
    return ns


def main():
    part_p()
    erows, nx = part_e()
    CAT[0] = "EXACT CERTIFICATE"
    nc, nontriv, stats = part_c()
    CAT[0] = "EXACT SAMPLE"
    ns = part_s()
    print("EXACT EXHAUSTIVE")
    print("  (P)  Det(N) = h^2 + 4dfg; clearing; L-move and 4fg d' = D - h'^2; U-move entries;")
    print("       4 omega = (D - y^2) - 4ry; y dfg - r omega = (E/4)(y - r) - r y^2  (identities over Q)")
    print("  (E)  e_min over Q_2 (classes of Q_2^x/(Q_2^x)^2 times 1, 4, 16): (D, cond, Q_2(sqrt D), e)")
    print("         " + " ".join(f"({a},{int(b)},{c.replace('Q_2(sqrt ', 'r').rstrip(')')},{e})" for a, b, c, e in erows))
    print(f"       enumeration over pi^k O_L agrees with the full Lemma W3.4 enumeration: {nx} cases, v(D) <= 3")
    print("EXACT CERTIFICATE (construction of Theorem W2.1, per instance)")
    print(f"  (C)  {nc} tensors, {nontriv} with trop(N) < U (L- or O-branch): g in G(O_L), X = gT, trop(X) = U_L(Det T)")
    by_field = {}
    for (name, tag, kind), cnt in sorted(stats.items()):
        by_field.setdefault(name, []).append(f"{tag}/{kind}:{cnt}")
    for name, items in by_field.items():
        print(f"         {name:<14} " + " ".join(items))
    print("EXACT SAMPLE (seeded; evidence only)")
    print(f"  (S)  trop(gT) <= U_L(Det T) for random g: {ns} cases")
    print("HAND PROOF (Phase3/Week2_Response.md; not asserted here)")
    print("  Thm W2.1 (all p, all finite L, all T with Det != 0), Cor W2.2 ((Col)), Cor W2.3 (e_min), W3.8, conj. 5.3")
    total = sum(COUNT.values())
    print(f"  assertions: {COUNT['EXACT EXHAUSTIVE']} exhaustive + {COUNT['EXACT CERTIFICATE']} certificate + "
          f"{COUNT['EXACT SAMPLE']} sample = {total}, failed: {len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
