#!/usr/bin/env python3
"""Phase 3, Week 3: the tensor-product interaction term Gamma_L(T, U) = kappa_L(T (x) U) - kappa_L(T) - kappa_L(U)
for non-degenerate 2x2x2 blocks (Python 3.8, standard library only).  Supports Phase3/Week3_Interaction.md.

Does not import any other script; the field arithmetic, the Theorem W2.1 construction (copied from
scripts/phase3_w2_check.py) and the exact simplex (copied from scripts/phase2_w4_check.py) are repeated here.
Valuations normalised by v(p) = 1.

Statements (HAND PROOF, Week3_Interaction.md):
  Thm W3-1  p odd, every finite L/Q_p, all T, U in Z_p^{2x2x2} with Det T Det U != 0:
            kappa_L(T (x) U) = nu_p(T) + nu_p(U), kappa_L(T (+) U) = (nu_p(T) + nu_p(U))/2, Gamma_L = 0.
  Thm W3-2  p = 2: the same when U_L(Det T) = v(Det T) and U_L(Det U) = v(Det U) (zero deficit over L).
  Thm W3-3  p = 2, K one of the six ramified quadratic fields with Eisenstein basis 1, pi, S_K its structure
            tensor: kappa_2(T (x) S_K) >= U_K(Det T)/4 + 1/4, hence
            (U_K(D) - U_2(D))/4 <= Gamma_2(T, S_K) <= (v(D) - U_2(D))/4 + (v(D_K) - 1)/4, D = Det T.

Five categories (Step 0 review, V1.2.1):
  HAND PROOF / EXACT CERTIFICATE / EXACT EXHAUSTIVE / EXACT SAMPLE / REPORT ONLY.

EXACT EXHAUSTIVE:
  (D)  for the six ramified K: Det S_K = disc(1, pi), v and U_2 of it, kappa_2(S_K) = U_2(Det S_K)/4 = 1/4;
       S_{Q_2(sqrt 2)} is T_2 after swapping indices on legs 1, 2; Det T mod 4 in {0, 1} over all
       4^8 tensors mod 4 (so D = 2, 3 mod 4 never occurs); U_K(Det S_K') = U_K'(Det S_K) for all 36 pairs;
       fibre example e000 + 8 e111 vs N(2, 2, 4, 0): same Det 64, rank 1, content 0, different flattening minors;
       table of the Theorem W3-3 lower endpoint (U_K(D) - U_2(D))/4 for the realisable D in
       {1,3,5,7,2,6,10,14} x {1,4,16} (D = 0, 1 mod 4; Theorem W2.1 enumeration).
EXACT CERTIFICATE (per instance; the general statements are the theorems above):
  (O)  p odd (Q_3, Q_5, Q_7, Q_3(sqrt -1), Q_5(sqrt 5)) and (Z) p = 2 zero-deficit pairs (Q_2,
       Q_2(sqrt -3), Q_2(sqrt 2)): X = gT, Y = g'U from the Theorem W2.1 construction, the exact LP gives
       m_L(X) = nu(T), m_L(Y) = nu(U), m_L(X (x) Y) = nu(T) + nu(U), m_L(X (+) Y) = (nu(T) + nu(U))/2;
       X (x) Y = (g (x) g')(T (x) U) checked on the first pairs.  With Theorem W4.7 (upper bound, HAND PROOF)
       this certifies Gamma_L(T, U) = 0 and the direct-sum value for that pair.
  (R)  p = 2, six ramified K, blocks T_2, GHZ, S_{K'} (six), S_{Z_2[zeta_3]}, random mod-2 rank 1 and
       rank 2 tensors: g in G(O_K) from the Theorem W2.1 construction, exact LP m_K(gT) = U_K(Det T)/4;
       R(gT) = G.(T (x) S_K) with G in GL_4(Z_2)^3; exact LP m_2(R(gT)) >= U_K(Det T)/4 + 1/4 and
       <= nu(T) + nu(S_K).  The interval endpoints for Gamma_2(T, S_K) are printed.
EXACT SAMPLE:
  (H)  R(gX) = G.R(X) for random g in GL_2(O_K)^3 and random X (restriction-of-scalars convention).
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


# ---------- fields: Q_p and Q_p(w), w^2 = d (w^2 = w - 1 for p = 2, d = -3); copied from phase3_w2_check ----------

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



# ---------- Theorem W2.1 construction (copied from phase3_w2_check) ----------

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



# ---------------------------------------------------------------- exact LP (energy)
def simplex_min(A, b, c):
    """min c.x, A x = b, x >= 0, exact (Fraction), two-phase with Bland's rule."""
    m, n = len(A), len(c)
    T = []
    for i in range(m):
        row = [Fr(a) for a in A[i]] + [Fr(int(j == i)) for j in range(m)] + [Fr(b[i])]
        T.append(row)
    basis = [n + i for i in range(m)]
    N = n + m

    def pivot(r, s):
        pv = T[r][s]
        T[r] = [t / pv for t in T[r]]
        for i in range(m):
            if i != r and T[i][s] != 0:
                f = T[i][s]
                T[i] = [a - f * bb for a, bb in zip(T[i], T[r])]
        basis[r] = s

    def run(cost, allowed):
        while True:
            cb = [cost[basis[i]] for i in range(m)]
            enter = None
            for j in range(N):
                if allowed[j] and j not in basis:
                    if cost[j] - sum(cb[i] * T[i][j] for i in range(m)) < 0:
                        enter = j
                        break
            if enter is None:
                return
            best = None
            for i in range(m):
                if T[i][enter] > 0:
                    r = T[i][-1] / T[i][enter]
                    if best is None or r < best[0] or (r == best[0] and basis[i] < basis[best[1]]):
                        best = (r, i)
            pivot(best[1], enter)

    run([Fr(0)] * n + [Fr(1)] * m, [True] * N)
    if sum(T[i][-1] for i in range(m) if basis[i] >= n) != 0:
        return None
    for i in range(m):
        if basis[i] >= n:
            for j in range(n):
                if T[i][j] != 0:
                    pivot(i, j)
                    break
    cost = [Fr(t) for t in c] + [Fr(0)] * m
    run(cost, [True] * n + [False] * m)
    return sum(cost[basis[i]] * T[i][-1] for i in range(m))


