#!/usr/bin/env python3
"""Week 4 checks (Python 3.8, standard library only).  Checks, not proofs.

EXACT (integer / Fraction arithmetic):
  (V) 2x2x2 vertex lemma: vertices of the uniform-marginal polytope P(S) are exactly the
      normalised Det monomials contained in S, for all 255 supports S; m_p = trop/4.
  (L) m_p(X (x) Y) = m_p(X) + m_p(Y) and m_p(X (+) Y) = (m_p(X) + m_p(Y))/2 (block diagonal).
  (O) T_p (+)/(x) T_p, GHZ: m_p(gZ) <= bound of Corollary 6.5 / Theorem 6.6 for random mixing g; tight at id.
  (K) kappa_2(T_2) = 1/4: exhaustive over GL_2(Z/4)^3.
  (S) structure tensors of Z[t]/(t^2 - a t - b): Det = a^2 + 4b; T_p = <Z[sqrt p]> after relabelling.
  (C) odd p, some leg form nonzero mod p: explicit g in GL_2(Z_(p))^3 to the even-tetrahedron
      normal form; kappa_p = v_p(Det)/4.
REPORT ONLY (search, no assertion):
  (R) odd p, T = rank 1 mod p: hill-climb search for g with trop(gT) = v_p(Det).
"""
import itertools
import random
import sys
import os
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import degenerate_check as d  # noqa: E402

FAIL = []
COUNT = [0]
CUBE = list(itertools.product(range(2), repeat=3))
EVEN = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
MON = [((0, 0, 0), (0, 0, 0), (1, 1, 1), (1, 1, 1)), ((0, 0, 1), (0, 0, 1), (1, 1, 0), (1, 1, 0)),
       ((0, 1, 0), (0, 1, 0), (1, 0, 1), (1, 0, 1)), ((1, 0, 0), (1, 0, 0), (0, 1, 1), (0, 1, 1)),
       tuple(EVEN), ((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1))]


def check(cond, msg):
    COUNT[0] += 1
    if not cond:
        FAIL.append(msg)


def vq(x, p):
    x = Fr(x)
    return d.vp(x.numerator, p) - d.vp(x.denominator, p)


def trop(X, p, cap=None):
    best = None
    for m in MON:
        if all(X.get(x, 0) != 0 for x in m):
            v = sum(vq(X[x], p) if cap is None else min(vq(X[x], p), cap) for x in m)
            best = v if best is None else min(best, v)
    return best


def mon_dist(m):
    out = {}
    for x in m:
        out[x] = out.get(x, 0) + Fr(1, 4)
    return out


def vertices(S):
    """All vertices (basic feasible solutions) of P(S) on {0,1}^3."""
    pts = sorted(S)
    A, b = d.marginal_system(pts, (2, 2, 2))
    A.append([1] * len(pts))
    b.append(Fr(1))
    r = d.rank(A)
    out = set()
    for size in range(1, r + 1):
        for J in itertools.combinations(range(len(pts)), size):
            sol = d.solve_unique([[row[j] for j in J] for row in A], b)
            if sol is None or any(x < 0 for x in sol):
                continue
            out.add(tuple(sorted((pts[j], x) for j, x in zip(J, sol) if x != 0)))
    return out


# ---------- (V) ----------

def part_v():
    mons = {tuple(sorted(mon_dist(m).items())) for m in MON}
    check(len(mons) == 6, "(V) six distinct monomial distributions")
    n = 0
    for k in range(1, 9):
        for S in itertools.combinations(CUBE, k):
            want = {md for md in mons if all(x in S for x, _ in md)}
            check(vertices(S) == want, f"(V) vertices of P({S})")
            n += 1
    rng = random.Random(41)
    ne = 0
    for p in (2, 3, 5):
        for _ in range(300):
            X = {x: p ** rng.randint(0, 3) for x in CUBE if rng.random() < 0.75}
            me = d.min_energy(X, (2, 2, 2), p)
            t = trop(X, p)
            check((me is None and t is None) or me == Fr(t, 4), f"(V) m_p = trop/4 for {X}")
            ne += 1
    return n, ne


# ---------- (L) ----------

def dsum(T, U):
    out = dict(T)
    for (a, b, c), x in U.items():
        out[(a + 2, b + 2, c + 2)] = x
    return out


def tprod(T, U):
    return {(2 * a + a2, 2 * b + b2, 2 * c + c2): x * y
            for (a, b, c), x in T.items() for (a2, b2, c2), y in U.items()}


