#!/usr/bin/env python3
"""Phase 2, Step 0: re-audit of the Phase 1 foundations (Python 3.8, standard library only).

Independent implementation: this file does not import any Phase 1 script.  Each part states
which proof step of Phase2/Step0_Foundations.md it supports.

Four categories (Step 0 review):
  EXACT EXHAUSTIVE  exact arithmetic over a complete finite object (all cases, or a full
                    polynomial expansion); may be a step of a proof.  Failure -> exit code 1.
  EXACT SAMPLE      exact arithmetic on a sample (a finite box of Z_2-tensors, random data);
                    evidence only, never a proof step.  Failure -> exit code 1.
  HAND PROOF        statements whose proof is handwritten; listed, not asserted here.
  REPORT ONLY       printed, not asserted.

EXACT EXHAUSTIVE:
  (Q)  |GL_2(Z/4)| = 96; reduction mod 2 is onto GL_2(F_2) with fibres of size 16.
  (K') second implementation of (K): over all 96^3 triples g0 in GL_2(Z/4)^3, computed in Z/4
       leg by leg (no integer lift), some normalised Det monomial class of g0.T_2 has all
       entries of 2-adic valuation <= 1 and valuation sum <= 1.  A proof step together with
       the reduction lemma (Step0_Foundations.md section 2.1 (iii)).
  (H1) hand lemma S0.4: polynomial identity Det = S^2 - 4 sum_{i<j} P_i P_j + 4(E + O)
       (symbolic expansion).
  (J)  differential of g -> g.GHZ at g = 1 has rank 8 (orbit of GHZ is Zariski dense).
  (M)  the six normalised monomial distributions have uniform marginals; the uniform-marginal
       distribution on the even tetrahedron E is unique (Prop. 3.2 of Week 3).
  (V') second implementation of (V): vertices of P(S) for all 255 nonempty S in {0,1}^3
       are the normalised Det monomials contained in S; common denominator D = 4.
EXACT SAMPLE:
  (H2) "v_2(Det X) = 3 => trop_2(X) <= 1" on all tensors with entries in {0,...,4} (a finite
       box, i.e. a sample of Z_2-tensors) and on 3000 random tensors (seed 2026).
  (S)  semi-invariance Det(gT) = (det g1 det g2 det g3)^2 Det(T), 400 random cases (seed 7).
"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr

FAIL = []
COUNT = {"EXACT EXHAUSTIVE": 0, "EXACT SAMPLE": 0}
CAT = ["EXACT EXHAUSTIVE"]
CUBE = list(itertools.product((0, 1), repeat=3))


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


# ---------- monomial classes of the Cayley hyperdeterminant ----------

def comp(x):
    return tuple(1 - c for c in x)


PAIRS = [((0, 0, 0), (1, 1, 1)), ((0, 0, 1), (1, 1, 0)), ((0, 1, 0), (1, 0, 1)), ((1, 0, 0), (0, 1, 1))]
E_TET = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
O_TET = [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)]
CLASSES = [(x, x, y, y) for x, y in PAIRS] + [tuple(E_TET), tuple(O_TET)]


def class_dist(c):
    out = {}
    for x in c:
        out[x] = out.get(x, Fr(0)) + Fr(1, 4)
    return out


# ---------- (Q) ----------

def part_q():
    allm = list(itertools.product(range(4), repeat=4))
    g4 = [m for m in allm if (m[0] * m[3] - m[1] * m[2]) % 2 == 1]
    check(len(g4) == 96, "(Q) |GL_2(Z/4)| = 96")
    fib = {}
    for m in g4:
        r = tuple(e % 2 for e in m)
        fib[r] = fib.get(r, 0) + 1
    check(len(fib) == 6 and all(c == 16 for c in fib.values()), "(Q) onto GL_2(F_2), fibres 16")
    # every residue class mod 4 with odd determinant is listed exactly once
    check(len(set(g4)) == 96, "(Q) representatives distinct")
    return g4


# ---------- (K') ----------

CAPV = (2, 0, 1, 0)  # min(v_2(a), 2) as a function of a mod 4


def act_leg(T, g, leg):
    """T: dict over CUBE of residues mod 4; g = (a, b, c, e) for [[a, b], [c, e]]."""
    M = ((g[0], g[1]), (g[2], g[3]))
    out = {}
    for x in CUBE:
        s = 0
        for a in (0, 1):
            y = list(x)
            y[leg] = a
            s += M[x[leg]][a] * T[tuple(y)]
        out[x] = s % 4
    return out


def capped_ok(X):
    """True iff some class has all entries of valuation <= 1 and capped valuation sum <= 1."""
    for c in CLASSES:
        vs = [CAPV[X[x]] for x in c]
        if max(vs) <= 1 and sum(vs) <= 1:
            return True
    return False


def part_k(g4):
    T2 = {x: 0 for x in CUBE}
    T2[(0, 0, 0)] = 2
    T2[(0, 1, 1)] = T2[(1, 0, 1)] = T2[(1, 1, 0)] = 1
    check(capped_ok(T2), "(K') identity")
    n = bad = 0
    for g1 in g4:
        X1 = act_leg(T2, g1, 0)
        for g2 in g4:
            X2 = act_leg(X1, g2, 1)
            for g3 in g4:
                X3 = act_leg(X2, g3, 2)
                n += 1
                if not capped_ok(X3):
                    bad += 1
    check(n == 96 ** 3, "(K') number of triples")
    check(bad == 0, "(K') every triple has a class with valuation sum <= 1")
    return n, bad


# ---------- symbolic polynomials (dict: sorted tuple of variables -> int) ----------

def padd(P, Q, c=1):
    R = dict(P)
    for m, a in Q.items():
        R[m] = R.get(m, 0) + c * a
        if R[m] == 0:
            del R[m]
    return R


def pmul(P, Q):
    R = {}
    for m1, a in P.items():
        for m2, b in Q.items():
            m = tuple(sorted(m1 + m2))
            R[m] = R.get(m, 0) + a * b
            if R[m] == 0:
                del R[m]
    return R


def var(x):
    return {(x,): 1}


def mono(*xs):
    return {tuple(sorted(xs)): 1}


def det_beta():
    """Det = beta(A, B)^2 - 4 det A det B, slices along leg 3 (Week 3, Prop. 1.3)."""
    a = {(i, j): var((i, j, 0)) for i in (0, 1) for j in (0, 1)}
    b = {(i, j): var((i, j, 1)) for i in (0, 1) for j in (0, 1)}
    beta = padd(padd(padd(pmul(a[0, 0], b[1, 1]), pmul(b[0, 0], a[1, 1])),
                     pmul(a[0, 1], b[1, 0]), -1), pmul(b[0, 1], a[1, 0]), -1)
    da = padd(pmul(a[0, 0], a[1, 1]), pmul(a[0, 1], a[1, 0]), -1)
    db = padd(pmul(b[0, 0], b[1, 1]), pmul(b[0, 1], b[1, 0]), -1)
    return padd(pmul(beta, beta), pmul(da, db), -4)


def det_hand():
    """S^2 - 4 sum_{i<j} P_i P_j + 4(E + O), with P_i the antipodal products."""
    P = [mono(x, y) for x, y in PAIRS]
    S = {}
    for q in P:
        S = padd(S, q)
    R = pmul(S, S)
    for i, j in itertools.combinations(range(4), 2):
        R = padd(R, pmul(P[i], P[j]), -4)
    R = padd(R, mono(*E_TET), 4)
    R = padd(R, mono(*O_TET), 4)
    return R


def det_int(X):
    g = lambda x: X.get(x, 0)  # noqa: E731
    P = [g(x) * g(y) for x, y in PAIRS]
    S = sum(P)
    E = g(E_TET[0]) * g(E_TET[1]) * g(E_TET[2]) * g(E_TET[3])
    O = g(O_TET[0]) * g(O_TET[1]) * g(O_TET[2]) * g(O_TET[3])
    return S * S - 4 * sum(P[i] * P[j] for i, j in itertools.combinations(range(4), 2)) + 4 * (E + O)


def trop2(X):
    best = None
    for c in CLASSES:
        if all(X.get(x, 0) != 0 for x in c):
            t = sum(v2(X[x]) for x in c)
            best = t if best is None else min(best, t)
    return best


def part_h():
    Db, Dh = det_beta(), det_hand()
    check(Db == Dh, "(H) Det = S^2 - 4 sum P_i P_j + 4(E + O) as polynomials")
    check(len(Dh) == 12, "(H) 12 monomials")
    CAT[0] = "EXACT SAMPLE"
    # a finite box of Z_2-tensors: entries in {0,1,2,3,4}
    nbox = n3 = 0
    for vals in itertools.product(range(5), repeat=8):
        X = {x: a for x, a in zip(CUBE, vals) if a}
        D = det_int(X)
        nbox += 1
        if D != 0 and v2(D) == 3:
            n3 += 1
            t = trop2(X)
            check(t is not None and t <= 1, f"(H) box: v2(Det)=3 but trop={t} for {X}")
    # random: entries 2^k * odd
    rng = random.Random(2026)
    nr = 0
    while nr < 3000:
        X = {}
        for x in CUBE:
            if rng.random() < 0.8:
                X[x] = rng.choice((1, -1)) * (2 ** rng.randint(0, 4)) * rng.choice((1, 3, 5, 7, 9))
        D = det_int(X)
        if D == 0 or v2(D) != 3:
            continue
        t = trop2(X)
        check(t is not None and t <= 1, f"(H) random: v2(Det)=3 but trop={t}")
        nr += 1
    CAT[0] = "EXACT EXHAUSTIVE"
    return nbox, n3, nr


# ---------- exact linear algebra ----------

def rank(rows):
    M = [[Fr(a) for a in r] for r in rows]
    rk, col = 0, 0
    ncol = len(M[0]) if M else 0
    while rk < len(M) and col < ncol:
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
        col += 1
    return rk


def solve(A, b):
    """Unique solution of A z = b if A has full column rank and the system is consistent."""
    n = len(A[0])
    M = [[Fr(a) for a in r] + [Fr(c)] for r, c in zip(A, b)]
    rk = 0
    pivcols = []
    for col in range(n):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            return None
        M[rk], M[piv] = M[piv], M[rk]
        M[rk] = [a / M[rk][col] for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * c for a, c in zip(M[i], M[rk])]
        pivcols.append(col)
        rk += 1
    if any(r[-1] != 0 for r in M[rk:]):
        return None
    return [M[i][-1] for i in range(n)]


def marg_rows(pts):
    A, b = [], []
    for k in range(3):
        for a in (0, 1):
            A.append([1 if x[k] == a else 0 for x in pts])
            b.append(Fr(1, 2))
    A.append([1] * len(pts))
    b.append(Fr(1))
    return A, b


# ---------- (J) ----------

def part_j():
    ghz = {(0, 0, 0): 1, (1, 1, 1): 1}
    rows = []
    for leg in range(3):
        for i in (0, 1):
            for j in (0, 1):
                out = {x: 0 for x in CUBE}
                for x, c in ghz.items():
                    if x[leg] == j:
                        y = list(x)
                        y[leg] = i
                        out[tuple(y)] += c
                rows.append([out[x] for x in CUBE])
    r = rank(rows)
    check(r == 8, "(J) rank of the orbit differential at GHZ is 8")
    return r


# ---------- (S) ----------

def apply_int(T, gs):
    out = {}
    for x in CUBE:
        s = sum(gs[0][x[0]][a[0]] * gs[1][x[1]][a[1]] * gs[2][x[2]][a[2]] * T.get(a, 0) for a in CUBE)
        if s:
            out[x] = s
    return out


def part_s():
    CAT[0] = "EXACT SAMPLE"
    rng = random.Random(7)
    n = 0
    for _ in range(400):
        T = {x: rng.randint(-5, 5) for x in CUBE}
        gs = [[[rng.randint(-4, 4) for _ in range(2)] for _ in range(2)] for _ in range(3)]
        chi = 1
        for g in gs:
            chi *= g[0][0] * g[1][1] - g[0][1] * g[1][0]
        check(det_int(apply_int(T, gs)) == chi ** 2 * det_int(T), "(S) Det(gT) = chi(g) Det(T)")
        n += 1
    CAT[0] = "EXACT EXHAUSTIVE"
    return n


# ---------- (M) and (V') ----------

def uniform_marginals(dist):
    for k in range(3):
        for a in (0, 1):
            if sum(m for x, m in dist.items() if x[k] == a) != Fr(1, 2):
                return False
    return sum(dist.values()) == 1


def part_m():
    for c in CLASSES:
        check(uniform_marginals(class_dist(c)), f"(M) class {c} has uniform marginals")
    A, b = marg_rows(E_TET)
    check(rank(A) == 4, "(M) marginal system on E has full column rank (uniqueness)")
    sol = solve(A, b)
    check(sol == [Fr(1, 4)] * 4, "(M) unique distribution on E is uniform")


def vertices(S):
    pts = sorted(S)
    A, b = marg_rows(pts)
    out = set()
    for size in range(1, min(len(pts), rank(A)) + 1):
        for J in itertools.combinations(range(len(pts)), size):
            sol = solve([[row[j] for j in J] for row in A], b)
            if sol is None or any(z < 0 for z in sol):
                continue
            out.add(tuple(sorted((pts[j], z) for j, z in zip(J, sol) if z != 0)))
    return out


def part_v():
    cls = {tuple(sorted(class_dist(c).items())) for c in CLASSES}
    nS = 0
    denoms = set()
    for k in range(1, 9):
        for S in itertools.combinations(CUBE, k):
            V = vertices(S)
            want = {c for c in cls if all(x in S for x, _ in c)}
            check(V == want, f"(V') vertices of P({S})")
            for vert in V:
                for _, z in vert:
                    denoms.add(z.denominator)
            nS += 1
    D = 1
    for q in denoms:
        D = D * q // math.gcd(D, q)
    check(nS == 255 and D == 4, "(V') 255 supports, common vertex denominator D = 4")
    return nS, D


def main():
    g4 = part_q()
    nk, bad = part_k(g4)
    nbox, n3, nr = part_h()
    r = part_j()
    ns = part_s()
    part_m()
    nS, D = part_v()
    print("EXACT EXHAUSTIVE (complete finite objects; integer / Fraction arithmetic;")
    print("                  independent of all Phase 1 scripts)")
    print("  (Q)  |GL_2(Z/4)| = 96, reduction mod 2 onto GL_2(F_2) with fibres 16")
    print(f"  (K') {nk} triples in GL_2(Z/4)^3, computed in Z/4 leg by leg: "
          f"{bad} without a class of valuation sum <= 1 (proof step with the reduction lemma)")
    print("  (H1) Det = S^2 - 4 sum P_iP_j + 4(E+O) (symbolic, 12 monomials)")
    print(f"  (J)  rank of d(g -> g.GHZ) at g = 1: {r}")
    print("  (M)  six normalised monomial classes have uniform marginals; unique distribution on E is uniform")
    print(f"  (V') {nS} supports: vertices = normalised Det monomials in S; common denominator D = {D}")
    print("EXACT SAMPLE (evidence only; not a proof step)")
    print(f"  (H2) v_2(Det)=3 => trop_2 <= 1 on {n3} of {nbox} box tensors (entries 0..4) "
          f"and {nr} random tensors (seed 2026)")
    print(f"  (S)  Det(gT) = (det g1 det g2 det g3)^2 Det(T): {ns} random checks (seed 7)")
    print("HAND PROOF (Phase2/Step0_Foundations.md; not asserted here)")
    print("  Prop. S0.3 (f^4 = f(GHZ)^4 Det^d), Prop. S0.5 / Cor. S0.6, semi-invariance of Det,")
    print("  reduction lemma 2.1 (iii), steps (i)-(iv) of section 2.1")
    print("REPORT ONLY: none in this script")
    total = sum(COUNT.values())
    print(f"  assertions: {COUNT['EXACT EXHAUSTIVE']} exhaustive + {COUNT['EXACT SAMPLE']} sample "
          f"= {total}, failed: {len(FAIL)}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")

if __name__ == "__main__":
    main()