def energy(X, dims, val):
    supp = [x for x, a in X.items() if val(a) is not None]
    rows, b = [], []
    for k in range(3):
        for a in range(dims[k]):
            rows.append([1 if x[k] == a else 0 for x in supp])
            b.append(Fr(1, dims[k]))
    return simplex_min(rows, b, [val(X[x]) for x in supp])



# ---------- n x n x n tensors over a Field ----------

def full_idx(n):
    return list(itertools.product(range(n), repeat=3))


def actn(F, X, gs, n):
    """(gX)_{ijk} = sum g1[i][a] g2[j][b] g3[k][c] X_{abc}; X a dict over full_idx(n)."""
    cur = dict(X)
    for leg in range(3):
        new = {x: F.zero() for x in cur}
        for x, a in cur.items():
            if F.is_zero(a):
                continue
            for i in range(n):
                gi = gs[leg][i][x[leg]]
                if not F.is_zero(gi):
                    y = list(x)
                    y[leg] = i
                    y = tuple(y)
                    new[y] = F.add(new[y], F.mul(gi, a))
        cur = new
    return cur


def tensor(F, T, U, nT, nU):
    Z = {}
    for x in full_idx(nT):
        for y in full_idx(nU):
            Z[tuple(nU * x[k] + y[k] for k in range(3))] = F.mul(T[x], U[y])
    return Z


def dsum(F, T, U, n):
    Z = {x: F.zero() for x in full_idx(2 * n)}
    for x in full_idx(n):
        Z[x] = T[x]
        Z[tuple(n + t for t in x)] = U[x]
    return Z


