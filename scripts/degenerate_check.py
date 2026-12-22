#!/usr/bin/env python3
"""Checks for Week03/DegenerateTensors.md (small tensors degenerate modulo p).

A check, not a proof. Pure Python 3 standard library. Output is split into an EXACT
section (integer / Fraction arithmetic; any failure gives exit status 1) and a
FLOATING POINT section (numbers reported with Frank-Wolfe gaps; the only floating
assertions are the K3 search and the lambda_0 threshold, both with stated margins).

Inner value in fixed coordinates (three legs, weights theta, scale s):
    F(X) = max over pi on supp X of s * sum_k theta_k H(pi_k) - lam ln p E_pi v_p(X).

EXACT
 (P) Semi-invariants as polynomials: Det (2x2x2, degree 4) and f6 = det Hess det(sum z_c T_c)
     (2x2x3, degree 6, divided by its content). Every monomial is balanced (each value of
     leg k occurs d/n_k times) -- the hypothesis of Lemma 1.1.
 (A) Det = discriminant of det(x T0 + y T1); Det(gT) = (det g1 det g2 det g3)^2 Det(T);
     16 Det^2 <= |T|_F^8 (Lemma 1.4: |Det| <= |T|_F^4 / 4), equality at GHZ.
 (B) Lemma 1.1 for 2x2x2: for g in GL(Z_p), supp gT carries a distribution with uniform
     marginals and E v_p <= v_p(Det T)/4.
 (C) Reduction classes of 2x2x2 tensors with entries in {0,1,p,p^2}.
 (M) Minimal energy of uniform-marginal distributions (exact vertex enumeration):
     T_p = p e000 + e011 + e101 + e110 has minimal energy 1/4 = v_p(Det)/4 for odd p
     (first-order slope pinned, Theorem 2.3) and 1/4 < 3/4 = v_2(Det)/4 for p = 2;
     minimal energy of g T_p <= 1/4 for random g.
 (H) 2x2x3: f6(gT) = (det g1 det g2)^3 (det g3)^2 f6(T); Lemma 1.1 certificates;
     a search of the family with entries {0,1,p,p^2} for tensors with v_p(f6) >= 1.
 (W) Controls: GHZ has Det = 1; W' = e011+e101+e110 has no uniform-marginal distribution,
     but for every gbar over F_2 (exhaustive) and random gbar over F_3, supp(gbar W')
     carries a distribution with any two marginals uniform; cw_2: uniform marginals at
     the identity and at random gbar (reported).
FLOATING POINT
 (D) T_p curves: lower bounds and F(T_p) with Frank-Wolfe gap, p in {2,3,5,7}; random g search.
 (T) threshold lambda_0 = ln 2 / ln p (equilateral): F_lam(T_p) = s*w for lam >= lambda_0.
 (E) K3 search with block-mixing g.
"""
import itertools
import math
import random
import sys
from fractions import Fraction
from math import gcd

FAIL = {"exact": [], "float": []}
COUNT = {"exact": 0, "float": 0}
INF = float("inf")


def check(cond, msg, kind="exact"):
    COUNT[kind] += 1
    if not cond:
        FAIL[kind].append(msg)


def det(M):
    n = len(M)
    if n == 0:
        return 1
    A = [r[:] for r in M]
    sign, prev = 1, 1
    for k in range(n - 1):
        if A[k][k] == 0:
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    A[k], A[i] = A[i], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def vp(x, p):
    if x == 0:
        return INF
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def rand_gl(q, p, rng, lo=-2, hi=2):
    while True:
        g = [[rng.randint(lo, hi) for _ in range(q)] for _ in range(q)]
        if det(g) % p != 0:
            return g


def apply(T, dims, gs):
    out = {}
    for (a, b, c), x in T.items():
        for i in range(dims[0]):
            ga = gs[0][i][a]
            if not ga:
                continue
            for j in range(dims[1]):
                gb = gs[1][j][b]
                if not gb:
                    continue
                for k in range(dims[2]):
                    gc = gs[2][k][c]
                    if gc:
                        out[(i, j, k)] = out.get((i, j, k), 0) + x * ga * gb * gc
    return {key: x for key, x in out.items() if x != 0}


