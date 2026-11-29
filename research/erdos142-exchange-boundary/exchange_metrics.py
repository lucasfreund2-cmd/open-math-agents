"""Exact finite tests for the extremal exchange lemma in Erdős #142."""

from functools import lru_cache
from itertools import combinations
from math import gcd
from cyclic_comparison import maximum


def progressions(n, k=3):
    for step in range(1, (n - 1) // (k - 1) + 1):
        for start in range(n - (k - 1) * step):
            yield frozenset(start + i * step for i in range(k))


def generic_maximum(n, k):
    patterns = tuple(progressions(n, k))
    for size in range(n, 0, -1):
        for candidate in combinations(range(n), size):
            points = set(candidate)
            if all(not pattern <= points for pattern in patterns):
                return points


def cover_number(edges, index):
    masks = {sum(1 << index[x] for x in edge) for edge in edges}

    @lru_cache(None)
    def solve(state):
        current = set(state)
        singles = 0
        while True:
            singleton = next((edge for edge in current
                              if edge & (edge - 1) == 0), None)
            if singleton is None:
                break
            singles += 1
            current = {edge for edge in current if not edge & singleton}
        if not current:
            return singles
        edge = min(current, key=int.bit_count)
        vertices = [1 << i for i in range(edge.bit_length()) if edge >> i & 1]
        return singles + 1 + min(solve(tuple(sorted(
            other for other in current if not other & vertex)))
            for vertex in vertices)

    return solve(tuple(sorted(masks)))


def conflict_cover(a, x, patterns):
    union = a | x
    edges = {pattern & a for pattern in patterns if pattern <= union}
    assert all(edge and edge != pattern for edge, pattern in
               ((pattern & a, pattern) for pattern in patterns
                if pattern <= union))
    return cover_number(edges, {point: i for i, point in enumerate(sorted(a))})


def incidence_matching(a, x, patterns):
    neighbors = {point: set() for point in x}
    union = a | x
    for pattern in patterns:
        if pattern <= union and pattern & a and pattern & x:
            for challenger in pattern & x:
                neighbors[challenger].update(pattern & a)
    matched = {}

    def augment(challenger, seen):
        for incumbent in neighbors[challenger] - seen:
            seen.add(incumbent)
            if incumbent not in matched or augment(matched[incumbent], seen):
                matched[incumbent] = challenger
                return True
        return False

    return sum(augment(challenger, set()) for challenger in x)


def analyze(n):
    a = set(maximum(n, False))
    p = 2 * n + 1
    patterns = tuple(progressions(n))
    cache = {}
    distribution = {}
    best = []
    for slope in (value for value in range(1, p) if gcd(value, p) == 1):
        for shift in range(p):
            image = {(slope * point + shift) % p for point in a}
            x = frozenset((image & set(range(n))) - a)
            if x not in cache:
                challenger = set(x)
                cache[x] = (conflict_cover(a, challenger, patterns),
                            incidence_matching(a, challenger, patterns))
            cover, matching = cache[x]
            assert cover >= len(x)
            assert matching == len(x)
            distribution[(len(x), cover)] = distribution.get((len(x), cover), 0) + 1
            if not best or len(x) > len(best[0][0]):
                best = [(x, cover, slope, shift)]
            elif len(x) == len(best[0][0]):
                best.append((x, cover, slope, shift))
    maximum_x = len(best[0][0])
    covers = [entry[1] for entry in best]
    expected = len(a) * (n - len(a)) / p
    return {
        "n": n,
        "p": p,
        "a": len(a),
        "expected": expected,
        "maximum_x": maximum_x,
        "cover_min_at_max": min(covers),
        "cover_max_at_max": max(covers),
        "different_challengers": len(cache),
        "distribution": distribution,
    }


def check_higher_k(n, k):
    a = generic_maximum(n, k)
    p = 2 * n + 1
    patterns = tuple(progressions(n, k))
    seen = set()
    largest = 0
    for slope in (value for value in range(1, p) if gcd(value, p) == 1):
        for shift in range(p):
            image = {(slope * point + shift) % p for point in a}
            x = frozenset((image & set(range(n))) - a)
            if x in seen:
                continue
            seen.add(x)
            challenger = set(x)
            assert conflict_cover(a, challenger, patterns) >= len(x)
            assert incidence_matching(a, challenger, patterns) == len(x)
            largest = max(largest, len(x))
    return n, k, len(a), largest, len(seen)


def greedy_pack(n):
    a = set(maximum(n, False))
    p = 2 * n + 1
    patterns = tuple(progressions(n))
    complement = set(range(n)) - a
    images = []
    for slope in (value for value in range(1, p) if gcd(value, p) == 1):
        for shift in range(p):
            images.append({(slope * point + shift) % p for point in a}
                          & set(range(n)))
    remaining = set(complement)
    challengers = []
    while 2 * len(remaining) >= len(complement):
        challenger = max((image & remaining for image in images), key=len)
        assert len(challenger) * p >= len(a) * len(remaining)
        assert conflict_cover(a, challenger, patterns) >= len(challenger)
        assert incidence_matching(a, challenger, patterns) == len(challenger)
        challengers.append(challenger)
        remaining -= challenger
    assert all(challengers[i].isdisjoint(challengers[j])
               for i in range(len(challengers))
               for j in range(i))
    return (n, len(a), len(challengers), min(map(len, challengers)),
            len(complement) - len(remaining), len(complement))


if __name__ == "__main__":
    print("N p r expected maxX coverRange challengers")
    for n in (8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30):
        result = analyze(n)
        print(result["n"], result["p"], result["a"],
              f'{result["expected"]:.3f}', result["maximum_x"],
              f'{result["cover_min_at_max"]}-{result["cover_max_at_max"]}',
              result["different_challengers"], flush=True)
    print("higher-k checks")
    for n, k in ((10, 4), (12, 4), (10, 5), (12, 5)):
        print(*check_higher_k(n, k), flush=True)
    print("greedy disjoint packs")
    for n in (10, 14, 18, 22, 26, 30):
        print(*greedy_pack(n), flush=True)
