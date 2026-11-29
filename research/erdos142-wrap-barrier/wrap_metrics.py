"""Measure cyclic wraparound triples in exact interval 3-free examples."""

from itertools import combinations, product
from cyclic_comparison import maximum


def wrap_triples(points, p):
    points = set(points)
    triples = set()
    for x, y, z in combinations(sorted(points), 3):
        if any((x + z - 2 * y) % p == 0
               for x, y, z in ((x, y, z), (x, z, y), (y, x, z))):
            triples.add((x, y, z))
    return sorted(triples)


def cover_number(triples):
    if not triples:
        return 0
    triples = [frozenset(t) for t in triples]

    def search(edges, chosen):
        if not edges:
            return chosen
        edge = min(edges, key=lambda e: sum(x in f for f in edges for x in e))
        return min(search([f for f in edges if x not in f], chosen + 1)
                   for x in edge)

    return search(triples, 0)


def best_linear_half(points, p):
    points = set(points)
    length = (p + 1) // 2
    return max(sum(start + j in points for j in range(length))
               for start in range(p - length + 1))


def normalized_maxima(p):
    """Enumerate every maximum interval example whose least point is zero."""
    target = len(maximum(p, False))
    forbidden = [[0] * p for _ in range(p)]
    for x, y in combinations(range(p), 2):
        completions = [2 * x - y, 2 * y - x]
        if (x + y) % 2 == 0:
            completions.append((x + y) // 2)
        for z in completions:
            if 0 <= z < p:
                forbidden[x][y] |= 1 << z
        forbidden[y][x] = forbidden[x][y]

    answers = []

    def extend(chosen, allowed):
        if len(chosen) + allowed.bit_count() < target:
            return
        if len(chosen) == target:
            answers.append(tuple(chosen))
            return
        while len(chosen) + allowed.bit_count() >= target:
            bit = allowed & -allowed
            allowed ^= bit
            point = bit.bit_length() - 1
            next_allowed = allowed
            for previous in chosen:
                next_allowed &= ~forbidden[point][previous]
            extend(chosen + [point], next_allowed)

    extend([0], ((1 << p) - 1) ^ 1)
    return answers


def cantor_set(m):
    return {sum(bit * 3 ** i for i, bit in enumerate(bits))
            for bits in product((0, 1), repeat=m)}


def check_cantor_barrier(m):
    """Check the maps used in the all-m proof, without optimizing a cover."""
    assert m % 2 == 0 and m >= 2
    q = (3 ** m + 1) // 2
    points = cantor_set(m)
    assert len(points) == 2 ** m
    pairs = {frozenset((x, q - 1 - x)) for x in points}
    assert len(pairs) == 2 ** (m - 1)
    images = set()
    for pair in pairs:
        x = min(pair)
        complement = q - 1 - x
        rotated = (3 * x + 1) % q
        rotated_complement = (3 * complement + 1) % q
        image = frozenset((rotated, rotated_complement))
        assert rotated in points and rotated_complement in points
        assert image in pairs
        assert (complement + rotated - 2 * x) % q == 0
        assert (x + rotated_complement - 2 * complement) % q == 0
        images.add(image)
    assert images == pairs
    lower = {x for x in points if x < 3 ** (m - 1)}
    assert len(lower) == 2 ** (m - 1)
    assert not wrap_triples(lower, q)
    return q, len(points), len(pairs)


def check_amplification():
    m, length = 2, 5
    modulus = ((3 ** m + 1) // 2) * (2 * length + 1)
    base = cantor_set(m)
    fiber = {0, 1, 3, 4}
    amplified = {(2 * length + 1) * c + b for c in base for b in fiber}
    ordinary = []
    for triple in combinations(sorted(amplified), 3):
        if any(x + z == 2 * y for x, y, z in
               ((triple[0], triple[1], triple[2]),
                (triple[0], triple[2], triple[1]),
                (triple[1], triple[0], triple[2]))):
            ordinary.append(triple)
    assert not ordinary
    wraps = wrap_triples(amplified, modulus)
    assert cover_number(wraps) == len(amplified) // 2
    return modulus, len(amplified), len(wraps)


if __name__ == "__main__":
    print("p interval cyclic wraps repair best_linear_half example")
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        interval = maximum(p, False)
        cyclic = maximum(p, True)
        wraps = wrap_triples(interval, p)
        print(p, len(interval), len(cyclic), len(wraps),
              cover_number(wraps), best_linear_half(interval, p),
              ",".join(str(x + 1) for x in interval), flush=True)

    print("\nall normalized interval maxima")
    print("p count repair_min repair_max half_min half_max")
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        examples = normalized_maxima(p)
        repairs = [cover_number(wrap_triples(a, p)) for a in examples]
        halves = [best_linear_half(a, p) for a in examples]
        print(p, len(examples), min(repairs), max(repairs),
              min(halves), max(halves), flush=True)

    print("\nternary cyclic-repair theorem checks")
    for m in (2, 4, 6, 8):
        print(m, *check_cantor_barrier(m), flush=True)
    print("amplified", *check_amplification(), flush=True)
