"""Exact finite checks for the localization note. Run with Python 3."""
from itertools import combinations, product
from fractions import Fraction


def progressions(n, k):
    for d in range(1, (n - 1) // (k - 1) + 1):
        for start in range(1, n - (k - 1) * d + 1):
            yield tuple(start + i * d for i in range(k))


def is_free(points, progressions_):
    return all(any(x not in points for x in pattern) for pattern in progressions_)


def largest(n, k):
    patterns = list(progressions(n, k))
    for t in range(n, 0, -1):
        for candidate in combinations(range(1, n + 1), t):
            if is_free(set(candidate), patterns):
                return set(candidate)


def check_affine(n, p, k):
    target = largest(n, k)
    patterns = list(progressions(n, k))
    pair = [2, 7]
    hist = [0, 0, 0]
    for slope, shift in product(range(p), repeat=2):
        points = {x for x in range(1, n + 1) if (slope * x + shift) % p in target}
        if slope:
            assert is_free(points, patterns)
        hist[sum(i in points for i in pair)] += 1
    a = len(target)
    assert hist == [(p - a) ** 2, 2 * a * (p - a), a ** 2]
    return p * (p - 1)


def check_packets(n):
    cases = 0
    for h in range(3, n + 1):
        for d in range(1, (n - 1) // (h - 1) + 1):
            for start in range(1, n - (h - 1) * d + 1):
                j = start // d
                for b in range(1, h + 1):
                    inner = b * max(0, (j + h) // b - (j + b - 1) // b)
                    outer = b * ((j + h + b - 1) // b - j // b)
                    assert h - 2 * b < inner <= h <= outer < h + 2 * b
                    cases += 1
    return cases


def check_fibers(n, q, k):
    v = (n + q - 1) // q
    s = 2 * v + 1
    base, fiber = largest((q - 1) // 2, k), largest(v, k)
    base = sorted(base)
    patterns = list(progressions(n, k))
    total = s ** len(base)
    occupancy = [0] * (n + 1)
    for shifts in product(range(s), repeat=len(base)):
        translate = dict(zip(base, shifts))
        points = {x for x in range(1, n + 1)
                  if x % q in translate and (x // q + translate[x % q]) % s in fiber}
        assert is_free(points, patterns)
        for x in points:
            occupancy[x] += 1
    for x in range(1, n + 1):
        assert occupancy[x] * s == total * len(fiber) * (x % q in base)
    alpha = Fraction(len(base), q)
    beta = Fraction(len(fiber), s)
    intervals = 0
    for h in range(2, n + 1):
        for pattern in progressions(n, h):
            if (pattern[1] - pattern[0]) % q == 0:
                continue
            mean = Fraction(sum(occupancy[x] for x in pattern), total)
            assert abs(mean - alpha * beta * h) <= len(base) * beta
            intervals += 1
    return total, intervals


if __name__ == "__main__":
    affine = sum(check_affine(10, 23, k) for k in (3, 4, 5))
    fibers = [check_fibers(27, 7, k) for k in (3, 4, 5)]
    print(f"{affine} nonzero affine copies passed (k=3,4,5).")
    print(f"{sum(x for x, _ in fibers)} fiber shift configurations passed.")
    print(f"{sum(y for _, y in fibers)} exact mean counts passed.")
    print(f"{check_packets(30)} progression/packet comparisons passed.")
