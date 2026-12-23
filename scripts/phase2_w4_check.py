#!/usr/bin/env python3
"""Phase 2, Week 4: tensor products and direct sums of 2x2x2 tensors.

Python 3.8 standard library only; imports no other project script.
Document: Phase2/Week4_Interface.md.

Parts (evidence class in brackets):
  (A) Lemmas W4.1, W4.2: column reduction to lower-triangular form over a DVR and the
      greedy choice of w with sum_i v((Mw)_i) <= v(det M); p = 2, 3, n = 2, 3, 4.
      [EXACT SAMPLE; the lemmas are HAND PROOF]
  (B) Theorem W4.3: n * min v(h<n>) <= sum_k v(det h_k); identity
      Z(w) = h1 diag(h3^T w) h2^T.  [EXACT SAMPLE; HAND PROOF]
  (G) Lemma W4.4: the constructive GHZ-orbit algorithm over Q(sqrt D) on random integer
      tensors: g.T = GHZ exactly and (prod det g_k)^2 * D = 1.  [EXACT SAMPLE; HAND PROOF]
  (K) Theorem W4.5 certificates: for every T = e000 + 2R (R in {0,1}^7, mod-2 rank 1)
      with Det T = 2^k, k >= 1, and for T_2: an explicit s in SL_2(L)^3,
      L = Q_2(2^{1/4}), with s.T = zeta * GHZ, v(zeta) = k/4 = nu_2(T).
      [EXACT CERTIFICATE]
  (L) Proposition W4.6 on samples: m(X (x) Y) = m(X) + m(Y), m(X (+) Y) = (m(X) + m(Y))/2.
      [EXACT SAMPLE; the proposition is HAND PROOF]
  (R) Theorem W4.9: restriction of scalars.  For K = Q_2(sqrt 2), Q_2(i) with basis 1, pi:
      R(gX) = G.R(X) with G in GL(Z_2) (random g), R(T) = T (x) S_K, and the certificate
      kappa_2(T (x) S_K) >= kappa_K(T) + 1/4 for T = T_2 (giving
      kappa_2(T_2 (x) T_2) >= 1 and kappa_2(T_2 (x) S_{Q_2(i)}) >= 5/8).  [EXACT CERTIFICATE]
  (U) Theorem W4.7 on samples: m_2(g(T (x) U)) <= nu(T) + nu(U),
      m_2(g(T (+) U)) <= (nu(T) + nu(U))/2.  [EXACT SAMPLE; HAND PROOF]
  (H) REPORT ONLY: short hill climbs for T_2 (x) T_2 and T_2 (+) T_2 over Q_2.
"""
import itertools
import random
from fractions import Fraction as Fr

FAILS = []
COUNT = {"EXHAUSTIVE": 0, "CERTIFICATE": 0, "SAMPLE": 0}


def check(cond, cls, msg):
    COUNT[cls] += 1
    if not cond:
        FAILS.append(msg)
        print("FAIL:", msg)


def vp(x, p):
    x = Fr(x)
    if x == 0:
        return None
    n, d, k = x.numerator, x.denominator, 0
    while n % p == 0:
        n //= p; k += 1
    while d % p == 0:
        d //= p; k -= 1
    return k


# ---------------------------------------------------------------- matrices over a ring
def mat_mul(A, B, zero):
    return [[sum((A[i][k] * B[k][j] for k in range(len(B))), zero) for j in range(len(B[0]))]
            for i in range(len(A))]


def det(M, zero, one):
    n = len(M)
    if n == 1:
        return M[0][0]
    s = zero
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = M[0][j] * det(minor, zero, one)
        s = s + term if j % 2 == 0 else s - term
    return s


def eye(n, zero, one):
    return [[one if i == j else zero for j in range(n)] for i in range(n)]