def part_l():
    rng = random.Random(42)
    eps = Fr(1, 1000)
    nt = ns = 0
    while nt < 40:
        p = rng.choice((2, 3))
        X = {x: p ** rng.randint(0, 2) for x in CUBE if rng.random() < 0.7}
        Y = {x: p ** rng.randint(0, 2) for x in CUBE if rng.random() < 0.7}
        mx, my = d.min_energy(X, (2, 2, 2), p), d.min_energy(Y, (2, 2, 2), p)
        if mx is None or my is None:
            continue
        for Z, dims, val in ((tprod(X, Y), (4, 4, 4), mx + my), (dsum(X, Y), (4, 4, 4), (mx + my) / 2)):
            check(d.uniform_with_energy(Z, dims, p, val), "(L) value attained")
            check(not d.uniform_with_energy(Z, dims, p, val - eps), "(L) nothing below value - 1/1000")
        nt += 1
        ns += 1
    return nt


def part_o():
    """Upper bounds of Corollary 6.5 / Theorem 6.6 on random g in GL_4(Z)^3 (mixing both blocks), tightness at id."""
    rng = random.Random(43)
    ghz = {(0, 0, 0): 1, (1, 1, 1): 1}
    unit4 = {(i, i, i): 1 for i in range(4)}
    check(tprod(ghz, ghz) == unit4 and dsum(ghz, ghz) == unit4, "(O) GHZ(x)GHZ = GHZ(+)GHZ = <4>")
    n = 0
    for p in (3, 5):
        Tp = d.T_p(p)
        for name, Z, bound in (("Tp+Tp", dsum(Tp, Tp), Fr(1, 4)), ("Tp+GHZ", dsum(Tp, ghz), Fr(1, 8)),
                               ("TpxTp", tprod(Tp, Tp), Fr(1, 2)), ("TpxGHZ", tprod(Tp, ghz), Fr(1, 4))):
            check(d.uniform_with_energy(Z, (4, 4, 4), p, bound), f"(O) {name} p={p} id attains")
            check(not d.uniform_with_energy(Z, (4, 4, 4), p, bound - Fr(1, 1000)), f"(O) {name} p={p} tight")
            for _ in range(15):
                gs = [d.rand_gl(4, p, rng, -1, 1) for _ in range(3)]
                check(d.uniform_with_energy(d.apply(Z, (4, 4, 4), gs), (4, 4, 4), p, bound),
                      f"(O) {name} p={p} m(gZ) <= {bound}")
                n += 1
    return n


# ---------- (K) ----------

def part_k():
    T2 = d.T_p(2)
    check(trop(T2, 2) == 1, "(K) trop(T_2) = 1")
    G = [[[a, b], [c, e]] for a, b, c, e in itertools.product(range(4), repeat=4) if (a * e - b * c) % 2]
    best = 0
    n = 0
    for gs in itertools.product(G, repeat=3):
        t = trop(d.apply(T2, (2, 2, 2), list(gs)), 2, cap=2)
        if t > best:
            best = t
        n += 1
    check(best == 1, "(K) max over GL_2(Z/4)^3 of trop capped at 2 is 1")
    check(d.vp(d.hdet(T2), 2) == 3, "(K) v_2(Det T_2) = 3")
    return len(G), n, best


# ---------- (S) ----------

def struct(a, b):
    T = {(0, 0, 0): 1, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 0): b, (1, 1, 1): a}
    return {x: v for x, v in T.items() if v}


def part_s():
    n = 0
    for a in range(-6, 7):
        for b in range(-6, 7):
            check(d.hdet(struct(a, b)) == a * a + 4 * b, f"(S) Det struct({a},{b})")
            n += 1
    swap = [[0, 1], [1, 0]]
    one = [[1, 0], [0, 1]]
    for p in (2, 3, 5, 7):
        check(d.apply(d.T_p(p), (2, 2, 2), [swap, swap, one]) == struct(0, p), f"(S) T_{p} relabel")
        n += 1
    return n


# ---------- (C) ----------

def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def det2(M):
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]


def inv2(M):
    D = Fr(det2(M))
    return [[M[1][1] / D, -M[0][1] / D], [-M[1][0] / D, M[0][0] / D]]


def tr2(M):
    return [[M[j][i] for j in range(2)] for i in range(2)]


def unit(x, p):
    return x != 0 and vq(x, p) == 0


def apply_q(T, gs):
    out = {}
    for x in CUBE:
        s = sum(gs[0][x[0]][i] * gs[1][x[1]][j] * gs[2][x[2]][k] * T.get((i, j, k), 0)
                for i, j, k in CUBE)
        if s:
            out[x] = Fr(s)
    return out


def leg_first(T, k):
    s = {0: (0, 1, 2), 1: (1, 0, 2), 2: (2, 1, 0)}[k]
    return {tuple(x[s[i]] for i in range(3)): v for x, v in T.items()}