def kron(F, g, h):
    n, m = len(g), len(h)
    return [[F.mul(g[i // m][j // m], h[i % m][j % m]) for j in range(n * m)] for i in range(n * m)]


def detn(F, M):
    n = len(M)
    if n == 1:
        return M[0][0]
    s = F.zero()
    for j in range(n):
        if F.is_zero(M[0][j]):
            continue
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        t = F.mul(M[0][j], detn(F, minor))
        s = F.add(s, t) if j % 2 == 0 else F.sub(s, t)
    return s


def in_gln(F, M):
    return all(F.integral(a) for row in M for a in row) and F.val(detn(F, M)) == 0


def m_L(F, X, n):
    return energy(X, (n, n, n), F.val)


def embed(F, T):
    """Z_p-coefficient tensor (values (a, 0)) viewed in the field F."""
    return {x: (Fr(a[0]), Fr(0)) for x, a in T.items()}


def base_block(B, T):
    """Check that T has coefficients in Z_p (second coordinate 0, p-integral)."""
    return all(a[1] == 0 and (a[0] == 0 or vp(B.p, a[0]) >= 0) for a in T.values())


# ---------- restriction of scalars for K = Q_2(w), basis 1, pi ----------

def coords(F, pi, z):
    b = z[1] / pi[1]
    return [z[0] - b * pi[0], b]


def restrict(F, pi, X, n):
    """R(X)_{(a,i),(b,j),(c,k)} = coord_k(pi^{i+j} X_{abc}), as (Fraction, 0) pairs."""
    pw = [F.one(), pi, F.mul(pi, pi)]
    R = {}
    for (a, b, c), z in X.items():
        for i in range(2):
            for j in range(2):
                cz = coords(F, pi, F.mul(pw[i + j], z))
                for k in range(2):
                    R[(2 * a + i, 2 * b + j, 2 * c + k)] = (cz[k], Fr(0))
    return R


def blockify(F, pi, g, transpose):
    """Image of g in M_{2n}(Z_2): z -> [z]^T (legs 1, 2) or z -> [z] (leg 3); [z] column k = coords(z pi^k)."""
    n = len(g)
    G = [[(Fr(0), Fr(0))] * (2 * n) for _ in range(2 * n)]
    G = [row[:] for row in G]
    for a in range(n):
        for a2 in range(n):
            cols = [coords(F, pi, F.mul(g[a][a2], F.power(pi, k))) for k in range(2)]
            M = [[cols[k][i] for k in range(2)] for i in range(2)]
            for i in range(2):
                for i2 in range(2):
                    G[2 * a + i][2 * a2 + i2] = (M[i2][i] if transpose else M[i][i2], Fr(0))
    return G


RAMIFIED = [(2, (Fr(0), Fr(1))), (-2, (Fr(0), Fr(1))), (6, (Fr(0), Fr(1))), (-6, (Fr(0), Fr(1))),
            (-1, (Fr(1), Fr(1))), (3, (Fr(1), Fr(1)))]  # pi = sqrt d, or 1 + sqrt d (Eisenstein)
Q2 = Field(2)


def structure_tensor(F, pi):
    one = {(0, 0, 0): F.one()}
    return restrict(F, pi, one, 1)


def as2(R):
    """A 2x2x2 (Fraction, 0) dict from restrict output with n = 1."""
    return {x: R[x] for x in CUBE}


# ---------- (D) ----------

def part_d():
    rows = []
    T2 = {x: Q2.zero() for x in CUBE}
    T2[(0, 0, 0)], T2[(0, 1, 1)], T2[(1, 0, 1)], T2[(1, 1, 0)] = Q2.const(2), Q2.one(), Q2.one(), Q2.one()
    for d, pi in RAMIFIED:
        K = Field(2, d)
        S = as2(structure_tensor(K, pi))
        DK = hyperdet(Q2, S)
        # disc(1, pi) = (pi - pi')^2 = (2 pi1 w)^2 = 4 d pi1^2
        check(DK == Q2.const(4 * d * pi[1] ** 2), f"(D) Det S_K = disc(1, pi), d = {d}")
        UK2, _ = U_and_y(Q2, DK)
        check(UK2 == 1, f"(D) U_2(Det S_K) = 1, kappa_2(S_K) = 1/4, d = {d}")
        rows.append((d, Q2.val(DK), UK2))
        if d == 2:
            sw = {(1 - a, 1 - b, c): t for (a, b, c), t in S.items()}
            check(sw == T2, "(D) S_{Q_2(sqrt 2)} = T_2 after swaps on legs 1, 2")
    # Det T mod 4 depends only on T mod 4 and lies in {0, 1} (Lemma S0.4: Det = S^2 mod 4)
    seen = set()
    for t in itertools.product(range(4), repeat=8):
        X = dict(zip(CUBE, t))
        P = [X[x] * X[y] for x, y in PAIRS]
        E4 = X[E_TET[0]] * X[E_TET[1]] * X[E_TET[2]] * X[E_TET[3]]
        O4 = X[O_TET[0]] * X[O_TET[1]] * X[O_TET[2]] * X[O_TET[3]]
        det = sum(P) ** 2 - 4 * sum(P[i] * P[j] for i, j in itertools.combinations(range(4), 2)) + 4 * (E4 + O4)
        seen.add(det % 4)
    check(seen == {0, 1}, "(D) Det T mod 4 in {0, 1} for all T mod 4, both values occur")
    # symmetry of the Theorem W3-3 lower bound between two structure tensors
    for (d1, p1), (d2, p2) in itertools.product(RAMIFIED, repeat=2):
        K1, K2 = Field(2, d1), Field(2, d2)
        D1, D2 = hyperdet(Q2, as2(structure_tensor(K1, p1))), hyperdet(Q2, as2(structure_tensor(K2, p2)))
        check(U_and_y(K2, D1)[0] == U_and_y(K1, D2)[0], f"(D) U_K(D_K') = U_K'(D_K), d = {d1}, {d2}")
    # I^+_all does not classify G(Z_2)-orbits: A = e000 + 8 e111 and B = N(2, 2, 4, 0) have the same Det = 64,
    # mod-2 rank 1 and content 0, but different minimal valuations of the 2x2 minors of the leg-1 flattening
    A = {x: Q2.zero() for x in CUBE}
    A[(0, 0, 0)], A[(1, 1, 1)] = Q2.one(), Q2.const(8)
    B = normal_elem(Q2, Q2.const(2), Q2.const(2), Q2.const(4), Q2.zero())

    def minor_val(X):
        rows = [[X[(i, j, k)] for j in (0, 1) for k in (0, 1)] for i in (0, 1)]
        vals = []
        for c1, c2 in itertools.combinations(range(4), 2):
            m = Q2.sub(Q2.mul(rows[0][c1], rows[1][c2]), Q2.mul(rows[0][c2], rows[1][c1]))
            if not Q2.is_zero(m):
                vals.append(Q2.val(m))
        return min(vals)
    check(hyperdet(Q2, A) == hyperdet(Q2, B) == Q2.const(64), "(D) fibre example: Det A = Det B = 64")
    check(rank_mod_pi(Q2, A) == rank_mod_pi(Q2, B) == 1, "(D) fibre example: both mod-2 rank 1")
    check(min(Q2.val(A[x]) for x in CUBE if not Q2.is_zero(A[x])) == 0 ==
          min(Q2.val(B[x]) for x in CUBE if not Q2.is_zero(B[x])), "(D) fibre example: both content 0")
    check((minor_val(A), minor_val(B)) == (3, 1), "(D) fibre example: leg-1 flattening minors 3 vs 1")
    table = []
    for u in (1, 3, 5, 7, 2, 6, 10, 14):
        for s in (1, 4, 16):
            if (u * s) % 4 not in (0, 1):
                continue
            D = Q2.const(u * s)
            U2, _ = U_and_y(Q2, D)
            check(U2 >= 0, f"(D) U_2(D) >= 0 for realisable D = {u * s}")
            lows = []
            for d, pi in RAMIFIED:
                K = Field(2, d)
                UK, _ = U_and_y(K, (D[0], Fr(0)))
                check(UK >= U2, f"(D) U_K(D) >= U_2(D) (monotone), D = {u * s}, d = {d}")
                lows.append((UK - U2) / 4)
            table.append((u * s, Q2.val(D), U2, lows))
    return rows, table


# ---------- (O), (Z): zero-deficit pairs ----------

def rand_block(B, rng, want_rank):
    """A Z_p tensor with Det != 0 and mod-p rank want_rank (1 or 2), v(Det) <= 8."""
    while True:
        if want_rank == 1:
            T = gen_rank1(B, rng, rng.choice(["tri", "non", "rnd"]), 8)
        else:
            T = {x: B.rand_int(rng, -4, 4) for x in CUBE}
        D = hyperdet(B, T)
        if B.is_zero(D) or B.val(D) > 8:
            continue
        if rank_mod_pi(B, T) == want_rank and base_block(B, T):
            return T


def zero_deficit_pair_check(L, T, U, first, stats):
    TL, UL = embed(L, T), embed(L, U)
    DT, DU = hyperdet(L, TL), hyperdet(L, UL)
    nuT, nuU = L.val(DT) / 4, L.val(DU) / 4
    UT, _ = U_and_y(L, DT)
    UU, _ = U_and_y(L, DU)
    check(UT == L.val(DT) and UU == L.val(DU), f"(O/Z) zero deficit over {L.name}")
    gT, X, _, _, _ = construct(L, TL)
    gU, Y, _, _, _ = construct(L, UL)
    for g in gT + gU:
        check(in_gl2(L, g), f"(O/Z) g in GL_2(O_L) {L.name}")
    check(act(L, TL, gT) == X and act(L, UL, gU) == Y, f"(O/Z) X = gT, Y = g'U {L.name}")
    mX, mY = m_L(L, X, 2), m_L(L, Y, 2)
    check(mX == nuT and mY == nuU, f"(O/Z) m_L(gT) = nu(T) {L.name}")
    Z = tensor(L, X, Y, 2, 2)
    if first:
        G = [kron(L, gT[k], gU[k]) for k in range(3)]
        check(all(in_gln(L, Gk) for Gk in G), f"(O/Z) g (x) g' in GL_4(O_L) {L.name}")
        check(actn(L, tensor(L, TL, UL, 2, 2), G, 4) == Z, f"(O/Z) X (x) Y = (g (x) g')(T (x) U) {L.name}")
    mZ = m_L(L, Z, 4)
    check(mZ == nuT + nuU, f"(O/Z) m_L(X (x) Y) = nu(T) + nu(U) {L.name}")
    mS = m_L(L, dsum(L, X, Y, 2), 4)
    check(mS == (nuT + nuU) / 2, f"(O/Z) m_L(X (+) Y) = (nu(T) + nu(U))/2 {L.name}")
    key = L.name
    stats[key] = stats.get(key, 0) + 1


def part_oz():
    rng = random.Random(20261225)
    stats = {}
    plan_odd = [(Field(3), Field(3)), (Field(5), Field(5)), (Field(7), Field(7)),
                (Field(3), Field(3, -1)), (Field(5), Field(5, 5))]
    for B, L in plan_odd:
        for t in range(6):
            T = rand_block(B, rng, 1 if t % 2 == 0 else 2)
            U = rand_block(B, rng, 1 if t < 3 else 2)
            zero_deficit_pair_check(L, T, U, t == 0, stats)
    # p = 2: blocks with zero deficit over L
    for L in (Field(2), Field(2, -3), Field(2, 2)):
        got = 0
        while got < 4:
            T = rand_block(Q2, rng, rng.choice([1, 2]))
            U = rand_block(Q2, rng, rng.choice([1, 2]))
            ok = True
            for W in (T, U):
                D = hyperdet(L, embed(L, W))
                if U_and_y(L, D)[0] != L.val(D):
                    ok = False
            if not ok:
                continue
            zero_deficit_pair_check(L, T, U, got == 0, stats)
            got += 1
    return stats


# ---------- (H), (R): restriction of scalars ----------

def part_h():
    rng = random.Random(5)
    n = 0
    for d, pi in RAMIFIED:
        K = Field(2, d)
        for _ in range(3):
            while True:
                g = [[[K.rand_int(rng, -3, 3) for _ in range(2)] for _ in range(2)] for _ in range(3)]
                if all(in_gl2(K, gk) for gk in g):
                    break
            X = {x: K.rand_int(rng, -3, 3) for x in CUBE}
            G = [blockify(K, pi, g[0], True), blockify(K, pi, g[1], True), blockify(K, pi, g[2], False)]
            okG = all(in_gln(Q2, Gk) for Gk in G)
            lhs = restrict(K, pi, act(K, X, g), 2)
            rhs = actn(Q2, restrict(K, pi, X, 2), G, 4)
            check(okG and lhs == rhs, f"(H) R(gX) = G.R(X), G in GL_4(Z_2)^3, d = {d}")
            n += 1
    return n


def blocks_r(rng):
    T2 = {x: Q2.zero() for x in CUBE}
    T2[(0, 0, 0)], T2[(0, 1, 1)], T2[(1, 0, 1)], T2[(1, 1, 0)] = Q2.const(2), Q2.one(), Q2.one(), Q2.one()
    GHZ = {x: Q2.zero() for x in CUBE}
    GHZ[(0, 0, 0)], GHZ[(1, 1, 1)] = Q2.one(), Q2.one()
    out = [("T2", T2), ("GHZ", GHZ)]
    for d, pi in RAMIFIED:
        out.append((f"S[{d}]", as2(structure_tensor(Field(2, d), pi))))
    out.append(("S[unr]", as2(structure_tensor(Field(2, -3), (Fr(0), Fr(1))))))
    for i in range(3):
        out.append((f"rk1#{i}", rand_block(Q2, rng, 1)))
    for i in range(2):
        out.append((f"rk2#{i}", rand_block(Q2, rng, 2)))
    return out


def part_r():
    rng = random.Random(20261226)
    rows, n, strict = [], 0, 0
    for name, T in blocks_r(rng):
        check(base_block(Q2, T), f"(R) block {name} has Z_2 coefficients")
        D = hyperdet(Q2, T)
        vD = Q2.val(D)
        U2, _ = U_and_y(Q2, D)
        for d, pi in RAMIFIED:
            K = Field(2, d)
            SK = as2(structure_tensor(K, pi))
            DK = hyperdet(Q2, SK)
            TK = embed(K, T)
            UK, _ = U_and_y(K, hyperdet(K, TK))
            g, X, _, _, _ = construct(K, TK)
            check(all(in_gl2(K, gk) for gk in g) and act(K, TK, g) == X, f"(R) g in G(O_K), X = gT, {name}, d = {d}")
            mK = m_L(K, X, 2)
            check(mK == UK / 4, f"(R) m_K(gT) = U_K(Det T)/4 (exact LP), {name}, d = {d}")
            G = [blockify(K, pi, g[0], True), blockify(K, pi, g[1], True), blockify(K, pi, g[2], False)]
            check(all(in_gln(Q2, Gk) for Gk in G), f"(R) G in GL_4(Z_2)^3, {name}, d = {d}")
            R = restrict(K, pi, X, 2)
            check(actn(Q2, tensor(Q2, T, SK, 2, 2), G, 4) == R, f"(R) R(gT) = G.(T (x) S_K), {name}, d = {d}")
            m2 = m_L(Q2, R, 4)
            low = UK / 4 + Fr(1, 4)
            nu = (vD + Q2.val(DK)) / 4
            check(m2 is not None and low <= m2 <= nu, f"(R) U_K/4 + 1/4 <= m_2(R(gT)) <= nu, {name}, d = {d}")
            g_lo = (UK - U2) / 4
            g_hi = (vD - U2) / 4 + (Q2.val(DK) - 1) / 4
            check(Fr(0) <= g_lo <= g_hi, f"(R) 0 <= interval low <= high, {name}, d = {d}")
            strict += int(g_lo > 0)
            rows.append((name, d, vD, U2, UK, m2, low, nu, g_lo, g_hi))
            n += 1
    return rows, n, strict


def fmt(x):
    return str(x)


def main():
    rows_d, table = part_d()
    CAT[0] = "EXACT CERTIFICATE"
    stats = part_oz()
    rows_r, nr, strict = part_r()
    CAT[0] = "EXACT SAMPLE"
    nh = part_h()
    print("EXACT EXHAUSTIVE")
    print("  (D)  S_K, six ramified quadratic K (d, v(Det S_K), U_2): " + " ".join(f"({d},{v},{u})" for d, v, u in rows_d))
    print("       kappa_2(S_K) = 1/4 for all six; S_{Q_2(sqrt 2)} = T_2 up to swaps; Det mod 4 in {0, 1} (4^8 tensors);")
    print("       U_K(Det S_K') = U_K'(Det S_K) for all 36 ordered pairs; fibre example: Det 64, rank 1, content 0,")
    print("       leg-1 flattening 2x2 minors of minimal valuation 3 (e000 + 8 e111) and 1 (N(2,2,4,0))")
    print("       Thm W3-3 lower endpoint (U_K(D) - U_2(D))/4 for K = sqrt 2, -2, 6, -6, -1, 3:")
    for D, vD, U2, lows in table:
        print(f"         D = {D:>3}  v = {vD}  U_2 = {U2}  " + " ".join(fmt(a) for a in lows))
    print("EXACT CERTIFICATE")
    print("  (O)/(Z) zero-deficit pairs: m(gT (x) g'U) = nu(T) + nu(U), m(gT (+) g'U) = (nu(T) + nu(U))/2:")
    print("         " + "  ".join(f"{k}: {v}" for k, v in stats.items()))
    print(f"  (R)  restriction of scalars: {nr} (block, K) instances, {strict} with forced Gamma_2(T, S_K) > 0")
    print("       block    d  v(D) U_2 U_K  m_2(R(gT))  low=U_K/4+1/4  nu   Gamma interval")
    for name, d, vD, U2, UK, m2, low, nu, glo, ghi in rows_r:
        tag = "" if m2 == low else "  (LP above the bound)"
        print(f"       {name:<7} {d:>3}  {fmt(vD):>3} {fmt(U2):>3} {fmt(UK):>3}  {fmt(m2):>9}  {fmt(low):>9}  {fmt(nu):>5}  [{fmt(glo)}, {fmt(ghi)}]{tag}")
    print("EXACT SAMPLE (seeded; evidence only)")
    print(f"  (H)  R(gX) = G.R(X), G in GL_4(Z_2)^3: {nh} cases")
    print("HAND PROOF (Phase3/Week3_Interaction.md; not asserted here)")
    print("  Thm W3-1 (p odd), Thm W3-2 (p = 2, zero deficit), Thm W3-3 (p = 2, T (x) S_K), Cor W3-4, W3-5")
    total = sum(COUNT.values())
    print(f"  assertions: {COUNT['EXACT EXHAUSTIVE']} exhaustive + {COUNT['EXACT CERTIFICATE']} certificate + "
          f"{COUNT['EXACT SAMPLE']} sample = {total}, failed: {len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