def act(g, X, dims, zero):
    """(gX)_{ijk} = sum g1[i][a] g2[j][b] g3[k][c] X[a][b][c]; X dict over full index set."""
    cur = dict(X)
    for k in range(3):
        new = {x: zero for x in cur}
        for x, a in cur.items():
            if a == zero:
                continue
            for i in range(len(g[k])):
                gi = g[k][i][x[k]]
                if gi != zero:
                    y = list(x); y[k] = i
                    new[tuple(y)] = new[tuple(y)] + gi * a
        cur = new
    return cur


def full(entries, dims, zero):
    X = {x: zero for x in itertools.product(*[range(d) for d in dims])}
    X.update(entries)
    return X


def unit_tensor(n, zero, one):
    return full({(i, i, i): one for i in range(n)}, (n, n, n), zero)


def tensor(T, U, nU, zero):
    Z = {}
    for x, a in T.items():
        for y, b in U.items():
            Z[tuple(nU * x[k] + y[k] for k in range(3))] = a * b
    return Z


def dsum(T, U, n, zero):
    Z = {x: zero for x in itertools.product(range(2 * n), repeat=3)}
    for x, a in T.items():
        Z[x] = a
    for y, b in U.items():
        Z[tuple(n + t for t in y)] = b
    return Z


def cayley_det(X):
    P = [X[(0, 0, 0)] * X[(1, 1, 1)], X[(0, 0, 1)] * X[(1, 1, 0)],
         X[(0, 1, 0)] * X[(1, 0, 1)], X[(1, 0, 0)] * X[(0, 1, 1)]]
    S = P[0] + P[1] + P[2] + P[3]
    pp = sum((P[i] * P[j] for i in range(4) for j in range(i + 1, 4)), P[0] * 0)
    XE = X[(0, 0, 0)] * X[(0, 1, 1)] * X[(1, 0, 1)] * X[(1, 1, 0)]
    XO = X[(0, 0, 1)] * X[(0, 1, 0)] * X[(1, 0, 0)] * X[(1, 1, 1)]
    return S * S - 4 * pp + 4 * (XE + XO)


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


# ---------------------------------------------------------------- number fields Q[x]/(f)
class NF:
    """Q[x]/(f), f monic in Z[x] of degree n.  If f is Eisenstein at p, v(sum c_k x^k)
    = min(v_p(c_k) + k/n) (the minimum is unique since the k/n are distinct mod 1)."""

    def __init__(self, f, p, eisenstein):
        self.f = [Fr(c) for c in f]          # f = x^n + f[n-1] x^{n-1} + ... + f[0]
        self.n = len(f)
        self.p = p
        self.eis = eisenstein
        self.zero = E(self, [0] * self.n)
        self.one = E(self, [1] + [0] * (self.n - 1))
        self.x = E(self, [0, 1] + [0] * (self.n - 2)) if self.n > 1 else None

    def c(self, a):
        return E(self, [Fr(a)] + [Fr(0)] * (self.n - 1))