def normal_form(T, p):
    """Odd p.  If some leg has (x,y) with det(xA+yB) a p-adic unit, return (k, gs, Y) with
    Y = gs.(leg k first) T supported on the even tetrahedron, Y_000 = Y_011 = 1.  Else None."""
    for k in range(3):
        X = leg_first(T, k)
        A = [[Fr(X.get((0, j, l), 0)) for l in range(2)] for j in range(2)]
        B = [[Fr(X.get((1, j, l), 0)) for l in range(2)] for j in range(2)]
        for x, y in ((1, 0), (0, 1)) + tuple((1, c) for c in range(1, p)):
            M = [[x * A[j][l] + y * B[j][l] for l in range(2)] for j in range(2)]
            if not unit(det2(M), p):
                continue
            g1 = [[Fr(x), Fr(y)], [Fr(0), Fr(1)]] if x == 1 else [[Fr(0), Fr(1)], [Fr(1), Fr(0)]]
            Bp = B if x == 1 else A
            g2 = inv2(M)
            B2 = mm(g2, Bp)
            c = (B2[0][0] + B2[1][1]) / 2
            g1 = mm([[1, 0], [-c, 1]], g1)
            B3 = [[B2[i][j] - c * (i == j) for j in range(2)] for i in range(2)]
            for v in ((1, 0), (0, 1), (1, 1)):
                Cv = [B3[0][0] * v[0] + B3[0][1] * v[1], B3[1][0] * v[0] + B3[1][1] * v[1]]
                if not any(Cv):
                    continue
                e = min(vq(z, p) for z in Cv if z != 0)
                P = [[Fr(v[0]), Cv[0] / Fr(p) ** e], [Fr(v[1]), Cv[1] / Fr(p) ** e]]
                if unit(det2(P), p):
                    break
            else:
                raise AssertionError("no cyclic vector")
            gs = [g1, mm(inv2(P), g2), tr2(P)]
            return k, gs, apply_q(X, gs)
    return None


def integral_gl(g, p):
    return unit(det2(g), p) and all(vq(e, p) >= 0 for row in g for e in row if e != 0)


def part_c():
    stats = {}
    rank1 = {}
    for p in (3, 5, 7):
        rng = random.Random(100 + p)
        vals = [0, 1, 2, p, 2 * p, p * p, p ** 3]
        st = {"pinned": 0, "rank<=1 mod p": 0}
        r1 = []
        while sum(st.values()) < 1500:
            T = {x: rng.choice(vals) * rng.choice((1, -1)) for x in CUBE}
            T = {x: v for x, v in T.items() if v}
            D = d.hdet(T)
            if D == 0:
                continue
            nf = normal_form(T, p)
            if nf is None:
                st["rank<=1 mod p"] += 1
                r1.append(T)
                for k in range(3):
                    X = leg_first(T, k)
                    A = [[X.get((0, j, l), 0) for l in range(2)] for j in range(2)]
                    B = [[X.get((1, j, l), 0) for l in range(2)] for j in range(2)]
                    check(all((det2(A) * a * a + d.beta(A, B) * a * b + det2(B) * b * b) % p == 0
                              for a in range(p) for b in range(p)), "(C) leg form vanishes mod p")
                continue
            k, gs, Y = nf
            check(all(integral_gl(g, p) for g in gs), "(C) g in GL_2(Z_(p))")
            check(set(Y) == set(EVEN) and Y[(0, 0, 0)] == 1 and Y[(0, 1, 1)] == 1,
                  "(C) normal form on the even tetrahedron")
            v = d.vp(D, p)
            check(vq(Y[(1, 0, 1)], p) + vq(Y[(1, 1, 0)], p) == v, "(C) energy*4 = v_p(Det)")
            check(trop(Y, p) == v, "(C) trop(gT) = v_p(Det)")
            Dy = 4 * Y[(1, 0, 1)] * Y[(1, 1, 0)]
            check(vq(Dy, p) == v, "(C) Det(normal form) = unit * Det(T)")
            st["pinned"] += 1
        stats[p] = st
        rank1[p] = r1
    T = {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1, (1, 1, 0): 5, (1, 1, 1): 25}
    k, gs, Y = normal_form(T, 5)
    check(trop(Y, 5) == 3 and d.vp(d.hdet(T), 5) == 3, "(C) Week 4 p=5 example")
    return stats, rank1, (k, gs, Y)


# ---------- (R) report only ----------

def climb(T, p, target, rng, iters=3000):
    X = dict(T)
    t = trop(X, p)
    mod = p ** (target + 3)
    for _ in range(iters):
        if t >= target:
            break
        k = rng.randrange(3)
        gs = [[[1, 0], [0, 1]] for _ in range(3)]
        if rng.random() < 0.9:
            i = rng.randrange(2)
            gs[k] = [[1, 0], [0, 1]]
            gs[k][i][1 - i] = rng.randrange(1, mod)
        else:
            gs[k] = [[0, 1], [1, 0]]
        Y = {x: v % mod for x, v in d.apply(X, (2, 2, 2), gs).items() if v % mod}
        ty = trop(Y, p)
        if ty is not None and ty >= t:
            X, t = Y, ty
    return t


