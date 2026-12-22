#!/usr/bin/env python3
"""Checks for Week02/LocalFunctional.md (candidate p-adic Gibbs support functional).

A check, not a proof. Pure Python 3 standard library. Exits with status 1 on any
failure. Output is split into an EXACT section (integer / Fraction arithmetic) and a
FLOATING POINT section; the two kinds of assertion are counted separately.
(L) hand-made unit tests of the exact simplex lp_feasible: feasible, infeasible and
    degenerate (redundant equality) systems.

Inner value of a tensor X in fixed coordinates (three legs, weights theta, scale s):
    F(X) = max over distributions pi on supp X of
           s * sum_k theta_k H(pi_k) - lam * ln p * E_pi v_p(X).

(A) Two points, Theorem 2.3 ingredients: for integer matrices M, the minimum
    valuation weight tau_t of a t-matching in supp M is at most E_t = v_p(d_t(M));
    the layer-cake distribution built from those matchings has both marginals
    majorized by w (exact, Fraction weights), and its value reaches the closed form
    d * ln sum_j p^(-lam e_j / d) (floating point).
(B) Two points, closed form Phi(M) = d ln sum_j p^(-lam e_j/d): exact exponent
    statements behind K1 (weak supermajorization of Smith exponents under integral
    restriction), K2 (Kronecker exponents = pairwise sums), K3 (direct sum = union).
(C) Unit tensor modulo p: for g in GL_q(F_p)^3, the support of g<q> carries a
    distribution with all three marginals uniform (exact simplex). Records how often
    the stronger "free diagonal" property fails (it does fail; it is not needed).
    Exhaustive for q=2, p in {2,3}; random for q=3,4.
(D) Three points at random g in GL(Z_p) (integer matrices with det prime to p):
    shared label, wire, wire product -- exact certificate that the unit entries of gX
    carry a distribution with uniform marginals (Lemma 2.1 + Prop. 2.5 / Thm 2.4);
    diagonal with mixed valuations -- numerical lower bound only (tolerance 1e-5).
(E) Fixed coordinates: F(X (+) Y) = soft_s(F(X), F(Y)) and F(X (x) Y) = F(X) + F(Y)
    (numerical sanity check of Lemmas 3.1 and 4.1).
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


# ---------- exact linear algebra ----------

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


def d(M, t):
    if t == 0:
        return 1
    g = 0
    for R in itertools.combinations(range(len(M)), t):
        for C in itertools.combinations(range(len(M[0])), t):
            g = gcd(g, det([[M[i][j] for j in C] for i in R]))
    return g


def vp(x, p):
    if x == 0:
        return INF
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def smith_exponents(M, p):
    e, prev = [], 0
    for t in range(1, min(len(M), len(M[0])) + 1):
        x = d(M, t)
        if x == 0:
            break
        v = vp(x, p)
        e.append(v - prev)
        prev = v
    return e


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, col)) for col in zip(*B)] for r in A]


def kron(A, B):
    return [[a * b for a in ra for b in rb] for ra in A for rb in B]


def dsum(A, B):
    n, n2 = len(A[0]), len(B[0])
    return [r + [0] * n2 for r in A] + [[0] * n + r for r in B]


def rand_gl(q, p, rng, lo=-2, hi=2):
    while True:
        g = [[rng.randint(lo, hi) for _ in range(q)] for _ in range(q)]
        if det(g) % p != 0:
            return g


# ---------- (A) two-point layer cake ----------

def min_matchings(V, t):
    """Minimum total valuation over t-matchings with finite entries; returns (value, edges)."""
    best, arg = INF, None
    rows, cols = len(V), len(V[0])
    for R in itertools.combinations(range(rows), t):
        for C in itertools.permutations(range(cols), t):
            w = sum(V[i][j] for i, j in zip(R, C))
            if w < best:
                best, arg = w, list(zip(R, C))
    return best, arg


def majorized(x, w):
    """x is majorized by w (both sum to 1): prefix sums of decreasing order."""
    xs, ws = sorted(x, reverse=True), sorted(w, reverse=True)
    ws += [0] * (len(xs) - len(ws))
    xs += [0] * (len(ws) - len(xs))
    acc_x = acc_w = 0
    for a, b in zip(xs, ws):
        acc_x += a
        acc_w += b
        if acc_x > acc_w:
            return False
    return True


def entropy(dist):
    return -sum(x * math.log(x) for x in dist if x > 0)


def part_a():
    rng = random.Random(20261222)
    n = 0
    for _ in range(400):
        p = rng.choice([2, 3, 5])
        vals = [0, 1, -1, p, -p, p * p, 2 * p, 1 + p, p ** 3]
        m, k = rng.choice([2, 3, 4]), rng.choice([2, 3, 4])
        M = [[rng.choice(vals) for _ in range(k)] for _ in range(m)]
        e = smith_exponents(M, p)
        r = len(e)
        if r == 0:
            continue
        V = [[vp(x, p) for x in row] for row in M]
        E = [sum(e[:t]) for t in range(1, r + 1)]
        match = []
        for t in range(1, r + 1):
            tau, edges = min_matchings(V, t)
            check(tau <= E[t - 1], f"(A) tau_{t}={tau} > E_{t}={E[t-1]} for {M}, p={p}")
            match.append(edges)
        # exact majorization with a random rational decreasing w on r points
        raw = sorted((Fraction(rng.randint(1, 9)) for _ in range(r)), reverse=True)
        w = [x / sum(raw) for x in raw]
        cs = [w[t] - (w[t + 1] if t + 1 < r else 0) for t in range(r)]
        pi = {}
        for t in range(r):
            for x in match[t]:
                pi[x] = pi.get(x, 0) + cs[t]
        check(sum(pi.values()) == 1, f"(A) layer cake mass for {M}")
        check(all(V[i][j] < INF for (i, j) in pi), f"(A) layer cake off support for {M}")
        m1, m2 = {}, {}
        for (i, j), x in pi.items():
            m1[i] = m1.get(i, 0) + x
            m2[j] = m2.get(j, 0) + x
        check(majorized(list(m1.values()), w), f"(A) row marginal not majorized, {M}")
        check(majorized(list(m2.values()), w), f"(A) column marginal not majorized, {M}")
        # value with Gibbs weights (floating point), d = 1, unequal leg weights
        for lam in (0.5, 1.0, 3.0):
            for d12, a1 in ((1.0, 0.5), (2.0, 0.3)):
                gw = [p ** (-lam * x / d12) for x in e]
                z = sum(gw)
                gw = [x / z for x in gw]
                cs = [gw[t] - (gw[t + 1] if t + 1 < r else 0) for t in range(r)]
                pf, f1, f2 = {}, {}, {}
                for t in range(r):
                    for x in match[t]:
                        pf[x] = pf.get(x, 0) + cs[t]
                for (i, j), x in pf.items():
                    f1[i] = f1.get(i, 0) + x
                    f2[j] = f2.get(j, 0) + x
                val = (d12 * (a1 * entropy(f1.values()) + (1 - a1) * entropy(f2.values()))
                       - lam * math.log(p) * sum(x * V[i][j] for (i, j), x in pf.items()))
                target = d12 * math.log(z)
                check(val >= target - 1e-9, f"(A) value {val} < {target} for {M}, p={p}", "float")
        n += 1
    return n


# ---------- (B) two-point closed form: exact exponent statements ----------

def weakly_super(ep, e):
    """Sorted increasing ep has prefix sums >= those of e, and len(ep) <= len(e)."""
    if len(ep) > len(e):
        return False
    a = b = 0
    for x, y in zip(sorted(ep), sorted(e)):
        a += x
        b += y
        if a < b:
            return False
    return True


def part_b():
    rng = random.Random(7)
    n = 0
    for _ in range(300):
        p = rng.choice([2, 3, 5])
        vals = [0, 1, -1, p, 2 * p, p * p, 3, 1 + p]

        def R(m, k):
            return [[rng.choice(vals) for _ in range(k)] for _ in range(m)]

        M = R(rng.choice([2, 3]), rng.choice([2, 3]))
        N = R(2, 2)
        X = R(rng.choice([1, 2, 3]), len(M))
        Y = R(len(M[0]), rng.choice([1, 2, 3]))
        e, f = smith_exponents(M, p), smith_exponents(N, p)
        check(weakly_super(smith_exponents(mul(mul(X, M), Y), p), e), f"(B) K1 {M}")
        check(sorted(smith_exponents(kron(M, N), p)) == sorted(a + b for a in e for b in f),
              f"(B) K2 {M},{N}")
        check(sorted(smith_exponents(dsum(M, N), p)) == sorted(e + f), f"(B) K3 {M},{N}")
        n += 1
    return n


# ---------- (C) free diagonals in supp of g<q> mod p ----------

def gl_list(q, p):
    out = []
    for ent in itertools.product(range(p), repeat=q * q):
        g = [list(ent[i * q:(i + 1) * q]) for i in range(q)]
        if det(g) % p != 0:
            out.append(g)
    return out


def unit_image_support(A, B, C, q, p):
    return {(a, b, c) for a in range(q) for b in range(q) for c in range(q)
            if sum(A[a][j] * B[b][j] * C[c][j] for j in range(q)) % p}


def has_free_diagonal(S, q):
    perms = list(itertools.permutations(range(q)))
    return any(all((a, s[a], t[a]) in S for a in range(q)) for s in perms for t in perms)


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


def uniform_marginals_feasible(S, dims):
    """Exact: a distribution on the finite set S with every leg marginal uniform."""
    pts = sorted(S)
    A, b = [], []
    for k, n in enumerate(dims):
        for a in range(n):
            A.append([int(x[k] == a) for x in pts])
            b.append(Fraction(1, n))
    return bool(pts) and lp_feasible(A, b)


def part_c():
    counts = []
    for q, p in ((2, 2), (2, 3)):
        G = gl_list(q, p)
        nofree = bad = 0
        for A in G:
            for B in G:
                for C in G:
                    S = unit_image_support(A, B, C, q, p)
                    if not has_free_diagonal(S, q):
                        nofree += 1
                        if not uniform_marginals_feasible(S, (q, q, q)):
                            bad += 1
        check(bad == 0, f"(C) q={q} p={p}: {bad} supports without uniform-marginal distribution")
        counts.append((q, p, len(G) ** 3, nofree, bad))
    rng = random.Random(11)
    for q, p, trials in ((3, 2, 3000), (3, 3, 3000), (4, 2, 300), (4, 3, 300)):
        nofree = bad = 0
        for _ in range(trials):
            A, B, C = (rand_gl(q, p, rng, 0, p - 1) for _ in range(3))
            S = unit_image_support(A, B, C, q, p)
            if not has_free_diagonal(S, q):
                nofree += 1
                if not uniform_marginals_feasible(S, (q, q, q)):
                    bad += 1
        check(bad == 0, f"(C) q={q} p={p}: {bad} random supports without uniform-marginal distribution")
        counts.append((q, p, trials, nofree, bad))
    return counts


# ---------- (D)/(E) three points, numerical inner value ----------

def tensor_apply(T, dims, gs):
    """(g1 x g2 x g3) T for T a dict {(a,b,c): value}."""
    out = {}
    for (a, b, c), x in T.items():
        for i in range(dims[0]):
            ga = gs[0][i][a]
            if ga == 0:
                continue
            for j in range(dims[1]):
                gb = gs[1][j][b]
                if gb == 0:
                    continue
                for k in range(dims[2]):
                    gc = gs[2][k][c]
                    if gc:
                        out[(i, j, k)] = out.get((i, j, k), 0) + x * ga * gb * gc
    return {key: x for key, x in out.items() if x != 0}


def inner_value(points, vals, s, theta, lam, p, iters=4000):
    """Exponentiated-gradient ascent; returns the best value found (a lower bound for F)."""
    n = len(points)
    pi = [1.0 / n] * n
    best = -INF
    lp = math.log(p)
    eta = 0.5 / max(s, 1e-9)
    for it in range(iters):
        marg = [{}, {}, {}]
        for x, pt in zip(pi, points):
            for k in range(3):
                marg[k][pt[k]] = marg[k].get(pt[k], 0.0) + x
        val = s * sum(theta[k] * entropy(marg[k].values()) for k in range(3)) \
            - lam * lp * sum(x * v for x, v in zip(pi, vals))
        best = max(best, val)
        grad = [s * sum(theta[k] * (-math.log(max(marg[k][pt[k]], 1e-300)) - 1) for k in range(3))
                - lam * lp * v for pt, v in zip(points, vals)]
        gm = max(grad)
        pi = [x * math.exp(eta * (g - gm)) for x, g in zip(pi, grad)]
        z = sum(pi)
        pi = [max(x / z, 1e-300) for x in pi]
    return best


def F_of(T, s, theta, lam, p, iters=4000):
    pts = list(T.keys())
    return inner_value(pts, [vp(T[x], p) for x in pts], s, theta, lam, p, iters)


def geometry(sides):
    d12, d23, d13 = sides
    s = (d12 + d23 + d13) / 2
    theta = ((s - d23) / s, (s - d13) / s, (s - d12) / s)
    return s, theta


def shared(q):
    return {(j, j, j): 1 for j in range(q)}


def wire12(q):
    return {(j, j, 0): 1 for j in range(q)}


def wire_product(q, r):
    # wire on {1,2} of size q times wire on {2,3} of size r; leg 2 indexed by (a, b) -> a*r + b
    return {(a, a * r + b, b): 1 for a in range(q) for b in range(r)}


def diag(cs):
    return {(j, j, j): c for j, c in enumerate(cs)}


def part_d():
    rng = random.Random(99)
    tol = 1e-5
    report = {}
    tri = [(1.0, 1.0, 1.0), (3.0, 4.0, 5.0)]
    cases = []
    for sides in tri:
        s, th = geometry(sides)
        d12, d23 = sides[0], sides[1]
        for q in (2, 3):
            cases.append(("shared", sides, shared(q), (q, q, q), s * math.log(q)))
        cases.append(("wire", sides, wire12(3), (3, 3, 1), d12 * math.log(3)))
        cases.append(("wire product", sides, wire_product(2, 2), (2, 4, 2),
                      d12 * math.log(2) + d23 * math.log(2)))
    # Exact certificate: the unit entries of gX carry a distribution with uniform marginals
    # of sizes dims, so F(gX) >= s * sum_k theta_k ln dims_k = target with zero penalty,
    # for every lam >= 0.
    for name, sides, T, dims, target in cases:
        s, th = geometry(sides)
        check(abs(s * sum(t * math.log(n) for t, n in zip(th, dims)) - target) < 1e-12,
              f"(D) target mismatch {name} {sides}")
        for _ in range(40):
            p = rng.choice([2, 3, 5])
            gs = [rand_gl(n, p, rng) for n in dims]
            X = tensor_apply(T, dims, gs)
            units = {x for x, v in X.items() if v % p}
            ok = uniform_marginals_feasible(units, dims)
            key = (name + " (exact)", "certified" if ok else "not certified")
            report[key] = report.get(key, 0) + 1
            check(ok, f"(D) {name} {sides} p={p}: no uniform-marginal distribution on unit entries")
    # diagonal with mixed valuations: K0 for 3-point diagonal tensors is open
    for sides in tri:
        s, th = geometry(sides)
        for _ in range(30):
            p = rng.choice([2, 3])
            lam = rng.choice([0.5, 1.0, 2.0])
            es = [rng.choice([0, 1, 2]) for _ in range(rng.choice([2, 3]))]
            T = diag([p ** e for e in es])
            q = len(es)
            target = s * math.log(sum(p ** (-lam * e / s) for e in es))
            gs = [rand_gl(q, p, rng) for _ in range(3)]
            val = F_of(tensor_apply(T, (q, q, q), gs), s, th, lam, p, 8000)
            key = ("diag mixed (numerical, tol 1e-5)",
                   "certified" if val >= target - tol else "not certified")
            report[key] = report.get(key, 0) + 1
    return report


def part_e():
    rng = random.Random(5)
    s, th = geometry((3.0, 4.0, 5.0))
    worst = 0.0
    for _ in range(15):
        p = rng.choice([2, 3])
        lam = rng.choice([0.5, 1.0])

        def rt():
            T = {}
            for a in range(2):
                for b in range(2):
                    for c in range(2):
                        if rng.random() < 0.6:
                            T[(a, b, c)] = rng.choice([1, p, p * p, 1 + p])
            return T or {(0, 0, 0): 1}

        X, Y = rt(), rt()
        fx, fy = F_of(X, s, th, lam, p), F_of(Y, s, th, lam, p)
        D = dict(X)
        D.update({(a + 2, b + 2, c + 2): x for (a, b, c), x in Y.items()})
        P = {(a * 2 + a2, b * 2 + b2, c * 2 + c2): x * y
             for (a, b, c), x in X.items() for (a2, b2, c2), y in Y.items()}
        soft = s * math.log(math.exp(fx / s) + math.exp(fy / s))
        fd, fp = F_of(D, s, th, lam, p, 6000), F_of(P, s, th, lam, p, 6000)
        worst = max(worst, abs(fd - soft), abs(fp - fx - fy))
    check(worst < 1e-4, f"(E) fixed-coordinate identities off by {worst}", "float")
    return worst


# ---------- (L) hand-made unit tests for lp_feasible ----------

LP_CASES = [
    # (name, A, b, expected)
    ("feasible: x1+x2=1, x1-x2=0", [[1, 1], [1, -1]], [1, 0], True),
    ("feasible: b = 0 (x = 0)", [[1, -1, 2]], [0], True),
    ("feasible: unique vertex x=(1,0,1/2)", [[1, 1, 0], [0, 1, 2], [1, 0, 0]], [1, 1, 1], True),
    ("infeasible: x1+x2=1 and x1+x2=2", [[1, 1], [1, 1]], [1, 2], False),
    ("infeasible: -x1-x2=1 with x>=0", [[-1, -1]], [1], False),
    ("infeasible: x1-x2=1, -x1+x2=1", [[1, -1], [-1, 1]], [1, 1], False),
    ("infeasible: zero row, b=1", [[0, 0]], [1], False),
    ("redundant: duplicated equality", [[1, 1, 0], [1, 1, 0], [0, 1, 1]], [1, 1, 1], True),
    ("redundant: zero row, b=0", [[1, 2], [0, 0]], [2, 0], True),
    ("redundant: row 3 = row 1 + row 2", [[1, 0, 1], [0, 1, 1], [1, 1, 2]], [1, 1, 2], True),
    ("redundant but inconsistent: 2*(x1+x2)=3", [[1, 1], [2, 2]], [1, 3], False),
    ("degenerate pivots: uniform marginals on full 2x2 grid",
     [[1, 1, 0, 0], [0, 0, 1, 1], [1, 0, 1, 0], [0, 1, 0, 1]],
     [Fraction(1, 2)] * 4, True),
    ("uniform marginals on supp W' = {011,101,110}: impossible",
     [[1, 0, 0], [0, 1, 1], [0, 1, 0], [1, 0, 1], [0, 0, 1], [1, 1, 0]],
     [Fraction(1, 2)] * 6, False),
]


def part_l():
    for name, A, b, expected in LP_CASES:
        check(lp_feasible(A, b) == expected, f"(L) lp_feasible wrong on '{name}'")
    return len(LP_CASES)


def main():
    na = part_a()
    nb = part_b()
    nc = part_c()
    rd = part_d()
    we = part_e()
    nl = part_l()
    print("EXACT (integer / Fraction arithmetic)")
    print(f"  (L) lp_feasible unit tests (feasible / infeasible / redundant): {nl} cases")
    print(f"  (A) two-point tau_t <= E_t and majorization: {na} matrices")
    print(f"  (B) two-point exponent statements: {nb} triples")
    for q, p, tot, nofree, bad in nc:
        print(f"  (C) q={q} p={p}: {tot} triples, {nofree} without free diagonal, "
              f"{bad} without uniform-marginal distribution")
    for key in sorted(rd):
        if "exact" in key[0]:
            print(f"  (D) {key[0]}: {key[1]} {rd[key]}")
    print(f"  exact assertions: {COUNT['exact']}, failed: {len(FAIL['exact'])}")
    print("FLOATING POINT (tolerances stated)")
    print(f"  (A) two-point Gibbs lower bound reached (tol 1e-9): {na} matrices")
    for key in sorted(rd):
        if "exact" not in key[0]:
            print(f"  (D) {key[0]}: {key[1]} {rd[key]}")
    print(f"  (E) fixed-coordinate identities (tol 1e-4): max deviation {we:.2e}")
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