class E:
    __slots__ = ("F", "c")

    def __init__(self, F, c):
        self.F = F
        self.c = [Fr(t) for t in c]

    def _w(self, o):
        return o if isinstance(o, E) else self.F.c(o)

    def __add__(self, o):
        o = self._w(o); return E(self.F, [a + b for a, b in zip(self.c, o.c)])
    __radd__ = __add__

    def __sub__(self, o):
        o = self._w(o); return E(self.F, [a - b for a, b in zip(self.c, o.c)])

    def __rsub__(self, o):
        return self._w(o) - self

    def __neg__(self):
        return E(self.F, [-a for a in self.c])

    def __mul__(self, o):
        o = self._w(o)
        n = self.F.n
        prod = [Fr(0)] * (2 * n - 1)
        for i, a in enumerate(self.c):
            if a:
                for j, b in enumerate(o.c):
                    if b:
                        prod[i + j] += a * b
        for d in range(2 * n - 2, n - 1, -1):
            t = prod[d]
            if t:
                prod[d] = Fr(0)
                for k in range(n):
                    prod[d - n + k] -= t * self.F.f[k]
        return E(self.F, prod[:n])
    __rmul__ = __mul__

    def __eq__(self, o):
        o = self._w(o); return self.c == o.c

    def __ne__(self, o):
        return not self.__eq__(o)

    def __hash__(self):
        return hash(tuple(self.c))

    def mult_matrix(self):
        """[z]: column k = coordinates of z * x^k."""
        cols, b = [], self.F.one
        for k in range(self.F.n):
            cols.append((self * b).c)
            b = b * self.F.x if self.F.n > 1 else b
        return [[cols[k][i] for k in range(self.F.n)] for i in range(self.F.n)]

    def inv(self):
        M = self.mult_matrix()
        n = self.F.n
        A = [row[:] + [Fr(int(i == 0))] for i, row in enumerate(M)]
        for col in range(n):
            piv = next(r for r in range(col, n) if A[r][col] != 0)
            A[col], A[piv] = A[piv], A[col]
            pv = A[col][col]
            A[col] = [t / pv for t in A[col]]
            for r in range(n):
                if r != col and A[r][col] != 0:
                    f = A[r][col]
                    A[r] = [a - f * b for a, b in zip(A[r], A[col])]
        return E(self.F, [A[i][n] for i in range(n)])

    def __truediv__(self, o):
        return self * self._w(o).inv()

    def val(self):
        assert self.F.eis
        best = None
        for k, a in enumerate(self.c):
            if a != 0:
                t = vp(a, self.F.p) + Fr(k, self.F.n)
                best = t if best is None or t < best else best
        return best


def inv2(M, one):
    d = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    di = one / d if isinstance(d, E) else Fr(1) / d
    return [[M[1][1] * di, -M[0][1] * di], [-M[1][0] * di, M[0][0] * di]]


# ---------------------------------------------------------------- (A) Lemmas W4.1, W4.2
def lower_triangularize(M, p):
    """Column operations in GL_n(Z_(p)): returns (B, gamma) with M gamma = B lower triangular."""
    n = len(M)
    B = [row[:] for row in M]
    gam = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for r in range(n):
        cand = [j for j in range(r, n) if B[r][j] != 0]
        j0 = min(cand, key=lambda j: vp(B[r][j], p))
        for R in (B, gam):
            for row in R:
                row[r], row[j0] = row[j0], row[r]
        for j in range(r + 1, n):
            if B[r][j] != 0:
                q = B[r][j] / B[r][r]
                assert vp(q, p) >= 0
                for R in (B, gam):
                    for row in R:
                        row[j] -= q * row[r]
    return B, gam


def greedy_t(B, p):
    n = len(B)
    t = [Fr(0)] * n
    for i in range(n):
        c = sum((B[i][j] * t[j] for j in range(i)), Fr(0))
        if c != 0 and vp(c, p) <= vp(B[i][i], p):
            t[i] = Fr(0)
        else:
            t[i] = Fr(1)
    return t


def rand_gl_q(n, rng, p):
    while True:
        M = [[Fr(rng.randint(-8, 8) * p ** rng.randint(0, 3), p ** rng.randint(0, 2)) for _ in range(n)]
             for _ in range(n)]
        if det(M, Fr(0), Fr(1)) != 0:
            return M