def part_r(rank1):
    rng = random.Random(7)
    out = {}
    for p, L in rank1.items():
        tally = {"trop(id)=v": 0, "found g": 0, "not found": 0}
        for T in L[:60]:
            v = d.vp(d.hdet(T), p)
            if trop(T, p) == v:
                tally["trop(id)=v"] += 1
            elif climb(T, p, v, rng) >= v:
                tally["found g"] += 1
            else:
                tally["not found"] += 1
        out[p] = tally
    hard = []
    for T in OPEN5:
        v = d.vp(d.hdet(T), 5)
        hard.append((v, trop(T, 5), max(climb(T, 5, v, rng, 6000) for _ in range(3))))
    out["hard p=5"] = hard
    return out


OPEN5 = [
    {(0, 0, 0): 2, (0, 0, 1): -125, (0, 1, 0): 50, (0, 1, 1): 125, (1, 0, 0): 5, (1, 0, 1): -25,
     (1, 1, 0): -10, (1, 1, 1): 125},
    {(0, 0, 0): 2, (0, 0, 1): 10, (0, 1, 0): 125, (0, 1, 1): 10, (1, 0, 0): 25, (1, 0, 1): 125, (1, 1, 1): 125},
    {(0, 0, 0): 2, (0, 0, 1): -25, (0, 1, 0): -10, (0, 1, 1): 25, (1, 0, 0): 5, (1, 0, 1): -50,
     (1, 1, 0): -50, (1, 1, 1): 125},
    {(0, 0, 0): 1, (0, 0, 1): 5, (0, 1, 0): -25, (0, 1, 1): 5, (1, 0, 0): 125, (1, 0, 1): 5, (1, 1, 1): -125},
    {(0, 0, 0): 2, (0, 0, 1): 50, (0, 1, 1): 125, (1, 0, 0): -10, (1, 0, 1): -50, (1, 1, 0): -125},
    {(0, 0, 0): 1, (0, 0, 1): -125, (0, 1, 0): 25, (1, 0, 0): 25, (1, 0, 1): -5, (1, 1, 0): -5, (1, 1, 1): -125},
]


def main():
    nv, ne = part_v()
    nl = part_l()
    no = part_o()
    ng, nk, best = part_k()
    ns = part_s()
    cst, rank1, ex = part_c()
    rr = part_r(rank1)
    print("EXACT (integer / Fraction arithmetic)")
    print(f"  (V) vertex lemma: {nv} supports S, vertices of P(S) = normalised Det monomials in S; "
          f"m_p = trop/4 on {ne} random tensors")
    print(f"  (L) tensor product m(X(x)Y) = m(X)+m(Y), block direct sum m = average: {nl} pairs")
    print(f"  (O) T_p(+)T_p, T_p(+)GHZ, T_p(x)T_p, T_p(x)GHZ, p=3,5: bound of Corollary 6.5 / Theorem 6.6 attained and tight"
          f" at id; m(gZ) <= bound on {no} random g in GL_4(Z)^3")
    print(f"  (K) kappa_2(T_2): |GL_2(Z/4)| = {ng}, {nk} triples, max trop capped at 2 = {best}"
          f" -> kappa_2(T_2) = 1/4 < v_2(Det)/4 = 3/4")
    print(f"  (S) structure tensors: {ns} checks (Det = a^2 + 4b, T_p relabelling)")
    for p, st in cst.items():
        print(f"  (C) p={p}: {st}")
    k, gs, Y = ex
    print(f"  (C) example e001+e010+e100+5e110+25e111 (p=5): leg {k} first, "
          f"g = {[[[str(e) for e in r] for r in g] for g in gs]}")
    print(f"      normal form {dict((x, str(v)) for x, v in sorted(Y.items()))}, trop = 3 = v_5(Det)")
    print(f"  exact assertions: {COUNT[0]}, failed: {len(FAIL)}")
    print("REPORT ONLY (search, no assertion)")
    hard = rr.pop("hard p=5")
    for p, t in rr.items():
        print(f"  (R) p={p}, rank <= 1 mod p (first 60): {t}")
    print("  (R) p=5, six rank-1-mod-p tensors left open by the Week 4 exploratory search:")
    for v, t0, t in hard:
        print(f"      v_5(Det) = {v}, trop(id) = {t0}, best trop found = {t}")
    if FAIL:
        print("FAILED:", FAIL[:10])
        sys.exit(1)
    print("ALL EXACT CHECKS PASSED")


if __name__ == "__main__":
    main()
