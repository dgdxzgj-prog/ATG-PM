#!/usr/bin/env python3
"""Exact-arithmetic checks for Foundations/HeightDictionary.md (week 1).

A check, not a proof. Pure Python 3 standard library, integer arithmetic only.
The saturated lattice V ∩ Z^n is computed independently of the height formula
(p-saturation of the row lattice), then compared with the formula.
Exits with status 1 on any failure.
"""
import itertools
import random
import sys
from math import gcd

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


def det(M):
    """Bareiss fraction-free determinant of a square integer matrix."""
    n = len(M)
    if n == 0:
        return 1
    A = [row[:] for row in M]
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


def minors(M, t):
    m, n = len(M), len(M[0])
    for R in itertools.combinations(range(m), t):
        for C in itertools.combinations(range(n), t):
            yield det([[M[i][j] for j in C] for i in R])


def d(M, t):
    """t-th determinantal divisor; d_0 = 1, and 0 when t exceeds the rank."""
    if t == 0:
        return 1
    if t > min(len(M), len(M[0])):
        return 0
    g = 0
    for x in minors(M, t):
        g = gcd(g, x)
    return g


def rank(M):
    r = 0
    for t in range(1, min(len(M), len(M[0])) + 1):
        if d(M, t) != 0:
            r = t
        else:
            break
    return r


def gram_det(B):
    return det([[sum(x * y for x, y in zip(u, v)) for v in B] for u in B])


def hnf_rows(M):
    """Row Hermite normal form; returns the nonzero rows (a Z-basis of the row lattice)."""
    A = [row[:] for row in M if any(row)]
    if not A:
        return []
    n = len(A[0])
    out, col = [], 0
    while A and col < n:
        nz = [r for r in A if r[col] != 0]
        if not nz:
            col += 1
            continue
        while len([r for r in A if r[col] != 0]) > 1:
            nz = sorted([r for r in A if r[col] != 0], key=lambda r: abs(r[col]))
            piv = nz[0]
            new = []
            for r in A:
                if r is piv or r[col] == 0:
                    new.append(r)
                else:
                    q = r[col] // piv[col]
                    new.append([a - q * b for a, b in zip(r, piv)])
            A = [r for r in new if any(r)]
        piv = [r for r in A if r[col] != 0][0]
        if piv[col] < 0:
            piv = [-x for x in piv]
        out.append(piv)
        A = [r for r in A if r[col] == 0 and any(r)]
        col += 1
    return out


def prime_factors(x):
    x, ps, p = abs(x), [], 2
    while p * p <= x:
        if x % p == 0:
            ps.append(p)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        ps.append(x)
    return ps


def left_kernel_mod_p(B, p):
    """A nonzero c in F_p^r with c B = 0 mod p, or None."""
    r, n = len(B), len(B[0])
    rows = [[B[i][j] % p for j in range(n)] + [1 if k == i else 0 for k in range(r)]
            for i in range(r)]
    lead = 0
    for j in range(n):
        piv = next((i for i in range(lead, r) if rows[i][j] % p), None)
        if piv is None:
            continue
        rows[lead], rows[piv] = rows[piv], rows[lead]
        inv = pow(rows[lead][j], p - 2, p)
        rows[lead] = [(x * inv) % p for x in rows[lead]]
        for i in range(r):
            if i != lead and rows[i][j]:
                f = rows[i][j]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[lead])]
        lead += 1
    if lead == r:
        return None
    return rows[lead][n:]