def part_a(rng):
    for p in (2, 3):
        for n in (2, 3, 4):
            for _ in range(40):
                M = rand_gl_q(n, rng, p)
                B, gam = lower_triangularize(M, p)
                ok_tri = all(B[i][j] == 0 for i in range(n) for j in range(i + 1, n))
                ok_mul = mat_mul(M, gam, Fr(0)) == B
                dg = det(gam, Fr(0), Fr(1))
                ok_int = all(vp(a, p) is None or vp(a, p) >= 0 for row in gam for a in row) and vp(dg, p) == 0
                t = greedy_t(B, p)
                w = [sum(gam[i][j] * t[j] for j in range(n)) for i in range(n)]   # M w = B t
                Mw = [sum(M[i][j] * w[j] for j in range(n)) for i in range(n)]
                ok_w = all(vp(a, p) is None or vp(a, p) >= 0 for a in w)
                ok_nz = all(a != 0 for a in Mw)
                ok_bound = ok_nz and sum(vp(a, p) for a in Mw) <= vp(det(M, Fr(0), Fr(1)), p)
                ok_each = ok_nz and all(vp(Mw[i], p) <= vp(B[i][i], p) for i in range(n))
                check(ok_tri and ok_mul and ok_int, "SAMPLE", "W4.1 p=%d n=%d" % (p, n))
                check(ok_w and ok_bound and ok_each, "SAMPLE", "W4.2 p=%d n=%d" % (p, n))


# ---------------------------------------------------------------- (B) Theorem W4.3
def part_b(rng):
    for p in (2, 3):
        for n in (2, 3, 4):
            for _ in range(25):
                h = [rand_gl_q(n, rng, p) for _ in range(3)]
                Z = act(h, unit_tensor(n, Fr(0), Fr(1)), (n, n, n), Fr(0))
                mv = min(vp(a, p) for a in Z.values() if a != 0)
                sdet = sum(vp(det(hk, Fr(0), Fr(1)), p) for hk in h)
                check(n * mv <= sdet, "SAMPLE", "W4.3 p=%d n=%d" % (p, n))
                w = [Fr(rng.randint(-5, 5)) for _ in range(n)]
                Zw = [[sum(w[c] * Z[(a, b, c)] for c in range(n)) for b in range(n)] for a in range(n)]
                h3w = [sum(h[2][c][i] * w[c] for c in range(n)) for i in range(n)]
                D = [[h3w[i] if i == j else Fr(0) for j in range(n)] for i in range(n)]
                h2T = [[h[1][j][i] for j in range(n)] for i in range(n)]
                rhs = mat_mul(mat_mul(h[0], D, Fr(0)), h2T, Fr(0))
                check(Zw == rhs, "SAMPLE", "W4.3 identity Z(w)")


# ---------------------------------------------------------------- (G) Lemma W4.4
def ghz_reduce(T, F, sqrtD):
    """Over the field F (elements E), return g = (g1,g2,g3) with g.T = GHZ (Lemma W4.4).
    sqrtD: an element with sqrtD^2 = Det T."""
    zero, one = F.zero, F.one
    A = [[T[(0, b, c)] for c in range(2)] for b in range(2)]
    B = [[T[(1, b, c)] for c in range(2)] for b in range(2)]
    d2 = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
    for (x0, y0) in [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3)]:
        Ap = [[A[i][j] * x0 + B[i][j] * y0 for j in range(2)] for i in range(2)]
        if d2(Ap) != zero:
            break
    g1 = [[F.c(x0), F.c(y0)], [zero, one]] if x0 != 0 else [[F.c(x0), F.c(y0)], [one, zero]]
    Ainv = inv2(Ap, one)
    g = [g1, Ainv, eye(2, zero, one)]
    X = act(g, T, (2, 2, 2), zero)
    C = [[X[(1, b, c)] for c in range(2)] for b in range(2)]
    eps = d2(g1) * d2(Ainv)
    sq = eps * sqrtD                                   # sq^2 = disc(C) = tr^2 - 4 det
    tr = C[0][0] + C[1][1]
    l1, l2 = (tr + sq) / 2, (tr - sq) / 2

    def evec(l):
        if C[0][1] != zero:
            return [C[0][1], l - C[0][0]]
        if C[1][0] != zero:
            return [l - C[1][1], C[1][0]]
        return [one, zero] if C[0][0] == l else [zero, one]
    v1, v2 = evec(l1), evec(l2)
    P = [[v1[0], v2[0]], [v1[1], v2[1]]]
    PT = [[P[0][0], P[1][0]], [P[0][1], P[1][1]]]
    g = [eye(2, zero, one), inv2(P, one), PT]
    X = act(g, X, (2, 2, 2), zero)
    dl = l1 - l2
    m1 = [[-l2 / dl, one / dl], [l1 / dl, -(one / dl)]]
    X = act([m1, eye(2, zero, one), eye(2, zero, one)], X, (2, 2, 2), zero)
    G1 = mat_mul(m1, g1, zero)
    G2 = mat_mul(inv2(P, one), Ainv, zero)
    G3 = PT
    return [G1, G2, G3], X