def rand_tensor(rng, vals, n=(2, 2, 2)):
    T = {}
    for x in itertools.product(*(range(k) for k in n)):
        v = rng.choice(vals)
        if v:
            T[x] = v
    return T


# ---------- semi-invariants ----------

def slices(T, n3):
    return [[[T.get((i, j, c), 0) for j in range(2)] for i in range(2)] for c in range(n3)]


def beta(A, B):
    """Polarisation of det on 2x2 matrices: det(A+B) = det A + beta(A,B) + det B."""
    return A[0][0] * B[1][1] + B[0][0] * A[1][1] - A[0][1] * B[1][0] - B[0][1] * A[1][0]


def hdet(T):
    A, B = slices(T, 2)
    return beta(A, B) ** 2 - 4 * det(A) * det(B)


def hdet_cayley(T):
    a = lambda i, j, k: T.get((i, j, k), 0)
    return (a(0, 0, 0) ** 2 * a(1, 1, 1) ** 2 + a(0, 0, 1) ** 2 * a(1, 1, 0) ** 2
            + a(0, 1, 0) ** 2 * a(1, 0, 1) ** 2 + a(1, 0, 0) ** 2 * a(0, 1, 1) ** 2
            - 2 * (a(0, 0, 0) * a(0, 0, 1) * a(1, 1, 0) * a(1, 1, 1)
                   + a(0, 0, 0) * a(0, 1, 0) * a(1, 0, 1) * a(1, 1, 1)
                   + a(0, 0, 0) * a(1, 0, 0) * a(0, 1, 1) * a(1, 1, 1)
                   + a(0, 0, 1) * a(0, 1, 0) * a(1, 0, 1) * a(1, 1, 0)
                   + a(0, 0, 1) * a(1, 0, 0) * a(0, 1, 1) * a(1, 1, 0)
                   + a(0, 1, 0) * a(1, 0, 0) * a(0, 1, 1) * a(1, 0, 1))
            + 4 * (a(0, 0, 0) * a(0, 1, 1) * a(1, 0, 1) * a(1, 1, 0)
                   + a(0, 0, 1) * a(0, 1, 0) * a(1, 0, 0) * a(1, 1, 1)))


def hess3_raw(T):
    S = slices(T, 3)
    return [[2 * det(S[c]) if c == d else beta(S[c], S[d]) for d in range(3)] for c in range(3)]


# polynomial arithmetic: dict {exponent tuple: int}

def padd(P, Q, c=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0) + c * v
        if R[k] == 0:
            del R[k]
    return R


def pmul(P, Q):
    R = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            R[k] = R.get(k, 0) + v1 * v2
    return {k: v for k, v in R.items() if v}


def generic_slices(dims):
    idx = list(itertools.product(*(range(n) for n in dims)))
    N = len(idx)

    def var(x):
        e = [0] * N
        e[idx.index(x)] = 1
        return {tuple(e): 1}
    S = [[[var((i, j, c)) for j in range(2)] for i in range(2)] for c in range(dims[2])]
    return idx, S


def pdet2(A):
    return padd(pmul(A[0][0], A[1][1]), pmul(A[0][1], A[1][0]), -1)


def pbeta(A, B):
    out = {}
    out = padd(out, pmul(A[0][0], B[1][1]))
    out = padd(out, pmul(B[0][0], A[1][1]))
    out = padd(out, pmul(A[0][1], B[1][0]), -1)
    out = padd(out, pmul(B[0][1], A[1][0]), -1)
    return out


def poly_det_2x2x2():
    idx, S = generic_slices((2, 2, 2))
    b = pbeta(S[0], S[1])
    P = padd(pmul(b, b), pmul(pdet2(S[0]), pdet2(S[1])), -4)
    return idx, P


