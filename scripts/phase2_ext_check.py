#!/usr/bin/env python3
"""Phase 2, Week 1: exact arithmetic in rings of integers of finite extensions of Q_p
(Python 3.8, standard library only).  Supports Phase2/Week1_Extensions.md section 7.

Does not import any other script.  Performs NO extension computation for T_2 (Week 2 work).

Ring models (integer coefficient vectors in a power basis, optionally reduced mod p^M):
  Eisenstein type   O_L = Z_p[pi], pi a root of an Eisenstein polynomial of degree e;
                    v(sum a_i pi^i) = min_i (v_p(a_i) + i/e)  (fractional parts i/e distinct).
  unramified type   O_L = Z_p[z], z a root of a monic Phi of degree f irreducible mod p;
                    v(sum a_i z^i) = min_i v_p(a_i).
Valuations are normalised by v(p) = 1 and returned as Fractions.

Four categories (Step 0 review):
  EXACT EXHAUSTIVE  exact arithmetic over a complete finite object; failure -> exit code 1.
  EXACT SAMPLE      exact arithmetic on samples (seeded); evidence only; failure -> exit 1.
  HAND PROOF        statements proved by hand in Week1_Extensions.md; listed, not asserted.
  REPORT ONLY       printed, not asserted.

EXACT EXHAUSTIVE:
  (I)  the Eisenstein polynomials used satisfy Eisenstein's criterion; the Phi used are
       irreducible mod p (trial division by all monic polynomials of degree <= f/2).
  (P)  e = f = 1 model (x - p) agrees with Z/p^M on all residues (add, mul, valuation).
  (T1) truncated valuation tau_N(a) = min(v(a), N/e) depends only on a mod pi^N, over a
       complete residue system mod p^K (K e >= N).
  (H)  radical tower: beta = x^((q-1)!) satisfies beta^q = p in Z[x]/(x^(q!) - p), v(beta) = 1/q.
  (N)  |GL_2(O_L / pi^N)| = |GL_2(F_q)| q^(4(N-1)) for small (e, f, N) by enumeration.
EXACT SAMPLE:
  (R)  ring axioms and v(ab) = v(a) + v(b), v(a + b) >= min, mod p^M.
  (U)  v(a) = 0  <=>  a is a unit in O_L / p^M.
  (V)  the basis valuation formula agrees with v_p(N_{L/Q_p}(a)) / [L:Q_p] (independent route).
  (G)  GL/SL lemma W1.4: g = d s, s in SL_2(Z[pi])^3, d = diag(u, 1); supports and valuations
       of gT and sT agree entrywise; m_L(gT) = m_L(sT).
  (C)  certificate W1.5 on O_L: Det(gT) = (det g1 det g2 det g3)^2 Det(T); m_L(gT) <= v(Det T)/4.
  (D)  m_L(gT) lies in (1/(4e)) Z  (Prop. W1.9 (1), 2x2x2, D = 4).
  (T2) tau_N unchanged under random lifts a + p^K r.
"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr

FAIL = []
COUNT = {"EXACT EXHAUSTIVE": 0, "EXACT SAMPLE": 0}
CAT = ["EXACT EXHAUSTIVE"]


def check(cond, msg):
    COUNT[CAT[0]] += 1
    if not cond:
        FAIL.append(CAT[0] + ": " + msg)


def vp(n, p):
    if n == 0:
        return None
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


# ---------- ring of integers modulo p^M (or exact over Z[x]/(P) when M is None) ----------

class Ring:
    def __init__(self, p, poly, kind, M=None, name=""):
        """poly: integer coefficients of a monic polynomial, low degree first."""
        assert poly[-1] == 1
        self.p, self.poly, self.kind, self.M, self.name = p, poly, kind, M, name
        self.n = len(poly) - 1
        self.e = self.n if kind == "eis" else 1
        self.f = 1 if kind == "eis" else self.n
        self.mod = None if M is None else p ** M

    def norm(self, a):
        return tuple(a) if self.mod is None else tuple(c % self.mod for c in a)

    def const(self, c):
        return self.norm([c] + [0] * (self.n - 1))

    def gen(self):
        return self.norm([0, 1] + [0] * (self.n - 2)) if self.n > 1 else self.norm([-self.poly[0]])

    def zero(self):
        return self.const(0)

    def one(self):
        return self.const(1)

    def add(self, a, b):
        return self.norm([x + y for x, y in zip(a, b)])

    def sub(self, a, b):
        return self.norm([x - y for x, y in zip(a, b)])

    def neg(self, a):
        return self.norm([-x for x in a])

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
        return self.norm(r[:n])

    def pow(self, a, k):
        out, base = self.one(), a
        while k:
            if k & 1:
                out = self.mul(out, base)
            base = self.mul(base, base)
            k >>= 1
        return out

    def is_zero(self, a):
        return all(c == 0 for c in a)

    def val(self, a):
        """Exact valuation (Fraction); None for 0 (exact model) or for 'v >= M' (truncated)."""
        best = None
        for i, c in enumerate(a):
            if c:
                w = Fr(vp(c, self.p)) + (Fr(i, self.e) if self.kind == "eis" else 0)
                best = w if best is None else min(best, w)
        return best

    def rand(self, rng, lo=-4, hi=4):
        return self.norm([rng.randint(lo, hi) for _ in range(self.n)])

    def rand_unit(self, rng):
        while True:
            a = self.rand(rng)
            if self.val(a) == 0:
                return a


EIS = [  # (p, Eisenstein polynomial low->high, label)
    (2, [-2, 1], "x - 2 (Q_2 itself)"),
    (2, [-2, 0, 1], "x^2 - 2"),
    (2, [2, 0, 1], "x^2 + 2"),
    (2, [2, 2, 1], "x^2 + 2x + 2 (Q_2(i))"),
    (2, [-2, 0, 0, 1], "x^3 - 2"),
    (2, [-2, 0, 0, 0, 0, 0, 1], "x^6 - 2 (L_3)"),
    (3, [-3, 0, 1], "x^2 - 3"),
    (3, [-3, 0, 0, 1], "x^3 - 3"),
]
UNR = [  # (p, monic Phi irreducible mod p, label)
    (2, [1, 1, 1], "x^2 + x + 1 (Q_4)"),
    (2, [1, 1, 0, 1], "x^3 + x + 1 (Q_8)"),
    (3, [1, 0, 1], "x^2 + 1 (Q_9)"),
]


# ---------- (I) ----------

def eisenstein(p, poly):
    return poly[-1] == 1 and all(c % p == 0 for c in poly[:-1]) and poly[0] % (p * p) != 0


def poly_divides_mod_p(d, f, p):
    """Does monic d divide f over F_p?  Coefficient lists low->high."""
    r = [c % p for c in f]
    dd = len(d) - 1
    for k in range(len(r) - 1, dd - 1, -1):
        c = r[k]
        if c:
            for i in range(dd + 1):
                r[k - dd + i] = (r[k - dd + i] - c * d[i]) % p
    return all(c == 0 for c in r[:dd])


def irreducible_mod_p(f, p):
    n = len(f) - 1
    for deg in range(1, n // 2 + 1):
        for low in itertools.product(range(p), repeat=deg):
            if poly_divides_mod_p(list(low) + [1], f, p):
                return False
    return True


def part_i():
    for p, poly, lab in EIS:
        check(eisenstein(p, poly), f"(I) Eisenstein {lab}")
    for n in range(1, 5):
        for p in (2, 3):
            check(eisenstein(p, [-p] + [0] * (math.factorial(n) - 1) + [1]), f"(I) x^{n}! - {p}")
    for p, phi, lab in UNR:
        check(irreducible_mod_p(phi, p), f"(I) irreducible mod p: {lab}")
    # sanity of the test itself: x^2 + 1 is reducible mod 2, x^2 + x + 1 reducible mod 3
    check(not irreducible_mod_p([1, 0, 1], 2) and not irreducible_mod_p([1, 1, 1], 3), "(I) reducible controls")
    return len(EIS), len(UNR)


# ---------- (P) ----------

def part_p():
    n = 0
    for p, M in ((2, 5), (3, 3), (5, 2)):
        R = Ring(p, [-p, 1], "eis", M)
        q = p ** M
        for a in range(q):
            A = R.const(a)
            va = R.val(A)
            check(va == (None if a == 0 else Fr(vp(a, p))), f"(P) val {a} mod {p}^{M}")
            for b in range(q):
                B = R.const(b)
                check(R.add(A, B) == R.const((a + b) % q), "(P) add")
                check(R.mul(A, B) == R.const((a * b) % q), "(P) mul")
                n += 1
    return n


# ---------- (R), (U) ----------

def all_rings(M):
    out = [Ring(p, poly, "eis", M, lab) for p, poly, lab in EIS]
    out += [Ring(p, phi, "unr", M, lab) for p, phi, lab in UNR]
    return out


def part_r():
    rng = random.Random(11)
    n = 0
    for M in (3, None):
        for R in all_rings(M):
            for _ in range(60):
                a, b, c = R.rand(rng), R.rand(rng), R.rand(rng)
                check(R.mul(R.mul(a, b), c) == R.mul(a, R.mul(b, c)), f"(R) assoc {R.name}")
                check(R.mul(a, b) == R.mul(b, a), f"(R) comm {R.name}")
                check(R.mul(a, R.add(b, c)) == R.add(R.mul(a, b), R.mul(a, c)), f"(R) distrib {R.name}")
                check(R.mul(a, R.one()) == a, f"(R) unit {R.name}")
                va, vb = R.val(a), R.val(b)
                vab, vs = R.val(R.mul(a, b)), R.val(R.add(a, b))
                if va is not None and vb is not None and (M is None or va + vb < M):
                    check(vab == va + vb, f"(R) v(ab) = v(a) + v(b) {R.name}")
                if va is not None and vb is not None and vs is not None:
                    check(vs >= min(va, vb), f"(R) ultrametric {R.name}")
                    if va != vb:
                        check(vs == min(va, vb), f"(R) strict ultrametric {R.name}")
                n += 1
    return n


def int_det(M):
    """Exact determinant of an integer matrix (Fraction elimination)."""
    A = [[Fr(x) for x in row] for row in M]
    n, det = len(A), Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if A[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = -det
        det *= A[c][c]
        for r in range(c + 1, n):
            f = A[r][c] / A[c][c]
            A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    assert det.denominator == 1
    return int(det)


def norm_val(R, a):
    """v_p(N_{L/Q_p}(a)) / [L:Q_p], N = det of multiplication by a (exact model)."""
    cols = []
    for i in range(R.n):
        basis = [0] * R.n
        basis[i] = 1
        cols.append(R.mul(a, R.norm(basis)))
    N = int_det([[cols[j][i] for j in range(R.n)] for i in range(R.n)])
    return None if N == 0 else Fr(vp(N, R.p), R.n)


def part_v():
    rng = random.Random(15)
    n = 0
    for R in all_rings(None):
        for _ in range(40):
            a = R.rand(rng, -9, 9)
            if R.is_zero(a):
                continue
            a = R.mul(a, R.pow(R.gen(), rng.randint(0, 3)))
            check(R.val(a) == norm_val(R, a), f"(V) valuation formula = norm formula {R.name}")
            n += 1
    return n


def part_u():
    rng = random.Random(12)
    n = 0
    M = 3
    for R in all_rings(M):
        q = R.p ** R.f
        order = (R.p ** (M * R.n)) // q * (q - 1)  # |(O_L / p^M)^x|
        for _ in range(40):
            a = R.rand(rng, 0, R.p ** M - 1)
            if R.is_zero(a):
                continue
            unit = R.val(a) == 0
            check((R.pow(a, order) == R.one()) == unit, f"(U) unit test {R.name}")
            if unit:
                inv = R.pow(a, order - 1)
                check(R.mul(a, inv) == R.one(), f"(U) inverse {R.name}")
            n += 1
    return n


# ---------- 2x2x2 tensors over a ring ----------

CUBE = list(itertools.product((0, 1), repeat=3))
PAIRS = [((0, 0, 0), (1, 1, 1)), ((0, 0, 1), (1, 1, 0)), ((0, 1, 0), (1, 0, 1)), ((1, 0, 0), (0, 1, 1))]
E_TET = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
O_TET = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]
CLASSES = [(x, x, y, y) for x, y in PAIRS] + [tuple(E_TET), tuple(O_TET)]
T2 = {(0, 0, 0): 2, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): 1}


def act_leg(R, X, g, leg):
    out = {}
    for x in CUBE:
        s = R.zero()
        for a in (0, 1):
            y = list(x)
            y[leg] = a
            s = R.add(s, R.mul(g[x[leg]][a], X[tuple(y)]))
        out[x] = s
    return out


def act(R, X, gs):
    for leg in range(3):
        X = act_leg(R, X, gs[leg], leg)
    return X


def det2(R, g):
    return R.sub(R.mul(g[0][0], g[1][1]), R.mul(g[0][1], g[1][0]))


def hyperdet(R, X):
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


def energy(R, X):
    """m_L(X) = trop_L(X) / 4 (vertex lemma B4; exact model only)."""
    best = None
    for c in CLASSES:
        vs = [R.val(X[x]) for x in c]
        if all(v is not None for v in vs):
            t = sum(vs)
            best = t if best is None else min(best, t)
    return None if best is None else best / 4


def rand_sl2(R, rng):
    """Product of elementary matrices with small entries of Z[pi] (exact SL_2)."""
    g = [[R.one(), R.zero()], [R.zero(), R.one()]]
    for k in range(3):
        c = R.rand(rng, -2, 2)
        E = [[R.one(), c], [R.zero(), R.one()]] if k % 2 == 0 else [[R.one(), R.zero()], [c, R.one()]]
        g = [[R.add(R.mul(g[i][0], E[0][j]), R.mul(g[i][1], E[1][j])) for j in (0, 1)] for i in (0, 1)]
    return g


def rand_tensor(R, rng):
    while True:
        T = {}
        for x in CUBE:
            T[x] = 0 if rng.random() < 0.2 else rng.choice((1, -1)) * R.p ** rng.randint(0, 3) * rng.randint(1, 5)
        if T == {x: T2.get(x, 0) for x in CUBE}:
            continue  # T_2 is excluded: no extension computation for T_2 this week
        X = {x: R.const(T[x]) for x in CUBE}
        if not R.is_zero(hyperdet(R, X)):
            return T, X


def part_gcd():
    rng = random.Random(13)
    ng = nc = nd = 0
    for R in all_rings(None):
        Z = Ring(R.p, [-R.p, 1], "eis")  # the e = f = 1 model: Z itself
        for _ in range(25):
            T, X = rand_tensor(R, rng)
            vdet = R.val(hyperdet(R, X))
            check(vdet == Z.val(hyperdet(Z, {x: Z.const(T[x]) for x in CUBE})),
                  f"(C) v_L(Det T) = v_p(Det T) {R.name}")
            ss = [rand_sl2(R, rng) for _ in range(3)]
            us = [R.rand_unit(rng) for _ in range(3)]
            gs = [[[R.mul(us[k], ss[k][0][0]), R.mul(us[k], ss[k][0][1])], ss[k][1]] for k in range(3)]
            sT, gT = act(R, X, ss), act(R, X, gs)
            # (G)
            check(all(det2(R, s) == R.one() for s in ss), f"(G) det s = 1 {R.name}")
            check(all(det2(R, gs[k]) == us[k] for k in range(3)), f"(G) det g = u {R.name}")
            check(all(R.val(gT[x]) == R.val(sT[x]) for x in CUBE), f"(G) valuations of gT, sT {R.name}")
            mg, ms = energy(R, gT), energy(R, sT)
            check(mg == ms, f"(G) m_L(gT) = m_L(sT) {R.name}")
            ng += 1
            # (C)
            chi = R.one()
            for g in gs:
                chi = R.mul(chi, det2(R, g))
            check(hyperdet(R, gT) == R.mul(R.mul(chi, chi), hyperdet(R, X)), f"(C) Det(gT) {R.name}")
            check(mg is not None and mg <= vdet / 4, f"(C) m_L(gT) <= v(Det T)/4 {R.name}")
            nc += 1
            # (D)
            check(mg is not None and (mg * 4 * R.e).denominator == 1, f"(D) m_L in (1/4e)Z {R.name}")
            nd += 1
    return ng, nc, nd


# ---------- (T1), (T2): truncated valuation ----------

def tau(R, a, N):
    v = R.val(a)
    cap = Fr(N, R.e)
    return cap if v is None or v >= cap else v


def part_t():
    rng = random.Random(14)
    n1 = n2 = 0
    cases = [(R, K) for R in all_rings(None) for K in (1, 2) if R.p ** (K * R.n) <= 64]
    for R, K in cases:
        box = [R.norm(list(c)) for c in itertools.product(range(R.p ** K), repeat=R.n)]
        for N in range(1, K * R.e + 1):
            cap = Fr(N, R.e)
            for a in box:
                for b in box:
                    d = R.val(R.sub(a, b))
                    if d is None or d >= cap:  # a = b mod pi^N
                        check(tau(R, a, N) == tau(R, b, N), f"(T1) {R.name} K={K} N={N}")
                        n1 += 1
            CAT[0] = "EXACT SAMPLE"
            for a in box:
                for _ in range(3):
                    r = R.rand(rng, -3, 3)
                    lift = R.add(a, R.mul(R.const(R.p ** K), r))
                    check(tau(R, lift, N) == tau(R, a, N), f"(T2) lift {R.name}")
                    n2 += 1
            CAT[0] = "EXACT EXHAUSTIVE"
    return n1, n2


# ---------- (H) radical tower ----------

def part_h():
    out = []
    for p in (2, 3):
        for q in (1, 2, 3, 4):
            m = math.factorial(q)
            R = Ring(p, [-p] + [0] * (m - 1) + [1], "eis", None, f"x^{m} - {p}")
            beta = R.pow(R.gen(), math.factorial(q - 1)) if m > 1 else R.gen()
            check(R.pow(beta, q) == R.const(p), f"(H) beta^q = p, p={p}, q={q}")
            check(R.val(beta) == Fr(1, q), f"(H) v(beta) = 1/q, p={p}, q={q}")
            out.append((p, q))
    return len(out)


# ---------- (N) |GL_2(O_L / pi^N)| ----------

def gl2_count(R):
    elems = [R.norm(list(c)) for c in itertools.product(range(R.p ** R.M), repeat=R.n)]
    units = {a for a in elems if R.val(a) == 0}
    cnt = 0
    for a, b, c, d in itertools.product(elems, repeat=4):
        if R.sub(R.mul(a, d), R.mul(b, c)) in units:
            cnt += 1
    return cnt


def gl2_formula(p, e, f, N):
    q = p ** f
    return (q * q - 1) * (q * q - q) * q ** (4 * (N - 1))


def part_n():
    rows = []
    for p, poly, kind, M in ((2, [-2, 0, 1], "eis", 1), (2, [-2, 0, 1], "eis", 2),
                             (2, [1, 1, 1], "unr", 1), (2, [1, 1, 1], "unr", 2), (3, [-3, 1], "eis", 2)):
        R = Ring(p, poly, kind, M)
        N = M * R.e  # O_L / p^M = O_L / pi^(M e)
        c = gl2_count(R)
        check(c == gl2_formula(p, R.e, R.f, N), f"(N) |GL_2| p={p} e={R.e} f={R.f} N={N}")
        rows.append((p, R.e, R.f, N, c))
    return rows


def main():
    ne, nu = part_i()
    npairs = part_p()
    CAT[0] = "EXACT SAMPLE"
    nr = part_r()
    nunit = part_u()
    nv = part_v()
    ng, nc, nd = part_gcd()
    CAT[0] = "EXACT EXHAUSTIVE"
    nt1, nt2 = part_t()
    nh = part_h()
    rows = part_n()
    print("EXACT EXHAUSTIVE (complete finite objects; integer / Fraction arithmetic)")
    print(f"  (I)  {ne} Eisenstein polynomials, x^(n!) - p (n <= 4, p = 2, 3), {nu} polynomials irreducible mod p")
    print(f"  (P)  e = f = 1 model equals Z/p^M on all {npairs} residue pairs (p^M = 32, 27, 25)")
    print(f"  (T1) tau_N depends only on a mod pi^N: {nt1} congruent pairs over complete residue systems")
    print(f"  (H)  radical tower beta = varpi_q^((q-1)!) has beta^q = p, v(beta) = 1/q: {nh} cases")
    print("  (N)  |GL_2(O_L/pi^N)| = |GL_2(F_q)| q^(4(N-1)) by enumeration:")
    for p, e, f, N, c in rows:
        print(f"         p={p} e={e} f={f} N={N}: {c}")
    print("EXACT SAMPLE (seeded; evidence only, not a proof step)")
    print(f"  (R)  ring axioms and valuation axioms: {nr} random triples (mod p^3 and exact)")
    print(f"  (U)  v(a) = 0 <=> unit in O_L/p^3: {nunit} random elements")
    print(f"  (V)  basis valuation formula = v_p(norm)/[L:Q_p] (independent route): {nv} random elements")
    print(f"  (G)  g = d s, valuations of gT and sT agree, m_L(gT) = m_L(sT): {ng} cases")
    print(f"  (C)  Det(gT) = chi(g)^2 Det(T) and m_L(gT) <= v(Det T)/4 over O_L: {nc} cases (T_2 excluded)")
    print(f"  (D)  m_L(gT) in (1/4e)Z: {nd} cases")
    print(f"  (T2) tau_N unchanged under random lifts: {nt2} cases")
    print("HAND PROOF (Phase2/Week1_Extensions.md; not asserted here)")
    print("  Lemmas W1.2-W1.5, Prop. W1.6, Thm W1.7 (kappa_p <= kappa_L <= nu_p), Prop. W1.8,")
    print("  Prop. W1.9 (uniform D), Note W1.10, Prop. W1.11, Thm W1.12, Lemma W1.13;")
    print("  Week1_LiteratureMap.md section 3 (kappa_p^infty = nu_p; pending review)")
    print("REPORT ONLY (not asserted): number of triples in GL_2(O_L/pi^N)^3")
    for p, e, f, N in ((2, 1, 1, 2), (2, 2, 1, 4), (2, 1, 2, 2), (2, 2, 1, 6), (2, 6, 1, 6)):
        g = gl2_formula(p, e, f, N)
        print(f"         p={p} e={e} f={f} N={N}: |GL_2| = {g}, triples = {g ** 3:.3e}")
    total = sum(COUNT.values())
    print(f"  assertions: {COUNT['EXACT EXHAUSTIVE']} exhaustive + {COUNT['EXACT SAMPLE']} sample "
          f"= {total}, failed: {len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