def part_g(rng):
    for _ in range(30):
        while True:
            T0 = {x: rng.randint(-4, 4) for x in itertools.product(range(2), repeat=3)}
            D = cayley_det(T0)
            if D != 0:
                break
        r = int(round(abs(D) ** 0.5))
        if r * r == D:
            F = NF([0], None, False)                    # Q itself (x^2 - D reducible)
            sqrtD = F.c(r)
        else:
            F = NF([-D, 0], None, False)                # the field Q[x]/(x^2 - D)
            sqrtD = F.x
        T = {x: F.c(a) for x, a in T0.items()}
        g, X = ghz_reduce(T, F, sqrtD)
        Y = act(g, T, (2, 2, 2), F.zero)
        ghz = {x: (F.one if x in ((0, 0, 0), (1, 1, 1)) else F.zero) for x in Y}
        dets = F.one
        for gk in g:
            dets = dets * (gk[0][0] * gk[1][1] - gk[0][1] * gk[1][0])
        check(all(Y[x] == ghz[x] for x in Y) and dets * dets * D == F.one, "SAMPLE",
              "W4.4 GHZ reduction D=%d" % D)


# ---------------------------------------------------------------- (K) Theorem W4.5 certificates
def part_k():
    F = NF([-2, 0, 0, 0], 2, True)                     # L = Q_2(2^{1/4}), x^4 - 2 Eisenstein
    x = F.x
    sqrt2 = x * x
    cases = []
    T2 = {(0, 0, 0): 2, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}
    cases.append(("T_2", T2))
    others = [x for x in itertools.product(range(2), repeat=3) if x != (0, 0, 0)]
    for bits in itertools.product(range(2), repeat=7):
        T0 = {(0, 0, 0): 1}
        for o, b in zip(others, bits):
            T0[o] = 2 * b
        cases.append(("e000+2R", T0))
    n_cert, ks = 0, set()
    for name, T0 in cases:
        T0f = {x_: T0.get(x_, 0) for x_ in itertools.product(range(2), repeat=3)}
        D = cayley_det(T0f)
        k = vp(D, 2) if D != 0 else None
        if D <= 0 or D != 2 ** k or k < 1:
            continue
        T = {x_: F.c(a) for x_, a in T0f.items()}
        sqrtD = F.one
        for _ in range(k):
            sqrtD = sqrtD * sqrt2                       # (sqrt 2)^k = 2^{k/2}
        g, _ = ghz_reduce(T, F, sqrtD)
        d = [gk[0][0] * gk[1][1] - gk[0][1] * gk[1][0] for gk in g]
        prod = d[0] * d[1] * d[2]                       # prod^2 = 1/D
        if prod * sqrtD != F.one:                       # flip sign with the swap on all legs
            sw = [[F.zero, F.one], [F.one, F.zero]]
            g = [mat_mul(sw, gk, F.zero) for gk in g]
            d = [-t for t in d]
            prod = d[0] * d[1] * d[2]
        assert prod * sqrtD == F.one
        t2 = [[F.one / d[1], F.zero], [F.zero, F.one]]
        t3 = [[F.one / d[2], F.zero], [F.zero, F.one]]
        t1 = [[d[1] * d[2], F.zero], [F.zero, F.one]]
        g = [mat_mul(t1, g[0], F.zero), mat_mul(t2, g[1], F.zero), mat_mul(t3, g[2], F.zero)]
        zeta = F.one
        for _ in range(k):
            zeta = zeta * x                            # zeta = 2^{k/4}, zeta^2 = sqrtD
        s = [[[zeta * a for a in row] for row in g[0]], g[1], g[2]]
        dets = [sk[0][0] * sk[1][1] - sk[0][1] * sk[1][0] for sk in s]
        Y = act(s, T, (2, 2, 2), F.zero)
        ok = all(dk == F.one for dk in dets)
        ok = ok and all(Y[x_] == (zeta if x_ in ((0, 0, 0), (1, 1, 1)) else F.zero) for x_ in Y)
        ok = ok and zeta.val() == Fr(k, 4)
        check(ok, "CERTIFICATE", "W4.5 %s D=%d" % (name, D))
        n_cert += 1
        ks.add(k)
    print("  (K) W4.5 certificates over Q_2(2^{1/4}): %d tensors (T_2 and e000+2R with Det = 2^k), k in %s"
          % (n_cert, sorted(ks)))