def poly_f6_2x2x3():
    idx, S = generic_slices((2, 2, 3))
    H = [[{k: 2 * v for k, v in pdet2(S[c]).items()} if c == d else pbeta(S[c], S[d])
          for d in range(3)] for c in range(3)]
    P = {}
    for perm in itertools.permutations(range(3)):
        sgn = 1
        for i in range(3):
            for j in range(i + 1, 3):
                if perm[i] > perm[j]:
                    sgn = -sgn
        term = pmul(pmul(H[0][perm[0]], H[1][perm[1]]), H[2][perm[2]])
        P = padd(P, term, sgn)
    return idx, P


def content(P):
    g = 0
    for v in P.values():
        g = gcd(g, v)
    return g


def balanced(P, idx, dims):
    for e in P:
        deg = sum(e)
        for k, n in enumerate(dims):
            if deg % n:
                return False
            for a in range(n):
                if sum(m for m, x in zip(e, idx) if x[k] == a) != deg // n:
                    return False
    return True


def peval(P, idx, T):
    tot = 0
    for e, c in P.items():
        term = c
        for m, x in zip(e, idx):
            if m:
                term *= T.get(x, 0) ** m
                if term == 0:
                    break
        tot += term
    return tot


F6_CONTENT = None


def f6(T):
    return det(hess3_raw(T)) // F6_CONTENT


# ---------- exact LP ----------

def lp_feasible(A, b):
    """Exact phase-1 simplex (Bland's rule): is there x >= 0 with A x = b?  b >= 0."""
    m, n = len(A), len(A[0])
    T = [[Fraction(v) for v in A[i]] + [Fraction(int(i == j)) for j in range(m)] + [Fraction(b[i])]
         for i in range(m)]
    basis = [n + i for i in range(m)]
    cost = [-sum(T[i][j] for i in range(m)) for j in range(n)] + [Fraction(0)] * m \
        + [-sum(T[i][-1] for i in range(m))]
    while True:
        col = next((j for j in range(n + m) if cost[j] < 0), None)
        if col is None:
            return cost[-1] == 0
        rows = [(T[i][-1] / T[i][col], basis[i], i) for i in range(m) if T[i][col] > 0]
        _, _, r = min(rows)
        pv = T[r][col]
        T[r] = [x / pv for x in T[r]]
        for i in range(m):
            if i != r and T[i][col] != 0:
                f = T[i][col]
                T[i] = [x - f * y for x, y in zip(T[i], T[r])]
        f = cost[col]
        cost = [x - f * y for x, y in zip(cost, T[r])]
        basis[r] = col


def marginal_system(pts, dims, legs=(0, 1, 2)):
    A, b = [], []
    for k in legs:
        n = dims[k]
        for a in range(n):
            A.append([int(x[k] == a) for x in pts])
            b.append(Fraction(1, n))
    return A, b


def uniform_feasible(pts, dims, legs=(0, 1, 2)):
    pts = sorted(pts)
    if not pts:
        return False
    A, b = marginal_system(pts, dims, legs)
    return lp_feasible(A, b)


def uniform_with_energy(X, dims, p, bound):
    """Exact: distribution on supp X, all marginals uniform, sum pi v_p <= bound."""
    pts = sorted(X)
    A, b = marginal_system(pts, dims)
    A = [row + [0] for row in A]
    A.append([vp(X[x], p) for x in pts] + [1])
    b.append(Fraction(bound))
    return lp_feasible(A, b)


def solve_unique(A, b):
    """Unique solution of A x = b (exact), or None (inconsistent or dependent columns)."""
    m, k = len(A), len(A[0])
    M = [[Fraction(A[i][j]) for j in range(k)] + [Fraction(b[i])] for i in range(m)]
    r = 0
    for col in range(k):
        pr = next((i for i in range(r, m) if M[i][col] != 0), None)
        if pr is None:
            return None
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][col]
        M[r] = [x / pv for x in M[r]]
        for i in range(m):
            if i != r and M[i][col] != 0:
                f = M[i][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    if any(M[i][-1] != 0 for i in range(r, m)):
        return None
    return [M[i][-1] for i in range(k)]


def rank(A):
    M = [[Fraction(x) for x in row] for row in A]
    r = 0
    for col in range(len(M[0])):
        pr = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col] / M[r][col]
                M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        r += 1
    return r