def saturate(M):
    """Z-basis of (row space of M) ∩ Z^n, computed by p-saturation, not by the formula."""
    B = hnf_rows(M)
    r = len(B)
    if r == 0:
        return B
    for p in prime_factors(d(B, r)):
        while True:
            c = left_kernel_mod_p(B, p)
            if c is None:
                break
            x = [sum(c[i] * B[i][j] for i in range(r)) for j in range(len(B[0]))]
            assert all(v % p == 0 for v in x)
            B = hnf_rows(B + [[v // p for v in x]])
            assert len(B) == r
    return B


def vp(x, p):
    if x == 0:
        return float("inf")
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def check_matrix(M, label):
    r = rank(M)
    if r == 0:
        return
    S = saturate(M)
    H2 = gram_det(S)
    check(H2 >= 1, f"{label}: H(V)^2 = {H2} < 1")
    B = hnf_rows(M)
    check(len(B) == r, f"{label}: lattice basis has {len(B)} rows, rank {r}")
    dr = d(M, r)
    check(d(B, r) == dr, f"{label}: d_r(B) = {d(B, r)} != d_r(M) = {dr}")
    check(gram_det(B) == dr * dr * H2, f"{label}: general-rank formula fails")
    if r == len(M):
        G = gram_det(M)
        check(G == sum(x * x for x in minors(M, r)), f"{label}: Cauchy-Binet fails")
        check(G == dr * dr * H2, f"{label}: full-row-rank formula fails")
        nz = [abs(x) for x in minors(M, r) if x != 0]
        check(dr <= min(nz) and min(nz) ** 2 <= G, f"{label}: d_r <= min|Delta| <= ||P||_2 fails")
    for p in (2, 3, 5):
        for t in range(0, min(len(M), len(M[0])) + 2):
            dt = d(M, t) if t <= min(len(M), len(M[0])) else 0
            w = 0
            if t == 0:
                w = 0
            elif dt == 0:
                w = float("inf")
            else:
                while all(x % p ** (w + 1) == 0 for x in minors(M, t)):
                    w += 1
            check(w == vp(dt, p), f"{label}: w_p^(t) != v_p(d_t) at p={p}, t={t}")


def main():
    counts = {}

    # Review example: rank 2, three rows, M M^T singular.
    M = [[2, 0], [0, 2], [2, 2]]
    check(gram_det(M) == 0, "review example: M M^T should be singular")
    check(hnf_rows(M) == [[2, 0], [0, 2]], "review example: lattice basis")
    check(d(M, 2) == 4 and gram_det(saturate(M)) == 1, "review example: H(V) = 1")
    check_matrix(M, "review example")

    # Mixing counterexample: numerator from independent rows, denominator from M.
    M = [[2, 0], [3, 0]]
    Bp = [[2, 0]]
    check(gram_det(Bp) != d(M, 1) ** 2 * gram_det(saturate(M)),
          "mixing example: should fail when mixing B' with d_r(M)")
    check(gram_det(Bp) == d(Bp, 1) ** 2 * gram_det(saturate(M)),
          "mixing example: B' with d_r(B') should give H(V)")
    check_matrix(M, "mixing example")

    # Exhaustive: all 2x3 matrices with entries in {-2..2}.
    n = 0
    for e in itertools.product(range(-2, 3), repeat=6):
        check_matrix([list(e[:3]), list(e[3:])], f"exhaustive {e}")
        n += 1
    counts["exhaustive 2x3 in [-2,2]"] = n

    # Random: full row rank and deficient rank, several shapes.
    rng = random.Random(20261222)
    n = 0
    for _ in range(300):
        m, k = rng.choice([(2, 4), (3, 4), (3, 5), (4, 4)])
        vals = [0, 1, -1, 2, 3, 4, 6, 9, -8, 12]
        M = [[rng.choice(vals) for _ in range(k)] for _ in range(m)]
        check_matrix(M, f"random {M}")
        n += 1
    for _ in range(200):
        m, k, r = rng.choice([(3, 4, 2), (4, 4, 2), (4, 5, 3), (3, 3, 1)])
        X = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(m)]
        Y = [[rng.randint(-3, 3) for _ in range(k)] for _ in range(r)]
        M = [[sum(X[i][s] * Y[s][j] for s in range(r)) for j in range(k)] for i in range(m)]
        check_matrix(M, f"low-rank {M}")
        n += 1
    counts["random"] = n

    # Section 6 remark: H(V (x) W) = H(V)^dim W * H(W)^dim V, saturation computed independently.
    n = 0
    for _ in range(60):
        A = [[rng.randint(-3, 3) for _ in range(3)] for _ in range(rng.choice([1, 2]))]
        Bm = [[rng.randint(-3, 3) for _ in range(2)] for _ in range(rng.choice([1, 2]))]
        r1, r2 = rank(A), rank(Bm)
        if r1 != len(A) or r2 != len(Bm):
            continue
        K = [[a * b for a in ra for b in rb] for ra in A for rb in Bm]
        HV, HW, HK = gram_det(saturate(A)), gram_det(saturate(Bm)), gram_det(saturate(K))
        check(HK == HV ** r2 * HW ** r1, f"tensor height: A={A}, B={Bm}")
        check(gram_det(K) == gram_det(A) ** r2 * gram_det(Bm) ** r1, f"Gram Kronecker: A={A}, B={Bm}")
        n += 1
    counts["tensor-height pairs"] = n

    for key, v in counts.items():
        print(f"{key}: {v} matrices")
    if FAIL:
        print(f"FAILED: {len(FAIL)}")
        for f in FAIL[:20]:
            print("  " + f)
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