# ---------------------------------------------------------------- (L) Proposition W4.6
def part_l(rng):
    val = lambda a: vp(a, 2)
    for _ in range(12):
        X = {x: rng.choice([0, 1, 2, 3, 4, 6, 8]) for x in itertools.product(range(2), repeat=3)}
        Y = {x: rng.choice([0, 1, 2, 3, 4, 6, 8]) for x in itertools.product(range(2), repeat=3)}
        mX, mY = energy(X, (2, 2, 2), val), energy(Y, (2, 2, 2), val)
        if mX is None or mY is None:
            continue
        mT = energy(tensor(X, Y, 2, 0), (4, 4, 4), val)
        mS = energy(dsum(X, Y, 2, 0), (4, 4, 4), val)
        check(mT == mX + mY, "SAMPLE", "W4.6 tensor")
        check(mS == (mX + mY) / 2, "SAMPLE", "W4.6 dsum")


# ---------------------------------------------------------------- (R) restriction of scalars
def restrict(X, F, dims):
    """R(X)_{(a,i),(b,j),(c,k)} = coord_k(x^{i+j} X_{abc}); basis 1, x, ..., x^{e-1}."""
    e = F.n
    pw = [F.one]
    for _ in range(2 * e):
        pw.append(pw[-1] * F.x)
    R = {}
    for (a, b, c), z in X.items():
        for i in range(e):
            for j in range(e):
                w = pw[i + j] * z
                for k in range(e):
                    R[(a * e + i, b * e + j, c * e + k)] = w.c[k]
    return R


def blockify(g, F, transpose_blocks):
    """Image of g in M_{ne}(Z_p) under z -> [z]^T (legs 1,2) or z -> [z] (leg 3)."""
    n, e = len(g), F.n
    G = [[Fr(0)] * (n * e) for _ in range(n * e)]
    for a in range(n):
        for a2 in range(n):
            M = g[a][a2].mult_matrix()
            for i in range(e):
                for i2 in range(e):
                    G[a * e + i][a2 * e + i2] = M[i2][i] if transpose_blocks else M[i][i2]
    return G


