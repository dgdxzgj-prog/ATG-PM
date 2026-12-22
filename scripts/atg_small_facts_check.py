#!/usr/bin/env python3
"""Exact checks of small facts used in Foundations/ATG_Understanding.md.

A check, not a proof. Pure Python 3 standard library; exact integer / Fraction
arithmetic except where noted. Exits with status 1 on any failure.

(a) Cut-integral example on points 0, 1, 2 of a line: the direct sum of a
    size-d label on {0,1} and one on {1,2} has rank d+1 across both cuts.
(b) Three points: quantum-functional weights theta_k = (s - d_ij)/s with scale s
    (s = half the perimeter) reproduce every wire length and the triangle value.
(c) Two-site thermal values phi_c(M) = sum_j c^{e_j} (Smith exponents e_j at p,
    c = p^{-t}): monotone under integral maps, multiplicative under Kronecker
    products, additive under direct sums. (External introductory example.)
(d) Diagonal Gibbs identity: max over distributions pi of
    H(pi) - lambda*ln(p)*E_pi[v] equals ln sum_j p^{-lambda v_j}, attained at
    the Gibbs distribution (checked numerically against a grid; floating point).
"""
import itertools
import math
import random
import sys
from fractions import Fraction
from math import gcd

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)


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


def rank(M):
    A = [[Fraction(x) for x in row] for row in M]
    r = 0
    for col in range(len(A[0]) if A else 0):
        piv = next((i for i in range(r, len(A)) if A[i][col] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, len(A)):
            if A[i][col] != 0:
                f = A[i][col] / A[r][col]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        r += 1
    return r


def vp(x, p):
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


def phi(M, p, c):
    return sum(c ** e for e in smith_exponents(M, p))


def mul(A, B):
    return [[sum(a * b for a, b in zip(r, col)) for col in zip(*B)] for r in A]


def kron(A, B):
    return [[a * b for a in ra for b in rb] for ra in A for rb in B]


def dsum(A, B):
    n, n2 = len(A[0]), len(B[0])
    return [r + [0] * n2 for r in A] + [[0] * n + r for r in B]


def part_a():
    # Legs: a at point 0, (b1, b2) at point 1, c at point 2.
    # X = sum_j e_j(a) e_j(b1), Y = sum_k e_k(b2) e_k(c); direct sum on all points.
    for dd in range(2, 7):
        # Direct sum on S={0,1,2}: block 1 uses (a: 0..d-1, b: 0..d-1, c: 0),
        # block 2 uses (a: d, b: d..2d-1, c: 1..d). Entries are 1 on the diagonals.
        A, B, C = dd + 1, 2 * dd, dd + 1
        T = {}
        for j in range(dd):
            T[(j, j, 0)] = 1
        for k in range(dd):
            T[(dd, dd + k, 1 + k)] = 1
        cut1 = [[T.get((a, b, c), 0) for b in range(B) for c in range(C)] for a in range(A)]
        cut2 = [[T.get((a, b, c), 0) for a in range(A) for b in range(B)] for c in range(C)]
        r1, r2 = rank(cut1), rank(cut2)
        check(r1 == dd + 1 and r2 == dd + 1, f"(a) d={dd}: cut ranks {r1}, {r2}")
        lhs = 2 * math.log2(dd + 1)
        check(lhs > math.log2(dd) + 2, f"(a) d={dd}: 2log(d+1) <= log d + 2")


def part_b():
    # Triangles with rational sides (and the unit equilateral triangle).
    for sides in [(1, 1, 1), (3, 4, 5), (2, 3, 4), (5, 5, 8), (Fraction(1, 2), 1, 1)]:
        d12, d23, d13 = (Fraction(x) for x in sides)
        s = (d12 + d23 + d13) / 2
        theta = {1: (s - d23) / s, 2: (s - d13) / s, 3: (s - d12) / s}
        check(all(t >= 0 for t in theta.values()), f"(b) {sides}: negative weight")
        check(sum(theta.values()) == 1, f"(b) {sides}: weights do not sum to 1")
        check(s * (theta[1] + theta[2]) == d12, f"(b) {sides}: wire 12")
        check(s * (theta[2] + theta[3]) == d23, f"(b) {sides}: wire 23")
        check(s * (theta[1] + theta[3]) == d13, f"(b) {sides}: wire 13")


def part_c():
    rng = random.Random(20261222)
    n = 0
    for _ in range(300):
        p = rng.choice([2, 3, 5])
        c = Fraction(1, p ** rng.choice([0, 1, 2, 3]))
        vals = [0, 1, -1, p, 2 * p, p * p, 3, 1 + p]

        def R(m, k):
            return [[rng.choice(vals) for _ in range(k)] for _ in range(m)]

        M = R(rng.choice([2, 3]), rng.choice([2, 3]))
        N = R(2, 2)
        A = R(rng.choice([2, 3]), len(M))
        B = R(len(M[0]), rng.choice([2, 3]))
        check(phi(mul(mul(A, M), B), p, c) <= phi(M, p, c), f"(c) monotone {M}")
        check(phi(kron(M, N), p, c) == phi(M, p, c) * phi(N, p, c), f"(c) mult {M},{N}")
        check(phi(dsum(M, N), p, c) == phi(M, p, c) + phi(N, p, c), f"(c) add {M},{N}")
        n += 1
    return n


def part_d():
    rng = random.Random(7)
    for _ in range(50):
        p = rng.choice([2, 3, 5])
        lam = rng.choice([0.25, 0.5, 1.0, 2.0])
        v = [rng.randint(0, 3) for _ in range(3)]
        target = math.log(sum(p ** (-lam * x) for x in v))
        z = sum(math.exp(-lam * math.log(p) * x) for x in v)
        gibbs = [math.exp(-lam * math.log(p) * x) / z for x in v]

        def F(pi):
            ent = -sum(q * math.log(q) for q in pi if q > 0)
            return ent - lam * math.log(p) * sum(q * x for q, x in zip(pi, v))

        check(abs(F(gibbs) - target) < 1e-12, f"(d) Gibbs value p={p} v={v}")
        best = -1e9
        steps = 60
        for i in range(steps + 1):
            for j in range(steps + 1 - i):
                best = max(best, F([i / steps, j / steps, (steps - i - j) / steps]))
        check(best <= target + 1e-12, f"(d) grid exceeds Gibbs value p={p} v={v}")


def main():
    part_a()
    part_b()
    nc = part_c()
    part_d()
    print(f"(a) line example d=2..6; (b) 5 triangles; (c) {nc} random matrices; (d) 50 Gibbs cases")
    if FAIL:
        print(f"FAILED: {len(FAIL)}")
        for f in FAIL[:20]:
            print("  " + f)
        sys.exit(1)
    print("all checks passed")


if __name__ == "__main__":
    main()