def min_energy(X, dims, p):
    """Exact min of E_pi v_p over distributions on supp X with all marginals uniform
    (vertex enumeration); None if no such distribution."""
    pts = sorted(X)
    vs = [vp(X[x], p) for x in pts]
    A, b = marginal_system(pts, dims)
    r = rank(A)
    best = None
    for size in range(1, r + 1):
        for S in itertools.combinations(range(len(pts)), size):
            sol = solve_unique([[row[j] for j in S] for row in A], b)
            if sol is None or any(x < 0 for x in sol):
                continue
            e = sum(x * vs[j] for x, j in zip(sol, S))
            if best is None or e < best:
                best = e
    return best


# ---------- (P) ----------

def part_p():
    global F6_CONTENT
    idx8, D = poly_det_2x2x2()
    check(balanced(D, idx8, (2, 2, 2)), "(P) Det has an unbalanced monomial")
    check(content(D) == 1, f"(P) Det content {content(D)} != 1")
    rng = random.Random(0)
    for _ in range(200):
        T = rand_tensor(rng, [0, 1, -1, 2, 3, -4])
        check(peval(D, idx8, T) == hdet_cayley(T) == hdet(T), f"(P) Det forms differ at {T}")
    idx12, P6 = poly_f6_2x2x3()
    F6_CONTENT = content(P6)
    P6 = {k: v // F6_CONTENT for k, v in P6.items()}
    check(balanced(P6, idx12, (2, 2, 3)), "(P) f6 has an unbalanced monomial")
    for _ in range(100):
        T = rand_tensor(rng, [0, 1, -1, 2, 3], (2, 2, 3))
        check(peval(P6, idx12, T) == f6(T), f"(P) f6 forms differ at {T}")
    return len(D), len(P6), F6_CONTENT


# ---------- (A) ----------

def part_a():
    rng = random.Random(1)
    n = 0
    for _ in range(2000):
        T = rand_tensor(rng, [0, 0, 1, -1, 2, 3, -5, 7])
        D = hdet(T)
        gs = [[[rng.randint(-3, 3) for _ in range(2)] for _ in range(2)] for _ in range(3)]
        check(hdet(apply(T, (2, 2, 2), gs)) == (det(gs[0]) * det(gs[1]) * det(gs[2])) ** 2 * D,
              f"(A) Det equivariance for {T}")
        nrm2 = sum(x * x for x in T.values())
        check(16 * D * D <= nrm2 ** 4, f"(A) |Det| > |T|^4/4 for {T}")
        n += 1
    ghz = {(0, 0, 0): 1, (1, 1, 1): 1}
    check(16 * hdet(ghz) ** 2 == 2 ** 4, "(A) GHZ not extremal for |Det| <= |T|^4/4")
    return n


# ---------- (B) ----------

def T_p(p):
    return {(0, 0, 0): p, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}


def part_b():
    rng = random.Random(2)
    n = 0
    fam = []
    for p in (2, 3, 5):
        fam.append((p, T_p(p)))
        fam.append((p, {(0, 0, 0): 1, (1, 1, 1): p ** 2}))
        fam.append((p, {(0, 0, 0): 1, (0, 1, 1): p, (1, 0, 1): 1, (1, 1, 0): 1, (1, 1, 1): p}))
    for _ in range(60):
        p = rng.choice([2, 3, 5])
        T = rand_tensor(rng, [0, 1, p, p * p, 1 + p])
        if hdet(T) != 0:
            fam.append((p, T))
    for p, T in fam:
        bound = Fraction(vp(hdet(T), p)) / 4
        for _ in range(8):
            gs = [rand_gl(2, p, rng) for _ in range(3)]
            X = apply(T, (2, 2, 2), gs)
            check(uniform_with_energy(X, (2, 2, 2), p, bound), f"(B) no certificate for {T}, p={p}")
            n += 1
    return n


# ---------- (C) ----------

def flat_ranks_mod_p(T, p, dims=(2, 2, 2)):
    def rk(rows):
        A = [[x % p for x in r] for r in rows]
        r = 0
        for col in range(len(A[0])):
            piv = next((i for i in range(r, len(A)) if A[i][col]), None)
            if piv is None:
                continue
            A[r], A[piv] = A[piv], A[r]
            inv = pow(A[r][col], p - 2, p)
            A[r] = [(x * inv) % p for x in A[r]]
            for i in range(len(A)):
                if i != r and A[i][col]:
                    f = A[i][col]
                    A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
            r += 1
        return r
    idx = list(itertools.product(*(range(n) for n in dims)))
    return tuple(rk([[T.get(x, 0) for x in idx if x[k] == a] for a in range(dims[k])])
                 for k in range(3))


def red_type(T, p):
    if hdet(T) % p:
        return "GHZ-type (Det unit)"
    r = flat_ranks_mod_p(T, p)
    if r == (2, 2, 2):
        return "W-type"
    if r == (0, 0, 0):
        return "zero"
    if r == (1, 1, 1):
        return "rank one"
    return "biseparable"


def part_c():
    counts = {}
    for p in (2, 3):
        vals = [0, 1, p, p * p]
        for ent in itertools.product(vals, repeat=8):
            T = {x: v for x, v in zip(itertools.product(range(2), repeat=3), ent) if v}
            D = hdet(T)
            if D == 0:
                continue
            key = (p, min(vp(D, p), 4), red_type(T, p))
            counts[key] = counts.get(key, 0) + 1
    for (p, v, t), c in counts.items():
        check((v == 0) == (t.startswith("GHZ")), f"(C) inconsistent class {(p, v, t)}")
    return counts


# ---------- (M) ----------

def part_m():
    rng = random.Random(6)
    out = {}
    for p in (2, 3, 5, 7):
        T = T_p(p)
        me = min_energy(T, (2, 2, 2), p)
        bound = Fraction(vp(hdet(T), p), 4)
        out[p] = (me, bound)
        check(me == Fraction(1, 4), f"(M) min energy of T_{p} is {me}, expected 1/4")
        check(bound == (Fraction(3, 4) if p == 2 else Fraction(1, 4)), f"(M) v_p(Det T_{p})/4 = {bound}")
        worst = Fraction(0)
        for _ in range(40):
            gs = [rand_gl(2, p, rng) for _ in range(3)]
            mg = min_energy(apply(T, (2, 2, 2), gs), (2, 2, 2), p)
            check(mg is not None and mg <= bound, f"(M) min energy of g T_{p} = {mg} > {bound}")
            worst = max(worst, mg)
        out[(p, "max over random g")] = worst
    return out


# ---------- (H) 2x2x3 ----------

def part_h():
    rng = random.Random(8)
    dims = (2, 2, 3)
    n_eq = n_cert = 0
    for _ in range(300):
        T = rand_tensor(rng, [0, 1, -1, 2, 3], dims)
        gs = [[[rng.randint(-2, 2) for _ in range(n)] for _ in range(n)] for n in dims]
        lhs = f6(apply(T, dims, gs))
        rhs = (det(gs[0]) * det(gs[1])) ** 3 * det(gs[2]) ** 2 * f6(T)
        check(lhs == rhs, f"(H) f6 semi-invariance fails at {T}")
        n_eq += 1
    for _ in range(60):
        p = rng.choice([2, 3, 5])
        T = rand_tensor(rng, [0, 1, 1, p, p * p], dims)
        if f6(T) == 0:
            continue
        bound = Fraction(vp(f6(T), p), 6)
        for _ in range(4):
            gs = [rand_gl(n, p, rng) for n in dims]
            check(uniform_with_energy(apply(T, dims, gs), dims, p, bound),
                  f"(H) no certificate for {T}, p={p}")
            n_cert += 1
    # search: entries {0,1,p,p^2}, v_p(f6) >= 1
    found = []
    stats = {}
    for p in (3, 5):
        seen = 0
        for _ in range(4000):
            T = rand_tensor(rng, [0, 0, 1, 1, p, p * p], dims)
            F = f6(T)
            if F == 0:
                continue
            v = vp(F, p)
            stats[(p, min(v, 3))] = stats.get((p, min(v, 3)), 0) + 1
            if v == 1 and seen < 12 and len(T) <= 7:
                me = min_energy(T, dims, p)
                check(me is not None and me <= Fraction(v, 6), f"(H) id certificate fails {T}")
                found.append((p, T, v, me))
                seen += 1
    return n_eq, n_cert, stats, found


# ---------- (W) controls ----------

def gl2_list(p):
    return [[[a, b], [c, d]] for a in range(p) for b in range(p) for c in range(p) for d in range(p)
            if (a * d - b * c) % p]


def red_support(T, dims, gs, p):
    return {x for x, v in apply(T, dims, gs).items() if v % p}


def cw2():
    T = {}
    for i in (1, 2):
        T[(0, i, i)] = 1
        T[(i, 0, i)] = 1
        T[(i, i, 0)] = 1
    return T


def part_w():
    res = {}
    ghz = {(0, 0, 0): 1, (1, 1, 1): 1}
    check(hdet(ghz) == 1, "(W) Det(GHZ) != 1")
    Wp = {(0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}
    check(hdet(Wp) == 0, "(W) Det(W') != 0")
    check(not uniform_feasible(Wp, (2, 2, 2)), "(W) W' has a uniform-marginal distribution")
    pairs = ((0, 1), (0, 2), (1, 2))
    G = gl2_list(2)
    n = 0
    for gs in itertools.product(G, repeat=3):
        S = red_support(Wp, (2, 2, 2), list(gs), 2)
        for legs in pairs:
            check(uniform_feasible(S, (2, 2, 2), legs), f"(W) two-leg uniform fails, F_2, {gs}")
        n += 1
    res["W' two-leg uniform, F_2 exhaustive"] = n
    rng = random.Random(9)
    G3 = gl2_list(3)
    n = 0
    for _ in range(1500):
        gs = [rng.choice(G3) for _ in range(3)]
        S = red_support(Wp, (2, 2, 2), gs, 3)
        for legs in pairs:
            check(uniform_feasible(S, (2, 2, 2), legs), f"(W) two-leg uniform fails, F_3, {gs}")
        n += 1
    res["W' two-leg uniform, F_3 random"] = n
    C = cw2()
    check(uniform_feasible(C, (3, 3, 3)), "(W) cw_2 identity: no uniform-marginal distribution")
    for p in (2, 3):
        ok = tot = 0
        for _ in range(300):
            gs = [rand_gl(3, p, rng, 0, p - 1) for _ in range(3)]
            S = red_support(C, (3, 3, 3), gs, p)
            ok += uniform_feasible(S, (3, 3, 3))
            tot += 1
        res[f"cw_2 uniform marginals on supp(gbar cw_2), F_{p} random"] = (ok, tot)
    return res


# ---------- numerical inner value with Frank-Wolfe gap ----------

def entropy(dist):
    return -sum(x * math.log(x) for x in dist if x > 0)


def inner_bounds(X, s, theta, lam, p, iters=6000):
    """Returns (lower, upper) for F(X): lower = f(pi), upper = f(pi) + FW gap."""
    pts = list(X)
    vals = [vp(X[x], p) for x in pts]
    n = len(pts)
    pi = [1.0 / n] * n
    lp = math.log(p)
    eta = 0.5 / max(s, 1e-9)
    lo, up = -INF, INF
    for it in range(iters):
        marg = [{}, {}, {}]
        for x, pt in zip(pi, pts):
            for k in range(3):
                marg[k][pt[k]] = marg[k].get(pt[k], 0.0) + x
        val = s * sum(theta[k] * entropy(marg[k].values()) for k in range(3)) \
            - lam * lp * sum(x * v for x, v in zip(pi, vals))
        grad = [s * sum(theta[k] * (-math.log(marg[k][pt[k]]) - 1) for k in range(3))
                - lam * lp * v for pt, v in zip(pts, vals)]
        gap = max(grad) - sum(x * g for x, g in zip(pi, grad))
        lo, up = max(lo, val), min(up, val + gap)
        gm = max(grad)
        pi = [x * math.exp(eta * (g - gm)) for x, g in zip(pi, grad)]
        z = sum(pi)
        pi = [max(x / z, 1e-300) for x in pi]
    return lo, up


def geometry(sides):
    d12, d23, d13 = sides
    s = (d12 + d23 + d13) / 2
    return s, ((s - d23) / s, (s - d13) / s, (s - d12) / s)


W_SUPP = {(0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}


def part_d():
    rows = []
    s, th = geometry((1.0, 1.0, 1.0))
    wl, wu = inner_bounds(W_SUPP, s, th, 0.0, 2, 4000)
    rng = random.Random(3)
    for p in (2, 3, 5, 7):
        T = T_p(p)
        v = vp(hdet(T), p)
        for lam in (0.0, 0.25, 0.5, 1.0, 2.0):
            lo_det = s * math.log(2) - lam * math.log(p) * v / 4
            lo, up = inner_bounds(T, s, th, lam, p)
            rows.append((p, lam, lo_det, lo, up))
        better = 0
        for _ in range(30):
            lam = rng.choice([0.25, 0.5, 2.0])
            gs = [rand_gl(2, p, rng) for _ in range(3)]
            _, up_g = inner_bounds(apply(T, (2, 2, 2), gs), s, th, lam, p, 3000)
            lo_id, _ = inner_bounds(T, s, th, lam, p, 3000)
            if up_g < lo_id - 1e-6:
                better += 1
        rows.append((p, "search", better))
    # collinear placement: x3 between x1, x2 -> theta_3 = 0
    sc, thc = geometry((1.0, 0.5, 0.5))
    cl, cu = inner_bounds(W_SUPP, sc, thc, 0.0, 2, 4000)
    return (wl, wu), rows, (sc, thc, cl, cu)


def part_t(w_low):
    s, th = geometry((1.0, 1.0, 1.0))
    out = []
    for p in (3, 5, 7):
        lam0 = math.log(2) / math.log(p)
        _, up_above = inner_bounds(T_p(p), s, th, 1.02 * lam0, p, 8000)
        lo_below, _ = inner_bounds(T_p(p), s, th, 0.8 * lam0, p, 8000)
        check(up_above < w_low + 1e-4, f"(T) p={p}: F above lambda_0 exceeds s*w", "float")
        check(lo_below > w_low + 1e-4, f"(T) p={p}: F below lambda_0 already s*w", "float")
        out.append((p, lam0, up_above, lo_below))
    return out


def soft(s, a, b):
    m = max(a, b)
    return m + s * math.log(math.exp((a - m) / s) + math.exp((b - m) / s))


def dsum(T, dT, U, dU):
    out = dict(T)
    for (a, b, c), x in U.items():
        out[(a + dT[0], b + dT[1], c + dT[2])] = x
    return out, tuple(x + y for x, y in zip(dT, dU))


def part_e():
    s, th = geometry((1.0, 1.0, 1.0))
    rng = random.Random(4)
    worst = -INF
    trials = 0
    for p in (3, 5):
        Tp = T_p(p)
        ghz = {(0, 0, 0): 1, (1, 1, 1): 1}
        pairs = [(Tp, (2, 2, 2), Tp, (2, 2, 2)), (Tp, (2, 2, 2), ghz, (2, 2, 2)),
                 (Tp, (2, 2, 2), {(0, 0, 0): 1}, (1, 1, 1))]
        for T, dT, U, dU in pairs:
            X, dX = dsum(T, dT, U, dU)
            for lam in (0.5, 2.0):
                def lower(Y, dY):
                    if dY == (1, 1, 1):
                        return 0.0
                    return s * math.log(2) - lam * math.log(p) * vp(hdet(Y), p) / 4
                target = soft(s, lower(T, dT), lower(U, dU))
                for _ in range(10):
                    gs = [rand_gl(n, p, rng, -1, 1) for n in dX]
                    _, up = inner_bounds(apply(X, dX, gs), s, th, lam, p, 3000)
                    worst = max(worst, target - up)
                    trials += 1
    check(worst < 1e-6, f"(E) K3 violation candidate: soft(L) - upper = {worst}", "float")
    return trials, worst


def fmt(T):
    return " + ".join(f"{v}*e{a}{b}{c}" for (a, b, c), v in sorted(T.items()))


def main():
    nd, n6, c6 = part_p()
    na = part_a()
    nb = part_b()
    nc = part_c()
    mm = part_m()
    h_eq, h_cert, h_stats, h_found = part_h()
    wres = part_w()
    (wl, wu), rows, coll = part_d()
    tt = part_t(wl)
    ne, we = part_e()
    print("EXACT (integer / Fraction arithmetic)")
    print(f"  (P) Det: {nd} monomials, all balanced, content 1; "
          f"f6 = det Hess / {c6}: {n6} monomials, all balanced")
    print(f"  (A) Det equivariance and 16 Det^2 <= |T|^8 (equality at GHZ): {na} random tensors")
    print(f"  (B) Lemma 1.1 certificates (2x2x2): {nb} (tensor, g) pairs")
    print("  (C) 2x2x2, entries in {0,1,p,p^2}, Det != 0, by (p, v_p(Det) capped at 4, type mod p):")
    for key in sorted(nc):
        print(f"      {key}: {nc[key]}")
    print("  (M) minimal energy of uniform-marginal distributions on supp T_p vs v_p(Det)/4:")
    for p in (2, 3, 5, 7):
        me, bd = mm[p]
        print(f"      p={p}: min energy {me}, v_p(Det)/4 = {bd}, "
              f"max over 40 random g of min energy(g T_p) = {mm[(p, 'max over random g')]}")
    print(f"  (H) 2x2x3: f6 semi-invariance {h_eq} pairs; certificates {h_cert} (tensor, g) pairs")
    print(f"      search counts by (p, v_p(f6) capped at 3): {dict(sorted(h_stats.items()))}")
    pinned = sum(1 for p, T, v, me in h_found if me == Fraction(v, 6))
    print(f"      v_p(f6) = 1 samples (support <= 7): {len(h_found)}, "
          f"first-order pinned at g = id (min energy = 1/6): {pinned}")
    for p, T, v, me in h_found[:4]:
        print(f"        p={p}: {fmt(T)}  min energy {me}")
    for k, v in wres.items():
        print(f"  (W) {k}: {v}")
    print(f"  exact assertions: {COUNT['exact']}, failed: {len(FAIL['exact'])}")
    print("FLOATING POINT (Frank-Wolfe gaps; only (T) and (E) assert)")
    print(f"  (D) equilateral unit triangle: s*w(W') in [{wl:.6f}, {wu:.6f}]; s ln 2 = {1.5 * math.log(2):.6f}")
    for r in rows:
        if r[1] == "search":
            print(f"      p={r[0]}: random g with certified F(gT_p) < F(T_p): {r[2]} of 30")
        else:
            p, lam, lo_det, lo, up = r
            print(f"      p={p} lam={lam:<5} mu=lam*ln p={lam * math.log(p):.4f}  "
                  f"Det bound {lo_det:.6f}  F(T_p) in [{lo:.6f}, {up:.6f}]")
    sc, thc, cl, cu = coll
    print(f"  (D) collinear (1, 1/2, 1/2), theta = {tuple(round(t, 3) for t in thc)}: "
          f"s*w(W') in [{cl:.6f}, {cu:.6f}], s ln 2 = {sc * math.log(2):.6f}")
    for p, lam0, ua, lb in tt:
        print(f"  (T) p={p}: lambda_0 = ln2/ln p = {lam0:.4f}; upper F at 1.02*lambda_0 = {ua:.6f}; "
              f"lower F at 0.8*lambda_0 = {lb:.6f}")
    print(f"  (E) K3 search: {ne} block-mixing g; max(soft(L_T,L_U) - upper F) = {we:.2e} "
          f"(negative = no violation)")
    print(f"  floating-point assertions: {COUNT['float']}, failed: {len(FAIL['float'])}")
    bad = FAIL["exact"] + FAIL["float"]
    if bad:
        print(f"FAILED: exact {len(FAIL['exact'])}, floating point {len(FAIL['float'])}")
        for f in bad[:20]:
            print("  " + f)
        sys.exit(1)
    print("all exact checks passed; all floating-point checks passed")


if __name__ == "__main__":
    main()