def part_r(rng):
    fields = [("Q_2(sqrt2)", NF([-2, 0], 2, True), "sqrt2", Fr(3, 4)),
              ("Q_2(i)", NF([2, -2], 2, True), "1+i", Fr(3, 8))]  # pi = 1+i: pi^2 - 2 pi + 2 = 0
    T2 = full({(0, 0, 0): 2, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}, (2, 2, 2), 0)
    val = lambda a: vp(a, 2)
    for name, F, _, kK in fields:
        S = restrict(full({(0, 0, 0): F.one}, (1, 1, 1), F.zero), F, (1, 1, 1))
        S = {x: S[x] for x in S}
        # (R1) R(T) = T (x) S_K
        TF = {x: F.c(a) for x, a in T2.items()}
        check(restrict(TF, F, (2, 2, 2)) == tensor(T2, S, 2, 0), "SAMPLE", "R(T)=T(x)S " + name)
        # (R2) R(gX) = G.R(X) for random g in GL_2(O_K)^3
        for _ in range(4):
            while True:
                g = [[[F.c(rng.randint(-3, 3)) + F.c(rng.randint(-3, 3)) * F.x for _ in range(2)]
                      for _ in range(2)] for _ in range(3)]
                dets = [gk[0][0] * gk[1][1] - gk[0][1] * gk[1][0] for gk in g]
                if all(dk != F.zero and dk.val() == 0 for dk in dets):
                    break
            X = {x: F.c(rng.randint(-3, 3)) + F.c(rng.randint(-3, 3)) * F.x
                 for x in itertools.product(range(2), repeat=3)}
            G = [blockify(g[0], F, True), blockify(g[1], F, True), blockify(g[2], F, False)]
            lhs = restrict(act(g, X, (2, 2, 2), F.zero), F, (2, 2, 2))
            rhs = act(G, full(restrict(X, F, (2, 2, 2)), (4, 4, 4), Fr(0)), (4, 4, 4), Fr(0))
            okG = all(vp(a, 2) is None or vp(a, 2) >= 0 for Gk in G for row in Gk for a in row)
            okG = okG and all(vp(det(Gk, Fr(0), Fr(1)), 2) == 0 for Gk in G)
            check(okG and all(lhs[x] == rhs[x] for x in lhs), "SAMPLE", "R(gX)=G.R(X) " + name)
        # (R3) certificate: g = (w,w,w), w = [[1,y],[1,y-1]], y = x; weights (-c,c), c = kappa_K(T_2)
        y = F.x
        w = [[F.one, y], [F.one, y - F.one]]
        g = [w, w, w]
        X = act(g, {x: F.c(a) for x, a in T2.items()}, (2, 2, 2), F.zero)
        c = kK
        okX = all(X[x].val() + c * (2 * sum(x) - 3) >= c for x in X if X[x] != F.zero)
        check(okX, "CERTIFICATE", "m_K(gT_2) >= kappa_K " + name)
        e = F.n
        avg = Fr(e - 1, 2 * e)
        yk = [-c, c]
        W1 = {(a * e + i): yk[a] - Fr(i, e) + avg for a in range(2) for i in range(e)}
        W3 = {(a * e + i): yk[a] + Fr(i, e) - avg for a in range(2) for i in range(e)}
        R = restrict(X, F, (2, 2, 2))
        sums_ok = sum(W1.values()) == 0 and sum(W3.values()) == 0
        cert = all(vp(R[x], 2) + W1[x[0]] + W1[x[1]] + W3[x[2]] >= c + avg
                   for x in R if R[x] != 0)
        G = [blockify(g[0], F, True), blockify(g[1], F, True), blockify(g[2], F, False)]
        RT = act(G, full(tensor(T2, S, 2, 0), (4, 4, 4), Fr(0)), (4, 4, 4), Fr(0))
        same = all(RT[x] == R.get(x, Fr(0)) for x in RT)
        check(sums_ok and cert and same, "CERTIFICATE",
              "kappa_2(T_2 (x) S_K) >= kappa_K(T_2) + 1/4 " + name)
        m = energy(RT, (4, 4, 4), val)
        print("  (R) %s: S_K = %s; m_2(G.(T_2 (x) S_K)) = %s (certified lower bound %s)"
              % (name, {x: int(a) for x, a in S.items() if a != 0}, m, c + avg))
    # T_2 (x) S_{Q_2(sqrt2)} is T_2 (x) T_2 up to swapping indices on legs 1, 2 of the second factor
    F = fields[0][1]
    S = restrict(full({(0, 0, 0): F.one}, (1, 1, 1), F.zero), F, (1, 1, 1))
    sw = {(1 - a, 1 - b, c): v for (a, b, c), v in S.items()}
    check(sw == {x: Fr(t) for x, t in T2.items()}, "EXHAUSTIVE", "S_{Q_2(sqrt2)} = T_2 after swaps")


# ---------------------------------------------------------------- (U) Theorem W4.7 samples
def rand_gl4z(rng, steps=12):
    g = [[int(i == j) for j in range(4)] for i in range(4)]
    for _ in range(steps):
        i, j = rng.sample(range(4), 2)
        c = rng.choice([1, -1, 2, -2, 3])
        g = [[g[r][s] + (c * g[j][s] if r == i else 0) for s in range(4)] for r in range(4)]
    return g


def part_u(rng):
    val = lambda a: vp(a, 2)
    T2 = full({(0, 0, 0): 2, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}, (2, 2, 2), 0)
    Si = full({(0, 0, 0): 1, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): -2, (1, 1, 1): 2}, (2, 2, 2), 0)
    E1 = full({(0, 0, 0): 1, (0, 1, 1): 2, (1, 0, 1): 2, (1, 1, 0): 2}, (2, 2, 2), 0)
    pairs = [("T2,T2", T2, T2), ("T2,Si", T2, Si), ("T2,E32", T2, E1)]
    for name, T, U in pairs:
        nu = Fr(vp(cayley_det(T), 2) + vp(cayley_det(U), 2), 4)
        for _ in range(5):
            g = [rand_gl4z(rng) for _ in range(3)]
            mt = energy(act(g, tensor(T, U, 2, 0), (4, 4, 4), 0), (4, 4, 4), val)
            ms = energy(act(g, dsum(T, U, 2, 0), (4, 4, 4), 0), (4, 4, 4), val)
            check(mt is not None and mt <= nu, "SAMPLE", "W4.7 tensor " + name)
            check(ms is not None and ms <= nu / 2, "SAMPLE", "W4.7 dsum " + name)


# ---------------------------------------------------------------- (H) REPORT ONLY
def part_h(rng):
    def fval(a):
        return vp(a, 2)

    def climb(X, iters):
        cur, e = X, energy(X, (4, 4, 4), fval)
        for _ in range(iters):
            k = rng.randrange(3); i, j = rng.sample(range(4), 2); c = rng.choice([1, -1, 2, -2, 4])
            g = [[[int(r == s) for s in range(4)] for r in range(4)] for _ in range(3)]
            g[k][i][j] = c
            Y = act(g, cur, (4, 4, 4), 0)
            if max(abs(a) for a in Y.values()) > 10 ** 12:
                continue
            e2 = energy(Y, (4, 4, 4), fval)
            if e2 is not None and e2 >= e:
                cur, e = Y, e2
        return e
    T2 = full({(0, 0, 0): 2, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}, (2, 2, 2), 0)
    print("  (H) REPORT ONLY, 150-step climbs: T2(x)T2 ->", climb(tensor(T2, T2, 2, 0), 150),
          "; T2(+)T2 ->", climb(dsum(T2, T2, 2, 0), 150))


def main():
    rng = random.Random(20261223)
    part_a(rng); print("(A) done")
    part_b(rng); print("(B) done")
    part_g(rng); print("(G) done")
    part_k(); print("(K) done")
    part_l(rng); print("(L) done")
    part_r(rng); print("(R) done")
    part_u(rng); print("(U) done")
    part_h(rng)
    tot = sum(COUNT.values())
    print("assertions: %d exhaustive + %d certificate + %d sample = %d, failed: %d"
          % (COUNT["EXHAUSTIVE"], COUNT["CERTIFICATE"], COUNT["SAMPLE"], tot, len(FAILS)))
    if FAILS:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
